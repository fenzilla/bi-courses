#!/usr/bin/env python3
"""Lab 8 Part B: lineage map and findings from an admin scan result.

Standard library only.

  Dry run:   python3 -I lineage_map.py --dry-run
  Your scan: python3 -I lineage_map.py --input scan_result.json --out governance/lineage_map.md

Input is the JSON returned by GET /v1.0/myorg/admin/workspaces/scanResult/{scanId}
(after POST .../workspaces/getInfo?lineage=True&datasourceDetails=True&datasetSchema=True
&getArtifactUsers=True). Module 7's admin-scan script produces exactly this file.

Output: a Mermaid lineage diagram (data sources -> semantic models -> reports), then three
finding tables: semantic models over the same Sales files, reports with no endorsement,
semantic models configured by an individual rather than a service principal.
"""
import argparse
import json
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SALES_RE = re.compile(r"sales_all\.csv|sales_monthly|MeridianData\\(prod|test)$", re.IGNORECASE)


def ds_label(ds):
    cd = ds.get("connectionDetails", {})
    return cd.get("path") or cd.get("connectionString") or cd.get("url") or cd.get("server") or ds.get("datasourceType")


def mermaid_id(prefix, s):
    return prefix + re.sub(r"[^A-Za-z0-9]", "_", s)[:40]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--input")
    p.add_argument("--service-principal", default="svc-", help="prefix that marks a service principal account (default: svc-)")
    p.add_argument("--impact", metavar="MODEL", help="only list what depends on this semantic model (offline impact analysis)")
    p.add_argument("--workspace", help="with --impact: the workspace holding the model (default: the Prod one)")
    p.add_argument("--out")
    a = p.parse_args()
    path = a.input or os.path.join(HERE, "sample_scan.json")
    with open(path, encoding="utf-8") as fh:
        scan = json.load(fh)

    sources = {d["datasourceId"]: d for d in scan.get("datasourceInstances", [])}
    datasets, reports = {}, []
    for ws in scan["workspaces"]:
        for d in ws.get("datasets", []):
            datasets[d["id"]] = (ws, d)
        for r in ws.get("reports", []):
            reports.append((ws, r))

    if a.impact:
        return impact(scan, datasets, reports, a.impact, a.workspace)

    out = ["# Lineage map (Lab 8 Part B)\n", f"Scan file: `{os.path.basename(path)}`. Workspaces: {len(scan['workspaces'])}. Semantic models: {len(datasets)}. Reports: {len(reports)}. Data sources: {len(sources)}.\n",
           "```mermaid", "flowchart LR"]
    for sid, s in sources.items():
        out.append(f'  {mermaid_id("S_", sid)}["{s["datasourceType"]}: {ds_label(s)}"]')
    for did, (ws, d) in datasets.items():
        badge = d.get("endorsementDetails", {}).get("endorsement", "")
        out.append(f'  {mermaid_id("M_", did)}[("{d["name"]}<br/>{ws["name"]}{" · " + badge if badge else ""}")]')
        for u in d.get("datasourceUsages", []):
            out.append(f'  {mermaid_id("S_", u["datasourceInstanceId"])} --> {mermaid_id("M_", did)}')
    for ws, r in reports:
        badge = r.get("endorsementDetails", {}).get("endorsement", "")
        out.append(f'  {mermaid_id("R_", r["id"])}["{r["name"]}<br/>{ws["name"]}{" · " + badge if badge else ""}"]')
        if r.get("datasetId") in datasets:
            out.append(f'  {mermaid_id("M_", r["datasetId"])} --> {mermaid_id("R_", r["id"])}')
    out.append("```\n")

    # finding 1: duplicate models over Sales files
    out.append("## Finding 1: semantic models that load the Sales files\n")
    out.append("| Workspace | Semantic model | Configured by | Sales source |\n|---|---|---|---|")
    sales_models = []
    for did, (ws, d) in datasets.items():
        for u in d.get("datasourceUsages", []):
            s = sources.get(u["datasourceInstanceId"])
            if s and SALES_RE.search(ds_label(s) or ""):
                sales_models.append((ws["name"], d["name"], d.get("configuredBy", ""), ds_label(s)))
                break
    for row in sales_models:
        out.append("| " + " | ".join(row) + " |")
    ent = [m for m in sales_models if m[1] == "Meridian Enterprise Model"]
    dup = [m for m in sales_models if m[1] != "Meridian Enterprise Model"]
    out.append(f"\n{len(sales_models)} models read Sales data: {len(ent)} copies of the Enterprise Model (Dev/Test/Prod are expected) and **{len(dup)} duplicates** outside the pipeline.\n")

    # finding 2: reports with no endorsement
    out.append("## Finding 2: reports with no endorsement\n")
    out.append("| Workspace | Report | Type | Created by | Last modified |\n|---|---|---|---|---|")
    unend = [(ws, r) for ws, r in reports if not r.get("endorsementDetails")]
    for ws, r in unend:
        out.append(f"| {ws['name']} | {r['name']} | {r.get('reportType', '')} | {r.get('createdBy', '')} | {r.get('modifiedDateTime', '')[:10]} |")
    out.append(f"\n**{len(unend)} of {len(reports)} reports** carry no endorsement.\n")

    # finding 3: models owned by individuals
    out.append("## Finding 3: semantic models configured by an individual\n")
    out.append("| Workspace | Semantic model | Configured by | On capacity |\n|---|---|---|---|")
    indiv = [(ws, d) for ws, d in datasets.values() if not d.get("configuredBy", "").lower().startswith(a.service_principal)]
    for ws, d in indiv:
        out.append(f"| {ws['name']} | {d['name']} | {d.get('configuredBy', '')} | {'yes' if ws.get('isOnDedicatedCapacity') else 'no'} |")
    out.append(f"\n**{len(indiv)} of {len(datasets)} semantic models** are configured by a person (their refresh credentials break when that person leaves).\n")

    # bonus: personal workspaces with shared content
    personal = [ws for ws in scan["workspaces"] if ws.get("type") == "PersonalGroup" and (ws.get("reports") or ws.get("datasets"))]
    out.append(f"Personal workspaces holding reports or models: {len(personal)} ({', '.join(w['name'] for w in personal) or 'none'}).\n")
    text = "\n".join(out)
    print(text)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)


