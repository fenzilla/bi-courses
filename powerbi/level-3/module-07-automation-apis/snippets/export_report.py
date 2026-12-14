#!/usr/bin/env python3
"""Lab 7 Part C: export the Meridian Executive report to PDF (West region only)
and, optionally, run an enhanced refresh of the 2026 Sales partitions.

Dry-run (no app registration, no network):
    python3 export_report.py --dry-run
    python3 export_report.py --dry-run --refresh-partitions

Full mode (service principal; needs the Part A setup and a workspace on
Fabric, Premium or PPU capacity because export-to-file and enhanced refresh
are capacity features):
    export PBI_TENANT_ID=...  PBI_CLIENT_ID=...  PBI_CLIENT_SECRET=...
    pip install msal requests
    python3 export_report.py --region West --out Meridian-West.pdf
    python3 export_report.py --refresh-partitions

The secret is read from the environment (or Azure Key Vault in production),
never from this file. `msal` and `requests` are imported only in full mode so
the dry run works on a machine with nothing but Python installed.
"""
import argparse
import json
import os
import sys
import time

BASE = "https://api.powerbi.com/v1.0/myorg"
SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]

# Deterministic placeholder IDs used only in dry-run output.
SAMPLE = {
    "workspace": "a1b2c3d4-0000-4000-8000-000000000007",
    "dataset": "d5e6f7a8-0000-4000-8000-00000000000d",
    "report": "e9f0a1b2-0000-4000-8000-00000000000e",
    "export": "MUxEV1R...dry-run-export-id",
    "refresh": "f3a4b5c6-0000-4000-8000-00000000000f",
}

# JSON body for Part C step 9: enhanced refresh of the 2026 Sales partitions.
# Partition names follow Power BI's incremental refresh naming (Year, YearQn,
# YearQnMM). Check yours in Tabular Editor or SSMS over XMLA (Module 3).
ENHANCED_REFRESH_BODY = {
    "type": "Full",
    "commitMode": "transactional",
    "maxParallelism": 2,
    "retryCount": 2,
    "objects": [
        {"table": "Sales", "partition": "2026Q1"},
        {"table": "Sales", "partition": "2026Q2"},
        {"table": "Sales", "partition": "2026Q3"},
        {"table": "Sales", "partition": "2026Q410"},
        {"table": "Sales", "partition": "2026Q411"},
    ],
}


class PowerBIClient:
    """Tiny REST client. In dry-run mode it prints every request it would send
    and returns canned responses so the rest of the script runs unchanged."""

    def __init__(self, dry_run: bool):
        self.dry_run = dry_run
        self._token = None
        self._poll_calls = 0

    # -- authentication -----------------------------------------------------
    def token(self) -> str:
        if self.dry_run:
            return "<access-token>"
        if self._token:
            return self._token
        import msal  # imported lazily: not needed for dry-run

        tenant = os.environ["PBI_TENANT_ID"]
        app = msal.ConfidentialClientApplication(
            os.environ["PBI_CLIENT_ID"],
            authority=f"https://login.microsoftonline.com/{tenant}",
            client_credential=os.environ["PBI_CLIENT_SECRET"],
        )
        result = app.acquire_token_for_client(scopes=SCOPE)
        if "access_token" not in result:
            sys.exit(f"Token request failed: {result.get('error_description')}")
        self._token = result["access_token"]
        return self._token

    # -- requests -----------------------------------------------------------
    def request(self, method: str, path: str, body=None, raw=False):
        url = f"{BASE}/{path}"
        print(f"\n{method} {url}")
        print("Authorization: Bearer <token>")
        if body is not None:
            print(json.dumps(body, indent=2))
        if self.dry_run:
            return self._canned(method, path)

        import requests  # lazy

        headers = {"Authorization": f"Bearer {self.token()}"}
        for attempt in range(6):
            r = requests.request(method, url, headers=headers, json=body, timeout=120)
            if r.status_code == 429:
                wait = int(r.headers.get("Retry-After", "30"))
                print(f"  429 throttled, waiting {wait}s")
                time.sleep(wait)
                continue
            if r.status_code >= 400:
                sys.exit(f"  {r.status_code} {r.text[:500]}")
            print(f"  {r.status_code} {r.reason}")
            if raw:
                return r.content
            return r.json() if r.content else {}
        sys.exit("Gave up after repeated 429 responses")

    def _canned(self, method, path):
        """Responses the real service would send, for dry-run only."""
        if path.startswith("groups?"):
            print("  200 OK (dry-run)")
            return {"value": [{"id": SAMPLE["workspace"], "name": "Meridian Analytics (Dev)"}]}
        if path.endswith("/reports"):
            print("  200 OK (dry-run)")
            return {"value": [{"id": SAMPLE["report"], "name": "Meridian Executive",
                               "datasetId": SAMPLE["dataset"]}]}
        if path.endswith("/ExportTo"):
            print("  202 Accepted (dry-run)")
            return {"id": SAMPLE["export"], "status": "NotStarted", "percentComplete": 0}
        if "/exports/" in path and path.endswith("/file"):
            print("  200 OK application/pdf (dry-run, no bytes)")
            return b""
        if "/exports/" in path:
            self._poll_calls += 1
            status = ["NotStarted", "Running", "Succeeded"][min(self._poll_calls - 1, 2)]
            print(f"  200 OK (dry-run) status={status}")
            return {"id": SAMPLE["export"], "status": status,
                    "percentComplete": [0, 50, 100][min(self._poll_calls - 1, 2)],
                    "resourceLocation": f"{BASE}/groups/{SAMPLE['workspace']}/reports/"
                                        f"{SAMPLE['report']}/exports/{SAMPLE['export']}/file"}
        if path.endswith("/refreshes") and method == "POST":
            print("  202 Accepted (dry-run)")
            print(f"  Location: {BASE}/{path}/{SAMPLE['refresh']}")
            return {}
        if "/refreshes/" in path:
            self._poll_calls += 1
            status = ["Unknown", "Unknown", "Completed"][min(self._poll_calls - 1, 2)]
            print(f"  200 OK (dry-run) status={status}")
            return {"requestId": SAMPLE["refresh"], "status": status, "extendedStatus": status,
                    "type": "Full", "commitMode": "transactional",
                    "objects": [{"table": o["table"], "partition": o["partition"],
                                 "status": status} for o in ENHANCED_REFRESH_BODY["objects"]]}
        print("  200 OK (dry-run)")
        return {}


