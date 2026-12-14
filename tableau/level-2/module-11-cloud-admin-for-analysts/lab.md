# Lab 11: Meridian Analytics on Tableau Cloud

**Course:** Tableau · Level 2 · Module 11
**Time:** 80–90 minutes (Parts A–F; Part F is the Desktop / Tableau Public path and takes 10 minutes on its own)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Set up a proper Dev/Prod structure for the analytics team, publish one trusted Sales data source that shows each regional manager only their own region, and make it so Marcus's dashboards stay fresh and documented without you babysitting them."
**You will build:** a `Meridian Analytics` project tree with groups and templates, a published data source **Meridian Sales (RLS)** secured by an entitlement-table data source filter and tested as each regional manager, the published workbook with a subscription and an alert, certification and documentation on the data source, a quick usage review, and a parameter-driven simulation of the same security logic for Desktop/Public.
**Start from:** `Meridian-L2-M10.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M11.twbx` plus the published data source **Meridian Sales (RLS)**

## Before you start

- Files needed: `Meridian-L2-M10.twbx`; `shared-data/data/L2-analyst/security_region_access.csv`; `snippets/formulas.txt` (every formula in this lab); `snippets/sample_admin_insights.csv` (Part E fallback).
- A **Tableau Cloud site** where you are a Site Administrator Creator: a Tableau Cloud trial, a developer site, or a student site your instructor created. Tableau Server 2025.x works too; differences are marked **Server:**.
- Tableau Desktop 2025.x (Creator trial is fine). Parts A–E need Desktop *and* the site. Part F needs only Desktop or Tableau Public.
- Concepts from the lecture this lab exercises, in order: projects, locked permissions, site roles, templates and groups (slides "Tableau Cloud and Server, top to bottom", "Projects: the unit of governance", "Locked vs customizable permissions", "Site roles: the ceiling on what a user can ever do", "Permission templates and the capabilities behind them", "Groups: assign to groups, not users"); publishing data sources, credentials, refresh and Bridge ("Embedded vs prompted credentials", "Publishing a data source and scheduling its refresh", "Tableau Bridge: when Tableau Cloud cannot reach your data", demo "Publish Meridian Sales and look at the schedule options"); row-level security, the entitlement calculation, the All rows and Filter as User ("Four ways to filter rows by user", "Manual user filter vs entitlement table", "The entitlement calculation", "Making the All rows work: join design", "Where RLS is enforced, and how to test it", demo "Testing as Catherine, Luis and Marcus"); subscriptions, alerts, custom views ("Subscriptions, alerts, custom views, comments, Pulse"); certification, lineage, quality warnings, impact analysis ("Certification, lineage and quality warnings", "Impact analysis before you rename a field"); Admin Insights and lifecycle ("Admin Insights: usage data for the site", "Content lifecycle: keep, fix, or retire").
- **No Cloud site?** Do Part F, read Parts A–E, and answer the checkpoint questions from the lecture notes. **Tableau Public users:** Public has no projects, permissions, users, published data sources, refresh schedules, subscriptions, alerts, certification or lineage. Each part below starts with an *Offline alternative* line that tells you what to do instead.

### Site preparation (5 min, once)

The RLS test in Part B uses Desktop's **Filter as User**, which can only list users who exist on the site. Add the seven people from `security_region_access.csv` as users:

1. In Tableau Cloud, open the left navigation → **Users** → **Add Users** → enter the email addresses, one per line:
   ```text
   catherine.king@meridianoutfitters.example
   kari.anderson@meridianoutfitters.example
   stacie.ross@meridianoutfitters.example
   luis.brown@meridianoutfitters.example
   benjamin.garcia@meridianoutfitters.example
   marcus.oyelaran@meridianoutfitters.example
   dana.whitfield@meridianoutfitters.example
   ```
   Site role **Viewer**. Tableau sends invitations; the `.example` domain never delivers them and nobody needs to accept, because Filter as User only needs the account to exist on the site.
2. If your site rejects these addresses (some trial sites require a verifiable domain), use seven test addresses you control instead, and in Part B edit a copy of `security_region_access.csv` so its `Email` column holds the same seven addresses in the same order. Every checkpoint number stays the same.

