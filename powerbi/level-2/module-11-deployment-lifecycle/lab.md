# Lab 11: From pbix to pipeline

**Course:** Power BI · Level 2 · Module 11
**Time:** 90 minutes (Parts A–B ≈ 35 min and need only Desktop; Parts C–F ≈ 55 min and need a Fabric workspace, with an offline alternative for each)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before the capstone goes live I need the Meridian model in source control, a Dev/Test/Prod path I can show the auditors, and a certified model that Lena and Tomás build their own reports on instead of copying your pbix."
**You will build:** a Power BI Project (PBIP) under Git with a `Net Revenue` measure on a feature branch, a three-stage deployment pipeline with a `DataFolder` rule, a thin report on the published model, endorsement, lineage review, workspace Git integration and refresh monitoring.
**Start from:** `Meridian-L2-M10.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M11.pbip` (a folder: `Meridian-L2-M11.pbip`, `Meridian-L2-M11.Report/`, `Meridian-L2-M11.SemanticModel/`)

## Before you start

- Software: Power BI Desktop (a 2026 monthly release); **Git for Windows** (https://git-scm.com); a text editor (VS Code recommended, Notepad works).
- For Parts C–F: a Fabric workspace on a Fabric trial, Fabric or Premium capacity, or Premium Per User. Deployment pipelines, Git integration and the XMLA endpoint are not available on a Pro workspace on shared capacity. If you cannot get one, do the **Offline alternative** box in each part; you will still finish with a complete deliverable.
- Optional for Part E: a free GitHub account or an Azure DevOps organisation.
- Files needed: `shared-data/data/L1-core/sales_monthly/` (for the Test data folder), `snippets/` in this module folder.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): PBIP folder and TMDL ("Anatomy of a Power BI Project folder", "A measure in TMDL", "Turning it on and what it enables", "Demo: Save Meridian-L2-M10 as a project"), Git basics ("Git basics in one pass", "Git habits that suit BI work"), workspace Git integration ("Fabric workspace Git integration", "The branch-per-workspace pattern"), deployment pipelines and rules ("A deployment pipeline for Meridian", "Deployment rules: what changes per stage", "Demo: Deploy Dev to Test with a DataFolder rule"), thin reports ("One pbix per report vs shared model + thin reports"), endorsement, lineage and impact analysis ("Endorsement and discovery", "Lineage view and impact analysis"), refresh settings ("Refresh: schedule, history, notifications, API"), XMLA ("The XMLA endpoint", stretch only).

### Rejoining if you don't have the previous file

Open `Meridian-L2-M09.pbix` or any Level 2 file from Module 1 onward. The lab needs: the `Sales` and `Returns` tables, the `_Measures` table containing `Total Revenue = SUM ( Sales[LineTotal] )` and `Refund Amount = SUM ( Returns[RefundAmount] )`, and the Power Query parameter `DataFolder` (text) that the Sales folder-combine query reads. If `DataFolder` is missing: **Home → Transform data → Manage Parameters → New Parameter**, name `DataFolder`, type Text, current value the full path to `shared-data/data/L1-core/sales_monthly`, then edit the Sales query's Source step to `Folder.Files(DataFolder)`. RLS roles from Module 10 are not required for this lab. Save as `Meridian-L2-M10.pbix` and continue.

---

## Part A: Save as a Power BI Project and read TMDL (≈15 min)

