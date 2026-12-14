# Lab 1: Meridian Sales (Certified)

**Course:** Tableau · Level 3 · Module 01
**Time:** 90 minutes (Part A ≈ 30 min, Part B ≈ 15 min, Part C ≈ 25 min, Part D ≈ 10 min, Part E ≈ 10 min)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before three more analysts start building on the Sales model, make it a product: one certified published source everyone connects to, security enforced once above the data sources, a refresh that only loads what is new, and a page that tells me who owns it and what breaks if we change it."
**You will build:** the certified published data source **Meridian Sales (Certified)** in `Meridian Analytics/Prod` (curated names, 15 field comments, six folders, hidden technical fields, default properties, an incremental extract on Order Date), a verified incremental refresh that adds 20 November 2026 rows, a virtual connection **Meridian DB - Retail** with a regional **data policy** (or the data source filter fallback), a Catalog lineage and impact-analysis check, a data quality warning, and `data-source-spec.md`.
**Start from:** `Meridian-L2-Capstone.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L3-M01.twbx` (connected to the published source) plus `data-source-spec.md`

## Before you start

- Files needed: `Meridian-L2-Capstone.twbx`; `shared-data/data/L1-core/sales_monthly/` (the 58 files your Sales union reads); `shared-data/data/database/meridian.db`; `shared-data/data/L2-analyst/security_region_access.csv`; this module's `snippets/` folder (`new_rows_2026-11.csv`, `policy_condition.txt`, `field_comments.md`, `load_entitlements.py`, `data-source-spec-template.md`).
- A **Tableau Cloud** site where you are a site administrator (your Level 2 trial site is fine), with the project tree `Meridian Analytics` → `Dev`, `Prod` from Level 2 Module 11. If it is missing, create it now: **Explore → New → Project** `Meridian Analytics`, then inside it two projects `Dev` and `Prod`.
- Tableau Desktop 2025.x signed in to that site (**Server → Sign In**). Virtual connections need Desktop 2021.4 or later.
- **Data Management add-on** (virtual connections, data policies, Catalog lineage and data quality warnings). Check: on the site, **New** shows **Virtual Connection**, and a data source page shows a **Lineage** tab. Without it, Part C uses the fallback and Part D uses the parts marked *core*.
- A database Tableau Cloud can reach, for the virtual connection (Part C). `meridian.db` is a SQLite file on your laptop and Tableau Cloud cannot open it directly. Options, best first: (1) a SQL endpoint your instructor provides; (2) your own PostgreSQL / MySQL / Snowflake trial, loaded with `snippets/load_entitlements.py --target <url>`; (3) Tableau Bridge with an ODBC/JDBC SQLite driver on your machine, if your site has a Bridge pool; (4) the fallback in C-alt.
- Fields this lab assumes in your **Meridian Sales** data source (names with spaces, from Level 2): `Order ID`, `Order Line ID`, `Order Date`, `Ship Date`, `Customer ID`, `Product ID`, `Store ID`, `Quantity`, `Unit Price`, `Discount`, `Line Total`, `Line Cost`, `Promo Code`; `Category`, `Subcategory`, `Brand`, `Product Name`; `Region`, `State`, `City`, `Store Name`; `Target Date`, `Target Revenue`; `Return ID`, `Return Date`, `Reason`, `Condition`, `Refund Amount`, `Return Quantity`; `Security Email`, `Security Region` and the data source filter `RLS Allowed`.
- Concepts from the lecture this lab exercises, in order: the product checklist and curation demo (slides "The product checklist for a published data source" and "Curating Meridian Sales in Desktop" → Part A), extract levers and incremental refresh ("Extract strategy: the levers and when to pull them", "Meridian numbers behind the strategy" → Parts A and B), virtual connections, data policies, the entitlement join and the Filter as User demo ("What a virtual connection gives you", "Building a virtual connection and a data policy", "The data policy condition", "Policy-table joins: making the All rows work", "Testing the policy as Catherine and Luis" → Part C), Catalog lineage, impact analysis, quality warnings and the certification workflow ("Catalog: lineage, impact analysis, quality warnings, certification", "The Meridian certification workflow" → Parts D and E), naming and lifecycle ("Naming conventions and project taxonomy", "Data source lifecycle: Dev → Prod → deprecation" → Part E).

