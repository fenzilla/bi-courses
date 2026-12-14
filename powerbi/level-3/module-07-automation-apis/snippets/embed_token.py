#!/usr/bin/env python3
"""Lab 7 Part E: generate an embed token for "Embed for your customers"
(app owns data). This is the backend half; embed-app-owns-data.html is the
browser half.

Dry-run (prints the GenerateToken request and a placeholder response):
    python3 embed_token.py --dry-run
    python3 embed_token.py --dry-run --username catherine.king@meridianoutfitters.example --role "Regional Manager"

Full mode (service principal from Part A; the workspace must be on a Fabric,
Premium, PPU or A-SKU capacity for production use):
    export PBI_TENANT_ID=... PBI_CLIENT_ID=... PBI_CLIENT_SECRET=...
    pip install msal requests
    python3 embed_token.py --workspace-id <guid> --report-id <guid> --dataset-id <guid> > embed-config.json

Rules this script follows (deck, slide "Embed token lifecycle"):
  * one token per page load, never per visual;
  * the token is scoped to one report and one dataset;
  * the service principal's own Entra token never leaves the server.
"""
import argparse
import json
import os
import sys

BASE = "https://api.powerbi.com/v1.0/myorg"
SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]

SAMPLE = {
    "workspace": "a1b2c3d4-0000-4000-8000-000000000007",
    "dataset": "d5e6f7a8-0000-4000-8000-00000000000d",
    "report": "e9f0a1b2-0000-4000-8000-00000000000e",
}


def get_token(dry_run: bool) -> str:
    if dry_run:
        return "<service-principal-access-token>"
    import msal  # lazy import: not needed in dry-run

    app = msal.ConfidentialClientApplication(
        os.environ["PBI_CLIENT_ID"],
        authority=f"https://login.microsoftonline.com/{os.environ['PBI_TENANT_ID']}",
        client_credential=os.environ["PBI_CLIENT_SECRET"],
    )
    result = app.acquire_token_for_client(scopes=SCOPE)
    if "access_token" not in result:
        sys.exit(f"Token request failed: {result.get('error_description')}")
    return result["access_token"]


def build_body(report_id, dataset_id, workspace_id, username, roles, lifetime):
    body = {
        "reports": [{"id": report_id, "allowEdit": False}],
        "datasets": [{"id": dataset_id}],
        "targetWorkspaces": [{"id": workspace_id}],
        "lifetimeInMinutes": lifetime,
    }
    if username:
        # Effective identity: the RLS roles are applied as if this user opened
        # the report. Required when the dataset has RLS roles.
        body["identities"] = [{"username": username, "roles": roles, "datasets": [dataset_id]}]
    return body


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--workspace-id", default=SAMPLE["workspace"])
    p.add_argument("--report-id", default=SAMPLE["report"])
    p.add_argument("--dataset-id", default=SAMPLE["dataset"])
    p.add_argument("--username", help="effective identity for RLS, e.g. a regional manager's email")
    p.add_argument("--role", action="append", default=[], help="RLS role(s) to apply (repeatable)")
    p.add_argument("--lifetime", type=int, default=60, help="minutes, max 60 for most SKUs")
    p.add_argument("--dry-run", action="store_true", help="print the request; send nothing")
    a = p.parse_args()

    if not a.dry_run:
        missing = [k for k in ("PBI_TENANT_ID", "PBI_CLIENT_ID", "PBI_CLIENT_SECRET") if k not in os.environ]
        if missing:
            sys.exit(f"Set {', '.join(missing)} (or use --dry-run)")

    body = build_body(a.report_id, a.dataset_id, a.workspace_id, a.username, a.role, a.lifetime)
    url = f"{BASE}/GenerateToken"

    if a.dry_run:
        print("DRY RUN: nothing will be sent", file=sys.stderr)
        print(f"POST {url}", file=sys.stderr)
        print("Authorization: Bearer <service-principal-access-token>", file=sys.stderr)
        print("Content-Type: application/json", file=sys.stderr)
        print(json.dumps(body, indent=2), file=sys.stderr)
        print("  200 OK (dry-run)", file=sys.stderr)
        response = {
            "token": "H4sIAAAAAAAEAC2WxQ...dry-run-embed-token",
            "tokenId": "0b7c2c7e-0000-4000-8000-000000000e7b",
            "expiration": "2026-11-19T10:00:00Z",
        }
    else:
        import requests  # lazy

        r = requests.post(url, headers={"Authorization": f"Bearer {get_token(False)}"}, json=body, timeout=60)
        if r.status_code >= 400:
            sys.exit(f"{r.status_code} {r.text[:500]}")
        response = r.json()

    # What the browser needs, and nothing more. Paste into embed-app-owns-data.html
    # (or serve it from an endpoint the page fetches before the token expires).
    embed_config = {
        "reportId": a.report_id,
        "embedUrl": f"https://app.powerbi.com/reportEmbed?reportId={a.report_id}&groupId={a.workspace_id}",
        "embedToken": response["token"],
        "expiration": response["expiration"],
    }
    print(json.dumps(embed_config, indent=2))


if __name__ == "__main__":
    main()