1. Open `Meridian-L2-M10.pbix` in Power BI Desktop.
2. **File → Options and settings → Options → Global → Preview features**. Tick the option for the Power BI Project (.pbip) save format if it is listed. If you also see options for the TMDL model format or the PBIR enhanced report format, tick them too. If none of these appear, they are already on by default in your build; continue.
3. If you ticked anything, click **OK**, close Desktop, reopen `Meridian-L2-M10.pbix`.
4. **File → Save as**. In the *Save as type* list choose **Power BI project files (*.pbip)**. Browse to a new, empty folder such as `C:\Meridian\M11\`, enter the name `Meridian-L2-M11` and click **Save**. Desktop keeps the pbix untouched and writes the project.
5. Open `C:\Meridian\M11\` in File Explorer. You should see `Meridian-L2-M11.pbip` and two folders: `Meridian-L2-M11.Report` and `Meridian-L2-M11.SemanticModel`. Turn on **View → Show → Hidden items** so the `.pbi` folders are visible.
6. Expand `Meridian-L2-M11.SemanticModel\definition\`. Note `model.tmdl`, `database.tmdl`, `relationships.tmdl`, `expressions.tmdl` and the `tables\` folder.
7. Open `expressions.tmdl` in your editor. Find the `DataFolder`, `RangeStart` and `RangeEnd` expressions. These are your Power Query parameters as text. Close without changing anything.
8. Open `tables\_Measures.tmdl`. Use Find to locate `measure 'Total Revenue'`. Read the lines under it: `formatString`, `displayFolder` (if set), `lineageTag`.
9. Directly under the `measure 'Total Revenue' = ...` line, add a property line with **exactly the same indentation** as the neighbouring property lines (the file uses either tabs or spaces; copy what is there):

```tmdl
		description: Revenue = SUM of Sales[LineTotal]. Grand total $50,613,219.96 (2022-01-01 to 2026-10-31).
