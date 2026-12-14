# Lab 7: The Meridian governance audit

**Course:** Tableau · Level 3 · Module 07
**Time:** 90 minutes (Parts A–F; every part works without a Tableau Cloud site)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before I renew the Tableau contract I need to know what on our site is used, what is dead, who really needs a Creator licence, and I want a written set of rules so we never have a Default project full of `Book1` again. Give me an audit, a policy, a cleaner project design, a certification checklist, a Dev-to-Prod plan and a standards document."
**You will build:** a `governance/` folder containing a **BI Health** workbook (five KPIs from a site export), a content lifecycle policy with a working stale-content script, a project and permission design, a 12-criterion certification checklist applied to your Module 1 certified source, a Dev → Prod migration plan, and `Meridian-BI-Standards.md`.
**Start from:** `Meridian-L3-M06.twbx` (Part D also uses the published **Meridian Sales (Certified)** from Module 1; see *Rejoining*)
**Save as:** `governance/` folder (listed in the Wrap-up) plus `Meridian-L3-M07.twbx` (the BI Health workbook)

## Before you start

- Files needed: `snippets/sample_ts_events.csv` (321 site events over 180 days, shaped like the Admin Insights **TS Events** source), `snippets/sample_site_content.csv` (40 content items, shaped like **Site Content**), `snippets/stale_content.py`. Python 3 for Part B (no packages needed in dry-run mode; `pip install tableauserverclient` only for a real run).
- Tableau Desktop 2025.x. A Tableau Cloud site where you are a Site Administrator Creator is **optional**: Parts A, C and E say what to do with and without one. The lab is written against the sample files so every checkpoint number is the same for every student; if you use real Admin Insights, record your own numbers next to the sample ones.
- The audit date for everything in this lab is **2026-11-16**. 90 days before is **2026-08-18**; 180 days before is **2026-05-20**; 30 days before is **2026-10-17**. The sample events run from 2026-05-20 to 2026-11-15.
- Concepts from the lecture this lab exercises, in order: Admin Insights data sources and custom admin views, BI Health KPIs, cost and licence hygiene (slides "The Admin Insights project", "Five BI Health KPIs for a BI team", demo "Demo: the BI Health view from the sample export", "Cost and licence hygiene"); the lifecycle policy and `stale_content.py` ("From finding to action: stale_content.py", "The content lifecycle policy"); project and permission redesign ("Project and permission redesign for Meridian"); certification criteria and the data governance checklist ("Certification criteria: twelve gates for a data source", "Data governance checklist for the platform"); Content Migration Tool ("Migration plan Dev → Prod with the Content Migration Tool"); the operating rhythm ("Weekly, monthly, quarterly").
- Create the deliverables folder now: `governance/` next to your workbooks.

### Rejoining if you don't have the previous files

Parts A, B, C, E and F need only the two sample CSVs and the script. Part D applies the certification checklist to the published data source **Meridian Sales (Certified)** from Level 3 Module 1. If you do not have it, use the Level 2 Module 11 source **Meridian Sales (RLS)**, or, with no site, open any workbook connected to `shared-data/data/L1-core/sales_all.csv` related to `stores.csv` and `products.csv` and apply the checklist to that embedded source: the reconciliation numbers are the same (revenue **$50,613,219.96**, 169,502 lines).

---

## Part A: The usage audit and the BI Health dashboard (≈25 min)

*With a real site:* in **Explore → Admin Insights**, open the **Admin Insights Starter** workbook and connect a new Desktop workbook to the published data sources **TS Events** and **Site Content** (Data → New Data Source → Tableau Server). Field names differ slightly from the sample (for example `Event Name`, `Item Name`, `Last Accessed At`); the calculations below are written for the sample columns, so rename as you go. Then follow the same steps.

### A1. Connect

1. Open Tableau Desktop. **Connect → To a File → Text file** → `snippets/sample_ts_events.csv` → **Open**. Rename the data source (click its name at the top left of the Data Source page) to **Site Usage**.
2. In the left pane, under **Files**, drag `sample_site_content.csv` onto the canvas to the right of the events table. In the relationship dialog relate them on **ContentName = ContentName**. Keep the default performance options (cardinality Many to One, referential integrity Some records match: the three deleted items in the events file have no row in Site Content).
3. Click the data grid and check the row counts: **sample_ts_events.csv** = **321 rows**; click the Site Content table: **40 rows**.
4. Rename these fields in the Data pane (right-click → Rename) so the calculations read naturally: `EventTime` → **Event Time**, `UserName` → **User Name**, `SiteRole` → **Site Role**, `EventType` → **Event Type**, `ContentName` → **Content Name**, `DurationSec` → **Duration Sec**, `ContentType` → **Content Type**, `LastViewed` → **Last Viewed**, `SizeMB` → **Size MB**, `ExtractRefreshStatus` → **Extract Refresh Status**, `ContentID` → **Content ID**. Confirm **Event Time** is Date & Time and **Last Viewed** is Date (click the data-type icon to change).

