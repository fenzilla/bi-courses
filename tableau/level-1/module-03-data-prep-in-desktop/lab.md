# Lab 03: Data preparation in Desktop

**Course:** Tableau · Level 1 · Module 03
**Time:** 75–90 minutes (Part A ≈ 35 min, Part B ≈ 30 min, Part C ≈ 15 min)
**Stakeholder request:** Tomás Reyes, Merchandising Director, asks: "Our ERP team sent me a raw product export and it is a mess. Can you get it into Tableau so I can trust the categories and prices, and while you are in there, set up the sales workbook so I can drill from category down to product and compare our house brand to the partner brands?" Lena Okafor adds: "And please load the 2026 store budget file. It has one column per month, which Tableau hates."
**You will build:** Three data sources in one workbook: a cleaned *Products Raw* source (Data Interpreter, custom split, type fixes, a CASE calculation), the enriched *Meridian Sales* source (hierarchies, geographic roles, a group, bins, a set, aliases) and a pivoted *Store Budget 2026* source.
**Start from:** `Meridian-L1-M02.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M03.twbx`

## Before you start

- Files needed:
  - `shared-data/data/L1-core/messy/products_export_raw.csv`
  - `shared-data/data/L1-core/messy/store_budget_2026_wide.csv`
  - Your `Meridian-L1-M02.twbx` from Lab 02 (contains the data source **Meridian Sales**)