```

10. Save the file. Back in File Explorer, double-click `Meridian-L2-M11.pbip`. Desktop opens the project.
11. In the **Data** pane, hover over `Total Revenue`. The tooltip shows your description. Select the measure: the **Properties** pane in Model view shows the same text in *Description*.
12. Look at the size of `Meridian-L2-M11.SemanticModel\.pbi\cache.abf` (tens of MB) versus every other file (KB). The cache is your imported data; everything else is definition.

> 📷 _Screenshot: File Explorer showing the two project folders, with `_Measures.tmdl` open in VS Code at the Total Revenue measure and its new description line._

> ✅ **Checkpoint A:** The folder contains `Meridian-L2-M11.pbip`, `Meridian-L2-M11.Report\definition.pbir`, `Meridian-L2-M11.SemanticModel\definition.pbism` and `...\definition\tables\_Measures.tmdl`. Desktop opens the project without an error and the `Total Revenue` tooltip shows your description. A card visual of `Total Revenue` still reads **$50,613,219.96**.

## Part B: Git, a branch and `Net Revenue` (≈20 min)

13. Open a terminal in the project folder: in File Explorer, right-click inside `C:\Meridian\M11\` and choose **Open Git Bash here** (or open PowerShell and `cd C:\Meridian\M11`).
14. Create the ignore file first so the data cache never enters history. Copy `snippets/gitignore.txt` into the folder and rename it `.gitignore` (no extension). Its contents:

```gitignore
**/.pbi/cache.abf
**/.pbi/localSettings.json
*.pbix
Thumbs.db
.DS_Store
```

15. Initialise the repository and make the first commit:

```bash
git init
git add -A
git status
git commit -m "Save Meridian-L2-M10 as a Power BI project (PBIP)"
```

16. Read the `git status` output before committing: it must not list `cache.abf` or `localSettings.json`. If it does, check the `.gitignore` filename and location.
17. Create and switch to a feature branch:

```bash
git switch -c feature/net-revenue
git branch
```

18. In Desktop (the project is still open), **Report view → Data pane → right-click `_Measures` → New measure**, and enter the measure Module 1 left for today (`Refund Amount` exists since Module 1; if you still have a `Net Revenue` from an earlier experiment, delete it first so the branch carries one clean addition):

```dax
Net Revenue = [Total Revenue] - [Refund Amount]
```

19. In the **Measure tools** ribbon set *Format* to Currency, 2 decimal places. In the **Properties** pane (Model view), set *Display folder* to `Sales` and *Description* to `Total Revenue minus Refund Amount.`
20. Add a card visual with `Net Revenue`. Record the value for Checkpoint B.
21. **File → Save** (Ctrl+S). Desktop rewrites only the files that changed.
22. Back in the terminal, see exactly what changed:

```bash
git status
git diff
```

The diff for `_Measures.tmdl` shows a handful of added lines (the measure, its formatString, displayFolder, description and lineageTag) and nothing else. If `report.json` or files under `Report\definition\` also changed, that is the new card visual.

23. Commit on the branch, then compare against main:

```bash
git add -A
git commit -m "Add Net Revenue (Total Revenue minus Refund Amount) for Tomas"
git log --oneline --all --graph
git diff main --stat
```

24. (Optional, if you have a GitHub or Azure DevOps account) Create an empty remote repository named `meridian-analytics`, then `git remote add origin <url>`, `git push -u origin main`, `git push -u origin feature/net-revenue`, and open a pull request from `feature/net-revenue` into `main` in the web UI. Ask a neighbour to review the TMDL diff and merge it. Then locally: `git switch main` and `git pull`.
25. (If you skipped step 24) Merge locally: `git switch main`, `git merge feature/net-revenue`.

> 📷 _Screenshot: Git Bash showing `git diff main --stat` with `_Measures.tmdl` listed and a small number of insertions._

> ✅ **Checkpoint B:** `git log --oneline` shows two commits. `git diff main feature/net-revenue` (before merging) touches `_Measures.tmdl` and report files only, never `cache.abf`. The `Net Revenue` card reads **$47,785,084.45** (method: total revenue $50,613,219.96 minus total refunds $2,828,135.51 from `REFERENCE_NUMBERS.md`; verified by summing `RefundAmount` in `returns.csv`).

## Part C: Deployment pipeline with a `DataFolder` rule (≈20 min, Fabric)

26. In the Fabric portal (app.powerbi.com or app.fabric.microsoft.com), create three workspaces: **Meridian Analytics (Dev)**, **Meridian Analytics (Test)**, **Meridian Analytics (Prod)**. If you already have a Dev workspace from Module 10, reuse it. In each workspace's settings, under the license or capacity section, assign the workspace to your Fabric trial (or capacity) — pipelines need it.
27. Prepare test data: copy 12 of the files from `shared-data/data/L1-core/sales_monthly/` (for example the 2025 files) into a new folder such as `C:\MeridianData\test\`. The full data stays where `DataFolder` currently points.
28. In Desktop, with `Meridian-L2-M11.pbip` open on `main` (after the merge), **Home → Publish**, choose **Meridian Analytics (Dev)**. Both the semantic model and the report are published.
29. In the Fabric navigation pane find **Deployment pipelines** (under Workspaces or via the Create menu, depending on your tenant's navigation). Click to create a new pipeline, name it `Meridian Analytics`, and accept the default three stages (Development, Test, Production). Newer tenants let you customise stage names and count; keep three.
30. Assign a workspace to each stage: select **Meridian Analytics (Dev)** for Development, **(Test)** for Test, **(Prod)** for Production. A workspace can be in only one pipeline.
31. In the Development stage, select both items (the semantic model and the report) and click **Deploy** to the Test stage. Wait for completion; the items now exist in Test and are *paired* with Dev.
32. In the Test stage, locate the semantic model and open its **deployment rules** (a settings/rules icon on the item, or a *Deployment rules* button for the stage). Add a **Parameter rule**: parameter `DataFolder`, value `C:\MeridianData\test` (the path your gateway machine sees; if you have no gateway, see the note below).
33. Deploy from Development to Test again so the rule is applied. Then open the Test workspace, open the semantic model's **Settings → Refresh**, and refresh now (or use the refresh icon next to the model). Open the Test copy of the report: the `Total Revenue` card is now much smaller than in Dev, because Test reads 12 months.
34. Deploy Test → Production. Prod has no rule, so it uses the original `DataFolder` value.
35. Create a difference on purpose: in Desktop, change the description of `Net Revenue` to `Total Revenue minus Refund Amount (Tomás, Nov 2026).`, save, commit (`git commit -am "Clarify Net Revenue description"`), and publish to Dev again.
36. In the pipeline, between Development and Test, open **Compare**. The semantic model shows **Different**; the report shows **Same**. Click the semantic model to see the schema comparison listing the description change.
37. Deploy Dev → Test and Test → Prod. Compare between every pair of stages now reads **Same** for every item.

> 📷 _Screenshot: the pipeline with three stages, the Compare indicator between Dev and Test showing the semantic model as Different before step 37._

**Gateway note.** The CSV folder is an on-premises source, so the Service can refresh it only through an on-premises data gateway (Module 10). If you have no gateway, you can still complete every step except the refresh in step 33: the rule is stored and applied, and Compare still works. Alternatively, make the Test rule point at a cloud path you can refresh (OneDrive/SharePoint folder URL) if your model uses the SharePoint folder connector.

> **Offline alternative (no Fabric):** in your repo create `pipeline.md` describing the three workspaces, which items are assigned, and the `DataFolder` rule for Test (`C:\MeridianData\test`). Then simulate the rule: in Desktop, **Home → Transform data → Manage Parameters**, set `DataFolder` to the test folder, **Close & Apply**, and record the `Total Revenue` value as "Test" in `pipeline.md`; set it back and record "Prod". Commit `pipeline.md`.

> ✅ **Checkpoint C:** The pipeline has three stages with a workspace assigned to each. After step 37, Compare shows **Same** for both items between Dev–Test and Test–Prod. The Test stage's semantic model has one parameter rule on `DataFolder`. (Offline: `pipeline.md` is committed and the Test `Total Revenue` value is smaller than Prod's $50,613,219.96.)

## Part D: Shared model, thin report, endorsement and lineage (≈15 min, Fabric)

38. In Desktop open a **new, blank** report (File → New). **Home → Get data → Power BI semantic models** (the connector may be labelled "Power BI semantic models"; it appears in the OneLake catalog / data hub picker). Select the model `Meridian-L2-M11` in **Meridian Analytics (Prod)** and click **Connect**.
39. The status bar shows a live connection; there is no Power Query and no Transform data for this file. Build one page: a card for `Total Revenue`, a card for `Net Revenue`, and a bar chart of `Total Revenue` by `Products[Category]`.
40. **File → Save as**, name it `Meridian Exec (thin)` (pbix is fine for a thin report; it contains no data). **Home → Publish** to **Meridian Analytics (Prod)**.
41. In the Prod workspace, open the **Settings** of the semantic model `Meridian-L2-M11` (More options → Settings). Expand **Endorsement and discovery**. Select **Promoted**, tick **Make discoverable**, and apply.
42. Now select **Certified**. If the option is greyed out, your tenant admin has not enabled certification or has not added you to the authorised group; note that in your README and leave it Promoted. In a trial tenant where you are the admin, enable it under the admin portal's tenant settings for certification, then return and certify.
43. In the Prod workspace header, switch the view from the list to **Lineage** (a *View* control offering List and Lineage). Observe: the data source (folder) on the left, the semantic model in the middle, and two reports on the right: `Meridian-L2-M11` and `Meridian Exec (thin)`.
44. On the semantic model's lineage card, click the **impact analysis** icon. The pane lists both reports and the number of viewers. Note that if you had built the thin report in another workspace it would still appear here.
45. Repeat step 43 in the Dev workspace: lineage shows only the original report, which is why impact analysis must be run on **Prod** before a breaking change.
46. (Pro feature, optional) On `Meridian Exec (thin)`, **More options → View usage metrics report**. Views will be near zero today; note where the report lives.

> 📷 _Screenshot: Prod workspace in Lineage view with the certified badge on the semantic model and two reports downstream._

> **Offline alternative (no Fabric):** in Desktop, build the same page inside `Meridian-L2-M11.pbip` on a new report page named `Exec (thin draft)`. In your README, write the two-sentence policy you would propose for Promoted versus Certified at Meridian and who may certify. Draw the lineage as a text diagram (source → model → reports). Commit.

> ✅ **Checkpoint D:** `Meridian Exec (thin)` is published in Prod with no data of its own; its `Net Revenue` card reads **$47,785,084.45**. The semantic model shows the Promoted (or Certified) badge. Lineage view in Prod shows one model and two reports; impact analysis lists both. (Offline: the `Exec (thin draft)` page and the README policy are committed.)

## Part E: Connect the Dev workspace to Git (≈10 min, Fabric + GitHub or Azure DevOps)

47. Create an empty repository `meridian-analytics-fabric` in GitHub or Azure DevOps (if you did step 24 you can reuse `meridian-analytics` and a new folder inside it).
48. Open **Meridian Analytics (Dev) → Workspace settings → Git integration**. Choose the provider (Azure DevOps or GitHub). For GitHub you first add a connection with a personal access token; follow the dialog.
49. Pick the organisation/account, repository, branch `main`, and a Git folder such as `/workspace-dev`. Click **Connect and sync**.
50. Fabric asks which direction to sync first. Choose to **commit workspace items to Git** (the workspace is the source of truth right now).
51. After the sync, the workspace header shows a **Source control** button with a count of 0 changes. Open the repository in the browser and look at `/workspace-dev/`. You see `Meridian-L2-M11.SemanticModel/` and `Meridian-L2-M11.Report/` with the same `definition/` layout as your local PBIP, plus small `.platform` metadata files.
52. Make a change in the Service: open the semantic model's settings and edit its **Description** (or rename the report page), then return to the workspace. **Source control** now shows 1 change. Open it, enter a message `Describe model in Dev`, and **Commit**.
53. Refresh the repo view in the browser: a new commit appears with the change inside the `.platform` or definition files.

> **Offline alternative (no Fabric):** in your local repo create a folder `workspace-dev/` and copy the two project subfolders into it (excluding `.pbi/`). Commit with the message `Simulate Fabric Git integration layout`. In your README, note that the Fabric commit would produce the same layout plus `.platform` files.

> ✅ **Checkpoint E:** The repository contains a `workspace-dev` folder with `Meridian-L2-M11.SemanticModel/definition/tables/_Measures.tmdl`, and the Source control pane in Dev shows 0 pending changes after your commit.

## Part F: Refresh schedule, failure notification and history (≈10 min, Fabric)

54. In **Meridian Analytics (Prod)**, open the semantic model's **Settings**. Under the data source credentials or gateway section, confirm the folder source is bound to a gateway (Module 10) or shows a credential error you can explain.
55. Expand **Refresh**. Turn on scheduled refresh, set the time zone, and add a refresh time of **06:00** daily. Save.
56. In the same section find the failure notification setting. Tick the option to notify the semantic model owner. If your workspace is on capacity you can also add other contacts; add Sam's address `sam.kowalczyk@meridianoutfitters.example` (it will not deliver anywhere, which is fine for the lab) or your own.
57. Trigger a manual refresh from the workspace item's refresh icon. When it finishes (or fails because no gateway is configured), open **Refresh history** (from Settings or the model's More options). Read the entry: start time, end time, status, and, on failure, the error text. Copy the error text into your README under *Known issues*.
58. In Dev, repeat step 55 but with no schedule (Dev refreshes on demand) and no notifications. Note the difference in your README: Prod is monitored, Dev is not.

> **Offline alternative (no Fabric):** in your README write the refresh plan: schedule (daily 06:00), who is notified on failure (owner + Sam), where history is checked, and the two most likely failure causes from Module 10 (expired credentials, gateway offline). Commit.

> ✅ **Checkpoint F:** Prod's semantic model shows a daily 06:00 schedule and at least one entry in Refresh history. The notification setting lists the owner (and Sam, if allowed). (Offline: the refresh plan is in the README.)

## Wrap-up

- Commit everything on `main` (`git add -A && git commit -m "Lab 11 complete"`) and, if you have a remote, push. Your deliverable is the folder `Meridian-L2-M11.pbip` plus its two subfolders, in a Git repository with at least three commits, and (Fabric) the `Meridian Analytics` pipeline showing Same across stages.
- What you built: a text-based, version-controlled model with a reviewed change on a branch; a Dev/Test/Prod pipeline whose Test stage reads a different data folder through a parameter rule; a certified shared model with a thin report and visible lineage; a workspace committed to Git; monitored refresh.
- What's next: Module 12, the capstone, requires this packaging: PBIP in Git (≥5 commits, cache ignored) and a Dev → Test pipeline with the `DataFolder` rule, or the documented offline alternative; endorsement and a thin report are recommended, not graded.

## Stretch goals

1. **Measure dictionary from TMDL (offline).** Run `python snippets/measure_dictionary.py Meridian-L2-M11.SemanticModel > MEASURES.md` in the project folder and commit it. — *Answer:* a Markdown table with one row per measure including `Total Revenue` (description from Part A) and `Net Revenue`. The row count equals the number of `measure` lines across `definition/tables/*.tmdl` (check with `grep -c "measure '" definition/tables/*.tmdl` in Git Bash). Rerun it after every PR.
2. **Tabular Editor 2 over XMLA (Fabric).** Install Tabular Editor 2 (free). **File → Open → From DB**, server `powerbi://api.powerbi.com/v1.0/myorg/Meridian Analytics (Prod)`, sign in, pick `Meridian-L2-M11`. Open the **Advanced Scripting** tab, paste `snippets/measure_dictionary_tabular_editor.csx`, run. — *Answer:* `MEASURES.md` is written to your Documents folder with the same rows as stretch 1. The XMLA endpoint is read-only unless the capacity admin enables read-write; read-only is enough here. If the connection is refused, the workspace is not on Fabric/Premium/PPU capacity: Pro workspaces on shared capacity have no XMLA endpoint.
3. **List workspaces with PowerShell.** Run `snippets/list_workspaces.ps1` (install `MicrosoftPowerBIMgmt` first as the comment says). — *Answer:* a table of your three `Meridian Analytics (...)` workspaces with `IsOnDedicatedCapacity` = True for the ones on your trial capacity, and the Prod model's last refresh status from Part F.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| *Save as* does not offer Power BI project files | PBIP preview option off, or Desktop not restarted | Options → Preview features → tick the PBIP option, restart Desktop |
| Project fails to open after the TMDL edit, error names `_Measures.tmdl` and a line | Indentation mismatch (tabs vs spaces) or a typo in the property name | Match the indentation of neighbouring lines exactly; property is `description:` lowercase |
| `git status` lists `cache.abf` | `.gitignore` saved as `.gitignore.txt` or in the wrong folder | Rename to `.gitignore` in the repo root; `git rm --cached -r .` then `git add -A` |
| Pipeline: cannot assign the workspace / "requires capacity" | Workspace not on Fabric trial or Premium/PPU | Workspace settings → assign to the trial capacity; start a Fabric trial from your account menu |
| Test report still shows $50,613,219.96 after the rule | Rule applies on deploy; data changes only on refresh, which needs the gateway | Deploy again, refresh the Test model, check Refresh history for a gateway/credential error |
| Thin report: "Power BI semantic models" connector cannot see the model | No Build permission, or model in a workspace you cannot access | You need Build (contributor or above, or Build granted on the model); check the Prod workspace role |
| Certified option greyed out | Tenant setting for certification disabled or you are not in the authorised group | Record as Promoted; ask the Fabric admin (in a trial tenant you may be the admin) |
| Tabular Editor cannot connect | Workspace on Pro shared capacity (no XMLA), or XMLA disabled | Use a Fabric/PPU workspace; capacity admin sets XMLA to read-only or read-write |

## Answer key

All formulas and commands used in this lab, in order:

```tmdl
		description: Revenue = SUM of Sales[LineTotal]. Grand total $50,613,219.96 (2022-01-01 to 2026-10-31).
```

```gitignore
**/.pbi/cache.abf
**/.pbi/localSettings.json
*.pbix
Thumbs.db
.DS_Store
```

```bash
git init
git add -A
git commit -m "Save Meridian-L2-M10 as a Power BI project (PBIP)"
git switch -c feature/net-revenue
# ... add the measure in Desktop and save ...
git diff
git add -A
git commit -m "Add Net Revenue (Total Revenue minus Refund Amount) for Tomas"
git switch main
git merge feature/net-revenue
```

```dax
Net Revenue = [Total Revenue] - [Refund Amount]
```

Deployment rule (Test stage, semantic model): Parameter `DataFolder` = `C:\MeridianData\test`.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Project folder exists; `Total Revenue` tooltip shows description; card = $50,613,219.96 |
| B | 2 commits; diff touches `_Measures.tmdl` (+ report files) only; `Net Revenue` = **$47,785,084.45** (= $50,613,219.96 − $2,828,135.51) |
| C | Pipeline 3 stages; Compare = Same everywhere after final deploy; 1 parameter rule on Test |
| D | Thin report in Prod with `Net Revenue` = $47,785,084.45; model Promoted/Certified; lineage shows 1 model, 2 reports |
| E | Repo folder `workspace-dev/.../_Measures.tmdl` exists; Source control shows 0 changes |
| F | Daily 06:00 schedule; owner notified; ≥1 refresh history entry |