> 📷 _Screenshot: the Data Source page with sample_ts_events.csv related to sample_site_content.csv on ContentName and 321 rows in the grid._

### A2. Most-viewed content

5. New sheet, name it **Most viewed 90d**. **Analysis → Create Calculated Field** → **Views 90d**:
   ```text
   SUM(IIF([Event Type] = "view" AND [Event Time] >= #2026-08-18#, 1, 0))
   ```
6. Drag **Content Name** to Rows and **Views 90d** to Columns. Sort descending (toolbar sort button). Add **Project** to Color.
7. Read the top five: **Meridian Executive 40**, Store Operations 26, Product Performance 18, E-commerce Funnel 15, Finance Margin 12. Show the column grand total (**Analysis → Totals → Show Column Grand Totals**): **192** view events in the last 90 days (279 over the full 180 days).

### A3. Content with no access in 90 days

8. New sheet **No access 90d**. Create **Days Since View**:
   ```text
   DATEDIFF('day', [Last Viewed], #2026-11-16#)
   ```
   and **No Access 90d**:
   ```text
   ISNULL([Last Viewed]) OR [Last Viewed] < #2026-08-18#
   ```
9. Drag **Content Type**, **Project**, **Content Name**, **Owner** and **Last Viewed** (exact date: right-click the pill → Exact Date, Discrete) to Rows, **Days Since View** to Text. Drag **No Access 90d** to Filters → tick **True**.
10. Count the rows: **12** items (10 workbooks, 2 data sources). Note which projects they sit in: Default 6, Archive 3, Dev 2, Prod 1 (**Customer Segments**, last viewed 2026-07-24, owner chen.wei).
11. Duplicate the sheet (right-click the tab → Duplicate), name it **Stale 180d**, create **Is Stale**:
    ```text
    ISNULL([Last Viewed]) OR [Last Viewed] < #2026-05-20#
    ```
    and swap it in for the filter. **7** items remain: Book1, Book2, Regional Copy, Old Sales Extract (Default) and FY2024 Review, Legacy Store KPI, Holiday 2023 (Archive). The oldest is Holiday 2023 at **992** days.

### A4. Creator licences without a publish

12. New sheet **Creators no publish**. Create **Is Creator**:
    ```text
    CONTAINS([Site Role], "Creator")
    ```
    and **Has Published**:
    ```text
    { FIXED [User Name] : MAX(IIF([Event Type] = "publish", 1, 0)) } = 1
    ```
13. Drag **User Name** and **Site Role** to Rows. Filters: **Is Creator** = True, **Has Published** = False. Add **Views 90d** to Text so Sam sees that these people do use the site.
14. Three users remain: **chen.wei** (Creator, 0 publishes, has left the company), **lena.okafor** (Creator, 0 publishes, 10 views in 90 days) and **tomas.reyes** (Creator, 0 publishes, 10 views). There are **8** Creator-type users on the sample site (7 Creators plus Sam as Site Administrator Creator), so 3 of 8 are downgrade candidates. Write in the sheet caption why only one of them is an automatic downgrade (answer key).

### A5. Largest extracts and failed refreshes

15. New sheet **Largest extracts**. **Content Name** on Rows, **Size MB** on Columns, filter **Content Type** = Data Source, sort descending. Top five: **Web Sessions 1,840.3 MB**, Inventory Snapshots 612.0, Meridian Sales (Certified) 412.5, Meridian Sales (RLS) 398.7, Old Sales Extract 388.0. Grand total of data sources: **4,013.8 MB** (all 40 items: 4,572.7 MB). Two retired copies, Old Sales Extract and Sales Scratch Extract, account for 539.2 MB.
16. New sheet **Failed refreshes**. **Content Name**, **Project**, **Owner** on Rows; filter **Extract Refresh Status** = Failed. Three rows: **Targets** (Prod, marcus.oyelaran), **Exchange Rates** (Finance, lena.okafor), **Old Sales Extract** (Default, chen.wei). Targets feeds Target Attainment in Prod, so it is the one to fix today.

> ✅ **Checkpoint A1:** Most viewed = **Meridian Executive, 40** views in 90 days; 192 view events in 90 days. No access in 90 days = **12** items; stale at 180 days = **7**. Creators without a publish = **3** of 8 (chen.wei, lena.okafor, tomas.reyes). Largest extract = **Web Sessions, 1,840.3 MB**. Failed refreshes = **3**. Method: filters and counts as written; dates relative to 2026-11-16.

### A6. The BI Health dashboard