> **Server:** Users → Add Users → New User. You can give them site role Unlicensed; Filter as User still finds them.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop, connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`. On the Data Source page drag `stores.csv` and `products.csv` (same folder) onto the canvas and relate them on **StoreID** and **ProductID**. Rename the data source (click its name at the top left) to **Meridian Sales**.
2. In the Data pane rename `LineTotal` → `Line Total`, `StoreID` → `Store ID`, `OrderDate` → `Order Date`, `OrderID` → `Order ID`.
3. Build one sheet, **Revenue by Region**: `Region` on Rows, `SUM(Line Total)` on Text. It should total **$50,613,219.96**. Build a second sheet, **Monthly Revenue**: `Order Date` (continuous Month) on Columns, `SUM(Line Total)` on Rows, line mark. Create a dashboard **Sales Overview** containing both.
4. Save as `Meridian-L2-M10.twbx` and continue. You are missing Returns, Targets, Inventory and Employees, which this lab does not use.

---

## Part A: Project structure, groups and templates (≈15 min)

*Offline alternative:* sketch the tree below on paper and write, for each group, which template it gets on Dev and on Prod. The answer key has the finished table.

### A1. The project tree

1. Sign in to your Tableau Cloud site in a browser. In the left navigation click **Explore**. Set the view to **All Projects** if the dropdown at the top left shows something else.
2. Click **New** → **Project**. Name it **Meridian Analytics**. Description: `Published content for the Meridian analytics team. Dev is a sandbox; Prod is locked and certified.` Click **Create**.
3. Open **Meridian Analytics**. Click **New** → **Project** again and create **Dev** (description `Sandbox. Analysts may publish and edit permissions on their own content.`). Repeat for **Prod** (description `Production. Permissions are locked to the project.`).
4. Go back to **Explore → All Projects** and confirm the tree reads *Meridian Analytics → Dev, Prod*.

### A2. Groups

5. Left navigation → **Groups** → **Add Group** (choose a local group if asked). Name it **Meridian Viewers**. Repeat for **Meridian Analysts**.
6. Open **Meridian Viewers** → **Add Users** → tick the seven Meridian users you added in Site preparation.
7. Open **Meridian Analysts** → **Add Users** → tick yourself. (On a real site this group would hold the analytics team.)

> 📷 _Screenshot: the Groups page listing Meridian Analysts (1 user) and Meridian Viewers (7 users) plus the built-in All Users group._

### A3. Permissions on Dev

8. **Explore → Meridian Analytics**. Hover **Dev**, open its actions menu (the **…** button) → **Permissions**.
9. At the top of the dialog, confirm the asset permissions setting reads **Customizable** (the default for a new project). Leave it.
10. Click **+ Add Group/User Rule**. Pick **Meridian Analysts**. In the row that appears, set the template for **Projects** to **Publish**, for **Workbooks** to **Publish**, and for **Data Sources** to **Publish**. (Each content type has its own dropdown in the row; the tabs or columns across the top of the dialog switch between content types.) The Publish template includes every Explore capability plus Overwrite and Move; this is "Explore + Publish on Dev". Click **Save**.
11. Add a second rule: **Meridian Viewers** → template **View** for Projects, Workbooks and Data Sources. **Save**.
12. Click any cell in the Meridian Viewers row and read the capability list: View, Filter, View Comments, Add Comments, Download Image/PDF, Download Summary Data and Share Customized are allowed; Download Full Data, Web Edit and Download Workbook/Save As are not. This is the row that keeps the RLS extract from leaking in Part B.

### A4. Permissions on Prod, locked

13. Back in **Meridian Analytics**, open **Prod** → **…** → **Permissions**.
14. At the top of the dialog, next to the asset permissions setting, click the edit link and change **Customizable** to **Locked**. Tick the option to apply the lock to nested projects if it is offered. Confirm.
15. Add the rule **Meridian Viewers** → **View** for Projects, Workbooks and Data Sources.
16. Add the rule **Meridian Analysts** → **View** for Workbooks and Data Sources, and **None** for Projects. Analysts can see Prod but cannot publish into it; promotion to Prod is a project-leader action.
17. Still in the Prod permissions dialog (or on the project's page, depending on your site version), find the **Project leaders** area and add yourself as project leader of **Meridian Analytics** (the parent, so Dev and Prod inherit it). Project leaders can certify data sources, move content and change permissions without being administrators.
18. Open a workbook or data source you already have on the site (any one), **…** → **Permissions**, and look for the **Effective permissions** or user-lookup area at the bottom of the dialog: type `catherine.king` and read what she can do. On content in Prod, every capability beyond the View set must show as denied.

> 📷 _Screenshot: the Prod permissions dialog with "Locked" at the top and two rules, Meridian Viewers = View and Meridian Analysts = View._

> ✅ **Checkpoint A:** Explore → All Projects shows **Meridian Analytics** with nested **Dev** and **Prod**. Prod's permissions dialog says **Locked**; Dev's says **Customizable**. Groups page: **Meridian Viewers** (7 users) and **Meridian Analysts** (1 user). On Dev, Meridian Analysts have **Publish** on Projects, Workbooks and Data Sources; on Prod they have **View**. Method: open each dialog and read the rule rows.

## Part B: Row-level security with the entitlement table (≈30 min)

*Offline alternative:* do steps B1–B4 in Desktop or Tableau Public exactly as written (the join and the calculation work anywhere), skip B5–B7, and jump to Part F, which tests the same logic with a parameter.

### B1. Add the entitlement table

19. Open `Meridian-L2-M10.twbx` in Tableau Desktop. Click the **Data Source** tab (bottom left) to open the **Meridian Sales** data source.
20. In the left pane, under **Connections**, click **Add** → **Text file** → `shared-data/data/L2-analyst/security_region_access.csv` → **Open**. The new connection appears in the Connections list; its file is listed under **Files**.
21. **Double-click the Stores logical table** on the canvas. It opens as its own canvas: this is the **physical layer** of the Stores table, where joins live.
22. Drag `security_region_access.csv` from the left pane onto the physical-layer canvas, to the right of `stores.csv`. Tableau proposes a join and opens the join dialog.

### B2. Make it a cross join

The CSV has one row per manager. Catherine's row says `West`; Marcus's and Dana's say `All`, which matches no store, so a join on Region would drop them and they would see nothing. Instead, pair every store with every entitlement row and let the calculation choose.

23. In the join dialog, set the join type to **Inner**. In the left field dropdown choose **Create Join Calculation…** and type:
    ```text
    1
    ```
    Click **OK**. In the right field dropdown choose **Create Join Calculation…** and type `1` again. Click **OK**. The join reads `1 = 1`.
24. Close the join dialog and click the **data grid** below the canvas. The Stores physical table now has **280 rows** (40 stores × 7 entitlement rows). Each store appears seven times, once per entitlement row.
25. Click the back arrow (or the data source name) at the top left of the physical canvas to return to the logical layer. Stores is still one logical table, still related to Sales on `Store ID`. Nothing else changed.

> 📷 _Screenshot: the Stores physical layer showing stores.csv joined to security_region_access.csv with the join clause 1 = 1 and 280 rows in the grid._

### B3. Rename the entitlement fields

26. In the data grid, find the two new columns from the CSV. Rename them so they cannot be confused with the Stores fields: the CSV's `Email` → **Email** (keep it) and the CSV's `Region` → **Entitled Region** (click the column header dropdown → **Rename**, or rename later in the Data pane). The Stores region stays **Region**.

### B4. The RLS calculation, as a data source filter

27. Go to any worksheet. **Analysis → Create Calculated Field**. Name it **RLS Filter**:
    ```text
    [Email] = USERNAME()
    AND (
        [Entitled Region] = [Region]
        OR [Entitled Region] = "All"
    )
    ```
    Click **OK**. It is a Boolean: true for the rows the signed-in user may see.
28. Why `USERNAME()`: it returns the signed-in user's **site username**. On Tableau Cloud the username is the email address, so the entitlement table must contain emails exactly as the site stores them, lower case. `USERFULLNAME()` returns the display name ("Catherine King"); never use it for security, because display names are not unique and can be changed.
29. Return to the **Data Source** tab. At the top right of the page, under **Filters**, click **Add**. In the dialog click **Add…**, pick **RLS Filter**, tick **True**, **OK**, **OK**. The filter now reads `RLS Filter: True` in the Filters area. A data source filter travels with the published data source and cannot be removed by a workbook author, unlike a filter on the Filters shelf.
30. Still on the Data Source page, switch the connection from **Live** to **Extract** (top right). Click **Edit** next to Extract and confirm there are no extract filters; leave storage as **Logical Tables**. When you later publish, Tableau builds the extract. Data source filters that contain user functions are *not* baked into the extract; they are applied at query time, so one extract serves every user.
31. Go to a worksheet. The view is now empty, or shows nothing for revenue: in Desktop, `USERNAME()` returns your own account, which has no row in the entitlement table, so no rows pass. This is the secure default and is expected. (If you want to see data while you build, temporarily use Part F's parameter calc instead; remove it before publishing.)

### B5. Publish the data source

32. **Server → Sign In…** Enter your Tableau Cloud site address (`https://<pod>.online.tableau.com/`), then your credentials, and pick the site.
33. **Server → Publish Data Source → Meridian Sales**. In the dialog:
    - **Project:** Meridian Analytics / **Dev**
    - **Name:** `Meridian Sales (RLS)`
    - **Description:** `Meridian Outfitters sales, 2022-01 to 2026-10, with row-level security by region from security_region_access. Regional managers see their region; executives see all.`
    - **Tags:** `meridian`, `rls`
    - **Permissions:** leave as the project's (Dev is customizable, so the dialog may show the project rules you set in Part A).
    - **Authentication:** this section only appears for connections that need credentials. File connections do not, so it may be absent; if your source includes a database connection, choose **Embedded password**.
    - Untick **Update workbook to use the published data source** for now; you will replace the data source deliberately in Part C.