- Concepts from the lecture this lab exercises, in order: data types and changing them (slides "The six data types and their icons", "Changing a data type: three places, one result"), dimension vs measure and discrete vs continuous ("Dimension or measure?", "Discrete vs continuous"), geographic roles ("Geographic roles"), aliases ("Aliases: rename a value, keep the data"), Describe and View Data ("Know your field: Describe and View Data"), hierarchies ("Hierarchies: drill from the top down"), groups ("Groups: merge members into a new dimension"), bins ("Bins: turn a measure into ranges"), sets ("Sets: in or out"), Data Interpreter ("The Data Interpreter: junk rows at the top"), splits and SPLIT() ("Splitting a combined column: three ways", "SPLIT and friends in a calculated field"), pivot ("Pivot: columns to rows").
- Field names: in **Meridian Sales** this lab uses the spaced names from Module 2 (`Line Total`, `Unit Price`, `Product Name`, `Store ID`). The two new sources you connect here (**Products Raw** and **Store Budget 2026**) keep whatever headers their files carry (`Product Id`, `Unit Cost ($)`, `StoreID`).
- **Tableau Public users:** everything in this lab works in Tableau Public. "Save" means **File → Save to Tableau Public As…**, name it "Meridian L1 M03" and hide it from your profile. Public shows the Data Source page the same way as Desktop.
- Module 4 opens this file and expects these exact names: hierarchies **Product** and **Location**, a group field **Brand Type**, and a data source named **Products Raw**. Spell them exactly.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop. **Connect → Text file**, choose `shared-data/data/L1-core/sales_all.csv` (the single-file equivalent of the Module 2 union).
2. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` from the left panel onto the canvas one at a time, next to `sales_all.csv`, so that Tableau creates relationships (orange "noodles"). Accept the suggested keys: ProductID, StoreID, CustomerID.
3. Rename the data source (click its name at the top left of the Data Source page) to **Meridian Sales**.
4. Rename the fields with spaces as in the Module 2 rename table (Lab 2, Part D step 28): at minimum `LineTotal` → **Line Total**, `LineCost` → **Line Cost**, `UnitPrice` → **Unit Price**, `OrderDate` → **Order Date**, `ProductName` → **Product Name**, `StoreName` → **Store Name**, `ProductID` → **Product ID**, `StoreID` → **Store ID**, `CustomerID` → **Customer ID**. Convert **Product ID** to a dimension.
5. Choose **Extract** at the top right and click **Sheet 1** to create it when prompted.

You now have everything Part B needs. You will have 169,502 rows; SUM(Line Total) = $50,613,219.96.

---

## Part A: Tomás's raw product export (≈35 min)

### A1. Connect and run the Data Interpreter

1. Open `Meridian-L1-M02.twbx`. Go to **Data → New Data Source → Text file** and open `shared-data/data/L1-core/messy/products_export_raw.csv`.
2. Look at the grid. The columns are named **F1** to **F12** (or the first column is named after the title line), and the real header names sit in the second data row. This is what two junk rows do.
3. In the left panel, under the connection name, tick **Use Data Interpreter**.
4. The grid refreshes. The column headers now read **Product Id, SKU, Product Name, Category, Subcategory, Brand, Unit Cost ($), List Price, Weight_g, LaunchDate, Status, Color/Size**.
5. Optional: click **Review the results**. Tableau opens an Excel workbook that highlights the rows it kept and the two it discarded. Close it without saving.
6. Click the data source name at the top left (it reads *products_export_raw*) and rename it to **Products Raw**.
7. Make sure the connection type at the top right is **Live** for now (a CSV is small; we will extract at the end).

> 📷 _Screenshot: Data Source page with "Use Data Interpreter" ticked, 12 named columns, and "361 rows" shown at the top right of the grid._

> ✅ **Checkpoint A1:** The top right of the grid reads **361 rows**. The two junk lines are gone. Method: 363 lines in the file minus 2 junk rows; counted with Python `pandas.read_csv(..., skiprows=2)`.

### A2. Custom split Color/Size

8. Scroll right to the **Color/Size** column. Hover its header and click the small **▾** dropdown that appears, then choose **Custom Split…**.
9. In the dialog, set **Use the separator** to a space, a slash and a space: ` / ` (three characters). Set **Split off** to **All** columns. Click **OK**.
10. Two new columns appear at the right, named **Color/Size - Split 1** and **Color/Size - Split 2**, each with an `=` in its icon (they are calculated fields).
11. Double-click the header **Color/Size - Split 1** and rename it **Color**. Rename **Color/Size - Split 2** to **Size**.
12. Right-click the **Color** header and choose **Edit Calculation…** (or **Edit** on the Data pane later). Note what Tableau wrote for you; it is equivalent to:

```text
TRIM( SPLIT( [Color/Size], " / ", 1 ) )
```

> ✅ **Checkpoint A2:** Create a sheet (click the **Sheet 1** tab or the new-sheet icon), drag **Color** to Rows: **8 distinct colors**. Replace it with **Size**: **6 sizes** (L, M, One Size, S, XL, XS). Method: pandas `str.split(' / ')` on all 361 rows, `nunique()` of each part.

### A3. Fix the numeric types and count what breaks

13. Back on the Data Source page, look at the icon above **Unit Cost ($)**: it is **Abc** (string) because the column contains the text `N/A`. Click the icon and choose **Number (decimal)**.
14. Do the same for **List Price**: it is Abc because 31 values start with `$`. Click the icon and choose **Number (decimal)**.
15. Tableau converts what it can. Every `N/A` and every `$34.99`-style value becomes **null**. Nothing warns you. Go to a sheet to measure the damage.
16. On a new sheet (rename it **A3 Null check**), drag **Product Id** to Text on the Marks card and change the aggregation to **COUNT** (right-click the pill → **Measure → Count**). It reads **361**.
17. Drag **Unit Cost ($)** to Text as well and set it to **Count** (COUNT ignores nulls). Then drag **List Price**, also **Count**.
18. The null counts are the differences: 361 − COUNT(Unit Cost) and 361 − COUNT(List Price). Alternatively, create a calculated field and drag it to Text:

```text
// Null Unit Costs
SUM( IF ISNULL([Unit Cost ($)]) THEN 1 ELSE 0 END )
```

```text
// Null List Prices
SUM( IF ISNULL([List Price]) THEN 1 ELSE 0 END )
```

19. Rename the fields on the Data Source page by double-clicking the headers: **Unit Cost ($)** → **Unit Cost**, **List Price** stays as is.

> ✅ **Checkpoint A3:** COUNT(Product Id) = **361**. Null Unit Costs = **13** (12 distinct products; one of the `N/A` rows is a duplicate row). Null List Prices = **31** (30 distinct products). Method: pandas `to_numeric(errors='coerce').isna().sum()` on the 361 rows; distinct counts on the 343 de-duplicated rows. If your sheet shows 12 and 30, you are counting after removing duplicates, which is also correct for the de-duplicated product list.

**Why we accept the nulls for now.** The correct fix for the `$` values is a calculated field `FLOAT(REPLACE([List Price (string)], "$", ""))` on the original string column, which you learn in Module 7. The *stretch goal* below walks through it. For the `N/A` rows there is no recoverable value; null is honest.

### A4. Fix Category casing with a calculated field

20. Right-click **Category** in the Data pane and choose **Describe…**. Under *Domain* click **Load**. You see **24 distinct values** such as `CAMPING`, `camping`, `Camping  ` (trailing spaces) and `Water Sports`. Close the dialog.
21. Excel users would reach for `PROPER()`. **Tableau has no PROPER function.** The usual imitation is to upper-case the first letter and lower-case the rest. Create it to see why it is not enough: **Analysis → Create Calculated Field…**, name it **Category Naive**:

```text
TRIM( UPPER(LEFT([Category],1)) + LOWER(MID([Category],2)) )
```

22. Drag **Category Naive** to Rows on a new sheet. There are 7 rows, but one reads **Water sports** with a lower-case *s*. The imitation only capitalises the first word.
23. Create the field you will actually keep. **Analysis → Create Calculated Field…**, name it **Category Clean**:

```text
CASE UPPER(TRIM([Category]))
    WHEN "ACCESSORIES"  THEN "Accessories"
    WHEN "APPAREL"      THEN "Apparel"
    WHEN "CAMPING"      THEN "Camping"
    WHEN "CLIMBING"     THEN "Climbing"
    WHEN "FOOTWEAR"     THEN "Footwear"
    WHEN "HIKING"       THEN "Hiking"
    WHEN "WATER SPORTS" THEN "Water Sports"
    ELSE "Unknown: " + TRIM([Category])
