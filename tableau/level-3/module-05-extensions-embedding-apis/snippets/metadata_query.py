#!/usr/bin/env python3
"""
metadata_query.py — lineage questions for Tomás via the Metadata API (GraphQL).

  Part C1: every workbook (with its sheets and dashboards) downstream of the
           published data source "Meridian Sales (Certified)".
  Part C2: every calculated field whose formula references the column
           "Line Total", grouped by data source.

Usage
-----
  python3 -I metadata_query.py --dry-run [--out out]
      Offline. Prints the HTTP requests it WOULD send and parses a canned
      response in the API's exact shape; writes out/metadata_downstream.json
      and out/metadata_calcs.json.

  export TABLEAU_SERVER=... TABLEAU_SITE=... TABLEAU_PAT_NAME=... TABLEAU_PAT_SECRET=...
  python3 -I metadata_query.py
      Real run. Signs in with REST (plain `requests`), then POSTs each query
      from metadata_query.graphql to /api/metadata/graphql.
"""
import argparse
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
QUERY_FILE = HERE / "metadata_query.graphql"
REST_VERSION = "3.24"   # any version your pod supports; 3.24 = 2024.2+

# ---------------------------------------------------------- canned responses
SAMPLE_DOWNSTREAM = {"data": {"publishedDatasources": [{
    "id": "4f1b8c2e-6d3a-4b9f-a1c7-0e5d2f8a9b10",
    "name": "Meridian Sales (Certified)", "isCertified": True, "projectName": "Prod",
    "owner": {"username": "analytics@meridianoutfitters.example"},
    "downstreamWorkbooks": [
        {"name": "Meridian Executive Analytics", "projectName": "Prod",
         "owner": {"username": "analytics@meridianoutfitters.example"},
         "sheets": [{"name": "KPI Revenue"}, {"name": "KPI Margin %"}, {"name": "KPI Orders"},
                    {"name": "KPI Online Share"}, {"name": "Rolling 12M"}, {"name": "Trend"},
                    {"name": "Forecast"}, {"name": "Attainment by month"}, {"name": "Category returns"},
                    {"name": "Inventory closing"}, {"name": "Cohorts"}],
         "dashboards": [{"name": "Executive"}, {"name": "Sales vs target"}, {"name": "Products & returns"},
                        {"name": "Inventory"}, {"name": "Customers"}]},
        {"name": "Meridian Store Performance", "projectName": "Prod",
         "owner": {"username": "analytics@meridianoutfitters.example"},
         "sheets": [{"name": "Store map"}, {"name": "Store rank"}, {"name": "Category bar"}],
         "dashboards": [{"name": "Overview"}, {"name": "Products"}, {"name": "Stores"}]},
        {"name": "Inventory aging (scaffold)", "projectName": "Dev",
         "owner": {"username": "you@meridianoutfitters.example"},
         "sheets": [{"name": "Aging buckets"}, {"name": "Events in progress"}],
         "dashboards": []},
    ]}]}}

SAMPLE_CALCS = {"data": {"columnFields": [
    {"name": "Line Total", "datasource": {"name": "Meridian Sales (Certified)", "__typename": "PublishedDatasource"},
     "referencedByCalculations": [
         {"name": "Revenue", "formula": "SUM([Line Total])", "datasource": {"name": "Meridian Sales (Certified)"}},
         {"name": "Margin", "formula": "SUM([Line Total]) - SUM([Line Cost])", "datasource": {"name": "Meridian Sales (Certified)"}},
         {"name": "Margin %", "formula": "[Margin] / SUM([Line Total])", "datasource": {"name": "Meridian Sales (Certified)"}},
         {"name": "Order Value (FIXED)", "formula": "{ FIXED [Order ID] : SUM([Line Total]) }", "datasource": {"name": "Meridian Sales (Certified)"}},
         {"name": "Customer Lifetime Revenue", "formula": "{ FIXED [Customer ID] : SUM([Line Total]) }", "datasource": {"name": "Meridian Sales (Certified)"}},
     ]},
    {"name": "Line Total", "datasource": {"name": "Meridian Sales (Certified)", "__typename": "EmbeddedDatasource"},
     "referencedByCalculations": [
         {"name": "Rolling 12M", "formula": "WINDOW_SUM(SUM([Line Total]), -11, 0)", "datasource": {"name": "Meridian Sales (Certified)"}},
         {"name": "Online Share", "formula": "SUM(IF [Channel] = 'Online' THEN [Line Total] END) / SUM([Line Total])", "datasource": {"name": "Meridian Sales (Certified)"}},
     ]},
]}}


