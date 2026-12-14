"""
stale_content.py — find content with no views in N days, list it, and tag it
`stale` on a Tableau Cloud / Server site with tableauserverclient (TSC).

Usage
-----
  Dry run on the sample export (no site, no network, no TSC import needed):
      python3 -I snippets/stale_content.py --dry-run

  Dry run against a real site (reads the site, writes nothing):
      python3 -I snippets/stale_content.py --dry-run \
          --server https://10ax.online.tableau.com --site meridian-dev

  Real run (adds the tag `stale` to every item it lists):
      python3 -I snippets/stale_content.py \
          --server https://10ax.online.tableau.com --site meridian-dev

Options
-------
  --days N        the stale threshold (default 180: Meridian's lifecycle policy)
  --as-of DATE    the audit date, YYYY-MM-DD (default 2026-11-16 so the sample
                  file always gives the same answer; omit on a real site and
                  it uses today)
  --csv PATH      the Site Content export to read in sample mode
                  (default snippets/sample_site_content.csv next to this file)
  --tag NAME      the tag to apply (default stale)
  --exclude-project NAME   skip a project (repeatable; Archive is skipped by
                  default because its content is already archived)

Authentication (real run only) uses a Personal Access Token. Create one in
Tableau Cloud under My Account Settings -> Personal Access Tokens and put it
in environment variables, never in the script:
    TABLEAU_PAT_NAME   and   TABLEAU_PAT_SECRET

What "last viewed" means on a real site: workbooks and views expose
updated_at but not a last-viewed date through the REST API. The script
therefore reads the Admin Insights "Site Content" published data source if
you point --csv at an export of it, or, with --server, it combines
server.workbooks.get() with the usage events from server.views.get(usage=True)
(total view count, which is cumulative, not windowed). Treat the real-site
list as candidates and confirm against Admin Insights before tagging.

Real run: pip install tableauserverclient
"""
import argparse
import csv
import os
import sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV = os.path.join(HERE, "sample_site_content.csv")
DEFAULT_ASOF = "2026-11-16"


def parse_args():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--dry-run", action="store_true", help="list, never tag")
    p.add_argument("--days", type=int, default=180)
    p.add_argument("--as-of", default=None, help="YYYY-MM-DD; default sample "
                   "mode = 2026-11-16, site mode = today")
    p.add_argument("--csv", default=DEFAULT_CSV)
    p.add_argument("--tag", default="stale")
    p.add_argument("--exclude-project", action="append", default=None)
    p.add_argument("--server", default=None, help="site URL; omit for sample mode")
    p.add_argument("--site", default="", help="site content URL (the part after /site/)")
    return p.parse_args()