def impact(scan, datasets, reports, model_name, ws_name):
    """Offline stand-in for the service's impact analysis pane: downstream items of one model."""
    hits = [(ws, d) for ws, d in datasets.values() if d["name"] == model_name and (ws_name is None or ws["name"] == ws_name)]
    if len(hits) != 1:
        names = ", ".join(f'{ws["name"]}' for ws, _ in hits) or "none"
        raise SystemExit(f"{len(hits)} models named '{model_name}' found ({names}); use --workspace to pick one.")
    ws, d = hits[0]
    print(f"# Impact analysis (offline): {d['name']} in {ws['name']}\n")
    print("| Downstream item | Type | Workspace | Endorsement |\n|---|---|---|---|")
    n = 0
    for rws, r in reports:
        if r.get("datasetId") == d["id"]:
            n += 1
            print(f"| {r['name']} | {r.get('reportType', 'Report')} | {rws['name']} | {r.get('endorsementDetails', {}).get('endorsement', '')} |")
    for dws in scan["workspaces"]:
        for db in dws.get("dashboards", []):
            if any(t.get("datasetId") == d["id"] for t in db.get("tiles", [])):
                n += 1
                print(f"| {db['displayName']} | Dashboard | {dws['name']} | |")
    print(f"\n{n} downstream items. Workspace users who can see them: {len(ws.get('users', []))}. Anything that uses a renamed measure breaks on next open.")


if __name__ == "__main__":
    main()
