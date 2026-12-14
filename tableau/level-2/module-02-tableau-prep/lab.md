# Lab 02: Tableau Prep Builder — the meridian_clean flow

**Course:** Tableau · Level 2 · Module 02
**Time:** 75–90 minutes (Part A ≈ 20 min, Part B ≈ 25 min, Part C ≈ 20 min, Part D ≈ 10 min; Part E optional ≈ 15 min)
**Stakeholder request:** Tomás Reyes, Merchandising Director, asks: "You cleaned my ERP product export in a workbook last quarter, and now three other analysts have each cleaned it again, differently. Can you make the clean version a thing that exists on its own and refreshes?" Priya Natarajan, Head of E-commerce, adds: "Same for customers. Marketing sends me West, Central and East extracts in three layouts every month and I want one 24,000-row table with real dates and one spelling of each loyalty tier."
**You will build:** One Tableau Prep flow, `meridian_clean.tfl`, with three branches and three outputs: a clean **products** table (343 rows, joined to a category-manager lookup), a unified **customers** table (24,000 rows) and a **store_month** aggregate of sales (2,214 rows). You write each as a Hyper extract and a CSV, run the flow, and verify the outputs in Tableau Desktop. Optionally you publish and schedule the flow on Tableau Cloud.
**Start from:** `Meridian-L2-M01.twbx`, needed in Part D only; the flow itself starts from raw CSV files (see *Rejoining* below)
**Save as:** `Meridian-L2-M02.tfl` (the flow), the output files, and `Meridian-L2-M02.twbx` (the Module 1 workbook with the three Hyper outputs added as separate data sources).

## Before you start

- Files needed (all under `shared-data/data/L1-core/`):
  - `messy/products_export_raw.csv`
  - `customers_regional/customers_west.csv`, `customers_central.csv`, `customers_east.csv`
  - `sales_all.csv`
  - `category_managers.csv` — a 7-row lookup you create in Part C1 (content given there; also in `snippets/category_managers.csv`)
  - Desktop-only path (optional): `shared-data/data/database/meridian.db`