END
```

24. Replace **Category Naive** on Rows with **Category Clean**. Drag **Product Id** to Text and set it to **Count (Distinct)** (right-click → Measure → Count (Distinct)). Rename the sheet **A4 Category Clean**.
25. Right-click **Category Naive** in the Data pane and **Delete** it; it has served its purpose. Right-click **Category** (the raw one) → **Hide** so nobody uses it by mistake.

> ✅ **Checkpoint A4:** Exactly **7 rows**, all properly cased, no "Unknown" row. COUNTD(Product Id) per category: Accessories 48, Apparel 53, Camping 49, Climbing 48, Footwear 48, Hiking 48, Water Sports 49 (sum 343). Method: pandas `strip().title()` on Category then `groupby().ProductId.nunique()`; `title()` happens to be correct for these seven names.

### A5. Prove the duplicates

26. On a new sheet named **A5 Duplicates**, drag **Product Id** to Text twice. Set the first pill to **Count** and the second to **Count (Distinct)**.
27. Read the two numbers: 361 rows but only 343 distinct products. The difference, 18, is the number of exact duplicate rows the ERP export contains. Tableau does not remove duplicates for you at the data source; in Module 7 you learn to work around them with `COUNTD` and, in Level 2, with LOD expressions or Tableau Prep.
28. Right-click **Product Id** in the Data pane and **Convert to Dimension** (it was guessed as a measure because it is numeric). Right-click **Weight_g** and confirm it is a measure, which is correct.
29. Check **LaunchDate**: its icon should be a calendar. If it shows Abc, click the icon on the Data Source page and choose **Date**.

> ✅ **Checkpoint A5:** COUNT(Product Id) = **361**, COUNTD(Product Id) = **343**, difference **18**. Method: pandas `len(df)`, `df['Product Id'].nunique()`, `df.duplicated().sum()`.

---

## Part B: Enrich Meridian Sales (≈30 min)

Switch to the **Meridian Sales** data source (click it at the top of the Data pane). All Part B work is in this source. Where this lab says *Products*, *Stores*, *Sales* it means the tables inside Meridian Sales.

### B1. Hierarchies

30. In the Data pane, find **Subcategory** (Products table) and drag it directly onto **Category**. In the *Create Hierarchy* dialog, name it **Product** and click OK.
31. Drag **Product Name** onto the **Product** hierarchy, below **Subcategory**. The order must read Category → Subcategory → Product Name. Drag within the hierarchy to reorder if needed.
32. Find **State** (Stores table) and drag it onto **Region**. Name the hierarchy **Location**. Drag **City** into it below **State**. Order: Region → State → City.
33. New sheet, rename it **B1 Drill**. Drag **Category** to Rows and **Line Total** to Text. Click the **+** on the Category pill to drill to Subcategory. Click **+** again to drill to Product Name. Click **−** twice to collapse.

> 📷 _Screenshot: Data pane showing the Product hierarchy (Category, Subcategory, Product Name) and the Location hierarchy (Region, State, City) with their hierarchy icons._

> ✅ **Checkpoint B1:** With Category drilled to Subcategory, the view shows **35 rows** (5 subcategories × 7 categories). Fully collapsed, Water Sports = **$19,838,886.94**. Method: REFERENCE_NUMBERS "Revenue by category"; Subcategory count from DATA_DICTIONARY.

### B2. Geographic roles

34. In the Data pane, right-click **State** → **Geographic Role → State/Province**. Its icon becomes a globe, and two generated fields, **Latitude (generated)** and **Longitude (generated)**, appear under Measures.
35. Right-click **City** → **Geographic Role → City**.
36. New sheet named **B2 Map**. Double-click **State**. Tableau draws a map of the United States with a mark per state.
37. Drag **City** to Detail on the Marks card. The marks now sit on cities. Drag **Line Total** to Size.
38. Look at the bottom-right corner of the map. If it says *n unknown*, click it → **Edit Locations…** and inspect. With State in the view, Portland (OR) and Richmond (VA) resolve correctly.

> ✅ **Checkpoint B2:** The map shows marks in **27 states** and **38 cities**. There is a Denver mark that is larger than expected because the WEB store is coded City = Denver, State = CO; filter **Channel** to **Store** (drag Channel to Filters, tick Store) and the Denver mark shrinks to the physical store only. Method: `stores.csv` distinct State and City counts with pandas.

### B3. Group: Brand Type

39. Right-click **Brand** (Products table) → **Create → Group…**.
40. In the dialog, click **Meridian** and press **Group**. Tableau names the group *Meridian*; type over it with **House**.
41. Click **Aurora**, then shift-click **TrailWorks** to select the other seven brands, and press **Group**. Rename the group **Partner**.
42. At the top of the dialog, change *Field Name* to **Brand Type**. Leave **Include 'Other'** unticked (every member is grouped). Click **OK**.
43. New sheet named **B3 Brand Type**. Drag **Brand Type** to Rows, **Line Total** to Text. Right-click the Line Total pill → **Format…**, set Numbers to **Currency (Standard)**. Better: right-click **Line Total** in the Data pane → **Default Properties → Number Format → Currency (Standard)** so every sheet gets it (Module 1 set this on the old data source; Meridian Sales needs it set once).

> ✅ **Checkpoint B3:** House = **$15,987,709.41**, Partner = **$34,625,510.55**, total **$50,613,219.96**. Method: House = REFERENCE_NUMBERS "Revenue by brand" Meridian row; Partner = grand total minus House; verified with pandas merge of sales_all and products, grouped by `Brand == 'Meridian'`.

### B4. Bins and a histogram

44. Right-click **Unit Price** (Sales table) → **Create → Bins…**.
45. The dialog shows Min **15.62** and Max **1,514.99**. Set **Size of bins** to **50**. Leave the name **Unit Price (bin)**. Click OK. The bin field appears under Dimensions with a histogram icon.
46. Right-click **Unit Price** → **Default Properties → Aggregation → Average**. From now on dragging Unit Price out gives AVG, which is what a price should do.
47. New sheet named **B4 Histogram**. Drag **Unit Price (bin)** to Columns. Drag **Sales (Count)** (the auto-generated count field at the bottom of the Sales table, called *sales_all.csv (Count)* if you rejoined from the single file) to Rows.
48. Right-click the **Unit Price (bin)** pill on Columns → **Show Missing Values** so empty bands still appear on the axis.
49. Hover the tallest bar.

> ✅ **Checkpoint B4:** **28 non-empty bins**. The tallest bar is the **100** bin (100.00–149.99) with **26,164** order lines; the **0** bin has 19,217 and the **50** bin 25,992. Total of all bars = 169,502. Method: pandas `(UnitPrice // 50 * 50).value_counts()`.

### B5. A computed set

50. Right-click **Product Name** → **Create → Set…**. Name it **Top 10 Products by Revenue**.
51. Click the **Top** tab. Choose **By field**, **Top 10** by **Line Total**, **Sum**. Click OK. The set appears under *Sets* in the Data pane.
52. New sheet named **B5 Top 10**. Drag **Product Name** to Rows, **Line Total** to Columns, and the set **Top 10 Products by Revenue** to Color. Sort descending (toolbar sort button).
53. Right-click the set pill on Color → **Show Members in Set**, then switch back to **Show In/Out of Set** to see both behaviours.

> ✅ **Checkpoint B5:** Ten products are **In**. The top one is **Expedition Paddle 330** at **$803,626.14**; tenth is **Storm Kayak 710** at **$615,770.19**. The ten together make **$6,881,731.20**, 13.6% of revenue. Method: REFERENCE_NUMBERS "Top 10 products by revenue"; sum computed with pandas `nlargest(10).sum()`.

### B6. Aliases and housekeeping

54. Right-click **Channel** (Stores table) → **Aliases…**. In the *Value (Alias)* column next to **Store**, type **In-store**. Leave Online as is. Click OK.
55. On sheet **B3 Brand Type**, drag **Channel** to Columns. The header reads **In-store** and **Online**. The underlying value is still "Store", so the filter in B2 still works.
56. Right-click **Channel** → **Default Properties → Sort…**, choose **Manual**, and move **Online** above **In-store** if Priya prefers her channel first. (Optional.)
57. Tidy the Data pane: click the **▾** dropdown at the top of the Data pane and choose **Group by Folder**. Right-click **Region** → **Folders → Create Folder…**, name it **Geography**, and drag the **Location** hierarchy and **Country** into it. Create a folder **Product attributes** for the Product hierarchy, Brand, Brand Type, Color, Size, Status.
58. Hide the join keys you will never chart: right-click **Product ID**, **Store ID**, **Customer ID** in the **Sales** table → **Hide**. Keep the copies in the dimension tables (Module 7 uses `[Store ID]` from Sales in a calculation, so if you prefer, hide only Product ID and Customer ID).
59. Right-click **Line Total** → **Default Properties → Comment…** and type: *Revenue. Quantity × Unit Price × (1 − Discount). Order-line grain.* Hover the field to see it.

> ✅ **Checkpoint B6:** On B3 with Channel on Columns, **In-store = $28,727,011.13** and **Online = $21,886,208.83**. Method: REFERENCE_NUMBERS "Revenue by region" Online row; Store = grand total minus Online; verified with pandas.

---

## Part C: Pivot Lena's budget file (≈15 min)

60. **Data → New Data Source → Text file**, open `shared-data/data/L1-core/messy/store_budget_2026_wide.csv`.
61. The grid shows **40 rows** and **13 columns**: StoreID, Budget Jan, Budget Feb, … Budget Dec. Rename the data source **Store Budget 2026**.
62. Click the **Budget Jan** header, then shift-click **Budget Dec** so all twelve budget columns are selected (StoreID must *not* be selected).
63. Click the **▾** on any selected header and choose **Pivot**.
64. The twelve columns are replaced by two: **Pivot Field Names** and **Pivot Field Values**. The row count at the top right now reads **480**.
65. Double-click **Pivot Field Names** and rename it **Month Raw**. Double-click **Pivot Field Values** and rename it **Budget**. Confirm Budget's icon is **#** (number): because every source column was numeric, Tableau typed it automatically.
66. Strip the "Budget " prefix. Either: hover **Month Raw** → **▾ → Custom Split…**, separator a single space, split off **Last 1** column, and rename the result **Month**. Or create a calculated field **Month**:

```text
TRIM( REPLACE( [Month Raw], "Budget ", "" ) )
```

67. Right-click **Month Raw** → **Hide**.
68. New sheet named **C Budget**. Drag **Month** to Columns, **Budget** to Text. Months sort alphabetically (Apr, Aug, Dec…). Right-click **Month** in the Data pane → **Default Properties → Sort… → Manual** and drag them into Jan–Dec order. (Module 7 shows the DATEPARSE alternative.)
69. Add **StoreID** to Rows. Add a grand total: **Analysis → Totals → Show Row Grand Totals** and **Show Column Grand Totals**.

> 📷 _Screenshot: Data Source page of Store Budget 2026 after the pivot, three columns (StoreID, Month, Budget) and "480 rows" at the top right._

> ✅ **Checkpoint C:** **480 rows** (40 stores × 12 months). Grand total Budget = **$50,881,000**. Jan column total = **$4,149,000**. S001 row total = **$1,528,000**. The WEB store is included (40 rows in the source). Method: pandas `melt` then `.sum()`; totals verified by column and by row.

---

## Wrap-up

- **Data → Products Raw → Extract Data…** and **Data → Store Budget 2026 → Extract Data…** so both new sources are embedded as .hyper extracts (Meridian Sales was already an extract in Lab 02). Tableau Public does this on save.
- **File → Save As…** `Meridian-L1-M03.twbx` (packaged workbook, so all three extracts travel with it).
- What you built:
  - **Products Raw**: Data Interpreter, Color and Size split fields, numeric Unit Cost and List Price, `Category Clean` with 7 members, evidence of 18 duplicate rows.
  - **Meridian Sales**: hierarchies **Product** and **Location**, geographic roles, **Brand Type** group, **Unit Price (bin)**, set **Top 10 Products by Revenue**, Channel alias, folders, hidden keys, default number format and aggregation.
  - **Store Budget 2026**: 480-row pivoted table with StoreID, Month, Budget.
- What's next: Module 4 opens this file and uses the Product and Location hierarchies and Brand Type group to teach the grammar of Tableau: what blue and green pills do on each shelf.

## Stretch goals

1. **Recover the `$` list prices.** In Products Raw, change **List Price** back to **String** on the Data Source page, then create a calculated field **List Price Clean**:

   ```text
   FLOAT( REPLACE( TRIM([List Price]), "$", "" ) )
   ```

   *Answer:* Null List Prices drops from 31 to **0**; SUM(List Price Clean) over the 361 rows = **$98,743.36** (vs $90,873.67 with the nulls). Max = $1,514.99. Method: pandas `str.replace('$','')` then `to_numeric().sum()`.

2. **Replace Data Source.** Build a sheet on **Products Raw** showing COUNTD(Product Id) by **Category Clean**. Then add `products.csv` as a fourth data source, and use **Data → Replace Data Source…** from Products Raw to it. *Answer:* Fields match only where names match exactly: Product Id vs ProductID and Category Clean (which does not exist in products.csv) show a red **!** in the Data pane. Right-click each → **Replace References…** and pick ProductID and Category. The sheet then shows the same seven categories with the same distinct counts (48/53/49/48/48/48/49), and no duplicates because products.csv has 343 rows. Delete the fourth data source afterwards (right-click → Close) or keep it; Module 4 does not mind either way.

3. **Budget vs actual preview.** In Store Budget 2026, use **Custom Split** on **Month Raw** with separator space, **Last 1**, instead of the REPLACE calc, and compare. *Answer:* Identical twelve values; the split version is itself a SPLIT calculation (`TRIM(SPLIT([Month Raw], " ", -1))`) that you can see with Edit. The negative token counts from the end.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Columns are named F1…F12 and header text appears as the first row | Data Interpreter not turned on | Tick **Use Data Interpreter** in the left panel of the Data Source page |
| **Custom Split** produced only one column or the wrong pieces | Separator typed as `/` instead of ` / ` (with spaces) | Edit the split, or use **All** columns with separator ` / `; trailing spaces are handled by TRIM anyway |
| SUM is not offered for Unit Cost or List Price; the field is under Dimensions with Abc | Column is still a string because of `N/A` or `$` | Click the Abc icon on the Data Source page → **Number (decimal)**; expect 13 and 31 nulls |
| Category Clean shows a row starting "Unknown:" | A raw value not covered by the CASE, usually a typo in a WHEN string | Open **Describe → Load** on raw Category, compare upper-cased trimmed values to the 7 WHEN strings |
| Hierarchy order is wrong (Product Name above Category) | Dropped the field in the wrong place | Drag fields up or down inside the hierarchy in the Data pane |
| Map shows "unknown" locations or marks in the wrong Portland | City role without State in the view | Keep State in the view (Detail) or use the Location hierarchy; **Edit Locations** for anything left |
| Pivot option is greyed out | StoreID is included in the selection, or only one column is selected | Select only the twelve Budget columns (click first, shift-click last) |
| Row count after pivot is not 480 | Not all twelve columns pivoted, or pivoted twice | Click **▾** on the pivot → **Remove Pivot**, then redo with all twelve |

## Answer key

All formulas used in this lab, in order:

```text
// A2 — what Custom Split generates (Products Raw)
Color = TRIM( SPLIT( [Color/Size], " / ", 1 ) )
Size  = TRIM( SPLIT( [Color/Size], " / ", 2 ) )

// A3 — null counters (Products Raw)
Null Unit Costs  = SUM( IF ISNULL([Unit Cost ($)]) THEN 1 ELSE 0 END )
Null List Prices = SUM( IF ISNULL([List Price])    THEN 1 ELSE 0 END )

// A4 — naive title case (demonstrates the problem; deleted afterwards)
Category Naive = TRIM( UPPER(LEFT([Category],1)) + LOWER(MID([Category],2)) )

// A4 — the keeper
Category Clean =
CASE UPPER(TRIM([Category]))
    WHEN "ACCESSORIES"  THEN "Accessories"
    WHEN "APPAREL"      THEN "Apparel"
    WHEN "CAMPING"      THEN "Camping"
    WHEN "CLIMBING"     THEN "Climbing"
    WHEN "FOOTWEAR"     THEN "Footwear"
    WHEN "HIKING"       THEN "Hiking"
    WHEN "WATER SPORTS" THEN "Water Sports"
    ELSE "Unknown: " + TRIM([Category])
END

// C — month name from the pivoted header (Store Budget 2026)
Month = TRIM( REPLACE( [Month Raw], "Budget ", "" ) )
// equivalent Custom Split result:
Month = TRIM( SPLIT( [Month Raw], " ", -1 ) )

// Stretch 1 — recover $-prefixed prices (List Price set back to String first)
List Price Clean = FLOAT( REPLACE( TRIM([List Price]), "$", "" ) )
```

Non-formula settings: Brand Type group (House = Meridian; Partner = Aurora, Blue Fjord, Cascadia Gear, Granite Peak, NorthForge, Summit Ridge, TrailWorks); Unit Price (bin) size 50; set Top 10 Products by Revenue = Top 10 Product Name by SUM(Line Total); Channel alias Store → In-store; geographic roles State/Province on State, City on City; default aggregation AVG on Unit Price; default number format Currency on Line Total.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | 361 rows after Data Interpreter |
| A2 | 8 colors; 6 sizes |
| A3 | COUNT(Product Id) 361; null Unit Cost 13 (12 distinct products); null List Price 31 (30 distinct products) |
| A4 | 7 categories; COUNTD per category 48 / 53 / 49 / 48 / 48 / 48 / 49 = 343 |
| A5 | COUNT 361, COUNTD 343, 18 duplicates |
| B1 | 35 subcategory rows; Water Sports $19,838,886.94 |
| B2 | 27 states, 38 cities on the map |
| B3 | House $15,987,709.41; Partner $34,625,510.55; total $50,613,219.96 |
| B4 | 28 bins; 100 bin = 26,164 lines; 0 bin 19,217; 50 bin 25,992 |
| B5 | Expedition Paddle 330 $803,626.14 first; Storm Kayak 710 $615,770.19 tenth; top 10 sum $6,881,731.20 |
| B6 | In-store $28,727,011.13; Online $21,886,208.83 |
| C | 480 rows; total $50,881,000; Jan $4,149,000; S001 $1,528,000 |
| Stretch 1 | 0 nulls; SUM(List Price Clean) $98,743.36 |