def load_queries() -> dict:
    """Split metadata_query.graphql into {operationName: query_text}."""
    text = QUERY_FILE.read_text()
    blocks = [b for b in text.split("\n\n") if b.strip().startswith("query")]
    return {b.split()[1].split("(")[0]: b for b in blocks}


def report_downstream(resp: dict, out: pathlib.Path) -> None:
    (out / "metadata_downstream.json").write_text(json.dumps(resp, indent=2))
    for ds in resp["data"]["publishedDatasources"]:
        cert = "certified" if ds["isCertified"] else "NOT certified"
        print(f"\n{ds['name']} ({cert}, project {ds['projectName']}, owner {ds['owner']['username']})")
        n_sheets = 0
        for wb in ds["downstreamWorkbooks"]:
            sheets = [s["name"] for s in wb["sheets"]]
            dashes = [d["name"] for d in wb.get("dashboards", [])]
            n_sheets += len(sheets)
            print(f"  └ {wb['name']} [{wb['projectName']}] owner {wb['owner']['username']}")
            print(f"      sheets ({len(sheets)}): {', '.join(sheets)}")
            if dashes:
                print(f"      dashboards ({len(dashes)}): {', '.join(dashes)}")
        print(f"  total: {len(ds['downstreamWorkbooks'])} workbooks, {n_sheets} sheets")


def report_calcs(resp: dict, out: pathlib.Path) -> None:
    (out / "metadata_calcs.json").write_text(json.dumps(resp, indent=2))
    total = 0
    for col in resp["data"]["columnFields"]:
        kind = col["datasource"].get("__typename", "")
        print(f"\n[{col['name']}] in {col['datasource']['name']} ({kind})")
        for calc in col["referencedByCalculations"]:
            total += 1
            print(f"  {calc['name']:<28} = {calc['formula']}")
    print(f"\n{total} calculated fields reference Line Total")


def post_graphql(session, server: str, token: str, query: str) -> dict:
    r = session.post(f"{server}/api/metadata/graphql", json={"query": query},
                     headers={"X-Tableau-Auth": token, "Content-Type": "application/json"}, timeout=60)
    r.raise_for_status()
    body = r.json()
    if body.get("errors"):
        print("GraphQL errors:", json.dumps(body["errors"], indent=2), file=sys.stderr)
    return body


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default="out")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    queries = load_queries()
    server = os.environ.get("TABLEAU_SERVER", "https://10ax.online.tableau.com")
    site = os.environ.get("TABLEAU_SITE", "meridian")

    if a.dry_run:
        print(f"DRY RUN — would POST {server}/api/{REST_VERSION}/auth/signin (PAT, site {site!r}) then, with X-Tableau-Auth:")
        for name, q in queries.items():
            print(f"  POST {server}/api/metadata/graphql  operation {name} ({len(q.splitlines())} lines)")
        print("\n=== C1 downstream of Meridian Sales (Certified) (canned response) ===")
        report_downstream(SAMPLE_DOWNSTREAM, out)
        print("\n=== C2 calculations referencing Line Total (canned response) ===")
        report_calcs(SAMPLE_CALCS, out)
        print(f"\nwrote {out / 'metadata_downstream.json'}, {out / 'metadata_calcs.json'}")
        print("Checkpoint C: 3 workbooks / 16 sheets downstream; 7 calculated fields reference Line Total.")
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
    token = r.json()["credentials"]["token"]
    try:
        print("=== C1 downstream of Meridian Sales (Certified) ===")
        report_downstream(post_graphql(s, server, token, queries["DownstreamOfCertified"]), out)
        print("\n=== C2 calculations referencing Line Total ===")
        report_calcs(post_graphql(s, server, token, queries["CalcsUsingLineTotal"]), out)
    finally:
        s.post(f"{server}/api/{REST_VERSION}/auth/signout", headers={"X-Tableau-Auth": token}, timeout=30)


if __name__ == "__main__":
    main()
