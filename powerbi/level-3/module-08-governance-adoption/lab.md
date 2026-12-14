# Lab 08: The Meridian governance audit

**Course:** Power BI · Level 3 · Module 08
**Time:** 90 minutes (Parts A, B, D, E, F ≈ 70 min and work fully offline with the sample files; Part C ≈ 20 min needs the Dev workspace and has an offline alternative)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before the capstone I need an honest audit of our Power BI estate: who uses what, where the copies of the Sales data are, what is endorsed and what is not, and a one-page standard the whole team signs up to. Leave me a folder I can act on, not screenshots."
**You will build:** a `governance/` folder containing activity findings, a lineage map with three finding tables, an endorsement and labelling record with an impact analysis, `Meridian-BI-Standards.md`, pipeline rules with an approval step and a roles table, and a 25-setting tenant review.
**Start from:** the **Meridian Analytics (Dev)** workspace holding the semantic model **Meridian Enterprise Model** and the report **Meridian Executive** (both published in Module 05 Part H from `Meridian-L3-M05.pbip`; Modules 6 and 7 did not change the model), the project `Meridian-L3-M05.pbip` itself (Part C adds two descriptions to it), plus Module 7's `Meridian-L3-M07-scripts/` folder if you have it. See *Rejoining* below.
**Save as:** `governance/` (a folder, committed to your `meridian-analytics` repository from Level 2 Module 11 if you still have it)

## Before you start

- Software: Python 3.10 or later (standard library only; no `pip install`). Power BI Desktop and a browser for Part C. Optional: PowerShell with `MicrosoftPowerBIMgmt` (Module 7) for live mode.
- Files needed, all in this module's `snippets/` folder:
  - `activity_report.py`, `lineage_map.py` (the scripts)
  - `sample_activity.json` (198 synthetic activity events, 2026-10-20 to 2026-11-18), `sample_users.csv` (22-user roster), `sample_scan.json` (admin scan of 6 workspaces)
  - `Meridian-BI-Standards-template.md`, `tenant_settings_checklist.md`
