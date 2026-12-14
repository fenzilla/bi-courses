#!/usr/bin/env python3
"""
vds_query.py — revenue by region from the VizQL Data Service (VDS), no viz.

VDS is an HTTP API on Tableau Cloud (GA 2025) and Tableau Server 2025.1+ that
runs an aggregate query against a PUBLISHED data source and returns JSON rows.
Permissions, data source filters and row-level security apply to the signed-in
user, exactly as they would in a viz.

Usage
-----
  python3 -I vds_query.py --dry-run [--out out]
      Offline. Prints the request body and the expected answer (the five region
      totals from REFERENCE_NUMBERS.md); writes out/vds_region_revenue.json.

  export TABLEAU_SERVER=... TABLEAU_SITE=... TABLEAU_PAT_NAME=... TABLEAU_PAT_SECRET=...
  python3 -I vds_query.py [--datasource "Meridian Sales (Certified)"]
      Real run: REST sign-in, look up the data source LUID, POST the query,
      compare the answer to the reference values.
"""
import argparse
import json
import os
import pathlib
import sys

REST_VERSION = "3.24"
DATASOURCE = "Meridian Sales (Certified)"

# Reference values: REFERENCE_NUMBERS.md → "Revenue by region (all years)"
EXPECTED = {"Online": 21886208.83, "West": 9223765.26, "East": 8720854.58,
            "Central": 6130369.16, "Mountain": 4652022.13}          # sum 50,613,219.96

QUERY = {
    "fields": [
        {"fieldCaption": "Region"},
        {"fieldCaption": "Line Total", "function": "SUM", "fieldAlias": "Revenue", "sortDirection": "DESC"},
    ]
    # Optional, e.g. only 2025:
    # "filters": [{"field": {"fieldCaption": "Order Date"}, "filterType": "DATE",
    #              "periodType": "YEARS", "dateRangeType": "LAST"}]
}


def request_body(datasource_luid: str) -> dict:
    return {"datasource": {"datasourceLuid": datasource_luid}, "query": QUERY,
            "options": {"returnFormat": "OBJECTS", "debug": False}}


def check(rows: list[dict], out: pathlib.Path) -> bool:
    (out / "vds_region_revenue.json").write_text(json.dumps({"data": rows}, indent=2))
    ok = True
    total = 0.0
    print(f"{'Region':<10} {'Revenue':>16}   check")
    for row in rows:
        region, rev = row["Region"], float(row["Revenue"])
        total += rev
        exp = EXPECTED.get(region)
        good = exp is not None and abs(rev - exp) < 0.005
        ok &= good
        print(f"{region:<10} {rev:>16,.2f}   {'OK' if good else f'expected {exp:,.2f}' if exp else 'unexpected region'}")
    print(f"{'Total':<10} {total:>16,.2f}   {'OK' if abs(total - 50613219.96) < 0.01 else 'expected 50,613,219.96'}")
    return ok


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="out")
    ap.add_argument("--datasource", default=DATASOURCE)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    server = os.environ.get("TABLEAU_SERVER", "https://10ax.online.tableau.com")
    site = os.environ.get("TABLEAU_SITE", "meridian")

    if a.dry_run:
        luid = "4f1b8c2e-6d3a-4b9f-a1c7-0e5d2f8a9b10"
        print(f"DRY RUN — would sign in to {server}/t/{site} with the PAT, then")
        print(f"GET  {server}/api/{REST_VERSION}/sites/{{site-id}}/datasources?filter=name:eq:{a.datasource}  → luid {luid}")
        print(f"POST {server}/api/v1/vizql-data-service/query-datasource   (header X-Tableau-Auth)")
        print(json.dumps(request_body(luid), indent=2))
        print("\nexpected response (data array, one object per row):")
        rows = [{"Region": k, "Revenue": v} for k, v in EXPECTED.items()]
        check(rows, out)
        print(f"\nwrote {out / 'vds_region_revenue.json'}")
        print("Checkpoint D: five regions, Online 21,886,208.83 first, total 50,613,219.96.")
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
    hdr = {"X-Tableau-Auth": token, "Accept": "application/json"}
    try:
        r = s.get(f"{server}/api/{REST_VERSION}/sites/{site_id}/datasources",
                  params={"filter": f"name:eq:{a.datasource}"}, headers=hdr, timeout=60)
        r.raise_for_status()
        items = r.json().get("datasources", {}).get("datasource", [])
        if not items:
            sys.exit(f"data source {a.datasource!r} not found on site {site!r}")
        luid = items[0]["id"]
        print(f"data source {a.datasource!r} luid {luid}")
        r = s.post(f"{server}/api/v1/vizql-data-service/query-datasource",
                   json=request_body(luid), headers={**hdr, "Content-Type": "application/json"}, timeout=120)
        if r.status_code >= 400:
            sys.exit(f"VDS returned {r.status_code}: {r.text[:500]}")
        rows = r.json().get("data", [])
        ok = check(rows, out)
        print("all five regions match REFERENCE_NUMBERS" if ok else "MISMATCH: is the source filtered or RLS-restricted for this user?")
    finally:
        s.post(f"{server}/api/{REST_VERSION}/auth/signout", headers=hdr, timeout=30)


if __name__ == "__main__":
    main()