34. Click **Publish**. Tableau creates the extract, uploads it and opens the data source page on the site in your browser.
35. On the data source page read the tabs: **Connections**, **Extract Refreshes**, **Connected Workbooks** (empty for now), and, if your site has Data Management, **Lineage**. The header shows the owner (you) and the project (Dev).

### B6. Test as each regional manager

36. Back in Desktop, create a **new workbook** (**File → New**) so the test uses only the published source. **Data → New Data Source → Tableau Server** (this connector covers Tableau Cloud too) → pick **Meridian Sales (RLS)** from Dev → **Connect**.
37. Build **Revenue by Region**: `Region` on Rows, `Line Total` on Text (it aggregates as SUM). Show the grand total: **Analysis → Totals → Show Column Grand Totals**. As yourself, the view is empty.
38. In the **bottom-right corner of the status bar**, click your username and choose **Filter as User** (the control appears once Desktop is connected to a site). Pick **catherine.king@meridianoutfitters.example**. The view shows one row: **West = 9,223,765.26**.
39. Repeat for each user and record the value:

    | Filter as User | Rows shown | SUM(Line Total) |
    |---|---|---|
    | catherine.king@… | West | 9,223,765.26 |
    | kari.anderson@… | Mountain | 4,652,022.13 |
    | stacie.ross@… | Central | 6,130,369.16 |
    | luis.brown@… | East | 8,720,854.58 |
    | benjamin.garcia@… | Online | 21,886,208.83 |
    | marcus.oyelaran@… | all five regions | 50,613,219.96 |
    | dana.whitfield@… | all five regions | 50,613,219.96 |

