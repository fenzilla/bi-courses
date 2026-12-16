#!/usr/bin/env python3
"""Lab 7 Part F: inventory a workspace with the admin scan API
(WorkspaceInfo GetInfo → GetScanStatus → GetScanResult) and write inventory.json.

Dry-run (no app registration, no network): the three requests are printed and
samples/scan_result_sample.json stands in for the scan result, so the same
transformation runs and inventory.json is written:
    python3 admin_scan.py --dry-run

Full mode needs, in addition to Part A:
  * tenant setting "Service principals can access read-only admin APIs" enabled
    for the app's security group (Admin portal → Admin API settings);
  * for DAX and M expressions in the result, the two "Enhance admin APIs
    responses ..." settings as well;
  * the workspace ID(s) to scan (Get them from Get-PowerBIWorkspace or the URL).
    export PBI_TENANT_ID=... PBI_CLIENT_ID=... PBI_CLIENT_SECRET=...
    python3 admin_scan.py --workspace-id a1b2c3d4-... [--workspace-id ...] --out inventory.json

Limits (2026): 100 workspace IDs per GetInfo call, 500 GetInfo calls per hour,
scan results are kept for 24 hours. Module 8 runs this across the tenant with
admin/workspaces/modified to find what changed.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

BASE = "https://api.powerbi.com/v1.0/myorg"
SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]
SAMPLE_WORKSPACE = "a1b2c3d4-0000-4000-8000-000000000007"
SAMPLE_SCAN_ID = "c0ffee00-0000-4000-8000-00000000005c"
HERE = Path(__file__).resolve().parent


def get_token(dry_run: bool) -> str:
    if dry_run:
        return "<access-token>"
    import msal  # lazy

    app = msal.ConfidentialClientApplication(
        os.environ["PBI_CLIENT_ID"],
        authority=f"https://login.microsoftonline.com/{os.environ['PBI_TENANT_ID']}",
        client_credential=os.environ["PBI_CLIENT_SECRET"],
    )
    result = app.acquire_token_for_client(scopes=SCOPE)
    if "access_token" not in result:
        sys.exit(f"Token request failed: {result.get('error_description')}")
    return result["access_token"]


def show(method, url, body=None):
    print(f"\n{method} {url}")
    print("Authorization: Bearer <token>")
    if body is not None:
        print(json.dumps(body, indent=2))


def scan(workspace_ids, dry_run):
    """Run the three-step scan and return the scan result JSON."""
    info_url = (f"{BASE}/admin/workspaces/getInfo?lineage=True&datasourceDetails=True"
                f"&datasetSchema=True&datasetExpressions=True")
    body = {"workspaces": workspace_ids}
    show("POST", info_url, body)

    if dry_run:
        print("  202 Accepted (dry-run)")
        scan_id = SAMPLE_SCAN_ID
        show("GET", f"{BASE}/admin/workspaces/scanStatus/{scan_id}")
        print("  200 OK (dry-run) status=Succeeded")
        show("GET", f"{BASE}/admin/workspaces/scanResult/{scan_id}")
        print("  200 OK (dry-run) -> samples/scan_result_sample.json")
        with open(HERE / "samples" / "scan_result_sample.json", encoding="utf-8") as f:
            return json.load(f)

    import requests  # lazy

    headers = {"Authorization": f"Bearer {get_token(False)}"}
    r = requests.post(info_url, headers=headers, json=body, timeout=60)
    if r.status_code != 202:
        sys.exit(f"  {r.status_code} {r.text[:500]}")
    scan_id = r.json()["id"]
    print(f"  202 Accepted scan id {scan_id}")

    status_url = f"{BASE}/admin/workspaces/scanStatus/{scan_id}"
    while True:
        show("GET", status_url)
        s = requests.get(status_url, headers=headers, timeout=60)
        if s.status_code == 429:
            time.sleep(int(s.headers.get("Retry-After", "30")))
            continue
        status = s.json().get("status")
        print(f"  {s.status_code} status={status}")
        if status == "Succeeded":
            break
        if status in ("Failed", "Cancelled"):
            sys.exit(f"Scan {status}: {s.text[:500]}")
        time.sleep(5)

    result_url = f"{BASE}/admin/workspaces/scanResult/{scan_id}"
    show("GET", result_url)
    res = requests.get(result_url, headers=headers, timeout=120)
    if res.status_code >= 400:
        sys.exit(f"  {res.status_code} {res.text[:500]}")
    print(f"  {res.status_code} OK")
    return res.json()


def to_inventory(scan_result: dict) -> dict:
    """Flatten the scan result into the inventory shape Module 8 consumes."""
    sources = {d["datasourceId"]: d for d in scan_result.get("datasourceInstances", [])}
    inventory = {"scannedAt": scan_result.get("createdDateTime"), "workspaces": []}
    for ws in scan_result.get("workspaces", []):
        entry = {
            "id": ws["id"],
            "name": ws.get("name"),
            "state": ws.get("state"),
            "onCapacity": ws.get("isOnDedicatedCapacity", False),
            "users": [
                {"name": u.get("displayName"), "principalType": u.get("principalType"),
                 "role": u.get("groupUserAccessRight"),
                 "email": u.get("emailAddress") or u.get("identifier")}
                for u in ws.get("users", [])
            ],
            "semanticModels": [],
            "reports": [],
            "dashboards": [d.get("displayName") for d in ws.get("dashboards", [])],
        }
        for ds in ws.get("datasets", []):
            measures = [m for t in ds.get("tables", []) for m in t.get("measures", [])]
            entry["semanticModels"].append({
                "id": ds["id"],
                "name": ds.get("name"),
                "owner": ds.get("configuredBy"),
                "endorsement": (ds.get("endorsementDetails") or {}).get("endorsement", "None"),
                "hasSensitivityLabel": "sensitivityLabel" in ds,
                "storageMode": ds.get("targetStorageMode"),
                "tables": len(ds.get("tables", [])),
                "measures": len(measures),
                "measuresWithoutDescription": [m["name"] for m in measures if not m.get("description")],
                "refreshSchedule": ds.get("refreshSchedule"),
                "dataSources": [
                    {"type": sources[u["datasourceInstanceId"]].get("datasourceType"),
                     "details": sources[u["datasourceInstanceId"]].get("connectionDetails"),
                     "gatewayId": sources[u["datasourceInstanceId"]].get("gatewayId")}
                    for u in ds.get("datasourceUsages", []) if u["datasourceInstanceId"] in sources
                ],
            })
        for rp in ws.get("reports", []):
            entry["reports"].append({
                "id": rp["id"],
                "name": rp.get("name"),
                "type": rp.get("reportType"),
                "semanticModelId": rp.get("datasetId"),
                "modifiedBy": rp.get("modifiedBy"),
                "modifiedAt": rp.get("modifiedDateTime"),
            })
        inventory["workspaces"].append(entry)
    inventory["summary"] = {
        "workspaces": len(inventory["workspaces"]),
        "semanticModels": sum(len(w["semanticModels"]) for w in inventory["workspaces"]),
        "reports": sum(len(w["reports"]) for w in inventory["workspaces"]),
        "uncertifiedModels": [m["name"] for w in inventory["workspaces"] for m in w["semanticModels"]
                              if m["endorsement"] != "Certified"],
        "servicePrincipalsWithAccess": [u["name"] for w in inventory["workspaces"] for u in w["users"]
                                        if u["principalType"] == "App"],
    }
    return inventory


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--workspace-id", action="append", default=[], help="repeatable; max 100 per call")
    p.add_argument("--out", default="inventory.json")
    p.add_argument("--dry-run", action="store_true", help="print requests; use the sample scan result")
    a = p.parse_args()

    if not a.dry_run:
        missing = [k for k in ("PBI_TENANT_ID", "PBI_CLIENT_ID", "PBI_CLIENT_SECRET") if k not in os.environ]
        if missing:
            sys.exit(f"Set {', '.join(missing)} (or use --dry-run)")
        if not a.workspace_id:
            sys.exit("Pass at least one --workspace-id (or use --dry-run)")

    ids = a.workspace_id or [SAMPLE_WORKSPACE]
    if len(ids) > 100:
        sys.exit("GetInfo accepts at most 100 workspace IDs per call; batch them")

    print("DRY RUN: nothing will be sent" if a.dry_run else "Live run")
    result = scan(ids, a.dry_run)
    inventory = to_inventory(result)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2)
    s = inventory["summary"]
    print(f"\nWrote {a.out}: {s['workspaces']} workspace(s), {s['semanticModels']} semantic model(s), "
          f"{s['reports']} report(s); uncertified models: {s['uncertifiedModels'] or 'none'}")


if __name__ == "__main__":
    main()