- Concepts from the lecture this lab exercises, in order: delivery scope ("Content delivery scope"), tenant settings ("Tenant settings that matter most", "Demo: Reading the tenant settings page"), endorsement and lineage ("Promoted vs Certified", "Finding and understanding content"), what to monitor and the activity API ("Usage and audit: what to monitor", "activity_report.py: the shape of the extraction"), workspace rules and the model standard ("Workspace governance rules", "Semantic model and report standard", "Documentation lives in the model, not in a wiki"), pipelines, approvals and roles ("Pipelines and approvals", "Workspace roles for the Meridian team"), the CoE and protection ("Center of Excellence: hub and spoke", "Information protection, DLP and residency").
- Create the deliverable folder now: `governance/` next to your PBIP (or in `C:\Meridian\M08\governance\`).

### Rejoining if you don't have the previous file

You need one published semantic model named **Meridian Enterprise Model** in a workspace named **Meridian Analytics (Dev)**, with one report on it named **Meridian Executive**. Open the newest Level 3 PBIP you have (`Meridian-L3-M05.pbip`, or `Meridian-L3-M01.pbip`, or `Meridian-L2-Capstone.pbip` from `powerbi/level-3/starter/README.md`). **Home → Publish** to the Dev workspace (create it if needed; a Pro or Fabric trial workspace is fine). In the workspace, rename the semantic model to `Meridian Enterprise Model` and the report to `Meridian Executive` (More options → Settings → Name), as Module 05 Part H did. Nothing else is required. Without any Fabric or Pro access at all, do the **Offline alternative** in Part C; everything else needs only Python.

If you do not have Module 7's `Meridian-L3-M07-scripts/` folder, you lose nothing: this lab's two scripts are standalone and have a `--dry-run` mode.

---

## Part A: Who did what — activity events (≈15 min)

A *governance audit* starts with usage, because stale content, oversharing and inactive licences are all visible in the activity log. The Activity Events API returns one UTC day per call and keeps only 30 days, which is why Module 7 scheduled a nightly extract.

1. Open a terminal in the module folder (`powerbi/level-3/module-08-governance-adoption/`). Run the script in dry-run mode so you see what it produces before touching a tenant:

```bash
python3 -I snippets/activity_report.py --dry-run
```

2. Read the output top to bottom. It has five sections: events by operation, top 10 reports by views, roster users with no activity, every export / download / share / publish-to-web / Analyze-in-Excel event, and an empty **Findings** section.
3. Note the warning under the inactive-users heading: the data covers 30 days, but Sam asked for 60. Read the script's docstring (`head -30 snippets/activity_report.py`) to see how archived extracts are combined with repeated `--input` arguments. Write one sentence about this in your findings later.
4. Open `snippets/sample_activity.json` in your editor. Find one `PublishToWebReport` event (search for the operation name) and read its fields: `UserId`, `WorkSpaceName`, `ItemName`, `EmbedUrl`. Then find a `ShareReport` event and read `SharingInformation`. These are the fields the script summarises.
5. Write the report into your deliverable folder:

```bash
python3 -I snippets/activity_report.py --dry-run --out governance/activity_findings.md
```

6. (Live option, if you have a Fabric admin token from Module 7.) In PowerShell: `Connect-PowerBIServiceAccount`, then `$env:PBI_TOKEN = (Get-PowerBIAccessToken -AsString) -replace '^Bearer ',''`, then `python -I snippets/activity_report.py --days 30 --roster my_users.csv --save governance/activity_raw.json --out governance/activity_findings.md`. Your roster CSV needs the columns `UserPrincipalName,DisplayName,Department,License`; export it from the Microsoft 365 admin center or Entra. Your numbers will differ from the checkpoint; record them with the same structure.
7. Open `governance/activity_findings.md` and replace the placeholder under **Findings** with 3 to 5 findings. Use the pattern *what, evidence, risk, action*. Two you must include: the publish-to-web events (which reports, by whom, from which workspaces) and the share to an address outside the Meridian domain. Suggested others: the personal-workspace report that is exported, downloaded and shared; the four inactive Pro licences; the Dev report that was never viewed.

> 📷 _Screenshot: terminal showing the "Top 10 reports by views" table with Store Performance at 42 views._

> ✅ **Checkpoint A (sample data):** 198 events; ViewReport 150, ExportReport 14, ShareReport 8, PublishToWebReport 2. Top report: **Store Performance** in Meridian Analytics (Prod), **42** views by **10** distinct viewers. **4 of 22** roster users had no activity (grace.mbeki, oliver.brandt, ravi.menon, wei.zhang). Publish to web: **Sales v2 (Tomás)** from his personal workspace on 2026-10-25 and **Promo Code Effectiveness** from Prod on 2026-11-17. Shares outside the roster domain: **1** (`t.reyes.personal@gmail.example`). `governance/activity_findings.md` exists with at least 3 findings written.

## Part B: What exists and how it is wired — admin scan and lineage (≈15 min)

The admin scan API (`POST /admin/workspaces/getInfo` then `GET /admin/workspaces/scanResult/{id}`) returns structure: workspaces, items, owners, endorsement, data sources and, when the *Enhance admin APIs responses with detailed metadata* tenant setting is on, tables and source expressions. Module 7's scan script saves exactly this JSON; `snippets/sample_scan.json` is a synthetic result for six Meridian workspaces.

8. Run the lineage script in dry-run mode and write the map:

```bash
python3 -I snippets/lineage_map.py --dry-run --out governance/lineage_map.md
```

9. Open `governance/lineage_map.md`. The first block is a Mermaid diagram: data sources on the left, semantic models in the middle (rounded boxes, with workspace and endorsement badge), reports on the right. If your editor previews Mermaid (VS Code with a Mermaid extension, GitHub, Azure DevOps), look at the picture; otherwise read the arrows. Count how many models the `Folder: C:\MeridianData\prod` source feeds.
10. Read **Finding 1**. Six models read Sales data. Three are the expected Dev / Test / Prod copies of the Enterprise Model. The other three are duplicates: `Finance Sales Copy` (Finance Sandbox, a file share copy of `sales_all.csv`), `Store Dashboard Data` (Retail Ops Reports, pointing at the production folder directly) and `Meridian Sales v2` (Tomás's personal workspace, a Downloads-folder copy). Under the table, add one line per duplicate saying what should happen to it: *retire and rebuild as a thin report on the certified model*, *keep as team scope with an owner*, or *migrate to a team workspace first*.
11. Read **Finding 2** (reports with no endorsement) and **Finding 3** (models configured by a person). For Finding 3, note which model is the exception and why it matters that it is the Test stage.
12. Live option: if you have a scan result from Module 7 (`scan_result.json`), run `python3 -I snippets/lineage_map.py --input scan_result.json --service-principal <your SPN prefix> --out governance/lineage_map.md`. The Sales-file detection looks for `sales_all.csv`, `sales_monthly` or a `MeridianData\prod|test` folder in the source path; edit `SALES_RE` at the top of the script if your paths differ.
13. Add a short **Decisions** section at the bottom of `governance/lineage_map.md`: which duplicate to consolidate first (hint: the one that was published to the web), and who owns the conversation with Lena, Marcus and Tomás.

> 📷 _Screenshot: the Mermaid lineage diagram rendered, with the prod folder source fanning out to four semantic models._

> ✅ **Checkpoint B (sample data):** `governance/lineage_map.md` reports **6 workspaces, 7 semantic models, 16 reports, 10 data sources**. Finding 1: **6** models read Sales data, **3** of them duplicates. Finding 2: **14 of 16** reports have no endorsement (only Store Performance and Regional Scorecard are Promoted). Finding 3: **6 of 7** models are configured by a person; the exception is the Test copy owned by `svc-meridian-bi`. Personal workspaces holding content: **1**.

## Part C: Endorse, describe, label, and check the blast radius (≈20 min)

This part works in the **Meridian Analytics (Dev)** workspace. Endorsing in Dev is a rehearsal: the standards you write in Part D say endorsement is applied in Prod after deployment. The point here is to learn the clicks and to see what impact analysis shows.

14. In the Fabric portal open **Meridian Analytics (Dev)**. On the report **Meridian Executive**, open **More options (…) → Settings**. Expand **Endorsement** (the section may be labelled *Endorsement and discovery*). Select **Promoted** and **Apply**. Back in the workspace list the report now shows a Promoted badge.
15. Open **Settings** of the semantic model **Meridian Enterprise Model**. In the same endorsement section, look at the **Certified** option. If it is enabled for you, your account is in the security group named in the *Certification* tenant setting: select it, tick **Make discoverable**, and **Apply**. If it is greyed out (the normal case for a student account), do not work around it. Instead write `governance/endorsement_log.md` with a dated line: *Certification requested for Meridian Enterprise Model (Dev); requires membership of the Certification group; checklist in Meridian-BI-Standards.md section 6*. That is the correct process, not a failure.
16. Still in the model's **Settings**, find the **Description** field (near the top, under the model's name). Enter: `Meridian certified Sales model. Star schema over Sales, Returns, Targets, Inventory, Web Sessions. Owner: Analytics CoE. Total Revenue grand total $50,613,219.96.` Apply.
17. Add a measure description where it belongs, in the model. Open `Meridian-L3-M05.pbip` in Power BI Desktop (Modules 6 and 7 did not change it; Module 5's script already drafted descriptions, so you are refining two of them), select `_Measures` → `Total Revenue`, and in **Model view → Properties** set **Description** to `Revenue = SUM of Sales[LineTotal]. Grand total $50,613,219.96 (2022-01-01 to 2026-10-31).` Do the same for `Net Revenue` with `Total Revenue minus Total Refunds. Grand total $47,785,084.45.` (If Level 2 Module 11 or Module 5's script already added these, replace the drafts with this wording.) **File → Save** (same name, `Meridian-L3-M05.pbip`; Module 9 opens this file), then **Home → Publish** to Dev, replacing **Meridian Enterprise Model** (choose *Replace* when prompted; the Service keeps the renamed model and its Promoted badge).
18. Apply a sensitivity label. In Desktop, **Home → Sensitivity** and choose **Confidential** (or your organisation's equivalent). The button is visible only when the tenant has Microsoft Purview Information Protection enabled for Fabric and the *Allow users to apply sensitivity labels for content* setting is on. If the button is missing, apply the label in the service instead: model **Settings → Sensitivity label**. If neither exists, write the fact in `governance/endorsement_log.md` with the tenant setting that controls it (checklist row 13). Publish again if you labelled in Desktop.
19. Switch the Dev workspace to **Lineage view** (the *View* control at the top right of the item list offers List and Lineage). Confirm the model card shows the label and the report card shows the Promoted badge.
20. On the semantic model's lineage card click the **impact analysis** icon (lightning bolt). The pane lists downstream items across workspaces and the number of viewers. Record what you see in `governance/endorsement_log.md` under the heading *Impact of renaming Total Revenue*: every listed report would lose its visuals that use the measure (they show an error on next open), and every measure in the model that references `[Total Revenue]` would break at the next model open unless the rename is done inside Desktop, which rewrites dependent measures but not reports.
21. Count the internal dependents from the PBIP text. In the folder `…SemanticModel\definition\tables\`, search `_Measures.tmdl` for the string `[Total Revenue]`:

```bash
grep -c "\[Total Revenue\]" Meridian-L3-M05.SemanticModel/definition/tables/_Measures.tmdl
```

(Windows PowerShell: `(Select-String -Path ...\_Measures.tmdl -Pattern '\[Total Revenue\]' -AllMatches).Matches.Count`.) Write the count in the log. The Level 3 starter model has at least 8 dependent measures (Net Revenue, Revenue PY, Revenue YoY %, Revenue YTD, Revenue FY YTD, Revenue Rolling 12M, Revenue % of Total, Online Revenue %, Attainment %); yours may have more from Module 5's generated variants.
22. Finish the log with your rename procedure: impact analysis in **Prod**, notify the contacts it lists, rename in Desktop (dependent measures update), fix thin reports, deploy through the pipeline, re-run impact analysis.

> **Offline alternative (no workspace):** run the offline impact analysis on the sample scan: `python3 -I snippets/lineage_map.py --dry-run --impact "Meridian Enterprise Model" --workspace "Meridian Analytics (Prod)"`. Paste the table into `governance/endorsement_log.md`, then do steps 17, 21 and 22 against your PBIP (descriptions in TMDL, grep count, procedure). Record the endorsement and label actions as *to do in the service* with the exact clicks from steps 14 to 18.

> 📷 _Screenshot: Dev workspace in Lineage view, Promoted badge on the report, Confidential label on the model, impact analysis pane open._

> ✅ **Checkpoint C:** `governance/endorsement_log.md` exists and records: the report is Promoted; certification applied or formally requested; the model description and two measure descriptions; the label applied or the blocking tenant setting named; the impact analysis result (offline sample: **10 downstream items**, 9 reports and the Exec Pins dashboard, visible to **8** workspace users); the `[Total Revenue]` grep count (≥ 8); the six-step rename procedure.

## Part D: Write Meridian-BI-Standards.md (≈20 min)

23. Copy `snippets/Meridian-BI-Standards-template.md` to `governance/Meridian-BI-Standards.md`.
24. Fill section 1 (purpose) in three sentences. Test each against the lecture's big idea: does it describe what the standard enables, not only what it forbids?
25. Section 2, naming: keep the rows given and add at least one row (dataflow, lakehouse, or paginated report). Make the *Anti-example* column real: use names you saw in Part B (`Sales v2 (Tomás)`, `PersonalWorkspace tomas.reyes`).
26. Section 3, folders: write the repository layout you actually use (from Level 2 Module 11: `workspace-dev/`, the PBIP folders, `scripts/`, `governance/`) and list the display folders in your model (open `_Measures.tmdl` and collect the distinct `displayFolder:` values).
27. Section 4, theme: name your theme file from Level 1 Module 10 or the capstone, and keep the four accessibility rules.
28. Section 5 is complete; read it and change nothing unless your team disagrees.
29. Section 6, certification checklist: the template has 12 criteria. Add at least one of your own (ideas: *no calculated columns where a measure would do*, *no bidirectional relationships*, *refresh under 10 minutes*, *RLS roles documented*). Remove any you cannot check; a criterion with no *How to check* is not a criterion.
30. Section 7, performance budget: fill every `<n>`. Reasonable starting values for the Meridian model: ≤ 8 visuals per page, slowest visual ≤ 1,500 ms warm, slowest DAX query ≤ 500 ms storage engine / ≤ 2,000 ms total, model ≤ 150 MB with no column above 20 MB, refresh ≤ 10 min, ≤ 15 % of daily CU. Use your own measurements from Module 5 (DAX Studio, VertiPaq Analyzer) if you have them.
31. Section 8, review process: fill who, how long and where the approval record lives. Section 9: fill the steward, CoE lead and champions with the stakeholders from this course (Lena for Finance, Marcus for Retail Ops, Priya for E-commerce, Tomás for Merchandising).
32. Read the whole document aloud. If it is longer than two pages, cut.

> ✅ **Checkpoint D:** `governance/Meridian-BI-Standards.md` has all nine sections, no remaining `<placeholder>` text (search for `<`), a naming table with ≥ 8 rows, a certification checklist with **≥ 13** criteria each with a *How to check*, and a performance budget with six numeric values.

## Part E: Pipeline rules, approval step and workspace roles (≈10 min)

33. Create `governance/pipeline_and_roles.md`. Under **Deployment pipeline rules**, list: the three stages and their workspaces; the Test-stage parameter rule on `DataFolder` (Level 2 Module 11 set it to a 12-month folder); whether Prod needs a data source rule (only if Prod reads a different path); when deployments happen (Dev → Test on merge to `main`; Test → Prod on the release day you choose); and the rule that **Compare** must read *Same* for every item after a deployment.
34. Under **Approval step**, describe it honestly: Fabric deployment pipelines have no built-in approval gate. Write the three controls that make up the approval: (1) pipeline access to the Production stage is held only by the release manager (Sam) and the service principal; (2) a deployment to Prod requires a recorded sign-off (ticket number, approver, date, Compare screenshot) stored in `governance/releases/`; (3) optionally, an Azure DevOps release with an approval step that calls the deployment pipelines REST API (`POST /pipelines/{id}/deployAll`, Module 7 style), so the approval is enforced by the tool.
35. Under **Workspace roles**, build this table for the Meridian team. Fill the blanks; the lecture's "Workspace roles for the Meridian team" slide is the reference.

| Person or principal | Dev | Test | Prod | Why |
|---|---|---|---|---|
| `svc-meridian-bi` (service principal) | Admin | Admin | Admin | |
| Sam Kowalczyk | Admin | Admin | Admin | |
| You (analyst) | Admin | Member | Viewer + Build | |
| Jordan Lee, Amira Hassan (analysts) | Contributor | Viewer | Viewer + Build | |
| Lena Okafor (Finance) | — | Viewer | Viewer + Build | |
| Dana, Marcus, Priya, Tomás | — | — | Viewer via app | |
| Regional managers (5) | — | — | Viewer via app, RLS role | |

36. Under the table, explain in two sentences why Build permission is separate from workspace roles and why consumers get the app rather than the workspace.
37. If you have the Dev / Test / Prod workspaces from Level 2 Module 11, apply the table in **Workspace → Manage access** for at least the Dev workspace (you can add classmates as the analysts). Record what you changed.

> ✅ **Checkpoint E:** `governance/pipeline_and_roles.md` has the five pipeline rules, the three-control approval step with a named approver and record location, a roles table with **7** rows and the *Why* column filled, and the two-sentence Build / app explanation.

## Part F: Tenant settings review (≈10 min)

38. Copy `snippets/tenant_settings_checklist.md` to `governance/tenant_settings_review.md`.
39. If you have the Fabric administrator role on a training tenant (or the instructor screen-shares **Admin portal → Tenant settings**), use the search box to find each of the 25 settings and record its state in **Course tenant value**: *Entire org*, *Specific groups (names)*, or *Disabled*. If you do not, write `hypothetical (default)` and use the **Default** column as the tenant value.
40. Mark **Compliant?** Yes or No for each row by comparing the tenant value with the *Meridian recommended value*.
41. Under **Scoring**, write the count of non-compliant rows, your top three fixes with a one-line reason each, and the owner (Sam, as Fabric administrator).
42. Finish with a `governance/README.md` listing the six files and one sentence on what each answers for Sam.

> ✅ **Checkpoint F:** `governance/tenant_settings_review.md` has 25 rows with both columns filled. For a default tenant, **20 of 25** rows are non-compliant (the compliant five are Export to Excel, Export to PowerPoint/PDF, external data sharing, cross-geo Azure OpenAI processing, and usage metrics). Top three fixes named. `governance/` contains six Markdown files plus the README.

## Wrap-up

- Commit `governance/` to your repository (`git add governance && git commit -m "Module 8 governance audit"`) or zip it.
- What you built: an evidence-based audit (activity and scan), a lineage map with three finding tables, an endorsement and labelling record with impact analysis, a one-page standards document, pipeline rules with an honest approval step and a roles table, and a tenant settings review Sam can take to the admin portal.
- What's next: Module 9 (Copilot) opens `Meridian-L3-M05.pbip` as you saved it in Part C (the published **Meridian Enterprise Model**), reads the descriptions you standardised, respects endorsement and labels, and depends on checklist rows 20 and 21. Bring `Meridian-BI-Standards.md`; Module 9 adds a Copilot readiness section.

## Stretch goals

1. Extend `activity_report.py` with a *views by consumption method* table (`ConsumptionMethod` field). — *Answer (sample data):* 150 views, of which **42** are Power BI Mobile and 108 Power BI Web; mobile share 28 %. A `Counter(e["ConsumptionMethod"] for e in events if e["Operation"] == "ViewReport")` is all it takes.
2. Add a *views by distribution method* table and decide what it says about sharing hygiene. — *Answer (sample data):* Workspace **72**, Shared **43**, Apps **35**. Almost half of consumption happens through workspace access or direct shares rather than the app, which is the opposite of the roles table in Part E; the finding is "move consumers to the app audience".
3. Which user exported or downloaded most, and what export types dominate? — *Answer (sample data):* Lena Okafor and Tomás Reyes tie with **4** export/download events each; export types XLSX 7, PDF 4, CSV 2, PPTX 1. Lena's are Finance work on her own copy of the model (consolidation candidate); Tomás's come from a personal workspace that was also published to the web (highest priority).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `python3: command not found` or the script opens in an editor | Python not installed or `.py` associated with an editor on Windows | Install Python 3.10+ from python.org; run `python -I snippets\activity_report.py --dry-run` from a terminal |
| `Set PBI_TOKEN (see Module 7) or use --dry-run / --input` | Live mode without a token | Add `--dry-run`, or set `PBI_TOKEN` from `Get-PowerBIAccessToken -AsString` |
| Live mode returns HTTP 401 or 403 | Token expired (1 hour) or the account is not a Fabric admin; for a service principal the *read-only admin APIs* setting is off | Reconnect; use an admin account; checklist row 18 |
| Lineage map shows no tables or expressions for your own scan | *Enhance admin APIs responses with detailed metadata* is disabled, or `datasetSchema=True` was not requested | Checklist row 19; re-run Module 7's scan with `lineage=True&datasourceDetails=True&datasetSchema=True` |
| Certified option greyed out in Endorsement settings | Your account is not in the Certification tenant setting's security group | Expected for students: record the request in `endorsement_log.md` (step 15) |
| **Home → Sensitivity** missing in Desktop | Tenant has no Purview labels enabled for Fabric, or the setting in row 13 is off, or you are not signed in | Apply in the service if available; otherwise record the blocking setting |
| Impact analysis lists only one report | You ran it in Dev; thin reports live in Prod and other workspaces | Run it on the Prod model; in the sample, use `--workspace "Meridian Analytics (Prod)"` |

## Answer key

Commands used in this lab, in order:

```bash
python3 -I snippets/activity_report.py --dry-run
python3 -I snippets/activity_report.py --dry-run --out governance/activity_findings.md
python3 -I snippets/lineage_map.py --dry-run --out governance/lineage_map.md
python3 -I snippets/lineage_map.py --dry-run --impact "Meridian Enterprise Model" --workspace "Meridian Analytics (Prod)"
grep -c "\[Total Revenue\]" Meridian-L3-M05.SemanticModel/definition/tables/_Measures.tmdl
```

Live-mode variants:

```powershell
Connect-PowerBIServiceAccount
$env:PBI_TOKEN = (Get-PowerBIAccessToken -AsString) -replace '^Bearer ',''
python -I snippets\activity_report.py --days 30 --roster my_users.csv --save governance\activity_raw.json --out governance\activity_findings.md
python -I snippets\lineage_map.py --input scan_result.json --service-principal svc- --out governance\lineage_map.md
```

Descriptions entered in Part C:

```text
Model:          Meridian certified Sales model. Star schema over Sales, Returns, Targets, Inventory, Web Sessions. Owner: Analytics CoE. Total Revenue grand total $50,613,219.96.
Total Revenue:  Revenue = SUM of Sales[LineTotal]. Grand total $50,613,219.96 (2022-01-01 to 2026-10-31).
Net Revenue:    Total Revenue minus Total Refunds. Grand total $47,785,084.45.
```

Checkpoint values (sample data; method: counts over `snippets/sample_activity.json` and `snippets/sample_scan.json` by the two scripts, which are the same counts a `Counter` over the JSON gives):

| Checkpoint | Expected |
|---|---|
| A | 198 events; ViewReport 150, ExportReport 14, ShareReport 8, PublishToWebReport 2, DownloadReport 3, AnalyzedByExternalApplication 4, RefreshDataset 12. Top 10 by views: Store Performance 42 (10 viewers), Online Channel Analytics 24, Meridian Executive Overview (Prod) 20, Inventory Health 14, Regional Scorecard 14, Store Dashboard 7, Merchandising Returns 6, Budget Tracker 2026 5, Store P&L (paginated) 5, Finance Margin Pack 4. Inactive: 4 of 22. External share recipients: 1. Publish to web: Sales v2 (Tomás) 2026-10-25, Promo Code Effectiveness 2026-11-17. |
| B | 6 workspaces, 7 models, 16 reports, 10 data sources. Sales-reading models 6, duplicates 3 (Finance Sales Copy, Store Dashboard Data, Meridian Sales v2). Unendorsed reports 14 of 16. Individually owned models 6 of 7 (exception: Test copy, `svc-meridian-bi`). Personal workspaces with content: 1. |
| C | Structural (see checkpoint). Offline impact analysis: 10 downstream items (9 reports + Exec Pins dashboard), 8 workspace users. `[Total Revenue]` grep count ≥ 8. |
| D | Nine sections, no `<placeholder>`, ≥ 8 naming rows, ≥ 13 certification criteria, 6 budget numbers. |
| E | 5 pipeline rules, 3-control approval step, 7-row roles table, Build/app explanation. |
| F | 25 rows filled; default tenant: 20 non-compliant, 5 compliant (rows 5, 8, 11, 21, 24). |
| Stretch | Mobile views 42 of 150; distribution Workspace 72 / Shared 43 / Apps 35; top exporters Lena Okafor 4 and Tomás Reyes 4; export types XLSX 7, PDF 4, CSV 2, PPTX 1. |