40. Add a second sheet, **Total Only**, with just `Line Total` on Text and no Stores field. Filter as User → Catherine again. It must read **9,223,765.26**, not 50,613,219.96. Data source filters are applied to every query, including ones that never mention the Stores table.
41. **If Total Only shows the grand total for Catherine**, the data source filter is not reaching Sales-only queries on your version. Use the fallback in `snippets/formulas.txt`: in the original workbook, open the **Sales** logical table's physical layer, join `stores.csv` on `Store ID` and then `security_region_access.csv` on the join calculation `1 = 1`, rebuild **RLS Filter** from those fields, re-add it as the data source filter and republish. Then repeat steps 36–40.
42. Choose **Filter as User → (your own account)** or close the dropdown to return to your own identity. Save this test workbook as `Meridian-L2-M11-rlstest.twbx` (optional).

> 📷 _Screenshot: Desktop status bar with "Filter as User: catherine.king@meridianoutfitters.example" and the Revenue by Region sheet showing only West, 9,223,765.26._

> ✅ **Checkpoint B:** Filter as User gives **West 9,223,765.26**, **Mountain 4,652,022.13**, **Central 6,130,369.16**, **East 8,720,854.58**, **Online 21,886,208.83** for the five regional managers, and **50,613,219.96** across five rows for Marcus and Dana. Your own account sees nothing. Method: SUM(LineTotal) grouped by Stores.Region over all years (REFERENCE_NUMBERS, "Revenue by region"). If a manager sees every region, check that the filter is a *data source* filter, not a Filters-shelf filter, and that the Email column matches the site username exactly.

## Part C: Publish the workbook, refresh schedule, subscription and alert (≈15 min)

*Offline alternative:* in Tableau Public, publish the Part F workbook to your profile (hidden from the gallery) and note that Public offers none of: scheduled refresh (Public refreshes only Google Sheets sources), subscriptions or alerts. Write one sentence on how you would deliver Marcus his Monday email without them (answer in the key).

### C1. Point the workbook at the published source and publish it