### Rejoining if you don't have the previous file

Follow `tableau/level-3/starter/README.md` (about 30 minutes on top of the 20-minute Level 2 starter). It rebuilds the Level 2 model: Sales union, Products, Stores (with the cross-joined entitlement table), Customers, Dates, Returns, Targets with the Category bridge, Inventory, Employees, the `RLS Allowed` data source filter and the handful of calculations this lab mentions. Check 169,502 rows and $50,613,219.96 before you begin.

---

## Part A: Make Meridian Sales a product and publish it (≈30 min)

### A1. Save, rename, set defaults (≈8 min)

1. Open `Meridian-L2-Capstone.twbx`. **File → Save As** → `Meridian-L3-M01.twbx`.
2. Open any worksheet. In the Data pane, confirm the data source is **Meridian Sales** (local, extract icon). If it is already a published source from Level 2, right-click it → **Create Local Copy** and work on the copy.
3. Rename for business readers (right-click field → **Rename**): `Line Cost` → `Cost`; `Quantity` → `Units`; `Target Revenue` → `Target`; `Refund Amount` → `Refund`; `Return Quantity` → `Units Returned`. Leave `Line Total` as it is for now: Part D renames it after an impact analysis.
4. Default number formats (right-click field → **Default Properties → Number Format**): `Line Total`, `Cost`, `Unit Price`, `Target`, `Refund` → **Currency (Custom)**, 2 decimals. `Discount` → **Percentage**, 2 decimals. `Units`, `Units Returned` → **Number (Custom)**, 0 decimals, thousands separator.
5. Default aggregations (**Default Properties → Aggregation**): `Unit Price` → **Average**; `Discount` → **Average**; `Square Feet` → **Sum**. Everything else stays **Sum**.
6. Default properties on the three Level 1 calculations: `Gross Margin` → Currency 2 dp; `Margin %` → Percentage 2 dp; `Average Order Value` → Currency 2 dp (they should already be set; check).

> 📷 _Screenshot: the Default Properties → Number Format dialog for Line Total set to Currency (Custom), 2 decimal places._

### A2. Comments on 15 key fields (≈6 min)

7. Open `snippets/field_comments.md`. For each of the 15 fields, right-click the field → **Default Properties → Comment…**, paste the comment, **OK**. (Use the current names: `Cost`, `Units`, `Target`, `Refund`.)
8. Hover `Line Total` in the Data pane. The comment appears as a tooltip. That tooltip is what every Creator on the site will see.

### A3. Folders (≈5 min)