def find_ids(client: PowerBIClient, workspace_name: str, report_name: str):
    """Workspace → report → dataset IDs, by name."""
    ws = client.request("GET", f"groups?$filter=name eq '{workspace_name}'")["value"]
    if not ws:
        sys.exit(f"Workspace '{workspace_name}' not found (is the app a member of it?)")
    ws_id = ws[0]["id"]
    reports = client.request("GET", f"groups/{ws_id}/reports")["value"]
    rep = next((r for r in reports if r["name"] == report_name), None)
    if not rep:
        sys.exit(f"Report '{report_name}' not found in {workspace_name}")
    return ws_id, rep["id"], rep["datasetId"]


def poll(client: PowerBIClient, path: str, done, interval: int):
    """Generic async poller: GET `path` until `done(response)` is true."""
    while True:
        resp = client.request("GET", path)
        if done(resp):
            return resp
        if not client.dry_run:
            time.sleep(interval)


def export_pdf(client, ws_id, report_id, region, out_path):
    body = {
        "format": "PDF",
        "powerBIReportConfiguration": {
            # OData filter syntax: Table/Column eq 'Value'. Column names must be
            # exactly as in the model (Stores[Region]).
            "reportLevelFilters": [{"filter": f"Stores/Region eq '{region}'"}]
        },
    }
    started = client.request("POST", f"groups/{ws_id}/reports/{report_id}/ExportTo", body)
    export_id = started["id"]
    final = poll(client, f"groups/{ws_id}/reports/{report_id}/exports/{export_id}",
                 lambda r: r.get("status") in ("Succeeded", "Failed"), interval=5)
    if final["status"] == "Failed":
        sys.exit(f"Export failed: {json.dumps(final.get('error'))}")
    content = client.request("GET", f"groups/{ws_id}/reports/{report_id}/exports/{export_id}/file", raw=True)
    if client.dry_run:
        print(f"\nDry run: would save {len(content)} bytes to {out_path}")
    else:
        with open(out_path, "wb") as f:
            f.write(content)
        print(f"\nSaved {len(content):,} bytes to {out_path}")


def enhanced_refresh(client, ws_id, dataset_id):
    path = f"groups/{ws_id}/datasets/{dataset_id}/refreshes"
    client.request("POST", path, ENHANCED_REFRESH_BODY)
    # The real service returns the refresh ID in the Location header; the
    # refresh history ($top=1) carries the same requestId, which is what we poll.
    refresh_id = SAMPLE["refresh"] if client.dry_run else latest_refresh_id(client, path)
    final = poll(client, f"{path}/{refresh_id}",
                 lambda r: r.get("status") in ("Completed", "Failed", "Cancelled"), interval=15)
    print(f"\nEnhanced refresh {final['status']} ({final.get('extendedStatus')})")
    for obj in final.get("objects", []):
        print(f"  {obj['table']}/{obj.get('partition', '*')}: {obj.get('status')}")


def latest_refresh_id(client, path):
    hist = client.request("GET", f"{path}?$top=1")["value"]
    return hist[0]["requestId"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--workspace", default="Meridian Analytics (Dev)")
    p.add_argument("--report", default="Meridian Executive")
    p.add_argument("--region", default="West", help="Stores[Region] value for the report-level filter")
    p.add_argument("--out", default="Meridian-West.pdf")
    p.add_argument("--refresh-partitions", action="store_true",
                   help="run the enhanced refresh of the 2026 Sales partitions instead of the export")
    p.add_argument("--dry-run", action="store_true", help="print requests; send nothing")
    a = p.parse_args()

    if not a.dry_run:
        missing = [k for k in ("PBI_TENANT_ID", "PBI_CLIENT_ID", "PBI_CLIENT_SECRET") if k not in os.environ]
        if missing:
            sys.exit(f"Set {', '.join(missing)} (or use --dry-run)")

    client = PowerBIClient(a.dry_run)
    print("DRY RUN: nothing will be sent" if a.dry_run else "Live run")
    ws_id, report_id, dataset_id = find_ids(client, a.workspace, a.report)
    print(f"\nworkspace={ws_id}\nreport={report_id}\ndataset={dataset_id}")
    if a.refresh_partitions:
        enhanced_refresh(client, ws_id, dataset_id)
    else:
        export_pdf(client, ws_id, report_id, a.region, a.out)


if __name__ == "__main__":
    main()
