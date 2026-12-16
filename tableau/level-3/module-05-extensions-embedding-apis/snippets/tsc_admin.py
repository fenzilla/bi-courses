#!/usr/bin/env python3
"""
tsc_admin.py — Sam's admin chores with tableauserverclient (TSC).

  1. list the workbooks in project Meridian Analytics / Prod
  2. download the Executive dashboard as PDF
  3. refresh the extract of "Meridian Sales (Certified)"
  4. add a user to the group "Meridian Viewers"
  5. print the permission rules of the Prod project

Usage
-----
  python3 -I tsc_admin.py --dry-run [--out out]
      Offline. Prints every request it WOULD make and writes sample outputs
      (out/workbooks.json, out/permissions.json, out/executive.pdf placeholder)
      from canned data, so you can see the shape before you have a site.

  export TABLEAU_SERVER=https://10ax.online.tableau.com
  export TABLEAU_SITE=meridian            # content URL: the part after /t/
  export TABLEAU_PAT_NAME=automation
  export TABLEAU_PAT_SECRET=...           # from My Account Settings → PATs
  python3 -I tsc_admin.py [--user priya.natarajan@meridianoutfitters.example] [--skip-refresh]
      Real run. Needs: pip install tableauserverclient
"""
import argparse
import json
import os
import pathlib
import sys

PROJECT = "Prod"
PARENT_PROJECT = "Meridian Analytics"
WORKBOOK = "Meridian Executive Analytics"
VIEW = "Executive"
DATASOURCE = "Meridian Sales (Certified)"
GROUP = "Meridian Viewers"

# ---------------------------------------------------------------- canned data
SAMPLE_WORKBOOKS = [
    {"name": "Meridian Executive Analytics", "id": "7c1e2b7a-0c6d-4a1e-9b1f-2e0f6a9c1d01",
     "project": "Prod", "owner": "analytics@meridianoutfitters.example",
     "updated_at": "2026-11-16T07:12:40Z",
     "views": ["Executive", "Sales vs target", "Products & returns", "Inventory", "Customers"]},
    {"name": "Meridian Store Performance", "id": "3b9d41f0-5e2a-4c77-8d3e-9a7b6c5d4e02",
     "project": "Prod", "owner": "analytics@meridianoutfitters.example",
     "updated_at": "2026-11-10T16:03:12Z", "views": ["Overview", "Products", "Stores"]},
    {"name": "Meridian Design System", "id": "a0f3c9d2-77b1-4e6f-bd21-6c4e8f0a1b03",
     "project": "Prod", "owner": "sam.kowalczyk@meridianoutfitters.example",
     "updated_at": "2026-10-28T09:45:00Z", "views": ["Palette", "KPI tile", "Chart templates"]},
]
SAMPLE_PERMISSIONS = [
    {"grantee": "group", "name": "Meridian Viewers",
     "capabilities": {"Read": "Allow", "ExportImage": "Allow", "ExportData": "Allow", "Filter": "Allow"}},
    {"grantee": "group", "name": "Meridian Analysts",
     "capabilities": {"Read": "Allow", "Write": "Deny", "ExportData": "Allow", "Filter": "Allow", "ShareView": "Allow"}},
    {"grantee": "user", "name": "sam.kowalczyk@meridianoutfitters.example",
     "capabilities": {"ProjectLeader": "Allow"}},
]
SAMPLE_REFRESH_JOB = {"id": "9e8d7c6b-5a49-4382-91f0-e1d2c3b4a505", "type": "RefreshExtract",
                      "mode": "Asynchronous", "created_at": "2026-11-17T06:00:03Z", "finish_code": 0}


def say(step: str, request: str) -> None:
    print(f"[{step}] {request}")