9. Click the ▼ at the top of the Data pane (next to the search box) → **Group by Folder**. If the option is missing, see *Troubleshooting*.
10. Right-click any field → **Folders → Create Folder…** → `Keys`. Repeat for `Dates`, `Money`, `Geography`, `Returns`, `Targets`.
11. Drag fields into folders:
    - **Keys:** `Order ID`, `Order Line ID`, `Customer ID`, `Product ID`, `Store ID`, `Return ID`, `Employee ID`
    - **Dates:** `Order Date`, `Ship Date`, `Return Date`, `Target Date`, `Snapshot Date`, `Date`, `Year`, `Quarter`, `Year Quarter`, `Month Name`, `Month Short`, `Year Month`, `Day Name`, `Is Weekend`, `Fiscal Year`, `Fiscal Quarter`
    - **Money:** `Line Total`, `Cost`, `Unit Price`, `Discount`, `Units`, `Gross Margin`, `Margin %`, `Average Order Value`
    - **Geography:** `Region`, `State`, `City`, `Country`, `Store Name`, `Channel`, `Format`, `Latitude`, `Longitude`
    - **Returns:** `Reason`, `Condition`, `Refund`, `Units Returned`
    - **Targets:** `Target`, `Category (Category)` (the bridge table's field), `Month`
    Leave product and customer attributes in their tables' default grouping or add folders `Products` and `Customers` if you have time.

### A4. Hide technical fields (≈3 min)

12. Right-click each of these → **Hide**: `Path`, `Table Name` (from the union), `Security Email`, `Security Region` (the RLS data source filter keeps working on hidden fields), `Date Key`, `Month Number`, `Day Of Week`, `Manager Employee ID`, `Weight_g`, `Manager ID`. Do **not** use *Hide All Unused Fields*: a published product must keep fields that future workbooks will need.
13. Check the Data pane menu ▼ → **Show Hidden Fields** is unticked so you see what an author sees.

> ✅ **Checkpoint A4:** On a scratch sheet, `COUNT(Order Line ID)` = **169,502** and `SUM(Line Total)` = **$50,613,219.96** (format now shows the currency). The Data pane shows six folders; hovering `Line Total` shows its comment; `Path` and `Security Email` are not listed.

### A5. Incremental extract on Order Date (≈4 min)

14. Go to the **Data Source** tab. Top right, make sure **Extract** is selected, then click **Edit** next to it.
15. In the Extract Data dialog: **Data Storage** = **Logical Tables** (incremental refresh and extract filters need this). Leave **Aggregation** unticked and **Number of Rows: All rows**.
16. Tick **Incremental refresh**. **Table:** `Sales`. **Identify new rows using column:** `Order Date`. This is the "new-rows column": Tableau remembers the maximum Order Date in the extract (2026-10-31) and on the next incremental refresh appends only rows with a later date.
    Why `Order Date` and not `Order Line ID`? The column must be one Tableau can compare with "greater than" reliably; a date is, a text key like `SO-208696-1` is not safe. Caveat for the spec: a row that arrives later with an *older* Order Date is never picked up by an incremental refresh, which is why the product also gets a monthly full refresh.
17. **OK**. If Tableau asks to create the extract now, let it. Click a worksheet tab to trigger the extract creation if needed.

> 📷 _Screenshot: the Extract Data dialog with Logical Tables, Incremental refresh ticked, Table Sales, column Order Date._

### A6. Publish to Prod and certify (≈4 min)

18. **Server → Publish Data Source → Meridian Sales**. Project: **Meridian Analytics / Prod**. Name: `Meridian Sales (Certified)`. Description:
    ```text
    Meridian order-line sales 2022-01-01 onward with Products, Stores, Customers, Dates,
    Returns, Targets (store x category x month), Inventory snapshots and Employees.
    Grain: one row per order line (169,502 at 2026-10-31). Revenue = SUM(Line Total).
    Row-level security by region (entitlement table). Incremental extract on Order Date.
    Owner: <your name>. Spec: data-source-spec.md in the Meridian Analytics repo.
    ```
    Tags: `sales`, `certified`, `level3`. Tick **Update workbook to use the published data source**. **Publish**.
19. The site opens the data source page. Check **About**: the description is there; **Connections** lists your files; the **Extract Refreshes** tab exists but, because the extract is built from files on your laptop, the site will tell you it cannot schedule a refresh without Bridge. That is expected; Part B refreshes from Desktop.
20. Certify: on the data source page, **Actions (…) → Data Labels → Certification** (older sites: **… → Certify**). Tick **Certified** and write the note:
    ```text
    Certified by Analytics on <date>. Criteria: row count 169,502 and revenue $50,613,219.96 match
    REFERENCE_NUMBERS; 15 key fields commented; six folders; technical fields hidden; RLS tested as 7 users;
    incremental refresh on Order Date verified. Contact: <your email>.
    ```
21. Back in Desktop, the Data pane now shows **Meridian Sales (Certified)** with the published (server) icon, and your sheets still render. The editable copy of the product now lives on the site: whenever you need to change it (Parts B and D) you **Download** the `.tdsx` from the data source page, edit it in Desktop and republish. **File → Save**.

> ✅ **Checkpoint A6:** On the site, `Meridian Analytics / Prod` lists **Meridian Sales (Certified)** with the green certified badge; **Connect to Data → Tableau Server** in Desktop lists it first with the badge; the description shows in the connect dialog. In the workbook, `SUM(Line Total)` still reads **$50,613,219.96**.

---

## Part B: Verify incremental refresh with 20 November rows (≈15 min)

The site cannot refresh a file-based extract on a schedule without Bridge, so you verify the behaviour in Desktop and republish. The logic (new rows identified by Order Date) is identical to what a scheduled refresh runs.

22. Copy `snippets/new_rows_2026-11.csv` into `shared-data/data/L1-core/sales_monthly/` and rename the copy **`sales_2026-11.csv`** so it matches the union's wildcard `sales_*.csv`. Do not edit the file. It holds **20 order lines, 14 orders, dated 2026-11-03 to 2026-11-29**, all with valid Customer, Product and Store keys, revenue **$12,602.67**, cost $6,048.24, 33 units.
23. On the site, open **Meridian Sales (Certified)** → **Actions (…) → Download**. Save `Meridian Sales (Certified).tdsx` into your lab folder and double-click it: Desktop opens it as a new workbook connected to your files.
24. In that workbook: **Data → Meridian Sales (Certified) → Extract → Refresh (Incremental)**. Watch the progress dialog: it reads the union, filters Order Date > 2026-10-31 and appends.
25. **Data → Meridian Sales (Certified) → Extract → History…**. The last entry is an **Incremental** refresh with **20 rows added**. Close.
26. Scratch sheet: `COUNT(Order Line ID)` and `SUM(Line Total)`. Then drag `Order Date` to Filters → **Month / Year → November 2026** and read the Nov figures.
27. Republish: **Server → Publish Data Source** → same project `Prod`, same name `Meridian Sales (Certified)`. Tableau warns the name exists; choose to **overwrite**. This creates revision 2 and keeps the certification badge (check it; re-certify if your site clears it).
28. Back in `Meridian-L3-M01.twbx`: **Data → Meridian Sales (Certified) → Refresh**. Numbers update.
29. On the site: data source page → **Actions (…) → Revision History**. Two revisions. (Stretch goal 3 restores revision 1.)

> ✅ **Checkpoint B:** `COUNT(Order Line ID)` = **169,522** (169,502 + 20); `SUM(Line Total)` = **$50,625,822.63** (50,613,219.96 + 12,602.67); `COUNTD(Order ID)` = **108,709**. Filtered to November 2026: **20 lines, 14 orders, $12,602.67**, `SUM(Cost)` **$6,048.24**, `SUM(Units)` **33**. By region, Nov 2026: West $1,609.94 · Mountain $2,449.93 · Central $2,173.47 · East $1,462.93 · Online $4,906.40.

Method for these values: pandas over `new_rows_2026-11.csv`, LineTotal = round(Quantity × UnitPrice × (1 − Discount), 2), joined to `stores.csv` for Region; added to the REFERENCE_NUMBERS grand totals.

---

## Part C: Virtual connection with a regional data policy (≈25 min)

**Needs Data Management and a reachable database.** If you have neither, do **C-alt** instead (≈10 min) and come back to C when you can.

### C1. Users and the entitlement table (≈5 min)

30. Site: **Users → Add Users → Enter email addresses**. Add the seven people from `security_region_access.csv` as **Viewer** if they are not there from Level 2: `catherine.king@`, `kari.anderson@`, `stacie.ross@`, `luis.brown@`, `benjamin.garcia@`, `marcus.oyelaran@`, `dana.whitfield@` (all `…@meridianoutfitters.example`). They never need to sign in; **Filter as User** only needs them to exist. Usernames on Tableau Cloud are the emails, which is what `USERNAME()` returns.
31. Put the entitlement table in the database. From the repo root, with a **copy** of `meridian.db` in a working folder:
    ```bash
    cp shared-data/data/database/meridian.db work/meridian.db
    python3 tableau/level-3/module-01-enterprise-data-architecture/snippets/load_entitlements.py --db work/meridian.db
    # and, if you are using your own SQL database for the virtual connection:
    python3 tableau/level-3/module-01-enterprise-data-architecture/snippets/load_entitlements.py --db work/meridian.db --target postgresql://user:password@host/meridian
    ```
    The script prints `SecurityRegionAccess loaded: 7 rows` and `vw_SalesDetail: 169,502 rows, revenue 50,613,219.96`. With `--target` it copies five tables: **Sales** (the view `vw_SalesDetail`, which carries `Region`, `Category`, `Subcategory`, `Brand`, `Channel`), **Stores**, **Products**, **Dates**, **SecurityRegionAccess**. The view matters: a data policy needs a column to map in *every* protected table, and the raw `Sales` table has `StoreID` but no `Region`.

### C2. Create the virtual connection (≈6 min)

32. Site: **New → Virtual Connection**. Choose your connector (PostgreSQL, MySQL, Snowflake, or the ODBC/JDBC connector routed through Bridge). Enter the server, database and the **service account** credentials. These credentials are stored in the connection and never shown to analysts. **Sign In**.
33. In the editor's **Tables** tab, tick **Sales** (or `vw_SalesDetail` if you connected to the SQLite copy), **Stores**, **Products**, **Dates**, **SecurityRegionAccess**. Leave each as **Live** for now (the editor also offers **Extract** per table with a schedule; that is the "extract once" option from the lecture).
34. For **SecurityRegionAccess**, switch its **Visible** setting off, so no analyst can build on the entitlement table.
35. Name the connection `Meridian DB - Retail` (top left).

### C3. The data policy (≈8 min)

36. Open the **Data Policies** tab → **New policy** (the + button). Name it `Regional access`.
37. **Add tables to the policy**: tick **Sales** and **Stores**. A table left out of every policy is served unfiltered, so the fact table must be here, not only Stores.
38. **Add entitlement table** → **SecurityRegionAccess**.
39. **Policy columns**: drag the `Region` column from **Sales** into the policy column area and name the policy column `Store Region`. Then map **Stores → Region** to the same policy column `Store Region`. (A policy column is one name that points at a column in each protected table; the condition refers to the name.)
40. In **Policy Condition**, paste the first condition from `snippets/policy_condition.txt`, exactly:
    ```text
    USERNAME() = [Email] AND ([Region] = [Store Region] OR [Region] = "All")
    ```
    `[Email]` and `[Region]` are columns of the entitlement table; `[Store Region]` is the policy column. The `OR` clause is what makes Dana's and Marcus's `All` rows work without a join you have to write.
41. Read the preview the editor shows for the policy table. Then **Publish** (top right) → project **Meridian Analytics / Prod** → **Publish**.

> 📷 _Screenshot: the data policy editor with Sales and Stores under the policy, SecurityRegionAccess as entitlement table, policy column Store Region mapped twice, and the condition in the box._

### C4. Test with Filter as User (≈6 min)

42. Desktop, new workbook: **Connect → To a Server → Tableau Server**, sign in, open the **Virtual Connections** list (or search), choose **Meridian DB - Retail**. Drag **Sales** to the canvas. Drag **Stores** onto it and relate on **Store ID = Store ID**; **Products** on **Product ID**; **Dates** on **Order Date = Date**. Rename the data source `Meridian Sales (VC)`.
43. Sheet: `Region` (from Stores) on **Rows**, `SUM(Line Total)` on **Text**; add a Grand Total (**Analysis → Totals → Show Column Grand Totals**). As yourself you see five regions and **$50,613,219.96** (your own email is not in the entitlement table; a site administrator is not restricted by data policies, which is itself worth noting in the spec).
44. Status bar (bottom right) → **Filter as User** → `catherine.king@meridianoutfitters.example`. Only **West** remains.
45. Switch to `luis.brown@meridianoutfitters.example`. Only **East**.
46. Switch to `marcus.oyelaran@meridianoutfitters.example`: all five regions. Then **Filter as User → (none)**.
47. Publish this data source too: **Server → Publish Data Source → Meridian Sales (VC)** → `Meridian Analytics / Prod`, description "Live on virtual connection Meridian DB - Retail; row-level security by data policy Regional access. Not certified: database copy for Part C, no Returns/Targets." Keep this workbook as `Meridian-L3-M01-VC.twbx` (optional).

> ✅ **Checkpoint C:** With **Filter as User** = Catherine King: one row, **West $9,223,765.26**. Luis Brown: one row, **East $8,720,854.58**. Marcus Oyelaran: five rows, grand total **$50,613,219.96**. (The database copy has no November rows, so these are the REFERENCE_NUMBERS values exactly.) Full table for the spec: Kari Anderson **Mountain $4,652,022.13**; Stacie Ross **Central $6,130,369.16**; Benjamin Garcia **Online $21,886,208.83**; Dana Whitfield all **$50,613,219.96**.

### C-alt. Fallback without Data Management: the same rule as a data source filter (≈10 min)

Your **Meridian Sales (Certified)** source already carries the Level 2 rule. Verify it and document it as the enforcement point.

- In `Meridian-L3-M01.twbx`, Data pane → right-click **Meridian Sales (Certified)** → **Create Local Copy** (so you can see the filter). **Data Source** tab → **Filters: Edit** shows `RLS Allowed` = True. The calculation (second block in `snippets/policy_condition.txt`):
  ```text
  // RLS Allowed
  USERNAME() = [Security Email]
  AND ([Security Region] = [Region] OR [Security Region] = "All")
  ```
- Delete the local copy again (right-click → **Close**) and build the same Region × `SUM(Line Total)` sheet on the published source. **Filter as User** as Catherine, Luis and Marcus.
- Expected values **after Part B** (the certified source now includes the 20 November rows): Catherine King **West $9,225,375.20**; Luis Brown **East $8,722,317.51**; Kari Anderson **Mountain $4,654,472.06**; Stacie Ross **Central $6,132,542.63**; Benjamin Garcia **Online $21,891,115.23**; Marcus and Dana **$50,625,822.63**.
- Difference to note in the spec: this rule protects one published data source; a data policy would protect every data source built on the connection.

---

## Part D: Catalog: lineage, impact analysis, quality warning (≈10 min)

*Lineage and data quality warnings need Data Management (Catalog). Steps marked **core** work on every site.*

48. **core** Publish the workbook so it appears downstream: in `Meridian-L3-M01.twbx`, **Server → Publish Workbook** → project `Meridian Analytics / Dev`, name `Meridian L3 M01`, **Show sheets as tabs** ticked, **Publish**.
49. **core** Site → `Prod` → **Meridian Sales (Certified)** → **Connected Workbooks** tab: `Meridian L3 M01` is listed. This is impact analysis without Catalog: direct dependants only.
50. **Lineage** tab. Read the chain left to right: the **files** (or database and tables) → the data source → **Workbooks (1)** → **Sheets (n)** → **Owners (1)**. Click **Workbooks** to see `Meridian L3 M01`; click **Fields** and find `Line Total`.
51. Impact analysis for the rename: with `Line Total` selected, the right pane shows the sheets and workbooks that use it. Note the count for the spec. The **Email owners** action is where you would notify authors; you are the only owner, so skip sending.
52. Make the change as a release: open the downloaded `Meridian Sales (Certified).tdsx` workbook from Part B, rename `Line Total` → `Revenue`, update its comment (first line of comment 1 in `field_comments.md` already says "Renamed Revenue from revision 2"), **Server → Publish Data Source** → overwrite. In `Meridian-L3-M01.twbx`, **Data → Refresh**: the field now shows as `Revenue`. Tableau renames change the field's caption, not its internal name, so connected sheets keep working; a *removed* or *hidden* field is what breaks dependants with a red exclamation mark. The impact analysis is still the habit: titles, tooltips and people's vocabulary still say Line Total.
53. Data quality warning: data source page → **Actions (…) → Data Labels → Data Quality Warning** (older sites: **… → Quality Warning**). Type **Warning**, message `Nov 2026 partial: 20 test rows loaded on <date>; month not complete.` Tick **Enable high visibility**. **Save**.
54. Observe where it surfaces: (a) the yellow warning icon on the data source in the Prod list and on its page; (b) in Desktop, **Connect → Tableau Server**: the warning icon next to the source; (c) open `Meridian L3 M01` on the site → any view → toolbar **Data Details**: the warning appears at the top of the pane, and in high-visibility mode a banner shows when the view opens.

> ✅ **Checkpoint D:** Lineage shows **1 workbook**, your sheet count, **1 owner** under the certified source; `Line Total`/`Revenue` is used by at least the sheets you built; the quality warning is visible in **Data Details** on the published view and in Desktop's connect list. The site's revision history for the source shows **3 revisions**.

---

## Part E: Write the product spec (≈10 min)

55. Copy `snippets/data-source-spec-template.md` to your lab folder as `data-source-spec.md`.
56. Fill every section. Minimums: owner and backup; the grain table with Sales **169,522** (after Part B) and the other logical tables; refresh = incremental on `Order Date`, full on the first Sunday of the month, runs from Desktop until Bridge is available; the six folders and the hidden fields list; default properties; security = data policy `Regional access` on `Meridian DB - Retail` (or the `RLS Allowed` data source filter) with the test table from Checkpoint C / C-alt; certification criteria ticked; known issues: *Nov 2026 partial (20 test rows)*, *incremental refresh misses late rows with older Order Date*, *site administrators are not filtered by the policy*, *Targets have no product grain; Inventory is semi-additive*; change log revisions 1–3.
57. Paste the Identity and Refresh sections into the site description if they fit (**About → Edit**).

> ✅ **Checkpoint E:** `data-source-spec.md` has no empty section; the test table lists seven users with expected and observed values.

## Wrap-up

- Save `Meridian-L3-M01.twbx`. It is connected to **Meridian Sales (Certified)**; Module 3 opens it (Module 2 is a Prep lab that starts from the Level 2 flow `Meridian-L2-M02.tfl`).
- Put the shared data back: delete `sales_2026-11.csv` from `sales_monthly/`, run **Extract → Refresh (Full)** on the downloaded `.tdsx` and republish (revision 4, back to 169,502 rows and $50,613,219.96 so the product matches REFERENCE_NUMBERS), then remove the quality warning. In the same revision 4, restore the Level 2 captions that every later lab writes: `Revenue` → `Line Total`, `Cost` → `Line Cost`, `Target` → `Target Revenue` (keep the comments; `Units`, `Refund` and `Units Returned` may stay renamed, but Modules 3–10 and `REFERENCE_NUMBERS.md` write `[Line Total]`, `[Line Cost]` and `[Target Revenue]`). The rename-as-a-release in Part D was the lesson; the product keeps the names the rest of the course uses. Record all of it in the change log.
- What you built: a certified, documented published data source with an incremental extract; a verified incremental refresh (+20 rows, +$12,602.67); a virtual connection with a data policy (or its fallback) tested as regional managers; a lineage and impact-analysis check; a one-page product spec.
- What's next: Module 2 moves upstream to Prep Conductor, flow parameters and incremental flows, and publishes a `.hyper` with the Hyper API; it starts from the Level 2 flow and publishes *Meridian Sales (Clean)* and *Meridian Customers (RFM)* into `Prod` beside the certified source. Module 3 reopens `Meridian-L3-M01.twbx`.

## Stretch goals

1. **Aggregated executive extract.** From the downloaded `.tdsx`, **Extract → Edit → Aggregate data for visible dimensions** with only `Store ID`, `Store Name`, `Region` and `MONTH(Order Date)` used on a sheet; publish as `Meridian Sales (Store Month)` to `Prod`. — *Answer:* **2,214** rows (40 stores × months with sales; Level 2 Module 10 value); `SUM(Line Total)` still **$50,613,219.96** (or $50,625,822.63 while the November file is in place).
2. **Group-based policy.** Create site groups `Meridian West`, `Meridian East`, `Meridian Central`, `Meridian Mountain`, `Meridian Online`, `Meridian All`; add the managers; replace the policy condition with the third block in `policy_condition.txt`. — *Answer:* `ISMEMBEROF("Meridian All") OR ISMEMBEROF("Meridian " + [Store Region])`; Catherine (in Meridian West) still sees **$9,223,765.26**; no entitlement table is needed, but every new region means a new group.
3. **Roll back.** Site → data source → **Revision History** → preview revision 1 → **Restore**. — *Answer:* `COUNT(Order Line ID)` returns to **169,502**; the restore itself becomes the newest revision, so nothing is lost; restore the latest again afterwards.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| **Incremental refresh** is greyed out in the Extract Data dialog | Data Storage is Physical Tables, or Aggregation / Top N is ticked | Choose **Logical Tables**, untick aggregation and row limits, then tick Incremental refresh |
| Refresh (Incremental) adds **0 rows** | The new file is not named `sales_*.csv`, is outside `sales_monthly/`, or its dates are not later than 2026-10-31 | Check the file name and folder; the wildcard union only sees matching names; run **Extract → History** to confirm |
| **Filter as User** is missing from the status bar | Desktop is not signed in to the site, or the data source is not connected through the site | **Server → Sign In**; for the VC test, connect via **Tableau Server → Virtual Connections** |
| Filter as User lists no managers | They are not users on the site | **Users → Add Users** with the exact emails from `security_region_access.csv` |
| Cannot find **Certification** or the badge does not appear | You are not a project leader / administrator on `Prod`, or the menu is under a different label on your release | Make yourself project leader on `Meridian Analytics`; look under **Data Labels** |
| **Group by Folder** is not offered in the Data pane menu | Some multi-table (relationship) sources show fields by table only | Document the intended folders in the spec and put folder names in field comments; create the folders when you publish a single-table or aggregated extract |
| **New → Virtual Connection** is missing, or the connector is not listed | No Data Management add-on, or the database type is not supported for virtual connections / needs Bridge | Use **C-alt**; or load the tables into a supported cloud database with `load_entitlements.py --target` |
| Policy column cannot be mapped to **Sales** | You exposed the raw `Sales` table, which has no `Region` column | Expose `vw_SalesDetail` (named Sales by the loader script) or switch to a `Store ID` policy column with a store-grain entitlement table |
| Regional manager sees **all** regions in the VC test | Sales is not in the policy, or the entitlement email differs from the site username (case, domain) | Add Sales to the policy's tables; compare the Users page email with the entitlement row |

## Answer key

All formulas used in this lab, in order:

```text
// Part C, data policy condition (virtual connection editor)
USERNAME() = [Email] AND ([Region] = [Store Region] OR [Region] = "All")

// Part C-alt, data source filter calculation on the published source (from Level 2)
// RLS Allowed
USERNAME() = [Security Email]
AND ([Security Region] = [Region] OR [Security Region] = "All")

// Stretch 2, group-based policy condition
ISMEMBEROF("Meridian All") OR ISMEMBEROF("Meridian " + [Store Region])

// Reference calculations already in the source (Level 1), with default formats
// Gross Margin          SUM([Line Total]) - SUM([Cost])          Currency 2 dp
// Margin %              [Gross Margin] / SUM([Line Total])       Percentage 2 dp
// Average Order Value   SUM([Line Total]) / COUNTD([Order ID])   Currency 2 dp
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A4 | 169,502 lines · $50,613,219.96 · six folders · comment tooltip on Line Total · Path and Security Email hidden |
| A6 | Certified badge on `Meridian Sales (Certified)` in `Meridian Analytics/Prod`; listed first in Desktop's connect dialog |
| B | 169,522 lines · $50,625,822.63 · 108,709 orders · Nov 2026: 20 lines, 14 orders, $12,602.67, cost $6,048.24, 33 units · Extract History: Incremental, 20 rows added |
| C (virtual connection, database copy without Nov rows) | Catherine King West $9,223,765.26 · Luis Brown East $8,720,854.58 · Kari Anderson Mountain $4,652,022.13 · Stacie Ross Central $6,130,369.16 · Benjamin Garcia Online $21,886,208.83 · Marcus / Dana $50,613,219.96 |
| C-alt (published source after Part B) | Catherine $9,225,375.20 · Luis $8,722,317.51 · Kari $4,654,472.06 · Stacie $6,132,542.63 · Benjamin $21,891,115.23 · Marcus / Dana $50,625,822.63 |
| D | Lineage: 1 workbook, 1 owner; warning visible in Data Details and Desktop connect list; 3 revisions |
| E | Spec complete; 7-user test table filled |
| Stretch 1 | 2,214 Store × Month rows |