43. Open `Meridian-L2-M10.twbx` again (the one with your dashboards). **Data → New Data Source → Tableau Server** → **Meridian Sales (RLS)** (Dev) → **Connect**.
44. **Data → Replace Data Source…**: Current = **Meridian Sales**, Replacement = **Meridian Sales (RLS)** → **OK**. Every sheet now uses the published source. If a sheet shows a red exclamation on a field, right-click the field → **Replace References** and pick the matching field (the names are identical, so this is rare).
45. Right-click the old **Meridian Sales** data source in the Data pane → **Close**. All views are now empty in Desktop (you have no entitlement row), which is correct.
46. **Server → Publish Workbook**. Project **Meridian Analytics / Dev**, name **Meridian Executive**. Under **Data Sources**, click **Edit** and confirm the connection to the published data source is **Embedded password** (so subscriptions and alerts can run without a login; the option may read **Embedded password** or **Allow refresh access** depending on the connection). Tick **Show sheets as tabs**. **Publish**.
47. The workbook opens in the browser. As a site administrator with no entitlement row you see empty views; that is the data source filter working. There is no Filter as User in the browser on Tableau Cloud (it is a Desktop feature, and Impersonate is Server only). If you want to see data in the browser as yourself, do stretch goal 1 later; otherwise trust the Desktop test from Part B.

### C2. Refresh schedule, and the Bridge reality

48. In the browser open **Meridian Sales (RLS)** → **Extract Refreshes** tab → the button to create a new refresh.
49. Read what the site tells you. Because the data source is built from a local CSV, Tableau Cloud reports that this connection type needs **Tableau Bridge** and offers no Cloud-run schedule. This is the expected outcome, and the lesson: Cloud cannot read your disk.
50. Decide, and write your decision in the data source description (Part D): *(a)* keep the extract static, which is fine for a training dataset that never changes; *(b)* install Bridge (Windows) and schedule through it; or *(c)* move the CSVs to Google Drive, OneDrive, Box or Dropbox and rebuild the connection with that connector, which Cloud refreshes itself. If you take option (c), the Extract Refreshes tab lets you create a schedule: pick **Weekly**, **Monday**, an early-morning time, **Full refresh**.
51. Note that the **workbook** itself never needs a refresh: it reads the published extract live, so whatever keeps the data source fresh keeps every connected workbook fresh.

> **Server:** schedules are predefined by the server administrator; pick one from the list. Bridge is not needed because Server sits inside your network, but the server machine must be able to reach the file path (use a UNC path, not `C:\Users\...`).

### C3. Subscription and alert

52. Open the **Meridian Executive** workbook → the **Sales Overview** dashboard (Level 1 Module 9; if you started Level 2 from the starter, use Module 7's **Drill-into-set** or Module 10's **Fast Dashboard** instead). In the toolbar click **Watch** → **Subscriptions**. Subscribe yourself, schedule **Weekly** on **Monday** around 08:00, format **Image** (or PDF), subject `Meridian Sales Overview, weekly`. Tick the option to send only when the data has been refreshed if you want to avoid duplicate emails. **Subscribe**.
53. Open a sheet with a continuous numeric axis: Level 1's **Revenue Trend**, Module 5's **Rolling 12M**, or the rejoining workbook's **Monthly Revenue**. Click the revenue axis to select it, then **Watch** → **Alerts** → create an alert. Condition: **Above** `1500000`. Frequency: **Once**, then as often as the site checks. Add yourself as recipient. **Create Alert**. July 2025 (1,590,105.83) and December 2025 (1,526,538.22) satisfy the condition, so the alert is true immediately; on a refreshing source this would email you after the next refresh.
54. In the toolbar, open **View** → **Save Custom View**: set Region = Online if a Region filter exists on the dashboard (add a quick filter in Desktop and republish if not), name it `Online only`, and save. This is what Dana would do for herself.

> 📷 _Screenshot: the Watch menu on the published dashboard showing Subscriptions and Alerts, with one weekly subscription listed._

> ✅ **Checkpoint C:** **Meridian Executive** is in **Meridian Analytics / Dev** and its Data Sources section shows **Meridian Sales (RLS)** as a published connection. The data source's Extract Refreshes tab shows either the Bridge requirement message (file source) or one weekly schedule (cloud-drive source). **My Content → Subscriptions** lists one weekly subscription, and **My Content → Alerts** lists one alert on monthly revenue > 1,500,000. Method: open each page and count.

## Part D: Certify, document, warn, trace lineage (≈10 min)

*Offline alternative:* write the certification note and the data quality warning text (steps 56 and 58) in the workbook's **Describe** box for the data source (right-click the data source in the Data pane → **Properties**/ description) and list, from your own workbook, every sheet that uses `Line Total` (impact analysis by hand).

