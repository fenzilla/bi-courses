#!/usr/bin/env python3
"""Lab 8 Part A: governance report from Power BI activity events.

Standard library only. Two modes:

  Dry run (no tenant needed; reads the sample file shipped with the module):
      python3 -I activity_report.py --dry-run
      python3 -I activity_report.py --dry-run --out governance/activity_findings.md

  Live (needs a Fabric admin or a service principal with the read-only admin APIs
  setting enabled; reuse the token step from Module 7):
      $env:PBI_TOKEN = (Get-PowerBIAccessToken -AsString) -replace '^Bearer ',''
      python3 -I activity_report.py --days 30 --out governance/activity_findings.md

  Archive mode (the Activity Events API only keeps 30 days; combine saved extracts
  to answer 60-day questions):
      python3 -I activity_report.py --input oct.json --input nov.json --inactive-days 60

What it reports: events by operation; top 10 reports by views (grouped by workspace AND
report, because the same report name can exist in Dev, Test and Prod); users in the roster
with no activity in the window; every export, download, share and publish-to-web event.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.powerbi.com/v1.0/myorg/admin/activityevents"
RISKY = ("ExportReport", "DownloadReport", "ShareReport", "PublishToWebReport",
         "AnalyzedByExternalApplication", "ExportArtifact")


def fetch_day(token, day):
    """All events for one UTC day, following continuation links (max window per call is 1 day)."""
    start = f"'{day.isoformat()}T00:00:00'"
    end = f"'{day.isoformat()}T23:59:59'"
    url = f"{API}?startDateTime={urllib.parse.quote(start)}&endDateTime={urllib.parse.quote(end)}"
    out = []
    while url:
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            page = json.load(resp)
        out.extend(page.get("activityEventEntities", []))
        url = page.get("continuationUri")
    return out


def load_events(args):
    if args.dry_run or args.input:
        files = args.input or [os.path.join(HERE, "sample_activity.json")]
        events = []
        for f in files:
            with open(f, encoding="utf-8") as fh:
                data = json.load(fh)
            events.extend(data["activityEventEntities"] if isinstance(data, dict) else data)
        return events, f"{len(files)} file(s): " + ", ".join(os.path.basename(f) for f in files)
    token = os.environ.get("PBI_TOKEN")
    if not token:
        sys.exit("Set PBI_TOKEN (see Module 7) or use --dry-run / --input.")
    today = dt.date.today()
    events = []
    for i in range(args.days):
        day = today - dt.timedelta(days=i)
        got = fetch_day(token, day)
        print(f"  {day}: {len(got)} events", file=sys.stderr)
        events.extend(got)
    if args.save:
        with open(args.save, "w", encoding="utf-8") as fh:
            json.dump({"activityEventEntities": events}, fh, indent=1)
    return events, f"live API, last {args.days} days"


def load_roster(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return {r["UserPrincipalName"].lower(): r for r in csv.DictReader(fh)}


def ts(e):
    return dt.datetime.fromisoformat(e["CreationTime"].replace("Z", ""))


def build_report(events, roster, inactive_days, source):
    lines = []
    w = lines.append
    first, last = min(map(ts, events)), max(map(ts, events))
    window_days = (last.date() - first.date()).days + 1
    w("# Activity findings (Lab 8 Part A)\n")
    w(f"Source: {source}. Window: {first.date()} to {last.date()} ({window_days} days). Events: {len(events)}.\n")

    w("## Events by operation\n")
    w("| Operation | Count |\n|---|---:|")
    for op, n in Counter(e["Operation"] for e in events).most_common():
        w(f"| {op} | {n} |")
    w("")

    w("## Top 10 reports by views\n")
    views = Counter((e.get("WorkSpaceName", "?"), e.get("ReportName", "?")) for e in events if e["Operation"] == "ViewReport")
    viewers = defaultdict(set)
    for e in events:
        if e["Operation"] == "ViewReport":
            viewers[(e.get("WorkSpaceName", "?"), e.get("ReportName", "?"))].add(e["UserId"].lower())
    w("| # | Workspace | Report | Views | Distinct viewers |\n|---:|---|---|---:|---:|")
    for i, ((ws, rp), n) in enumerate(views.most_common(10), 1):
        w(f"| {i} | {ws} | {rp} | {n} | {len(viewers[(ws, rp)])} |")
    w("")
    never = sorted({(e.get("WorkSpaceName"), e.get("ReportName")) for e in events if e.get("ReportName")} - set(views))
    if never:
        w("Reports that appear in the log but were never viewed in the window: " + "; ".join(f"{ws} / {rp}" for ws, rp in never) + "\n")

    w(f"## Roster users with no activity (window asked: {inactive_days} days; data covers {window_days})\n")
    if window_days < inactive_days:
        w(f"> The loaded data covers only {window_days} days. The Activity Events API keeps 30 days, so a true {inactive_days}-day check needs archived extracts (`--input a.json --input b.json`). Treat the list below as 'inactive in the last {window_days} days'.\n")
    seen_users = {e["UserId"].lower() for e in events}
    inactive = [r for upn, r in sorted(roster.items()) if upn not in seen_users]
    w("| User | Department | License |\n|---|---|---|")
    for r in inactive:
        w(f"| {r['UserPrincipalName']} | {r['Department']} | {r['License']} |")
    w(f"\n{len(inactive)} of {len(roster)} roster users had no activity. Active identities not in the roster (service principals, guests): "
      + (", ".join(sorted(seen_users - set(roster))) or "none") + "\n")

    w("## Export, download, share, publish-to-web and Analyze-in-Excel events\n")
    w("| When | User | Operation | Workspace | Item | Detail |\n|---|---|---|---|---|---|")
    counts = Counter()
    for e in sorted((e for e in events if e["Operation"] in RISKY), key=ts):
        counts[e["Operation"]] += 1
        detail = ""
        if e["Operation"] == "ExportReport":
            detail = e.get("ExportedArtifactInfo", {}).get("ExportType", "")
        elif e["Operation"] == "ShareReport":
            detail = "; ".join(f"{s.get('RecipientEmail')}{' (reshare)' if s.get('ResharePermission') else ''}" for s in e.get("SharingInformation", []))
        elif e["Operation"] == "PublishToWebReport":
            detail = "PUBLIC EMBED: " + e.get("EmbedUrl", "")
        w(f"| {e['CreationTime']} | {e['UserId']} | {e['Operation']} | {e.get('WorkSpaceName', '')} | {e.get('ItemName', '')} | {detail} |")
    w("")
    w("Totals: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + "\n")
    ext = [e for e in events if e["Operation"] == "ShareReport"
           for s in e.get("SharingInformation", []) if not s.get("RecipientEmail", "").lower().endswith(roster_domain(roster))]
    w(f"Shares to recipients outside the roster domain: {len(ext)}.\n")
    w("## Findings\n\n_Write 3 to 5 findings here (what, evidence, risk, recommended action)._\n")
    return "\n".join(lines)


def roster_domain(roster):
    upn = next(iter(roster))
    return upn[upn.index("@"):]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dry-run", action="store_true", help="use snippets/sample_activity.json")
    p.add_argument("--input", action="append", help="saved activity JSON (repeatable)")
    p.add_argument("--days", type=int, default=30, help="live mode: days back to fetch (max 30)")
    p.add_argument("--inactive-days", type=int, default=60, help="inactivity threshold to report")
    p.add_argument("--roster", default=os.path.join(HERE, "sample_users.csv"), help="CSV with UserPrincipalName,DisplayName,Department,License")
    p.add_argument("--save", help="live mode: save raw events here for archiving")
    p.add_argument("--out", help="write the Markdown report here (also printed)")
    args = p.parse_args()
    if args.days > 30:
        sys.exit("The Activity Events API retains 30 days; use --input with archived files for more.")
    events, source = load_events(args)
    if not events:
        sys.exit("No events loaded.")
    report = build_report(events, load_roster(args.roster), args.inactive_days, source)
    print(report)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(report)
        print(f"\nwrote {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