def load_sample(path):
    """Rows of the Site Content export as dicts; LastViewed may be blank."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["LastViewedDate"] = (date.fromisoformat(r["LastViewed"])
                               if r.get("LastViewed") else None)
        r["SizeMB"] = float(r.get("SizeMB") or 0)
    return rows


def find_stale(rows, as_of, days, excluded):
    """Items whose last view is older than `days` before as_of, or never viewed."""
    cutoff = as_of - timedelta(days=days)
    stale = []
    for r in rows:
        if r["Project"] in excluded:
            continue
        lv = r["LastViewedDate"]
        if lv is None or lv < cutoff:
            r["DaysSinceView"] = (as_of - lv).days if lv else None
            stale.append(r)
    stale.sort(key=lambda r: (r["Project"], r["ContentName"]))
    return cutoff, stale


def print_report(stale, cutoff, as_of, days, tag, dry_run):
    print(f"Stale content audit  as of {as_of}  rule: no views since {cutoff} "
          f"({days} days)")
    print(f"{'Project':<26}{'Type':<12}{'Name':<28}{'Owner':<18}"
          f"{'Last viewed':<12}{'Days':>5}{'MB':>8}")
    print("-" * 109)
    total_mb = 0.0
    for r in stale:
        owner = r["Owner"].split("@")[0]
        lv = r["LastViewed"] or "never"
        d = r["DaysSinceView"] if r["DaysSinceView"] is not None else "-"
        total_mb += r["SizeMB"]
        print(f"{r['Project']:<26}{r['ContentType']:<12}{r['ContentName']:<28}"
              f"{owner:<18}{lv:<12}{d:>5}{r['SizeMB']:>8.1f}")
    print("-" * 109)
    print(f"{len(stale)} stale items, {total_mb:,.1f} MB")
    by_owner = {}
    for r in stale:
        by_owner.setdefault(r["Owner"], []).append(r["ContentName"])
    print("Owners to notify:")
    for owner, names in sorted(by_owner.items()):
        print(f"  {owner}: {', '.join(names)}")
    verb = "would add" if dry_run else "adding"
    print(f"{verb} tag '{tag}' to {len(stale)} items")


def tag_on_site(args, stale_names):
    """Real run: sign in with a PAT and add the tag to each listed workbook / data source."""
    import tableauserverclient as TSC  # imported here so sample mode needs nothing

    name = os.environ.get("TABLEAU_PAT_NAME")
    secret = os.environ.get("TABLEAU_PAT_SECRET")
    if not name or not secret:
        print("set TABLEAU_PAT_NAME and TABLEAU_PAT_SECRET first", file=sys.stderr)
        return 2
    auth = TSC.PersonalAccessTokenAuth(name, secret, site_id=args.site)
    server = TSC.Server(args.server, use_server_version=True)
    tagged = 0
    with server.auth.sign_in(auth):
        for item in TSC.Pager(server.workbooks):
            if item.name in stale_names:
                item.tags.add(args.tag)
                server.workbooks.update(item)      # PUT /sites/<site>/workbooks/<id>
                tagged += 1
        for item in TSC.Pager(server.datasources):
            if item.name in stale_names:
                item.tags.add(args.tag)
                server.datasources.update(item)    # PUT /sites/<site>/datasources/<id>
                tagged += 1
    print(f"tagged {tagged} items with '{args.tag}'")
    return 0


def rows_from_site(args):
    """Site mode: build the same row shape from the REST API (candidates only)."""
    import tableauserverclient as TSC

    name = os.environ.get("TABLEAU_PAT_NAME")
    secret = os.environ.get("TABLEAU_PAT_SECRET")
    if not name or not secret:
        print("set TABLEAU_PAT_NAME and TABLEAU_PAT_SECRET first", file=sys.stderr)
        sys.exit(2)
    auth = TSC.PersonalAccessTokenAuth(name, secret, site_id=args.site)
    server = TSC.Server(args.server, use_server_version=True)
    rows = []
    with server.auth.sign_in(auth):
        projects = {p.id: p.name for p in TSC.Pager(server.projects)}
        for wb in TSC.Pager(server.workbooks):
            server.workbooks.populate_views(wb, usage=True)
            total_views = sum(v.total_views or 0 for v in wb.views)
            # No last-viewed date in the REST API: a workbook with zero total
            # views is certainly stale; others need Admin Insights to confirm.
            rows.append({"ContentID": wb.id, "ContentName": wb.name,
                         "ContentType": "Workbook",
                         "Project": projects.get(wb.project_id, "?"),
                         "Owner": wb.owner_id or "", "LastViewed": "",
                         "LastViewedDate": None if total_views == 0
                         else wb.updated_at.date(),
                         "SizeMB": (wb.size or 0) / 1048576.0})
    return rows


def main():
    args = parse_args()
    excluded = set(args.exclude_project or ["Archive"])
    if args.server:
        as_of = date.fromisoformat(args.as_of) if args.as_of else date.today()
        rows = rows_from_site(args)
    else:
        as_of = date.fromisoformat(args.as_of or DEFAULT_ASOF)
        rows = load_sample(args.csv)
    cutoff, stale = find_stale(rows, as_of, args.days, excluded)
    print_report(stale, cutoff, as_of, args.days, args.tag, args.dry_run)
    if args.dry_run or not args.server:
        if not args.server and not args.dry_run:
            print("sample mode: nothing to tag (add --server to tag on a site)")
        return 0
    return tag_on_site(args, {r["ContentName"] for r in stale})


if __name__ == "__main__":
    sys.exit(main())