55. Open **Meridian Sales (RLS)** on the site. On its page, edit the **description** (the About / description area near the top; click to edit) and append your Part C refresh decision, e.g. `Static extract for training; no refresh scheduled. Owner: analytics team.`
56. Open the data source's actions menu (**…**) and choose the certification item (as a project leader or site administrator you see it; the dialog asks for a note). Certify it with the note: `Certified by the Meridian analytics team. Source of truth for sales revenue, 2022–2026. RLS by region.` The certified badge now appears next to the name everywhere the source is listed, and the source sorts first when a Creator connects to data.
57. If your site has Data Management, open the **Lineage** tab. Read the chain: the two CSV files (external assets) → **Meridian Sales (RLS)** → **Meridian Executive** → its sheets → owner. Click **Line Total** in the field list and read which sheets use it. Without Data Management, open the **Connected Workbooks** tab instead: it lists **Meridian Executive** and is the impact list for the whole data source.
58. Impact analysis: Tomás wants `Line Total` renamed to `Net Revenue`. Count the sheets that reference it (lineage or Connected Workbooks → open the workbook → every sheet with revenue). Write the count in your description. Then set a **data quality warning** (actions menu → the data quality warning item; Data Management only): type **Under maintenance**, message `Line Total may be renamed Net Revenue on <date>; confirm your sheets afterwards.`, and tick the high-visibility option so it shows when viewers open dependent views. Without Data Management, put the same sentence in the description.
59. Do **not** actually rename the field. A renamed field breaks every connected sheet (red exclamation marks). The safe pattern is to add `Net Revenue` as a new field, keep `Line Total`, republish, migrate sheets, then retire the old field. Remove the warning when the work is done (or now, after reading it).

> ✅ **Checkpoint D:** The data source shows the **certified** badge with your note, a description that includes the refresh decision, and (Data Management) a data quality warning or (otherwise) the warning sentence in the description. Connected Workbooks or Lineage lists **Meridian Executive**. The field impact count for `Line Total` equals the number of revenue sheets in your Module 10 workbook (method: count them; for the rejoining workbook it is 2).

## Part E: Usage data, with Admin Insights or the sample file (≈10 min)

*Offline alternative:* use the sample CSV below in Desktop or Tableau Public; it is the same shape as the Admin Insights "Site Content" and "TS Events" fields you would use.

60. **If your site exposes Admin Insights** (left navigation → **Explore** → project **Admin Insights**, visible to site administrators): open the starter workbook and find the dashboard about traffic to views. Identify the most-viewed view in the last 90 days, then open the stale content view and count items with no views in that window. Record both.
61. **Otherwise**, in Desktop connect to `snippets/sample_admin_insights.csv` (Text file). Build:
    - **Most viewed**: `View` and `Workbook` on Rows, `Views_90d` on Columns, sort descending. Top bar: **Sales Overview** (Meridian Executive) = **1,842** views, 61 unique viewers.
    - **Stale content**: `View`, `Project`, `Owner`, `Last_Viewed` on Rows; drag `Views_90d` to Filters, choose **At most 0** (or create `Is Stale = [Views_90d] = 0` and filter True). **7** views qualify, and 5 of them sit in the **Default** project or an *Archive* workbook: the Default project is where unplanned publishing collects.
    - **Where attention goes**: `Project` on Rows, `SUM(Views_90d)` on Text: Prod **8,015**, Dev **132**, Default **19**, of **8,166** total.
62. Write two actions for Sam in the workbook's caption: move the 7 stale views to an `Archive` project with View-only for administrators, then delete after 30 days; and ask the owner of **Book1 / Sheet 1** (luis.brown) whether it is needed. Save the sheets in your `Meridian-L2-M11.twbx` as a separate data source.

> ✅ **Checkpoint E:** Sample file: most viewed = **Sales Overview, 1,842**; stale (0 views in 90 days) = **7**; total views = **8,166**, of which Prod = **8,015**. Method: sort by `Views_90d`; count rows where `Views_90d` = 0; SUM(`Views_90d`). Real Admin Insights: your two numbers, written down with the date.

## Part F: Desktop / Public alternative, the Simulate User parameter (≈10 min)

Desktop's **Server → Create User Filter** and **Filter as User** both need a site connection, and Tableau Public has no users, so `USERNAME()` cannot be demonstrated there. A parameter stands in for the signed-in user and proves the calculation logic.

