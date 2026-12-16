#!/usr/bin/env python3
"""
webhook.py — register a Tableau webhook for DatasourceRefreshSucceeded.

A webhook is a subscription: when the event fires, Tableau POSTs a small JSON
payload to the URL you give. Registering one is a single REST call and needs a
site administrator role. The destination must be HTTPS and reachable from
Tableau Cloud, so for the lab we register in --dry-run and DESCRIBE the
receiver (see lab.md Part F); a cloud function or a tunnel (e.g. a dev tunnel
to a local Flask app) is the usual way to test for real.

Usage
-----
  python3 -I webhook.py --dry-run [--url https://hooks.meridian.example/tableau/7f3a9c]
      Offline. Prints the create request and the payload Tableau would send;
      writes out/webhook_request.json and out/webhook_sample_payload.json.

  export TABLEAU_SERVER=... TABLEAU_SITE=... TABLEAU_PAT_NAME=... TABLEAU_PAT_SECRET=...
  python3 -I webhook.py --url https://<your-public-https-endpoint>
  python3 -I webhook.py --list
  python3 -I webhook.py --delete <webhook-id>
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import secrets
import sys

REST_VERSION = "3.24"
EVENT = "DatasourceRefreshSucceeded"
NAME = "meridian-certified-refresh-ok"
DATASOURCE = "Meridian Sales (Certified)"

# Other events you can subscribe to (REST API 3.24 names):
EVENTS = ["DatasourceRefreshStarted", "DatasourceRefreshSucceeded", "DatasourceRefreshFailed",
          "DatasourceCreated", "DatasourceUpdated", "DatasourceDeleted",
          "WorkbookRefreshStarted", "WorkbookRefreshSucceeded", "WorkbookRefreshFailed",
          "WorkbookCreated", "WorkbookUpdated", "WorkbookDeleted",
          "ViewDeleted", "UserDeleted", "AdminPromoted", "AdminDemoted",
          "LabelCreated", "LabelUpdated", "LabelDeleted"]


def create_body(url: str) -> dict:
    return {"webhook": {"name": NAME, "event": EVENT,
                        "webhook-destination": {"webhook-destination-http": {"method": "POST", "url": url}}}}


def sample_payload() -> dict:
    return {"resource": "DATASOURCE", "event_type": EVENT,
            "resource_name": DATASOURCE,
            "resource_luid": "4f1b8c2e-6d3a-4b9f-a1c7-0e5d2f8a9b10",
            "site_luid": "a9c2d4e6-1f3b-4c5d-8e7f-0a1b2c3d4e5f",
            "created_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", ".000Z")}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--url", default=f"https://hooks.meridianoutfitters.example/tableau/{secrets.token_hex(4)}",
                    help="HTTPS receiver URL; include a random segment and treat it as a secret")
    ap.add_argument("--list", action="store_true", help="real run: list webhooks on the site")
    ap.add_argument("--delete", metavar="WEBHOOK_ID", help="real run: delete a webhook")
    ap.add_argument("--out", default="out")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    server = os.environ.get("TABLEAU_SERVER", "https://10ax.online.tableau.com")
    site = os.environ.get("TABLEAU_SITE", "meridian")

    if not a.url.startswith("https://"):
        sys.exit("Tableau only delivers webhooks to HTTPS URLs")

    if a.dry_run:
        body = create_body(a.url)
        payload = sample_payload()
        print(f"DRY RUN — would sign in to {server}/t/{site} with the PAT, then:")
        print(f"POST {server}/api/{REST_VERSION}/sites/{{site-id}}/webhooks   (X-Tableau-Auth, site admin)")
        print(json.dumps(body, indent=2))
        print("\nEach time the extract of", DATASOURCE, "refreshes successfully, Tableau POSTs to", a.url)
        print(json.dumps(payload, indent=2))
        print("\nReceiver contract: answer 2xx within a few seconds, verify resource_luid, then do the slow work "
              "(e.g. tsc_admin.py step 2: render executive.pdf). Repeated delivery failures disable the webhook.")
        (out / "webhook_request.json").write_text(json.dumps(body, indent=2))
        (out / "webhook_sample_payload.json").write_text(json.dumps(payload, indent=2))
        print(f"\nwrote {out / 'webhook_request.json'}, {out / 'webhook_sample_payload.json'}")
        print(f"Checkpoint F: event {EVENT}, method POST, URL starts with https://.")
        return

    import requests
    try:
        pat_name, pat_secret = os.environ["TABLEAU_PAT_NAME"], os.environ["TABLEAU_PAT_SECRET"]
    except KeyError as e:
        sys.exit(f"missing environment variable {e}; see docstring or use --dry-run")
    s = requests.Session()
    r = s.post(f"{server}/api/{REST_VERSION}/auth/signin", json={"credentials": {
        "personalAccessTokenName": pat_name, "personalAccessTokenSecret": pat_secret,
        "site": {"contentUrl": site}}}, headers={"Accept": "application/json"}, timeout=60)
    r.raise_for_status()
    creds = r.json()["credentials"]
    token, site_id = creds["token"], creds["site"]["id"]
    hdr = {"X-Tableau-Auth": token, "Accept": "application/json", "Content-Type": "application/json"}
    base = f"{server}/api/{REST_VERSION}/sites/{site_id}/webhooks"
    try:
        if a.list:
            r = s.get(base, headers=hdr, timeout=60); r.raise_for_status()
            for wh in r.json().get("webhooks", {}).get("webhook", []):
                print(wh["id"], wh["name"], wh.get("event"), wh["webhook-destination"]["webhook-destination-http"]["url"])
        elif a.delete:
            r = s.delete(f"{base}/{a.delete}", headers=hdr, timeout=60); r.raise_for_status()
            print("deleted", a.delete)
        else:
            r = s.post(base, json=create_body(a.url), headers=hdr, timeout=60)
            if r.status_code >= 400:
                sys.exit(f"create failed {r.status_code}: {r.text[:500]}")
            wh = r.json()["webhook"]
            print(f"created webhook {wh['id']} name={wh['name']} event={wh.get('event')}")
            (out / "webhook_created.json").write_text(json.dumps(wh, indent=2))
            # Optional: ask Tableau to send a test payload now.
            t = s.get(f"{base}/{wh['id']}/test", headers=hdr, timeout=60)
            print("test delivery:", t.status_code, t.text[:200])
    finally:
        s.post(f"{server}/api/{REST_VERSION}/auth/signout", headers=hdr, timeout=30)


if __name__ == "__main__":
    main()