- Software: **Tableau Prep Builder 2025.x** (Creator license) and **Tableau Desktop 2025.x**. Prep Builder is not part of Tableau Public. If you do not have Prep Builder, skip to **Desktop-only path** at the end; it reaches the same three tables and the same checkpoints. **Tableau Public users:** Prep is not available, so take the Desktop-only path; where it connects to the SQLite database (Desktop only) use the aggregated-extract alternative given there, and save to your profile as *Meridian L2 M02* (hidden) instead of a `.twbx`. Creator users on Tableau Cloud can alternatively author the flow in the browser (**Explore → New → Flow**); the steps are the same, but file inputs must be uploaded.
- Concepts from the lecture this lab exercises, in order: the Prep window and the Changes pane (slides "The Prep Builder window", "How a flow thinks"), input step and Data Interpreter ("The input step"), clean operations and Group Values ("Clean step operations", "Group Values: four ways to merge members"), calculations with FLOAT/REPLACE/DATEPARSE/CASE ("Calculated fields in a flow use Tableau syntax"), aggregate step ("The aggregate step"), join and union with their diagnostics ("Join step vs union step", "Reading the join result profile"), output step ("The output step"), parameters and Conductor ("Flow parameters", "Incremental refresh in a flow", "Prep Conductor: scheduling and linked tasks"), Desktop-only alternative ("No Creator license? The Desktop-only alternative").
- Version note: menu labels below are those of Prep Builder 2024–2025 releases. Where a feature exists only in newer versions (the clean step's *Remove duplicates*, date parameters) the lab says so and gives the older method.

### Rejoining if you don't have the previous file

The flow (Parts A–C) needs nothing from Lab 01: it starts from the raw CSV files listed above. Part D opens `Meridian-L2-M01.twbx` and adds the three Hyper outputs to it. If you do not have that file, rebuild the **Meridian Sales** source from `tableau/level-2/starter/README.md` (20 minutes), then do Lab 01 Parts A–D (or at least Parts A–B) so that Returns, Targets and the Category table are in the model; Modules 4, 6 and 7 need them. If time is short, open a new workbook in Part D, save it as `Meridian-L2-M02.twbx`, and use Lab 03's *Rejoining* section when you get there.

---

## Part A: Tomás's product export (≈20 min)

### A1. Input step with the Data Interpreter

1. Open **Tableau Prep Builder**. On the start page click **Connect to Data** (or the **+** next to *Connections*) → **To a File → Text file**. Choose `shared-data/data/L1-core/messy/products_export_raw.csv` and click **Open**.
2. An input step named *products_export_raw* appears in the flow pane. The profile area below shows the input settings. Notice the field names: the first is the junk title line (`Meridian Outfitters - Product Master Export`) and the others are `F2`… or similar. Two junk rows sit above the real header.
3. In the **Settings** tab on the left, under the file connection, tick **Use Data Interpreter**. The field list refreshes to twelve named fields: **Product Id, SKU, Product Name, Category, Subcategory, Brand, Unit Cost ($), List Price, Weight_g, LaunchDate, Status, Color/Size**.
4. Still in the input step, look at the **Data Sample** tab. For a 361-row file the default sample is the whole file; leave it. (Remember this tab for Part C, where the sales file is large.)
5. In the field list, note the data types Prep guessed: **Unit Cost ($)** and **List Price** are **String** (Abc) because of `N/A` and `$`. We fix those in the clean step, not here.

> 📷 _Screenshot: the input step with "Use Data Interpreter" ticked and twelve named fields listed; the row count under the step name reads 361._

> ✅ **Checkpoint A1:** Hover the input step in the flow pane (or read the bottom of the profile area): **361 rows, 12 fields**. Method: 363 lines in the file minus 2 junk rows, counted with Python `pandas.read_csv(..., skiprows=2)`.

### A2. Clean step: group the categories

6. Click the **+** on the right of the input step and choose **Clean Step**. Rename it: double-click the step name and type **Clean Products**.
7. In the profile pane find the **Category** card. It shows 24 distinct values: `Camping`, `CAMPING`, `camping`, `Camping  ` (trailing spaces) and so on.
8. Click the **…** (more options) on the Category card → **Group Values → Common characters**. Prep groups the spellings and shows a paper-clip icon on each grouped value. The card now shows **7** values.
9. Open the grouping editor (**Group Values → Manual Selection**) to inspect what was merged. Check each group's name is the proper-case spelling: **Accessories, Apparel, Camping, Climbing, Footwear, Hiking, Water Sports**. If a group was named after a wrong-case member (e.g. `CAMPING`), double-click the group name and retype it. Click **Done**.
10. If *Common characters* ever leaves a value apart (for example a trailing-space variant), select it and the correct group with Ctrl-click in the editor and click **Group**; or run **Group Values → Spelling** as a second pass.

> ✅ **Checkpoint A2:** The **Category** card shows exactly **7** values. Member counts on the (still duplicated) 361 rows: Apparel 54, Water Sports 52, Camping 51, Climbing 50, Hiking 50, Footwear 54, Accessories 50. Method: pandas `str.strip().str.title()` then `value_counts()` on the 361 rows. (After dedupe in A4 the counts become 53/49/49/48/48/48/48.)

### A3. Clean step: trim, replace, convert, split

11. **Product Name** card → **…** → **Clean → Trim Spaces**. Twenty-six values had leading or trailing spaces; the card now shows the trimmed names.
12. **Unit Cost ($)** card: double-click the value **N/A** in the card and press **Delete**, then **Enter** — or select **N/A** and choose **…** → **Replace with Null**. The value becomes `null` (13 rows).
13. Click the **Abc** type icon on the **Unit Cost ($)** card and choose **Number (decimal)**. Double-click the card title and rename the field **Unit Cost**.
14. **List Price** card: 31 values start with `$`, so changing the type directly would null them. Instead click **Create Calculated Field** on the toolbar (or **…** → **Create Calculated Field → Custom Calculation**), name it **List Price Clean**, and enter:

```text
FLOAT( REPLACE( [List Price], "$", "" ) )
```

15. Click **Save**. Check the new card: it is a decimal with **0** nulls. Remove the old field: **List Price** card → **…** → **Remove**. Rename **List Price Clean** to **List Price**.
16. **Color/Size** card → **…** → **Split Values → Custom Split…**. Separator: ` / ` (space, slash, space). Split off: **All** fields. Click **Split**. Two fields appear, **Color/Size - Split 1** and **Color/Size - Split 2**. Rename them **Color** and **Size**. Remove **Color/Size**.
17. Rename the remaining fields to the clean schema used by `products.csv`: **Product Id → ProductID**, **Product Name → ProductName**, **Unit Cost → UnitCost**, **List Price → ListPrice**. (SKU, Category, Subcategory, Brand, Weight_g, LaunchDate, Status keep their names.) Click the **LaunchDate** type icon and set **Date** if Prep did not already.
18. Open the **Changes** pane (the **>** arrow at the left of the profile pane). You should see about twelve numbered changes in the order you made them. Any of them can be edited later.

> 📷 _Screenshot: the Clean Products step with the Changes pane open, showing Group Values, Trim Spaces, Replace with Null, Change Type, the calculated field, Remove, Custom Split and the renames._

> ✅ **Checkpoint A3:** **UnitCost** card: **13 null** values. **ListPrice** card: **0 nulls**, minimum 15.62, maximum 1,514.99. **Color**: **8** values; **Size**: **6** values (L, M, One Size, S, XL, XS). Method: pandas on the 361 rows, `to_numeric` after `str.replace('$','')`, `nunique()` on each split part.

### A4. Remove the 18 duplicate rows

The export contains 18 exact duplicate rows (361 rows, 343 distinct products). Use **one** of these two methods:

**Method 1 — Aggregate step (works in every version).**

19. Click **+** after *Clean Products* → **Aggregate**. Rename the step **Dedupe Products**.
20. Drag **every** field (all 13: ProductID, SKU, ProductName, Category, Subcategory, Brand, UnitCost, ListPrice, Weight_g, LaunchDate, Status, Color, Size) from the left list into **Grouped Fields**. Leave **Aggregated Fields** empty. Grouping by every field keeps one row per distinct combination, which is exactly "remove exact duplicates".
21. Tip: you can drag the whole field list by selecting the first field, shift-clicking the last, then dragging.

**Method 2 — Remove duplicates on the clean step (recent versions).**

19. In *Clean Products*, click the **…** on the step's toolbar (or right-click the step) and look for **Remove Duplicates** (added in a 2024 release; if your version does not show it, use Method 1). Choose to compare **all fields**. Prep adds a change "Remove duplicate rows" to the Changes pane. If you use this method, you need no Aggregate step; the next step in the flow attaches to *Clean Products*.

> ✅ **Checkpoint A4:** The step after deduplication shows **343 rows**. COUNTD(ProductID) = 343. Category counts: Apparel 53, Water Sports 49, Camping 49, Accessories 48, Climbing 48, Footwear 48, Hiking 48. UnitCost nulls drop from 13 to **12** (one of the N/A rows was a duplicate). Method: pandas `drop_duplicates()` then `groupby('Category').size()`.

---

## Part B: Priya's three regional customer files (≈25 min)

Target schema (the West file's layout, which matches `customers.csv` apart from Region): **CustomerID, FirstName, LastName, Email, Gender, BirthDate, City, State, JoinDate, LoyaltyTier, Segment, MarketingOptIn** — 12 fields.

### B1. Three input steps

22. **+** next to Connections → **Text file** → `customers_regional/customers_west.csv`. Repeat for `customers_central.csv` and `customers_east.csv`. You now have three more input steps. Rename them **West**, **Central**, **East** (double-click the step name).
23. Compare their field lists: West has the target names and ISO dates; Central has `Cust ID, Full Name, E-mail, Joined, DOB, City, ST, Tier, Segment, Gender, Opt In`; East has snake_case names, `customer_name` as "Last, First", `birth_date`/`join_date` as `09-Aug-2015`, `loyalty_tier_code` 0–3 and `marketing_opt_in` 1/0.

> ✅ **Checkpoint B1:** Row counts on the three input steps: **West 10,465**, **Central 5,483**, **East 8,052** (sum 24,000). Method: `wc -l` minus the header line on each file; matches `DATA_DICTIONARY.md`.

### B2. Clean West (the reference layout)

24. **+** after *West* → **Clean Step**, name it **Conform West**.
25. **BirthDate** and **JoinDate**: if their type icon is not a calendar, click it and choose **Date**. ISO strings convert cleanly.
26. **MarketingOptIn** arrives as the strings `True`/`False`. Create a calculated field **MarketingOptIn Bool**:

```text
[MarketingOptIn] = "True"
```

   Remove the original **MarketingOptIn** and rename the new field **MarketingOptIn**. (Changing the type directly to Boolean also works in current versions; the calculation is explicit and version-proof.)
27. Open the **LoyaltyTier** card: four values, **None, Bronze, Silver, Gold** (West counts 4,707 / 3,123 / 1,800 / 835).

### B3. Clean Central

28. **+** after *Central* → **Clean Step**, name it **Conform Central**.
29. **Full Name** → **…** → **Split Values → Custom Split…**, separator a single space, split off **All**. Every Central name is exactly two words. Rename **Full Name - Split 1 → FirstName** and **Full Name - Split 2 → LastName**. Remove **Full Name**.
30. Create calculated field **JoinDate**:

```text
DATEPARSE( "MM/dd/yyyy", [Joined] )
```

31. Create calculated field **BirthDate**:

```text
DATEPARSE( "MM/dd/yyyy", [DOB] )
```

32. Create calculated field **LoyaltyTier**:

```text
CASE [Tier]
    WHEN "none"   THEN "None"
    WHEN "bronze" THEN "Bronze"
    WHEN "silver" THEN "Silver"
    WHEN "gold"   THEN "Gold"
END
```

   (In recent versions `PROPER([Tier])` gives the same result in one call; the CASE documents the mapping.)
33. Create calculated field **MarketingOptIn**:

```text
[Opt In] = "Y"
```

34. Remove **Joined, DOB, Tier, Opt In**. Rename **Cust ID → CustomerID**, **E-mail → Email**, **ST → State**. You should now have the 12 target fields. Check the field order does not matter for the union; names and types do.

> ✅ **Checkpoint B3:** *Conform Central* shows **12 fields**, 5,483 rows; **JoinDate** card is a Date with **0 nulls**; **LoyaltyTier** has four values with counts None 2,437, Bronze 1,719, Silver 908, Gold 419. Method: pandas `to_datetime(format='%m/%d/%Y')` and `value_counts()`.

### B4. Clean East

35. **+** after *East* → **Clean Step**, name it **Conform East**.
36. **customer_name** → **Custom Split…**, separator `, ` (comma, space), split off **All**. The value `Evans, Andrew` gives Split 1 = `Evans` (the last name) and Split 2 = `Andrew`. Rename **customer_name - Split 1 → LastName** and **customer_name - Split 2 → FirstName**. Remove **customer_name**.
37. Create **JoinDate**:

```text
DATEPARSE( "dd-MMM-yyyy", [join_date] )
```

38. Create **BirthDate**:

```text
DATEPARSE( "dd-MMM-yyyy", [birth_date] )
```

39. Check the type of **loyalty_tier_code**: Prep usually reads it as a whole number. Create **LoyaltyTier**:

```text
CASE [loyalty_tier_code]
    WHEN 0 THEN "None"
    WHEN 1 THEN "Bronze"
    WHEN 2 THEN "Silver"
    WHEN 3 THEN "Gold"
END
```

   If the field is a string in your version, write the WHEN values in quotes (`WHEN "0"`).
40. Create **MarketingOptIn**:

```text
[marketing_opt_in] = 1
```

41. Remove **join_date, birth_date, loyalty_tier_code, marketing_opt_in**. Rename **customer_id → CustomerID**, **email → Email**, **gender → Gender**, **city → City**, **state → State**, **segment → Segment**.

> ✅ **Checkpoint B4:** *Conform East* shows **12 fields**, 8,052 rows; **JoinDate** has **0 nulls**; **LoyaltyTier** counts None 3,593, Bronze 2,476, Silver 1,365, Gold 618. Method: pandas `to_datetime(format='%d-%b-%Y')`, crosstab of codes against `customers.csv` tiers.

### B5. Union

42. Drag the *Conform Central* step onto the *Conform West* step and release it on the **Union** drop zone. A **Union** step appears. Drag *Conform East* onto the Union step and release on **Add**.
43. Rename the step **Union Customers**. In the left panel, read **Mismatched Fields**. It should be **empty** (or show "Show only mismatched fields" with nothing listed). If a field is listed, it is spelled differently in one branch: go back to that Conform step and fix the rename, or drag the orphan onto its twin in the pane to merge.
44. Prep adds a **Table Names** field recording the source step of each row. Keep it for now; it is a free Region hint (West file = West + Mountain). Remove it only if you want the output to match `customers.csv` exactly.
45. Check the **LoyaltyTier** card (four values), **MarketingOptIn** (True/False), **JoinDate** (Date, 0 nulls).

> 📷 _Screenshot: the Union Customers step with the Mismatched Fields pane empty, 13 fields (12 + Table Names), and 24,000 rows._

> ✅ **Checkpoint B5:** **24,000 rows**. LoyaltyTier totals: **None 10,737, Bronze 7,318, Silver 4,073, Gold 1,872**. MarketingOptIn **True 14,387**. Customers with JoinDate in **2025: 1,653**. Method: pandas on `customers.csv` (`value_counts`, `JoinDate.str[:4]=='2025'`), which the three files reconstruct exactly.

---

## Part C: Join a lookup; aggregate sales (≈20 min)

### C1. The category-manager lookup

46. Tomás's team assigns a manager to each category. Create `shared-data/data/L1-core/category_managers.csv` in any text editor with exactly this content (also provided as `snippets/category_managers.csv`):

```text
Category,CategoryManager,ManagerEmail
Accessories,Nadia Ferreira,nadia.ferreira@meridianoutfitters.example
Apparel,Owen Blackwood,owen.blackwood@meridianoutfitters.example
Camping,Hana Sato,hana.sato@meridianoutfitters.example
Climbing,Diego Alvarez,diego.alvarez@meridianoutfitters.example
Footwear,Maya Lindqvist,maya.lindqvist@meridianoutfitters.example
Hiking,Ravi Chandran,ravi.chandran@meridianoutfitters.example
Water Sports,Ellie Marsh,ellie.marsh@meridianoutfitters.example
```

47. **+** next to Connections → **Text file** → `category_managers.csv`. Rename the input step **Category Managers**.

### C2. Left join Products to the lookup

48. Drag the *Category Managers* input onto the *Dedupe Products* step (or *Clean Products* if you used Method 2) and release on **Join**. Rename the join step **Join Managers**.
49. In the join settings, check **Applied Join Clauses** reads **Category = Category**. If Prep guessed another pair, click the clause and change both sides to Category.
50. Click the Venn diagram and choose **Left** (all products, matched managers). The left input must be the products step; if Prep put the lookup on the left, click **Swap** (or use **Right** instead).
51. Read **Summary of Join Results**: the Products bar shows **343** included, **0** excluded; the lookup bar shows **7** included, 0 excluded. The join clause value lists show the seven categories on both sides with **no red** (unmatched) values.
52. Add a **Clean Step** after the join, name it **Products Out**. Remove the duplicate **Category-1** field that came from the lookup (keep the products' Category). Field count: 15.

> 📷 _Screenshot: the Join Managers step with the Venn diagram on Left, Applied Join Clauses "Category = Category", and the Summary of Join Results showing 343 and 7 included rows._

> ✅ **Checkpoint C2:** **343 rows**, **0 nulls** in **CategoryManager**. Products managed by Ellie Marsh (Water Sports) = **49**. Method: pandas merge on Category after dedupe; `isna().sum()`; `groupby`.

### C3. Aggregate sales to store × month

53. **+** next to Connections → **Text file** → `shared-data/data/L1-core/sales_all.csv`. Rename the step **Sales**.
54. This file has 169,502 rows. Open the **Data Sample** tab: the default sample may show fewer rows while you design. Either accept it (the final run uses all rows) or choose **Use all data** so the profile counts match the checkpoints during design.
55. In the field list, untick everything except **OrderID, OrderDate, StoreID, LineTotal**. Set **OrderDate** to **Date** if needed.
56. **+** → **Clean Step**, name it **Add Month**. Create calculated field **Month**:

```text
DATETRUNC( "month", [OrderDate] )
```

57. **+** → **Aggregate**, name it **Store Month**. Drag **StoreID** and **Month** into **Grouped Fields**. Drag **LineTotal** into **Aggregated Fields** and keep **SUM**; drag **OrderID** into **Aggregated Fields** and change its aggregation to **Count Distinct**.
58. **+** → **Clean Step**, name it **Store Month Out**. Rename **LineTotal → Revenue** and **OrderID → Orders**.

> ✅ **Checkpoint C3:** **2,214 rows** (if you kept the default sample during design, the count may be lower until you run the flow in Part D). SUM(Revenue) = **$50,613,219.96**; SUM(Orders) = **108,695**; rows with Month in 2025 = **475**; the WEB row for July 2025 shows Revenue **$733,155.91** and **1,220** orders. Method: pandas `groupby(['StoreID', OrderDate.dt.to_period('M')])`; 36 stores trade all 58 months (2,088 rows) + S024 52 + S037 29 + S038 17 + S039 28 = 2,214.

---

## Part D: Outputs and verification (≈10 min)

59. **+** after *Products Out* → **Output**. In the output pane choose **Save to file**, **Output type: Tableau Data Extract (.hyper)**, browse to the folder where you keep your lab files, name it **meridian_clean_products.hyper**. Write option **Create table**. Rename the step **Out Products hyper**.
60. Add a second **Output** after *Products Out*: **Save to file**, type **CSV**, name **products_clean.csv**. (A flow can have as many outputs as you like; each writes one table. Prep writes one table per .hyper file, so the three tables below become three Hyper files that together form the "meridian_clean" output set.)
61. Repeat for *Union Customers*: **meridian_clean_customers.hyper** and **customers_clean.csv**.
62. Repeat for *Store Month Out*: **meridian_clean_store_month.hyper** and **store_month.csv**.
63. **File → Save As** → `Meridian-L2-M02.tfl` in your lab folder. (Choose **.tflx** instead if you want the input files packaged with the flow for a colleague.)
64. Click **Run Flow** (the ▶ at the top of the flow pane) → **All outputs** (or run each output step's ▶). Prep processes every row, not the sample, and reports each output's row count when it finishes.
65. Open **Tableau Desktop** and open `Meridian-L2-M01.twbx` (the Module 1 workbook with the **Meridian Sales** multi-fact model). **Data → New Data Source → More…** and choose `meridian_clean_products.hyper`. Repeat **Data → New Data Source** for `meridian_clean_customers.hyper` and `meridian_clean_store_month.hyper`. Rename the three new data sources (right-click the name at the top of the Data pane → **Rename**) **Products Clean**, **Customers Clean** and **Store Month**. Leave **Meridian Sales** exactly as it was: do not relate or join the new tables to it; they are separate reference sources.
66. On a sheet for each data source, drag the table's **Count** (or **Number of Records** / `Migrated Data (Count)`) to Text and read the row count. For *Store Month*, also drag **Revenue** to Text.
67. **File → Save As** → `Meridian-L2-M02.twbx`. The packaged workbook now holds four data sources: Meridian Sales plus the three Prep outputs. **[Public]** Save to your profile as *Meridian L2 M02* and hide it from the gallery.

> 📷 _Screenshot: the finished flow with three input branches, the join, two aggregates and six output steps; the run summary lists 343, 24,000 and 2,214 rows._

> ✅ **Checkpoint D:** In Desktop, **Products Clean = 343 rows**, **Customers Clean = 24,000 rows**, **Store Month = 2,214 rows** with SUM(Revenue) **$50,613,219.96**, which equals the grand total in `REFERENCE_NUMBERS.md`, and on the **Meridian Sales** source Sales (Count) still reads **169,502**. The three CSVs have the same row counts plus a header line.

---

## Part E (optional): Publish, schedule, parameterise (≈15 min; needs Tableau Cloud with Data Management)

68. **Parameter.** In Prep Builder click the **Parameters** icon on the toolbar → **Create Parameter**. Name **Source Folder**, type **String**, current value the full path of your `L1-core` folder (e.g. `C:\data\L1-core`). Allowable values: **All**.
69. On each file input step, open the **Settings** tab and click the parameter icon beside the file path; replace the folder part of the path with the parameter so the path reads `<Source Folder>\messy\products_export_raw.csv` and so on. Run one output to confirm nothing changed. Now the flow moves between machines by changing one value.
70. **Publish.** **Server → Sign In** to your Tableau Cloud site. **Server → Publish Flow**. Choose the **Dev** project (or any project you own), name **Meridian Clean**. For file inputs Cloud cannot reach a laptop path, so the publish dialog offers to **upload** the files with the flow (packaged inputs) — accept, or repoint the inputs to a published data source or cloud storage. Click **Publish**.
71. **Schedule.** On the flow's page in Tableau Cloud, open **Scheduled Tasks → New Task**. Pick a schedule (e.g. daily 02:00), **Full refresh**, and set the **Source Folder** parameter value for the server environment. Save. If your site lacks Data Management, the tab shows **Run Now** only; run it once manually.
72. **Linked task (Data Management).** **New Linked Task**: step 1 *Meridian Clean*, step 2 any other flow you own; choose **Stop remaining tasks** on failure. This is how a customers flow can run before a sales flow that depends on it.
73. Check **Run History** after the first run and confirm the three published outputs (or the packaged file outputs) show the Part D counts.

> ✅ **Checkpoint E:** The flow page in Tableau Cloud lists one successful run; the published data source *Products Clean* (if you chose publish-as-data-source) shows 343 rows when opened in web authoring.

---

## Desktop-only path (no Prep Builder)

You can reach the same three tables in Tableau Desktop. Use the Level 1 Module 3 techniques for products and customers, and custom SQL on the SQLite database (or, in Tableau Public, an aggregated extract) for the aggregate. Build each table as a **new data source inside `Meridian-L2-M01.twbx`** (**Data → New Data Source**), name them **Products Clean**, **Customers Clean** and **Store Month**, create an extract for each (**Data → Extract Data**) and save as `Meridian-L2-M02.twbx`; the packaged workbook then carries three `.hyper` extracts equivalent to the flow outputs, next to the untouched Meridian Sales source. **Tableau Public:** everything below works except the database connection in step 12; use step 12b instead, and save to your profile as *Meridian L2 M02* (hidden).

**Products (343 rows).**

1. **Connect → Text file** → `messy/products_export_raw.csv`. In the left panel tick **Use Data Interpreter** (361 rows).
2. **Color/Size** header → **▾ → Custom Split…**, separator ` / `, All columns. Rename the two results **Color** and **Size**.
3. **Unit Cost ($)** type icon → **Number (decimal)**: 13 nulls (expected).
4. Create calculated field **ListPrice**: `FLOAT( REPLACE( TRIM([List Price]), "$", "" ) )` and hide the raw field.
5. **Category**: right-click the header → **Create Group** and group the 24 spellings into 7 (or create the **Category Clean** CASE calculation from Lab L1-03: `CASE UPPER(TRIM([Category])) WHEN "CAMPING" THEN "Camping" … END`).
6. **ProductName**: `TRIM([Product Name])`.
7. Duplicates: Desktop cannot delete rows on the Data Source page. Either (a) **Extract → Edit → Aggregate data for visible dimensions** after hiding nothing but keeping all fields (which collapses exact duplicates on extract), or (b) connect to `shared-data/data/database/meridian.db` (Tableau Desktop only: **Other Databases (JDBC)** with the SQLite JDBC driver, or an ODBC SQLite driver) and use **New Custom SQL**: `SELECT DISTINCT * FROM Products` (343 rows). Option (b) skips the cleaning because the database table is already clean; it is the fast way to get the 343-row table if you only need the output.
8. Join to the lookup: on the Data Source page, double-click the products table to open the physical layer, drag `category_managers.csv` beside it, set a **Left** join on Category = Category Clean (or Category after grouping). Check 343 rows.

**Customers (24,000 rows).**

9. **Connect → Text file** → `customers_regional/customers_west.csv`. Drag `customers_central.csv` **under** the West table on the canvas until **Drag table to union** appears; repeat for `customers_east.csv`. (Or use **New Union → Wildcard** with pattern `customers_*.csv`.)
10. Desktop unions match columns by name, so you get ~34 columns with nulls. Merge them: on the Data Source page select a pair of equivalent columns (Ctrl-click headers, e.g. `Email` and `E-mail`), **▾ → Merge Mismatched Fields**; repeat for each pair, then for the triples. Alternatively build each clean field as a calculation that coalesces the three sources, for example:

```text
// JoinDate
IFNULL( [JoinDate],
  IFNULL( DATEPARSE("MM/dd/yyyy", [Joined]),
          DATEPARSE("dd-MMM-yyyy", [join_date]) ) )
```

```text
// LoyaltyTier
IFNULL( [LoyaltyTier],
  IFNULL( CASE [Tier] WHEN "none" THEN "None" WHEN "bronze" THEN "Bronze"
                      WHEN "silver" THEN "Silver" WHEN "gold" THEN "Gold" END,
          CASE [loyalty_tier_code] WHEN 0 THEN "None" WHEN 1 THEN "Bronze"
                                   WHEN 2 THEN "Silver" WHEN 3 THEN "Gold" END ) )
```

```text
// FirstName
IFNULL( [FirstName],
  IFNULL( TRIM(SPLIT([Full Name], " ", 1)), TRIM(SPLIT([customer_name], ", ", 2)) ) )
```

```text
// LastName
IFNULL( [LastName],
  IFNULL( TRIM(SPLIT([Full Name], " ", 2)), TRIM(SPLIT([customer_name], ", ", 1)) ) )
```

```text
// MarketingOptIn
IFNULL( [MarketingOptIn] = "True",
  IFNULL( [Opt In] = "Y", [marketing_opt_in] = 1 ) )
```

11. Hide the raw columns. Verify 24,000 rows and the Checkpoint B5 tier counts on a sheet.

**Store × month aggregate (2,214 rows).**

12. **Tableau Desktop:** connect to `shared-data/data/database/meridian.db` (ODBC SQLite driver, or **Other Databases (JDBC)** with the SQLite JDBC jar; see `shared-data/DATA_DICTIONARY.md`). Drag **New Custom SQL** onto the canvas and paste:

```sql
SELECT
    StoreID,
    date(OrderDate, 'start of month')  AS Month,
    SUM(LineTotal)                     AS Revenue,
    COUNT(DISTINCT OrderID)            AS Orders
FROM Sales
GROUP BY StoreID, date(OrderDate, 'start of month')
```

12b. **Without a database connection (Tableau Public, or no SQLite driver):** **Data → New Data Source → Text file** → `sales_all.csv`. In the Data pane hide every field except **StoreID**, **OrderDate** and **LineTotal** (select them, right-click → **Hide**). Choose **Extract** (top right) → **Edit** → tick **Aggregate data for visible dimensions** and **Roll up dates to → Month** → **OK**, and create the extract. The result has **2,214 rows** and SUM(LineTotal) = **$50,613,219.96**; an Orders column (COUNT DISTINCT) cannot be produced by an aggregated extract, so skip that part of the checkpoint. Module 10 uses this same technique on purpose.
13. Set **Month** to type Date. Verify **2,214 rows**, SUM(Revenue) **$50,613,219.96**, SUM(Orders) **108,695** (custom SQL path only). Method: the same query run with Python `sqlite3` against the shipped database.
14. For each of the three new data sources choose **Extract**, then **File → Save As** `Meridian-L2-M02.twbx`. The packaged workbook now contains the Meridian Sales model plus three `.hyper` extracts equivalent to the flow outputs.

---

## Wrap-up

- Save the flow as `Meridian-L2-M02.tfl` (plus the six output files) and the Module 1 workbook, with the three outputs added as data sources, as `Meridian-L2-M02.twbx`.
- What you built: a three-branch flow that cleans and deduplicates products (343), conforms and unions customers from three layouts (24,000), joins a lookup with a verified left join, aggregates 169,502 sales lines to 2,214 store-months, and writes Hyper and CSV outputs; optionally published, parameterised and scheduled.
- What's next: Module 3 (LOD expressions I) opens `Meridian-L2-M02.twbx` and works in the **Meridian Sales** source. *Products Clean*, *Customers Clean* and *Store Month* stay in the workbook as reference tables: *Store Month* is a quick check for Module 5's Rolling 12M, and Module 10 rebuilds the same aggregate as an aggregated extract.

## Stretch goals

1. **Break the join on purpose.** Edit `category_managers.csv` so the last row reads `Watersports` instead of `Water Sports`, refresh the input (right-click → **Refresh**), and read the join step. — *Answer:* The Summary of Join Results shows Products 343 included (left join keeps them) but the lookup bar shows 6 included, 1 excluded; `Watersports` appears in red in the lookup's Category list and **CategoryManager** has **49** nulls (the Water Sports products). Switching to Inner drops the result to **294** rows. Fix by clicking the red value and editing it, or with Group Values on the lookup. Restore the file afterwards.
2. **Add Region to customers.** In *Union Customers* create **Region**: `CASE [State] WHEN "AZ" THEN "West" WHEN "WA" THEN "West" WHEN "NV" THEN "West" WHEN "CA" THEN "West" WHEN "UT" THEN "West" WHEN "OR" THEN "West" WHEN "ID" THEN "West" WHEN "CO" THEN "Mountain" WHEN "NM" THEN "Mountain" WHEN "MT" THEN "Mountain" WHEN "WY" THEN "Mountain" WHEN "TX" THEN "Central" WHEN "MN" THEN "Central" WHEN "MI" THEN "Central" WHEN "WI" THEN "Central" WHEN "IL" THEN "Central" WHEN "MO" THEN "Central" WHEN "OH" THEN "Central" ELSE "East" END`. — *Answer:* Region counts **West 6,751, Mountain 3,714, Central 5,483, East 8,052**, matching `customers.csv`. Method: pandas `groupby('Region').size()` on `customers.csv`.
3. **Pivot Lena's budget in Prep.** Add `messy/store_budget_2026_wide.csv` as an input, add a **Pivot** step, choose **Columns to Rows**, tick **Use wildcard search to pivot** with pattern `Budget`, and rename *Pivot1 Names → Month*, *Pivot1 Values → Budget*. — *Answer:* **480 rows** (40 stores × 12 months), SUM(Budget) **$50,881,000**, as in Lab L1-03 Part C. Strip the word with `REPLACE([Month], "Budget ", "")`.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Input step shows one field with the title text and others named F2… | Data Interpreter not ticked | Input step → **Settings** → tick **Use Data Interpreter** |
| Category grouping produced 8 or more values | A trailing-space variant or a mis-named group | **Group Values → Manual Selection**: drag the stray value into its group; rename the group to proper case |
| ListPrice has 31 nulls | Type changed directly instead of REPLACE then FLOAT | Delete the type change in the Changes pane; create `FLOAT(REPLACE([List Price], "$", ""))` |
| JoinDate is all null in Central or East | Wrong DATEPARSE pattern (lowercase `mm` = minutes; `MMM` needed for `Aug`) | Central `"MM/dd/yyyy"`, East `"dd-MMM-yyyy"`; patterns are case sensitive |
| Mismatched Fields pane lists `Email`, `E-mail`, `email` (or similar) | A rename missed in one Conform step | Fix the rename upstream, or drag the orphan fields onto each other in the pane to merge |
| Union has 13 fields but one shows nulls for one source | Same-name fields have different types (string vs date) | Set the type in the Conform step so all three branches agree before the union |
| Join result is 294 rows or CategoryManager has nulls | Inner join, or a lookup value spelled differently | Set join type **Left**; check for red values in the join clause lists and fix the lookup |
| Store Month shows fewer than 2,214 rows while designing | Input sampled (Data Sample tab) | Normal; **Run Flow** processes all rows. Or set **Use all data** on the Sales input |
| Output step is greyed or Run fails with a path error | Output folder not writable, or a file is open in Desktop | Close the Hyper in Desktop (it locks the file) and rerun |

## Answer key

All formulas used in this lab, in order:

```text
// A3 — List Price (Prep clean step)
List Price Clean = FLOAT( REPLACE( [List Price], "$", "" ) )
// A3 — Custom Split generates the equivalent of:
Color = TRIM( SPLIT( [Color/Size], " / ", 1 ) )
Size  = TRIM( SPLIT( [Color/Size], " / ", 2 ) )

// B2 — West
MarketingOptIn = [MarketingOptIn] = "True"

// B3 — Central
FirstName = TRIM( SPLIT( [Full Name], " ", 1 ) )     // via Custom Split
LastName  = TRIM( SPLIT( [Full Name], " ", 2 ) )
JoinDate  = DATEPARSE( "MM/dd/yyyy", [Joined] )
BirthDate = DATEPARSE( "MM/dd/yyyy", [DOB] )
LoyaltyTier = CASE [Tier] WHEN "none" THEN "None" WHEN "bronze" THEN "Bronze"
                          WHEN "silver" THEN "Silver" WHEN "gold" THEN "Gold" END
MarketingOptIn = [Opt In] = "Y"

// B4 — East
LastName  = TRIM( SPLIT( [customer_name], ", ", 1 ) ) // via Custom Split
FirstName = TRIM( SPLIT( [customer_name], ", ", 2 ) )
JoinDate  = DATEPARSE( "dd-MMM-yyyy", [join_date] )
BirthDate = DATEPARSE( "dd-MMM-yyyy", [birth_date] )
LoyaltyTier = CASE [loyalty_tier_code] WHEN 0 THEN "None" WHEN 1 THEN "Bronze"
                                       WHEN 2 THEN "Silver" WHEN 3 THEN "Gold" END
MarketingOptIn = [marketing_opt_in] = 1

// C3 — Sales
Month = DATETRUNC( "month", [OrderDate] )
// Aggregate step: Grouped = StoreID, Month; Aggregated = SUM(LineTotal) → Revenue,
//                 COUNT DISTINCT(OrderID) → Orders

// Desktop-only path — coalescing calculations (see section) and the custom SQL:
SELECT StoreID, date(OrderDate, 'start of month') AS Month,
       SUM(LineTotal) AS Revenue, COUNT(DISTINCT OrderID) AS Orders
FROM Sales GROUP BY StoreID, date(OrderDate, 'start of month')

// Stretch 2 — Region (abbreviated; full CASE in the stretch goal)
Region = CASE [State] WHEN "AZ" THEN "West" ... ELSE "East" END
```

Non-formula settings: Group Values → Common characters on Category (7 groups, proper case); Trim Spaces on Product Name; Replace with Null on `N/A`; type Unit Cost → Number (decimal); Aggregate *Dedupe Products* grouped by all 13 fields (or Remove Duplicates); join **Left**, clause Category = Category; union of Conform West + Central + East with an empty Mismatched Fields pane; outputs Create table.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | 361 rows, 12 fields after Data Interpreter |
| A2 | 7 Category values (on 361 rows: Apparel 54, Footwear 54, Water Sports 52, Camping 51, Climbing 50, Hiking 50, Accessories 50) |
| A3 | UnitCost 13 nulls; ListPrice 0 nulls (15.62–1,514.99); 8 colors; 6 sizes |
| A4 | 343 rows; categories 53/49/49/48/48/48/48; UnitCost 12 nulls |
| B1 | West 10,465; Central 5,483; East 8,052 |
| B3 | Central: 12 fields, JoinDate 0 nulls; tiers 2,437 / 1,719 / 908 / 419 |
| B4 | East: 12 fields, JoinDate 0 nulls; tiers 3,593 / 2,476 / 1,365 / 618 |
| B5 | 24,000 rows; None 10,737, Bronze 7,318, Silver 4,073, Gold 1,872; opt-in True 14,387; joined in 2025 = 1,653 |
| C2 | 343 rows; 0 null CategoryManager; Ellie Marsh 49 products |
| C3 | 2,214 rows; Revenue $50,613,219.96; Orders 108,695; 475 rows in 2025; WEB 2025-07 = $733,155.91 / 1,220 orders |
| D | Desktop: 343 / 24,000 / 2,214 rows; Store Month SUM(Revenue) $50,613,219.96; Meridian Sales still 169,502 lines |
| E | One successful scheduled run; published Products Clean = 343 rows |
| Stretch 1 | Left: 49 null managers; Inner: 294 rows |
| Stretch 2 | West 6,751; Mountain 3,714; Central 5,483; East 8,052 |
| Stretch 3 | 480 rows; $50,881,000 |