63. Open your `Meridian-L2-M10.twbx`-based workbook (the one with the cross-joined Stores table from B1–B3; if you skipped B4 it still has the 280-row Stores table). If the data source is still the published one from Part C, duplicate the workbook first and use the embedded **Meridian Sales** copy, or re-do B1–B3 on a fresh connection to the three CSVs.
64. Right-click in the Data pane → **Create Parameter**. Name **Simulate User**, data type **String**, allowable values **List**. Click **Add values from** → **Email** (from the entitlement table) so the seven emails populate; current value `catherine.king@meridianoutfitters.example`. **OK**. Right-click the parameter → **Show Parameter**.
65. **Analysis → Create Calculated Field** → **RLS Filter (simulated)**:
    ```text
    [Email] = [Simulate User]
    AND (
        [Entitled Region] = [Region]
        OR [Entitled Region] = "All"
    )
    ```
66. Create a sheet **Simulated Region View**: `Region` on Rows, `Line Total` on Text, grand totals on. Drag **RLS Filter (simulated)** to the **Filters** shelf and tick **True**. Right-click the pill → **Apply to Worksheets → All Using This Data Source** so the dashboards follow.
67. Create **Viewing as**:
    ```text
    [Simulate User]
    ```
    and insert it in the sheet title (**Worksheet → Show Title**, double-click the title, **Insert → Viewing as**) so the audience sees whose data is on screen.
68. Step through the parameter: Catherine → West 9,223,765.26; Kari → Mountain 4,652,022.13; Stacie → Central 6,130,369.16; Luis → East 8,720,854.58; Benjamin → Online 21,886,208.83; Marcus and Dana → five rows totalling 50,613,219.96.
69. Explain in a caption why this is a demonstration, not security: a viewer can change the parameter. Only `USERNAME()` evaluated by Tableau Cloud or Server, behind a data source filter, is enforced.

> 📷 _Screenshot: Simulated Region View with the Simulate User parameter control set to marcus.oyelaran@… and five region rows totalling 50,613,219.96._

> ✅ **Checkpoint F:** Changing **Simulate User** reproduces the Checkpoint B table exactly; selecting Marcus or Dana shows all five regions and **50,613,219.96**. Method: same as Checkpoint B.

## Wrap-up

- Save as `Meridian-L2-M11.twbx` (File → Save As, packaged workbook). It contains the cross-joined Stores table, **RLS Filter**, the **Simulate User** parameter sheet, and the Part E usage sheets. The published assets are **Meridian Sales (RLS)** (certified, Dev) and **Meridian Executive** (Dev), with a subscription and an alert.
- What you built: a governed project tree with group-based templates and a locked Prod; a published, certified data source whose data source filter enforces region access per signed-in user; a scheduled delivery (subscription) and a threshold alert; a documented impact analysis; and a usage review.
- What's next: the Module 12 capstone publishes your final deliverable to **Prod** (as project leader you move it), expects RLS on the capstone data source, and asks for certification, a subscription and an alert in the rubric.

## Stretch goals

1. **See data in the browser as yourself.** Add a row for your own site email with Region `All` to a copy of `security_region_access.csv`, repoint the connection to the copy, republish the data source (overwrite). — *Answer:* Your account now passes `RLS Filter`; the published dashboard shows $50,613,219.96 for you and still one region for each manager. On a real site you would instead add yourself to an executives group and use `ISMEMBEROF("Meridian Executives")` as the OR branch (formula in `snippets/formulas.txt`).
2. **Group-based RLS without the table.** Create site groups `Meridian West`, `Meridian Mountain`, `Meridian Central`, `Meridian East`, `Meridian Online` and `Meridian Executives`, put each manager in their group, and build `RLS Filter (groups)` from `snippets/formulas.txt` as a data source filter on a copy of the data source. — *Answer:* Filter as User gives the same Checkpoint B numbers. Trade-off: no entitlement table to refresh, but group membership lives in Tableau rather than in data, and ISMEMBEROF() needs the exact group names.
3. **Promote to Prod.** As project leader, move **Meridian Sales (RLS)** and **Meridian Executive** to **Prod** (actions menu → Move). — *Answer:* The items take Prod's locked rules: Meridian Analysts drop from Publish to View, and the Effective permissions check for `catherine.king` shows View only. Moving a data source keeps its certification and Connected Workbooks; the workbook's connection follows automatically because it references the data source by its site identity, not its project path.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Filter as User lists no Meridian users | The users were not added to the site, or Desktop is not signed in to that site | Users → Add Users (Site preparation); Server → Sign In and reconnect to the published source |
| A manager sees every region | `RLS Filter` is on the Filters shelf, or was not added as a data source filter, or the extract was created before the filter and the workbook still uses the old embedded source | Data Source page → Filters → Add → RLS Filter = True; republish; Replace Data Source in the workbook |
| A manager sees nothing (and so do Marcus and Dana) | `Email` values do not match site usernames (case, spaces, a different domain); or the join was made on Region instead of `1 = 1` | Compare `Email` to Users page values; rebuild the join as a cross join and check 280 rows |
| Stores grid shows 40 rows, not 280 | The join dialog was closed before the second join calculation was entered, so Tableau used a default field match | Reopen the join (click the join icon in the physical layer) and set both sides to the join calculation `1` |
| Revenue doubles or more for Marcus | Two entitlement rows match the same store for one user (e.g., a duplicated `All` row, or you added yourself twice) | De-duplicate the CSV; one row per user per region |
| Publish Data Source is greyed out | Not signed in to the site | Server → Sign In…, then retry |
| The site says a Bridge client is required | File-based connection on Tableau Cloud (expected in C2) | Keep the extract static, use a cloud-drive connector, or install Bridge |
| Certify option is missing | You are not a project leader or site administrator for that project | Add yourself as project leader of Meridian Analytics (A4) and reload |
| No Lineage tab or Data Quality Warning item | Site has no Data Management add-on | Use Connected Workbooks and the description instead, as written in Part D |