# ------------------------------------------------------------------- dry run
def dry_run(out: pathlib.Path, user: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    server = os.environ.get("TABLEAU_SERVER", "https://10ax.online.tableau.com")
    site = os.environ.get("TABLEAU_SITE", "meridian")
    print(f"DRY RUN against {server}/t/{site} — no network calls are made.\n")

    say("auth", f"POST {server}/api/3.x/auth/signin  credentials: personalAccessTokenName=$TABLEAU_PAT_NAME, site.contentUrl={site}")
    say("1 list", f"GET  /sites/{{site-id}}/workbooks?pageSize=100&pageNumber=1  → keep project_name == {PROJECT!r}")
    for wb in SAMPLE_WORKBOOKS:
        print(f"         {wb['name']:<32} {wb['id']}  updated {wb['updated_at']}  views={len(wb['views'])}")
    (out / "workbooks.json").write_text(json.dumps(SAMPLE_WORKBOOKS, indent=2))

    wb = SAMPLE_WORKBOOKS[0]
    say("2 pdf", f"GET  /sites/{{site-id}}/views/{{view-id of {VIEW!r} in {wb['name']!r}}}/pdf?type=A4&orientation=Landscape")
    (out / "executive.pdf").write_bytes(b"%PDF-1.4\n% dry-run placeholder: the real run writes the rendered Executive dashboard here\n%%EOF\n")

    say("3 refresh", f"POST /sites/{{site-id}}/datasources/{{datasource-id of {DATASOURCE!r}}}/refresh  → JobItem")
    print(f"         job {SAMPLE_REFRESH_JOB['id']} ({SAMPLE_REFRESH_JOB['type']}, {SAMPLE_REFRESH_JOB['mode']})")
    say("3 wait", "GET  /sites/{site-id}/jobs/{job-id}  polled by server.jobs.wait_for_job until finishCode 0")

    say("4 user", f"GET  /sites/{{site-id}}/users?filter=name:eq:{user}  → exists? else POST /sites/{{site-id}}/users (siteRole=Viewer)")
    say("4 group", f"GET  /sites/{{site-id}}/groups?filter=name:eq:{GROUP}  then POST /sites/{{site-id}}/groups/{{group-id}}/users {{user-id}}")

    say("5 perms", f"GET  /sites/{{site-id}}/projects/{{project-id of {PROJECT!r}}}/permissions")
    for rule in SAMPLE_PERMISSIONS:
        caps = ", ".join(f"{k}={v}" for k, v in rule["capabilities"].items())
        print(f"         {rule['grantee']:<5} {rule['name']:<45} {caps}")
    (out / "permissions.json").write_text(json.dumps(SAMPLE_PERMISSIONS, indent=2))

    say("auth", "POST /auth/signout")
    print(f"\nwrote {out / 'workbooks.json'}, {out / 'permissions.json'}, {out / 'executive.pdf'} (placeholder)")
    print("Checkpoint B1: 3 workbooks in Prod; Checkpoint B5: 3 permission rules, 'Meridian Viewers' has Read=Allow.")


# ------------------------------------------------------------------ real run
def real_run(out: pathlib.Path, user: str, skip_refresh: bool) -> None:
    try:
        import tableauserverclient as TSC
    except ImportError:
        sys.exit("tableauserverclient is not installed: pip install tableauserverclient  (or use --dry-run)")
    try:
        server_url = os.environ["TABLEAU_SERVER"]
        site = os.environ.get("TABLEAU_SITE", "")
        auth = TSC.PersonalAccessTokenAuth(os.environ["TABLEAU_PAT_NAME"], os.environ["TABLEAU_PAT_SECRET"], site_id=site)
    except KeyError as e:
        sys.exit(f"missing environment variable {e}; see the docstring, or use --dry-run")
    out.mkdir(parents=True, exist_ok=True)
    server = TSC.Server(server_url, use_server_version=True)

    with server.auth.sign_in(auth):
        # 1. workbooks in Prod (filter client-side; RequestOptions filter is the stretch goal)
        prod = [wb for wb in TSC.Pager(server.workbooks) if wb.project_name == PROJECT]
        rows = []
        for wb in prod:
            server.workbooks.populate_views(wb)
            rows.append({"name": wb.name, "id": wb.id, "project": wb.project_name, "owner": wb.owner_id,
                         "updated_at": wb.updated_at.isoformat() if wb.updated_at else None,
                         "views": [v.name for v in wb.views]})
            print(f"[1 list] {wb.name:<32} {wb.id}  views={len(wb.views)}")
        (out / "workbooks.json").write_text(json.dumps(rows, indent=2))

        # 2. the Executive view as PDF (a workbook PDF would include every view)
        exec_wb = next((wb for wb in prod if wb.name == WORKBOOK), None)
        if exec_wb is None:
            print(f"[2 pdf] workbook {WORKBOOK!r} not found in {PROJECT!r}; skipping PDF")
        else:
            view = next(v for v in exec_wb.views if v.name == VIEW)
            opts = TSC.PDFRequestOptions(page_type=TSC.PDFRequestOptions.PageType.A4,
                                         orientation=TSC.PDFRequestOptions.Orientation.Landscape)
            server.views.populate_pdf(view, opts)
            (out / "executive.pdf").write_bytes(view.pdf)
            print(f"[2 pdf] wrote {out / 'executive.pdf'} ({len(view.pdf):,} bytes)")

        # 3. refresh the certified extract and wait for the job
        if not skip_refresh:
            ds = next((d for d in TSC.Pager(server.datasources) if d.name == DATASOURCE), None)
            if ds is None:
                print(f"[3 refresh] data source {DATASOURCE!r} not found; skipping")
            else:
                job = server.datasources.refresh(ds)
                print(f"[3 refresh] job {job.id} started; waiting…")
                job = server.jobs.wait_for_job(job)
                print(f"[3 refresh] finished with finish_code={job.finish_code} (0 = success)")

        # 4. add the user to Meridian Viewers (create as Viewer if missing)
        group = next((g for g in TSC.Pager(server.groups) if g.name == GROUP), None)
        if group is None:
            print(f"[4 group] group {GROUP!r} not found; skipping")
        else:
            existing = next((u for u in TSC.Pager(server.users) if u.name.lower() == user.lower()), None)
            if existing is None:
                existing = server.users.add(TSC.UserItem(user, "Viewer"))
                print(f"[4 user] created {user} as Viewer")
            server.groups.add_user(group, existing.id)
            print(f"[4 group] added {user} to {GROUP!r}")

        # 5. permission rules on the Prod project
        proj = next((p for p in TSC.Pager(server.projects) if p.name == PROJECT), None)
        if proj is None:
            print(f"[5 perms] project {PROJECT!r} not found")
        else:
            server.projects.populate_permissions(proj)
            rules = []
            for rule in proj.permissions:
                rules.append({"grantee": rule.grantee.tag_name, "id": rule.grantee.id, "capabilities": rule.capabilities})
                print(f"[5 perms] {rule.grantee.tag_name:<5} {rule.grantee.id}  {rule.capabilities}")
            (out / "permissions.json").write_text(json.dumps(rules, indent=2))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="offline: print requests, write sample outputs")
    ap.add_argument("--out", default="out", help="output folder (default ./out)")
    ap.add_argument("--user", default="priya.natarajan@meridianoutfitters.example", help="user to add to Meridian Viewers")
    ap.add_argument("--skip-refresh", action="store_true", help="real run: do not trigger the extract refresh")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    if a.dry_run:
        dry_run(out, a.user)
    else:
        real_run(out, a.user, a.skip_refresh)


if __name__ == "__main__":
    main()