17. Create the five KPI measures (Analysis → Create Calculated Field):
    **Active Users 30d**
    ```text
    COUNTD(IIF([Event Type] = "view" AND [Event Time] >= #2026-10-17#, [User Name], NULL))
    ```
    **View Rate 90d** (share of workbooks viewed in the last 90 days)
    ```text
    COUNTD(IIF([Event Type] = "view" AND [Event Time] >= #2026-08-18#
               AND [Content Type] = "Workbook", [Content Name], NULL))
    / COUNTD(IIF([Content Type] = "Workbook", [Content ID], NULL))
    ```
    **Extract Success Rate**
    ```text
    SUM(IIF([Extract Refresh Status] = "Success", 1, 0))
    / SUM(IIF([Extract Refresh Status] = "Success" OR [Extract Refresh Status] = "Failed", 1, 0))
    ```
    **Slow View %** (view events slower than 10 seconds)
    ```text
    SUM(IIF([Event Type] = "view" AND [Duration Sec] > 10, 1, 0))
    / SUM(IIF([Event Type] = "view", 1, 0))
    ```
    **Stale Content %**
    ```text
    SUM(IIF([Is Stale], 1, 0)) / COUNTD([Content ID])
    ```
18. **Extract Success Rate** and **Stale Content %** count content items, so they must be computed over Site Content rows only, not over events (an item with 40 view events would be counted 40 times). Build those two sheets with **Content ID** on Detail and **Content Type** (any Site Content field) in the view so that Tableau queries the Site Content table alone, or, simpler, build them from a second connection to `sample_site_content.csv` on its own (**Data → New Data Source**). The expected values below assume Site Content alone.
19. Build five sheets named after the KPIs, each a single number with Text formatting (Module 3's KPI tile: value large, label small, no gridlines). Expected: **Active Users 30d = 20** (of 24 users), **View Rate 90d = 63.0%** (17 of 27 workbooks), **Extract Success Rate = 76.9%** (10 of 13 scheduled), **Slow View % = 10.0%** (28 of 279), **Stale Content % = 17.5%** (7 of 40).
20. New dashboard **BI Health**, 1,200 × 800. Top row: the five KPI tiles in a horizontal container. Second row: **Most viewed 90d** and **Failed refreshes**. Bottom row: **Stale 180d** and **Creators no publish**. Add a text object with the audit date and the data source (sample export or Admin Insights). Apply the Module 3 design-system colours: KPIs that miss target (view rate, extract success, slow views, stale) in the warning colour, active users in the neutral colour.
21. Add a sheet **Slowest content**: **Content Name** on Rows, AVG(**Duration Sec**) on Columns, filter **Event Type** = view, sort descending. **Inventory Aging** averages **16.5 s** over 14 views and produces 13 of the 28 slow events; Web Sessions Daily (14.5 s) and Regional Scorecard (10.2 s) follow. This is the Module 3 performance budget applied to the whole site.
22. Save as `Meridian-L3-M07.twbx` and, with a site, publish the workbook to **Admin Insights** (or your Sandbox project) with the **View** template for a **Meridian Stewards** group. Export the dashboard as PDF to `governance/BI-Health-2026-11-16.pdf`.

> 📷 _Screenshot: the BI Health dashboard with five KPI tiles reading 20, 63.0%, 76.9%, 10.0%, 17.5% and the four detail sheets below._

> ✅ **Checkpoint A2:** Active Users 30d **20**; View Rate 90d **63.0%**; Extract Success Rate **76.9%**; Slow View % **10.0%**; Stale Content % **17.5%**. Slowest content: Inventory Aging **16.5 s** average. Method: the five formulas above over the sample files, audit date 2026-11-16.

## Part B: The content lifecycle policy and the stale-content script (≈15 min)

23. Create `governance/content-lifecycle-policy.md`. Use the lecture's lifecycle table as the skeleton and write Meridian's rules in full sentences. The policy must contain:
    - **Stale rule:** an item with no views in **180 days** is tagged `stale` by the monthly script run; the owner is notified the same day and has **30 days** to reply with a reason to keep it (reply = remove the tag and add a note to the description).
    - **Archive rule:** unanswered stale items are moved to the **Archive** project (locked; administrators have View only), any extract refresh schedule or subscription is removed, and the item is deleted after **90 days** in Archive. Deletion is permanent and takes revision history with it, so the policy states who may delete (platform owner only) and that the monthly review minutes record each deletion.
    - **Exemptions:** certified data sources and anything tagged `regulatory` are never auto-archived; they are reviewed by the steward instead.
    - **Owner-change procedure:** when a user is deactivated (SCIM or manual), within 5 working days the platform owner (a) lists their content (Site Content filtered by owner, or `server.workbooks.get()` filtered by owner), (b) reassigns each item with **Change Owner** to the steward of its domain (Finance → Lena, Merchandising → Tomás, Sales/E-commerce → Priya, Platform → Sam), (c) re-tests any subscription, alert or embedded credential that ran as the old owner, (d) applies the stale rule to the reassigned items, (e) releases the licence. Include the sample-site case: Chen Wei's four items (Regional Scorecard and Customer Segments in Prod, Regional Copy and Old Sales Extract in Default).
    - **Revision history:** stays on (site setting, default 25 revisions); authors are told that **Restore** exists so they stop keeping `_v2` copies.
    - **Tagging standard:** `stale`, `archive-<yyyy-mm>`, domain tags (`sales`, `finance`, `merchandising`, `ecommerce`, `operations`, `platform`), `regulatory`.
24. Open a terminal **in the module folder** (`tableau/level-3/module-07-governance-administration/`) and run the script in dry-run mode on the sample export:
    ```bash
    python3 -I snippets/stale_content.py --dry-run
    ```
    Read the table. It lists **4** items (Book1, Book2, Old Sales Extract, Regional Copy; **412.4 MB**) and three owners to notify. Archive is excluded by default, which is why the three Archive items from A3 are not listed: they are already where the policy puts them.
25. Run it again including Archive, and once more with the 90-day threshold to see how the policy's number would change:
    ```bash
    python3 -I snippets/stale_content.py --dry-run --exclude-project None
    python3 -I snippets/stale_content.py --dry-run --exclude-project None --days 90
    ```
    Expected: **7** items (484.8 MB), then **12** items.
26. Open `snippets/stale_content.py` and read `find_stale()` (the rule) and `tag_on_site()` (the tableauserverclient calls). Note the two things the docstring is honest about: the REST API does not expose a last-viewed date, so on a real site the script reads an Admin Insights export or treats the REST result as candidates; and nothing is tagged until you drop `--dry-run` and add `--server`. **With a site and Advanced Management or a PAT:** export Site Content from Admin Insights to CSV, run with `--csv your_export.csv --dry-run`, review, then run for real against a test project only.
27. Paste the dry-run output into the policy document under *Audit 2026-11-16* and add the three owner notices as a short email template.

> ✅ **Checkpoint B:** `python3 -I snippets/stale_content.py --dry-run` prints **4 stale items, 412.4 MB** and `would add tag 'stale' to 4 items`; with `--exclude-project None` it prints **7 stale items, 484.8 MB**; with `--days 90` as well, **12**. Method: `LastViewed` earlier than 2026-05-20 (or 2026-08-18), Archive excluded by default.

## Part C: Project and permission redesign (≈15 min)

*Without a site:* produce the table and the test plan; they are the deliverable. *With a site:* build it under your existing **Meridian Analytics** project from Level 2 (Dev and Prod can stay until the migration in Part E).

28. Create `governance/project-permissions.md` with this hierarchy and justify each choice in one sentence:
    ```text
    Meridian Analytics                (project leaders: Sam, Priya, Lena, Tomás)
    ├── Certified                     (Locked, including nested)
    │   ├── Sales
    │   ├── Finance
    │   ├── Merchandising
    │   ├── E-commerce
    │   └── Operations
    ├── Sandbox                       (Customizable at top; each domain sub-project Locked)
    │   ├── Sales · Finance · Merchandising · E-commerce · Operations
    ├── Archive                       (Locked; administrators View only)
    └── Design System                 (Locked; the Module 3 library workbook: Analysts View, Stewards Administer)
    Default                           (publishing restricted to administrators)
    ```
29. Document the group templates as a table (this is the deliverable Sam reviews):

    | Project | Permissions mode | Meridian Viewers | Meridian Analysts | Meridian Stewards | All Users |
    |---|---|---|---|---|---|
    | Meridian Analytics (top) | Customizable | View (Projects only) | View (Projects only) | View (Projects only) | no rule |
    | Certified (+ sub-projects) | Locked (nested) | View (Workbooks, Data Sources, Flows) | View | Administer (Workbooks, Data Sources, Flows); Publish (Projects) | no rule |
    | Sandbox / <domain> | Locked per domain | View | Publish (Projects, Workbooks, Data Sources, Flows) | Administer | no rule |
    | Archive | Locked | none | none | View | no rule |
    | Default | Customizable | none | none | none | no rule (admins only publish) |

    Add the group definitions: **Meridian Viewers** (synced from the IdP group `BI-Viewers`; minimum site role Viewer), **Meridian Analysts** (`BI-Analysts`; minimum site role Explorer (can publish)), **Meridian Stewards** (Priya, Lena, Tomás, Sam; Creator). Rule: no permission rule ever names an individual user.
30. Write a test plan with one user per group and the expected answer from the **effective permissions** lookup: Catherine King (Viewers) on a Certified workbook → View, Filter, Download Summary Data, no Web Edit, no Download Full Data; Jordan Lee (Analysts) on Sandbox/Sales → Publish, Overwrite, Move; Jordan Lee on Certified/Sales → View only; Lena Okafor (Stewards) on Certified/Finance → Set Permissions, Change Owner, Move, Certify (via project leader); anyone on Archive → nothing unless administrator.
31. **With a site:** **Explore → Meridian Analytics → New → Project** for **Certified**, **Sandbox**, **Archive**; inside Certified and Sandbox, create the five domain sub-projects. On **Certified** → **… → Permissions**, change the asset permissions setting from **Customizable** to **Locked** and tick the nested option; add the three group rules from the table. Repeat for **Archive** (Locked, Stewards View only). On each **Sandbox/<domain>** sub-project set Locked and the Analysts Publish rule. Create the **Meridian Stewards** group (**Groups → Add Group**) and add yourself. Add the stewards as **project leaders** on **Meridian Analytics**. Finally, on **Default** → Permissions, remove any rule that grants Publish to All Users.
32. **With a site:** verify with the effective-permissions lookup for `catherine.king` on a Certified item and for yourself on Sandbox/Sales, and paste the results into the document.

> ✅ **Checkpoint C:** The table has 5 project rows × 4 group columns, Certified and Archive are **Locked**, Analysts have **Publish** only under Sandbox, Stewards have **Administer** on Certified, and the All Users column is empty everywhere. With a site: Explore shows **Meridian Analytics → Certified (5 sub-projects), Sandbox (5), Archive**; Certified's permissions dialog reads **Locked**. Method: read the dialogs.

## Part D: The certification checklist (≈10 min)

33. Create `governance/certification-checklist.md` with at least these **12 criteria**, each with *How to check* and *Pass/Fail* columns:

    | # | Criterion | How to check |
    |---|---|---|
    | 1 | Named owner in a steward group | Data source page header; owner in Meridian Stewards |
    | 2 | Description states purpose, grain, date range, refresh cadence, contact | Data source page → description |
    | 3 | Lineage to source systems visible (Catalog) or documented in the description | Lineage tab / description |
    | 4 | 30 days of successful extract refreshes | Extract Refreshes tab history; Admin Insights Site Content |
    | 5 | Performance budget met: reference view ≤ 5 s | Performance Recording in Desktop or Viz Load Times |
    | 6 | Row-level security or data policy tested as ≥ 2 users | Filter as User: Catherine = West **9,223,765.26**; Marcus = **50,613,219.96** |
    | 7 | Name follows the standard (`Meridian <Subject> (Certified)`) | Standards doc |
    | 8 | No open data quality warnings | Data source page |
    | 9 | Every exposed field has a comment; technical fields hidden; folders used | Desktop Data pane → hover fields |
    | 10 | No duplicate of an existing certified source | Search the site for the subject; compare connections |
    | 11 | Workbook Optimizer pass on the reference workbook with no high-priority findings | Desktop → Server → Run Optimizer (or on publish) |
    | 12 | Review date set (6 months) and recorded in the description | Description, standards doc register |
    | 13 | Totals reconcile to reference numbers | Revenue **$50,613,219.96**; 2025 **$11,815,659.61**; 169,502 lines |
    | 14 | Credentials embedded (not personal) and refresh owner is a service or steward account | Connections tab |

34. Apply it to **Meridian Sales (Certified)** from Module 1 (or the rejoining source). Open the data source in Desktop, hover five fields to confirm comments, build a one-sheet reconciliation: SUM(Line Total) = **$50,613,219.96**, Year 2025 = **$11,815,659.61**, COUNT of lines = **169,502**. With a site, open the data source page and read owner, description, refresh history and warnings; run **Filter as User** for Catherine King and Marcus Oyelaran if the source carries RLS (Module 1 virtual connection or the Level 2 RLS source).
35. Record a Pass/Fail per row. On the Module 1 source as built, criteria 1, 2, 7, 9, 13 pass by construction; 4 and 5 depend on your site; 6 passes only for the RLS/data-policy variant; 12 is almost certainly **Fail** because nobody set a review date: set one now (`Review by 2027-05-16`) in the description and record the change.
36. Add a **certification register** table at the end: source, owner, certified on, review by, last checklist result. One row for Meridian Sales (Certified).

> ✅ **Checkpoint D:** The checklist has ≥ 12 criteria with a How-to-check column; the reconciliation sheet reads **$50,613,219.96** total, **$11,815,659.61** for 2025 and **169,502** lines (REFERENCE_NUMBERS grand totals and revenue by year); the register has one row with a review date six months out.

## Part E: Migration plan Dev → Prod (≈10 min)

37. Create `governance/migration-plan.md`. Context: the Level 2 **Dev** project (Meridian Executive workbook + Meridian Sales (RLS)) becomes **Sandbox/Sales**, and promoted content goes to **Certified/Sales**. Write the plan in the Content Migration Tool's own structure:
    1. **Plan:** name `Sandbox-Sales to Certified-Sales`; source site = destination site (same site, different projects) or Dev site → Prod site on Server; save the plan file (`.tcmx`) in `governance/`.
    2. **Selection:** workbook **Meridian Executive**; data sources it depends on; exclude anything tagged `scratch` or `stale`.
    3. **Mappings:** project `Meridian Analytics/Dev` → `Meridian Analytics/Certified/Sales`; data source `Meridian Sales (RLS)` (Dev) → `Meridian Sales (Certified)`; owner `<analyst>` → `priya.natarajan` (steward).
    4. **Transformations:** workbook rename to `Meridian Executive` (drop any `_v2`); add tags `sales`, `certified`; apply destination project permissions (inherit Locked rules); embed credentials; set **Show sheets as tabs**.
    5. **Options:** overwrite newer content = off (fail if the destination is newer); copy revision history = off; run log saved to `governance/migration-logs/`.
    6. **Verification:** open the destination workbook, confirm it points at the certified source (Data Sources tab), SUM(Line Total) = **$50,613,219.96**, RLS still filters (Filter as User Catherine = 9,223,765.26), subscriptions re-created by the owner.
    7. **Schedule:** weekly on Friday 17:00 via the CMT console runner once the promotion queue is stable; otherwise on demand after each monthly review.
38. Add the **manual alternative** for sites without Advanced Management, as a numbered procedure plus this `tableauserverclient` sketch (read it; running it needs a site and a PAT):
    ```python
    import tableauserverclient as TSC
    auth = TSC.PersonalAccessTokenAuth(NAME, SECRET, site_id=SITE)
    server = TSC.Server(URL, use_server_version=True)
    with server.auth.sign_in(auth):
        projects = {p.name: p for p in TSC.Pager(server.projects)}
        wb = next(w for w in TSC.Pager(server.workbooks)
                  if w.name == "Meridian Executive" and
                  w.project_id == projects["Dev"].id)
        path = server.workbooks.download(wb.id, filepath="governance/tmp")
        # repoint the connection in Desktop (Replace Data Source) or edit the XML
        new = TSC.WorkbookItem(project_id=projects["Sales"].id,
                               name="Meridian Executive", show_tabs=True)
        new = server.workbooks.publish(new, path, mode="Overwrite")
        new.owner_id = next(u.id for u in TSC.Pager(server.users)
                            if u.name.startswith("priya.natarajan"))
        server.workbooks.update(new)
    ```
    State the difference honestly: the manual path has no mappings or transformations, so the data-source repoint is done in Desktop (**Data → Replace Data Source**) or by editing the `.twb` XML before publishing, and permissions come from the destination project because it is Locked.
39. Close with a rollback line: the previous version of the destination workbook is in **Revision History → Restore**; the source project keeps its copy until the next archive run.

> ✅ **Checkpoint E:** The plan names the project mapping (`Dev` → `Certified/Sales`), the data source mapping (`Meridian Sales (RLS)` → `Meridian Sales (Certified)`), the owner mapping, at least three transformations, the verification total **$50,613,219.96**, and the manual alternative. Method: read your own document against this list.

## Part F: Meridian-BI-Standards.md (≈15 min)

40. Create `governance/Meridian-BI-Standards.md` with these sections. Write each as rules a new analyst can follow on day one, not as prose about why; the answer key has a model skeleton.
    1. **Scope and owners:** who maintains this document (platform owner + stewards), review cadence (quarterly), where it lives (Certified/Operations, as a workbook description link and in the repo).
    2. **Naming:** data sources `Meridian <Subject> (Certified)` or `Meridian <Subject> (Sandbox)`; workbooks `<Domain> – <Purpose>` (e.g. `Sales – Executive Overview`); sheets in Title Case naming the question; calculated fields noun phrases with no abbreviations, helper calcs prefixed `_`; parameters prefixed `p.`; sets prefixed `s.`; tags from the Part B list; no `Book1`, `Sheet 1`, `Copy of`, `_v2`, `final`.
    3. **Projects and promotion:** the Part C tree; everything starts in Sandbox; promotion by a steward after the Part D checklist; Default is not a destination.
    4. **Colours and design system:** reference the Module 3 design-system workbook (palette tokens, type scale, KPI tile, header/footer components); Meridian category colours fixed across all dashboards; sequential and diverging palettes named; accessible mode and minimum contrast from the Module 3 checklist; dashboard sizes (1,200 × 800 desktop, device layouts for phone).
    5. **Calculation conventions:** LOD before table calc where either works; comments (`//`) on every calc longer than one line; date logic uses the Dates table; fiscal year rule (starts 1 October); currency via the exchange-rate pattern from Module 4; no hard-coded dates except in audit sheets with the date in the sheet name; reference numbers for reconciliation (revenue **$50,613,219.96**, 2025 **$11,815,659.61**).
    6. **Documentation:** description template for data sources (purpose, grain, date range, refresh, owner, RLS, review date); field comments mandatory in Certified; a *How to read this dashboard* text object on executive dashboards; data quality warnings for every known issue.
    7. **Security:** RLS or data policy on all regional/customer data; entitlement table owned by HR/Finance; embedded credentials via a service account; no personal data beyond need; Filter as User test recorded on certification.
    8. **Review process:** the Part D checklist; who reviews (steward of the domain, never the author); turnaround (5 working days); what a review comment looks like; appeal to the platform owner.
    9. **Lifecycle:** one paragraph pointing to `content-lifecycle-policy.md` with the 180 / 30 / 90 clock.
    10. **Operating rhythm:** the weekly / monthly / quarterly / annual table from the lecture, each row with an owner and the artefact it produces (BI Health PDF, stale list, licence review sheet, standards revision).
    11. **KPIs and targets:** the five BI Health KPIs with Meridian's targets (≥ 80% active, ≥ 75% view rate, ≥ 98% refresh success, ≤ 5% slow views, ≤ 10% stale) and the current sample values.
41. Add a one-page **summary table** at the top (rule → where enforced → who checks) so Sam can skim it.

> ✅ **Checkpoint F:** The document has all 11 sections, the naming section bans the five anti-patterns, the colour section references the Module 3 design-system workbook by name, and the operating-rhythm table has four rows with owners. Method: section headings count.

## Wrap-up

- Your `governance/` folder contains: `BI-Health-2026-11-16.pdf` (and `Meridian-L3-M07.twbx`), `content-lifecycle-policy.md`, `project-permissions.md`, `certification-checklist.md`, `migration-plan.md`, `Meridian-BI-Standards.md`.
- What you built: a usage audit with five KPIs from Admin-Insights-shaped data; a lifecycle policy backed by a script that already runs; a permission design on groups and locked projects; certification criteria applied to a real source; a repeatable promotion plan; and the standards document that ties the whole Level 3 course together.
- What's next: Module 8 (TabPy) consumes the certified source; the Module 10 capstone requires this folder as the **governance pack** and scores the policy, the permission table and the standards document.

## Stretch goals

1. **Top viewers and downloaders.** From the events, who are the three most active viewers in 90 days, and how many downloads happened in the window? — *Answer:* dana.whitfield 15, marcus.oyelaran 14, priya.natarajan 12 view events; **10** downloads in the last 90 days (12 over 180 days), 14 publishes in 90 days (27 over 180). Dana downloading the executive workbook is a sign she wants a subscription, which costs nothing and leaks nothing.
2. **Where the storage goes.** SUM(Size MB) by project. — *Answer:* Prod 3,754.9 MB, Default 565.4, Dev 154.6, Archive 72.4, Finance 25.4. Default holds 12% of the site's storage in content nobody opens: the two retired sales extracts.
3. **Licence cost scenario.** Assume a Creator seat costs 5 units a month, Explorer 2.5 and Viewer 1. What does the sample site cost today, and after the Part A downgrades (Chen Wei removed, Lena and Tomás kept as stewards)? — *Answer:* today 8 × 5 + 3 × 2.5 + 13 × 1 = **60.5** units; after removing Chen Wei: **55.5** units, 8.3% less, with no change for anyone still working. If Lena and Tomás were moved to Explorer as well, 50.5 units, but they need Desktop for certification reviews, which is why the policy makes the downgrade a conversation.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Views 90d shows 0 for everything | `Event Time` is a string, or the date literal is in the wrong format | Change the data type to Date & Time; literals are `#2026-08-18#` |
| Stale Content % reads 1.7% or another tiny number | The calc ran over event rows (each item counted once per event) | Build the sheet from Site Content fields only, or from a second connection to `sample_site_content.csv` |
| View Rate 90d is not 63.0% | Deleted items (Book3, Sheet test, Old Returns Copy) counted in the numerator, or Content ID not used in the denominator | Numerator must also test `[Content Type] = "Workbook"`, which is NULL for events with no Site Content row |
| `Has Published` filter removes everyone | FIXED LOD written on the related table without the IIF, or filtered to True instead of False | Copy the formula exactly; filter **False** |
| `python3: can't open file 'snippets/stale_content.py'` | Terminal is not in the module folder | `cd tableau/level-3/module-07-governance-administration` first |
| Script prints 7 items, not 4 | You passed `--exclude-project None` (or a different `--as-of`) | Default run excludes Archive; both numbers are in the answer key |
| `ModuleNotFoundError: tableauserverclient` | You ran without `--dry-run` or with `--server` | Dry run needs nothing; `pip install tableauserverclient` for a real run |
| Certify option missing on the data source page | Not a project leader or site administrator | Add yourself as project leader of Meridian Analytics (Part C step 31) |

## Answer key

All calculated fields used in this lab, in order:

```text
-- A2 Views 90d
SUM(IIF([Event Type] = "view" AND [Event Time] >= #2026-08-18#, 1, 0))

-- A3 Days Since View
DATEDIFF('day', [Last Viewed], #2026-11-16#)

-- A3 No Access 90d
ISNULL([Last Viewed]) OR [Last Viewed] < #2026-08-18#

-- A3 Is Stale
ISNULL([Last Viewed]) OR [Last Viewed] < #2026-05-20#

-- A4 Is Creator
CONTAINS([Site Role], "Creator")

-- A4 Has Published
{ FIXED [User Name] : MAX(IIF([Event Type] = "publish", 1, 0)) } = 1

-- A6 Active Users 30d
COUNTD(IIF([Event Type] = "view" AND [Event Time] >= #2026-10-17#, [User Name], NULL))

-- A6 View Rate 90d
COUNTD(IIF([Event Type] = "view" AND [Event Time] >= #2026-08-18#
           AND [Content Type] = "Workbook", [Content Name], NULL))
/ COUNTD(IIF([Content Type] = "Workbook", [Content ID], NULL))

-- A6 Extract Success Rate (Site Content rows only)
SUM(IIF([Extract Refresh Status] = "Success", 1, 0))
/ SUM(IIF([Extract Refresh Status] = "Success" OR [Extract Refresh Status] = "Failed", 1, 0))

-- A6 Slow View %
SUM(IIF([Event Type] = "view" AND [Duration Sec] > 10, 1, 0))
/ SUM(IIF([Event Type] = "view", 1, 0))

-- A6 Stale Content % (Site Content rows only)
SUM(IIF([Is Stale], 1, 0)) / COUNTD([Content ID])
```

A4 caption, model answer: Chen Wei has left, so his seat is released by the owner-change procedure, not by a downgrade decision. Lena Okafor and Tomás Reyes are the Finance and Merchandising stewards; they review certification candidates in Desktop and need Creator, so the policy keeps them and records why. The rule is "every Creator without a publish is a conversation", not "is downgraded".

Part F model skeleton (headings and one example rule each): 1 Scope: "Owned by the platform owner; reviewed quarterly in the governance meeting." 2 Naming: "`Meridian Sales (Certified)`; `Sales – Executive Overview`; helper calcs `_Days Since View`; banned: Book1, Sheet 1, Copy of, _v2, final." 3 Projects: "Publish to Sandbox/<domain>; a steward moves it." 4 Design: "Use `Meridian Design System.twbx` palette tokens; category colours never change." 5 Calcs: "Comment every multi-line calc; fiscal year starts 1 October; reconcile to $50,613,219.96." 6 Documentation: "Description template: purpose · grain · range · refresh · owner · RLS · review by." 7 Security: "Regional data: RLS or data policy; tested as two users on certification." 8 Review: "Domain steward, five working days, comments in the data source description." 9 Lifecycle: "180 / 30 / 90; see content-lifecycle-policy.md." 10 Rhythm: "Weekly Sam; monthly team (BI Health PDF); quarterly stewards + Dana; annual strategy." 11 KPIs: "≥ 80% active · ≥ 75% view rate · ≥ 98% refresh · ≤ 5% slow · ≤ 10% stale."

Checkpoint values (all from `snippets/sample_ts_events.csv` and `snippets/sample_site_content.csv`, audit date 2026-11-16; computed with pandas by the module author and reproduced by `stale_content.py`):

| Checkpoint | Expected |
|---|---|
| A1 | Most viewed Meridian Executive **40** (90 days; 56 over 180); 192 view events in 90 days of 279; no access 90 days **12** (10 workbooks, 2 data sources); stale 180 days **7** (Default 4, Archive 3); Creators without a publish **3 of 8** (chen.wei, lena.okafor, tomas.reyes); largest extract Web Sessions **1,840.3 MB** (data sources total 4,013.8 MB); failed refreshes **3** (Targets, Exchange Rates, Old Sales Extract) |
| A2 | Active Users 30d **20** of 24; View Rate 90d **63.0%** (17/27); Extract Success Rate **76.9%** (10/13); Slow View % **10.0%** (28/279); Stale Content % **17.5%** (7/40); Inventory Aging avg **16.5 s** (13 of the 28 slow views) |
| B | Dry run: **4 items, 412.4 MB**, owners chen.wei (2), luis.brown, theo.baptiste; with Archive: **7 items, 484.8 MB**; with `--days 90` too: **12** |
| C | 5 project rows × 4 group columns; Certified and Archive Locked; Analysts Publish on Sandbox only; Stewards Administer on Certified; All Users empty |
| D | ≥ 12 criteria; reconciliation **$50,613,219.96** · 2025 **$11,815,659.61** · **169,502** lines; one register row with review date 2027-05-16 |
| E | Mappings Dev → Certified/Sales, RLS source → Certified source, owner → steward; ≥ 3 transformations; verification total $50,613,219.96; manual alternative present |
| F | 11 sections; 5 banned name patterns; design-system workbook referenced; 4-row rhythm table |
| Stretch 1 | dana.whitfield 15 · marcus.oyelaran 14 · priya.natarajan 12; downloads 90d **10**; publishes 90d 14 |
| Stretch 2 | Prod 3,754.9 · Default 565.4 · Dev 154.6 · Archive 72.4 · Finance 25.4 MB |
| Stretch 3 | 60.5 units today; 55.5 after removing Chen Wei; 50.5 if the two stewards were also downgraded |