## Answer key

All formulas used in this lab, in order (also in `snippets/formulas.txt`):

```text
-- B2: join calculation, typed on BOTH sides of the Stores x security_region_access join (cross join, 280 rows)
1

-- B4: RLS Filter (Boolean; Data Source page -> Filters -> Add -> RLS Filter -> True)
[Email] = USERNAME()
AND (
    [Entitled Region] = [Region]
    OR [Entitled Region] = "All"
)

-- F: parameter Simulate User (String, List of the 7 emails), then:
RLS Filter (simulated) =
[Email] = [Simulate User]
AND (
    [Entitled Region] = [Region]
    OR [Entitled Region] = "All"
)

Viewing as = [Simulate User]

-- Stretch 2: group-based alternative (data source filter = True)
(ISMEMBEROF("Meridian West")     AND [Region] = "West")
OR (ISMEMBEROF("Meridian Mountain") AND [Region] = "Mountain")
OR (ISMEMBEROF("Meridian Central")  AND [Region] = "Central")
OR (ISMEMBEROF("Meridian East")     AND [Region] = "East")
OR (ISMEMBEROF("Meridian Online")   AND [Region] = "Online")
OR  ISMEMBEROF("Meridian Executives")
```

Part A permission design:

| Project | Mode | Meridian Viewers | Meridian Analysts | Project leader |
|---|---|---|---|---|
| Meridian Analytics | Customizable | View | View | you (inherited by Dev and Prod) |
| Dev | Customizable | View | Publish (Projects, Workbooks, Data Sources) | inherited |
| Prod | Locked (applies to nested) | View | View (Workbooks, Data Sources); None (Projects) | inherited |

Part C offline alternative, model answer: without subscriptions, deliver Marcus's Monday email by sharing the Tableau Public link or exporting an image from Desktop by hand; the honest answer is that scheduled delivery is a Cloud/Server feature and Public cannot do it.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Tree Meridian Analytics → Dev (Customizable), Prod (Locked); groups Meridian Viewers (7), Meridian Analysts (1); Analysts = Publish on Dev, View on Prod |
| B | West 9,223,765.26 · Mountain 4,652,022.13 · Central 6,130,369.16 · East 8,720,854.58 · Online 21,886,208.83 · Marcus/Dana 50,613,219.96 (five rows) · you: nothing |
| C | Meridian Executive in Dev with published connection to Meridian Sales (RLS); Bridge message or one weekly schedule; one weekly subscription; one alert > 1,500,000 on a monthly revenue sheet |
| D | Certified badge + note; description with refresh decision; Connected Workbooks / Lineage lists Meridian Executive; data quality warning or its sentence in the description |
| E | Sales Overview 1,842 views; 7 stale views; 8,166 total views, Prod 8,015, Dev 132, Default 19 |
| F | Same values as B driven by the Simulate User parameter; Marcus/Dana 50,613,219.96 |
| Stretch 1 | Your account sees 50,613,219.96; managers unchanged |
| Stretch 3 | After the move, Meridian Analysts have View on both items; certification preserved |
