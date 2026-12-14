# Lab 03: Power Query essentials

**Course:** Power BI · Level 1 · Module 03
**Time:** 75 minutes (Part A ≈ 40 min, Part B ≈ 20 min, Part C ≈ 10 min)
**Stakeholder request:** Tomás Reyes, Merchandising Director, asks: "Here is the product master straight out of the ERP. Can you make it usable so the category totals stop splitting?" Marcus Oyelaran, VP Retail Operations, adds: "And load the 2026 store budget while you are in there."
**You will build:** a clean 343-row Products query built from the raw ERP export (replacing the Module 2 Products query), a 480-row StoreBudget2026 query, and a quick profile of the Sales query.
**Start from:** `Meridian-L1-M02.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M03.pbix`

## Before you start

- Files needed:
  - `shared-data/data/L1-core/messy/products_export_raw.csv`
  - `shared-data/data/L1-core/messy/store_budget_2026_wide.csv`
  - `shared-data/data/L1-core/products.csv` (for comparison only)
- Concepts from the lecture this lab exercises, in lecture order: the editor layout and Applied Steps (the "The editor at a glance", "The four ribbon tabs you will use" and "Applied Steps: a recipe, not an edit" slides), data types and the automatic Changed Type step (the "Three number types: which one?" and "The Changed Type step and locale" slides), Remove Top Rows / Use First Row as Headers / Remove Duplicates (the "Rows first: skip, promote, deduplicate" slide), Trim / Capitalize Each Word / Replace Values / Split Column (the "Text cleaners on the Transform tab", "Replace Values and Fill Down" and "Split Column and Merge Columns" slides), Unpivot (the "Unpivot: twelve columns become one" and "The unpivot step in M" slides), Column profile and the "top 1000 rows" setting (the "Three profiling tools on the View tab" slide).
- Power Query shows a **preview** (roughly the first 1,000 rows). Row counts you can trust come from **Table view** in Power BI Desktop after **Close & Apply**, or from Column profile with *entire data set* switched on.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop and create a blank report.
2. **Home → Get data → Text/CSV**, load `stores.csv`, `customers.csv` and `dates.csv` from `shared-data/data/L1-core/` (click **Load** each time).
3. **Home → Get data → Text/CSV**, load `sales_all.csv` and rename the query **Sales** (right-click the query in the Data pane → **Rename**). This stands in for the folder-combined Sales query from Module 2; the row count is the same (169,502).
4. **Home → Get data → Text/CSV**, load `products.csv`. You now have the five queries Module 2 produced: Products, Stores, Customers, Dates, Sales.
5. Save as `Meridian-L1-M02.pbix` and continue.

---

## Part A: Tomás's raw product export (≈40 min)

### A1. Connect and reset the automatic steps

1. Open `Meridian-L1-M02.pbix`. **Home → Transform data** to open the Power Query editor.
2. **Home → New Source → Text/CSV**. Browse to `shared-data/data/L1-core/messy/products_export_raw.csv` and click **Open**.
3. In the preview dialog, note that the first row reads *Meridian Outfitters - Product Master Export* and most of the first two rows are blank. Click **OK** (in the editor this button loads the query without leaving Power Query).
4. In **Query Settings → Applied Steps** (right pane) you should see three steps: *Source*, *Promoted Headers*, *Changed Type*. Both of the automatic steps are wrong because the real header is on row 3. Click the **X** next to **Changed Type**, then the **X** next to **Promoted Headers**. Only *Source* remains.
5. Click **Source**. The preview shows columns **Column1** to **Column12**, with the title text in Column1 row 1, the "Exported:" line in row 2, and the real headers (Product Id, SKU, ...) in row 3.

> 📷 _Screenshot: the Source step selected, columns Column1–Column12, first two rows mostly null, third row containing the real header names._

### A2. Remove the junk rows and promote headers

6. **Home → Remove Rows → Remove Top Rows**. Type **2** and click **OK**. A step *Removed Top Rows* appears; the header row is now the first row.
7. **Home → Use First Row as Headers**. The columns are now named **Product Id, SKU, Product Name, Category, Subcategory, Brand, Unit Cost ($), List Price, Weight_g, LaunchDate, Status, Color/Size**.
8. Power Query added another automatic **Changed Type** step. Delete it (click its **X**). You will set types yourself in step A7, after cleaning. Your Applied Steps now read: *Source, Removed Top Rows, Promoted Headers*.
9. Click the formula bar (if hidden, **View → Formula Bar**) with *Removed Top Rows* selected. Read, do not edit:

```m
= Table.Skip(Source, 2)
```

### A3. Clean Category and Product Name

10. **View** tab → tick **Column distribution** and **Column quality**. Under the **Category** header you should see **24 distinct** values (the preview holds every row of this small file, so the count is exact).
11. Select the **Category** column. **Transform → Format → Trim**. Distinct drops (the trailing-space variants such as `Climbing  ` merge with `Climbing`).
12. With **Category** still selected, **Transform → Format → Capitalize Each Word**. Distinct now reads **7**: Accessories, Apparel, Camping, Climbing, Footwear, Hiking, Water Sports. Check that **Water Sports** has a capital W and a capital S: Capitalize Each Word works word by word, so the two-word category survives.
13. Select **Product Name**. **Transform → Format → Trim** (26 names in the raw file have a leading or trailing space).
14. Select **Product Name** again. **Transform → Format → Clean** (removes any non-printing characters; there are none in this file, but it is a cheap habit).

> ✅ **Checkpoint A3:** Column distribution under **Category** shows **7 distinct**. If it shows more, click the *Trimmed Text* step and confirm Category was the selected column.

### A4. Fix the two money columns

15. Select **Unit Cost ($)**. **Transform → Replace Values**. In **Value To Find** type `N/A`. In **Replace With** type `null` (the four lower-case letters; Power Query reads this as the empty value, not as text). Click **OK**. The 13 `N/A` cells become `null`.
16. With **Unit Cost ($)** selected, click the **ABC** type icon on its header → **Fixed decimal number**. No errors appear because every remaining value is a plain number or null.
17. Select **List Price**. **Transform → Replace Values**. **Value To Find** `$`, **Replace With** left empty. Click **OK**. The 31 values such as `$34.99` become `34.99`.
18. With **List Price** selected, click the type icon → **Fixed decimal number**.

The formula bar for step 15 shows:

```m
= Table.ReplaceValue(#"Cleaned Text", "N/A", null, Replacer.ReplaceValue, {"Unit Cost ($)"})
```

### A5. Remove duplicate rows

19. Click the **Product Id** header, then press **Ctrl+A** to select every column.
20. **Home → Remove Rows → Remove Duplicates**. The export contained 18 exact duplicate rows; the step *Removed Duplicates* appears.

```m
= Table.Distinct(#"Changed Type")
```

> ✅ **Checkpoint A5 (preview):** Column quality under **Unit Cost ($)** should now report **12 empty** (13 before deduplication: one of the `N/A` rows was a duplicate). The authoritative row count (343) is confirmed after Close & Apply in A8.

### A6. Split Color/Size

21. Select **Color/Size**. **Transform → Split Column → By Delimiter**.
22. In the dialog choose **--Custom--** and type a space, a slash and a space: ` / ` (three characters). Leave **Each occurrence of the delimiter** selected. Click **OK**. Two columns appear: **Color/Size.1** and **Color/Size.2**.
23. Delete the automatic **Changed Type** step that followed the split (both new columns are text anyway; you will type everything in A7).
24. Double-click the header **Color/Size.1** and rename it **Color**. Rename **Color/Size.2** to **Size**. Power Query records both in one *Renamed Columns* step.

> 📷 _Screenshot: the Color and Size columns side by side, e.g. "Forest Green" and "One Size", with no leading space in Size._

### A7. Rename columns to match products.csv and set all types

25. Rename the remaining headers (double-click each) so they match `products.csv` exactly:

| Raw header | New name |
|---|---|
| Product Id | ProductID |
| Product Name | ProductName |
| Unit Cost ($) | UnitCost |
| List Price | ListPrice |

SKU, Category, Subcategory, Brand, Weight_g, LaunchDate, Status, Color and Size already match.

26. Set the data type of each column by clicking its type icon:

| Column | Type |
|---|---|
| ProductID, Weight_g | Whole Number |
| UnitCost, ListPrice | Fixed Decimal Number (already set) |
| LaunchDate | Date |
| SKU, ProductName, Category, Subcategory, Brand, Status, Color, Size | Text |

Tip: select several columns with Ctrl+click, then **Transform → Data Type** to set them together. Power Query merges consecutive type changes into one *Changed Type* step.

27. In **Query Settings → Properties → Name**, change the query name from *products_export_raw* to **ProductsClean** and press Enter.

### A8. Make it the Products query

28. In the **Queries** pane, right-click the old **Products** query (loaded from products.csv in Module 2) → **Rename** → `Products_Original`.
29. Right-click **Products_Original** → untick **Enable load**. The query name turns italic: it stays in the file for reference but no longer creates a table in the model. (Alternative: right-click → **Delete**. Nothing depends on it, so either is fine. If you keep it, it stays load-disabled for the rest of Level 1; Modules 4–10 never touch it and Module 11 deletes it before publishing.)
30. Right-click **ProductsClean** → **Rename** → `Products`.
31. **Home → Close & Apply**. Wait for the load to finish.
32. In Power BI Desktop switch to **Table view** (the grid icon on the left). Select **Products** in the Data pane. The status bar at the bottom shows the row count.
33. Build a quick check in **Report view**: a **Table** visual with **Category** and **Count of ProductID** (drag ProductID in, then use the field's dropdown → **Count**). Add a **Card** with **ProductID** set to **Count**.

> 📷 _Screenshot: Table view showing Products with 343 rows in the status bar; the first columns ProductID, SKU, ProductName, Category._

> ✅ **Checkpoint A:**
> - Table view status bar: **343 rows** for Products (361 after promoting headers, minus 18 duplicates).
> - The table visual lists **7 categories**; **Water Sports = 49** products (Apparel 53, Camping 49, Hiking 48, Climbing 48, Footwear 48, Accessories 48).
> - In Power Query, Column quality on **UnitCost** shows **12 empty** values; in a report, a card with **Count of UnitCost** shows **331** (343 − 12).
> - Method: `products.csv` row count and `Category` value counts computed with pandas; `N/A` count on the deduplicated raw export.

## Part B: Marcus's wide budget file (≈20 min)

34. **Home → Transform data**. **Home → New Source → Text/CSV** → `shared-data/data/L1-core/messy/store_budget_2026_wide.csv` → **Open** → **OK**.
35. Inspect the result: 40 rows (S001–S039 and WEB), 13 columns: **StoreID, Budget Jan, Budget Feb, ... Budget Dec**. This time the automatic *Promoted Headers* and *Changed Type* steps are correct; keep them.
36. Select the **StoreID** column (only that one). **Transform → Unpivot Columns → Unpivot Other Columns**. The twelve month columns collapse into two: **Attribute** (the old header) and **Value** (the number).

```m
= Table.UnpivotOtherColumns(#"Changed Type", {"StoreID"}, "Attribute", "Value")
```

37. Rename **Attribute** to **Month** and **Value** to **Budget** (double-click each header).
38. Select **Month**. **Transform → Replace Values**. **Value To Find** `Budget ` (the word followed by one space), **Replace With** empty. Click **OK**. Values now read `Jan`, `Feb`, ... `Dec`.

```m
= Table.ReplaceValue(#"Renamed Columns", "Budget ", "", Replacer.ReplaceText, {"Month"})
```

39. Set types: **StoreID** → Text, **Month** → Text, **Budget** → Whole Number (budgets are whole dollars; Fixed Decimal Number is also acceptable).
40. Rename the query **StoreBudget2026** in Query Settings → Properties.
41. **Home → Close & Apply**. In **Table view** select StoreBudget2026 and read the row count. In Report view, a card with **Budget** (default Sum) gives the total.

> ✅ **Checkpoint B:** StoreBudget2026 has **480 rows** (40 stores × 12 months). Sum of Budget = **50,881,000**. Month column distribution shows **12 distinct** values, each appearing 40 times. (Method: pandas `melt` on the wide file; sum of all month columns.)

## Part C: Profile the Sales query (≈10 min)

42. **Home → Transform data**. Select the **Sales** query in the Queries pane.
43. **View** tab → tick **Column profile** (leave quality and distribution on). A profile pane opens below the preview.
44. Look at the bottom-left of the editor window. The status bar reads **Column profiling based on top 1000 rows**. Click it and choose **Column profiling based on entire data set**. Wait a few seconds while Power Query scans all 169,502 rows.
45. Click the **Discount** column header. In the **Column statistics** panel read **Min** and **Max**, and in **Value distribution** count the bars.
46. Click the **LineTotal** column header. Read **Empty** and **Error** in Column statistics.
47. Click **Close & Apply**. **File → Save As** → `Meridian-L1-M03.pbix`.

> ✅ **Checkpoint C:** Discount: **Min 0**, **Max 0.3**, **7 distinct** values (0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3). LineTotal: **Empty 0**, **Error 0**. (Method: pandas `min`, `max`, `nunique`, `isna().sum()` on `sales_all.csv`.) If Discount's Count reads 1000, you are still profiling the top 1,000 rows; repeat step 44.

## Wrap-up

- Save as `Meridian-L1-M03.pbix`.
- What you built: a **Products** query that turns Tomás's raw ERP export into the same 343-row, 15-column shape as `products.csv`, recorded as a replayable recipe; a **StoreBudget2026** query unpivoted to 480 store-month rows; and a profiled **Sales** query. The old Products query remains as *Products_Original* with load disabled.
- What's next: Module 4 opens this file, builds a Customers table from three differently shaped regional files (append and merge), and adds a folder-path parameter. It expects **Products** to be the query built from `messy/products_export_raw.csv` and **StoreBudget2026** to exist.

## Stretch goals

1. **Robustness test.** In the Products query, click the gear icon next to *Removed Top Rows* and change 2 to 3. What happens downstream, and why? Restore it to 2. — *Answer:* *Promoted Headers* now promotes the first data row (product 1221), so the column names become "1221", "MO-APP-1221", ... and every later step that names a column (Trimmed Text on "Category", Replace Values on "Unit Cost ($)") fails with "The column 'Category' of the table wasn't found". Steps depend on the shape produced by the step before them.
2. **Merge Columns.** In the Products query, use **Add Column → Merge Columns** on Brand and ProductName with a space separator and name it *BrandProduct*. Then delete the step. — *Answer:* a new column such as "Cascadia Gear Storm Pants & Short 480"; Brand and ProductName are kept because you used Add Column rather than Transform. The step in M is `Table.AddColumn(..., "BrandProduct", each Text.Combine({[Brand], [ProductName]}, " "), type text)`.
3. **Pivot it back.** Reference StoreBudget2026 (right-click → **Reference**), select **Month**, **Transform → Pivot Column**, Values column = Budget, aggregation = Sum. — *Answer:* you get back the 40-row wide layout with one column per month; the pivot needs an aggregation choice because the dialog cannot know each StoreID–Month pair is unique. Delete this reference query afterwards (or disable its load) so it does not enter the model.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| After Use First Row as Headers the columns are named *Meridian Outfitters - Product Master Export*, Column2, ... | Remove Top Rows was skipped or the automatic Promoted Headers step was not deleted | Delete steps back to *Source*, then Remove Top Rows = 2 before promoting headers |
| Setting UnitCost to a number type shows **Error** cells | `N/A` was not replaced with null first, or you typed `"null"` with quotes | Click the gear on *Replaced Value*, make sure **Replace With** is the bare word `null` |
| ListPrice still text or some values show Error after type change | The `$` replace was skipped, or Replace Values matched the whole value instead of the `$` character | Replace `$` with nothing on the text column *before* changing type |
| Category shows 8 or more distinct values after cleaning | Trim or Capitalize Each Word was applied to a different column, or Clean was used instead of Trim | Click each text step and check the column name in the formula bar; redo on **Category** |
| Size column starts with a space (" One Size") | Split delimiter was `/` instead of ` / ` | Gear icon on *Split Column by Delimiter* → Custom → type space-slash-space |
| Products shows 361 rows after Close & Apply | Remove Duplicates was applied with only one column selected, or not at all | Select all columns (Ctrl+A) before **Remove Duplicates** |
| "A query with the name 'Products' already exists" | You renamed ProductsClean before renaming the old Products | Rename or delete the old query first |
| Column profile shows Count 1000 for Discount | Profiling is still based on the top 1,000 rows | Click the status bar text → *Column profiling based on entire data set* |

## Answer key

All formulas used in this lab, in order (as produced by the UI; read-only in this module):

```m
// Part A, Products
= Table.Skip(Source, 2)
= Table.PromoteHeaders(#"Removed Top Rows", [PromoteAllScalars=true])
= Table.TransformColumns(#"Promoted Headers", {{"Category", Text.Trim, type text}})
= Table.TransformColumns(#"Trimmed Text", {{"Category", Text.Proper, type text}})
= Table.TransformColumns(#"Capitalized Each Word", {{"Product Name", Text.Trim, type text}})
= Table.TransformColumns(#"Trimmed Text1", {{"Product Name", Text.Clean, type text}})
= Table.ReplaceValue(#"Cleaned Text", "N/A", null, Replacer.ReplaceValue, {"Unit Cost ($)"})
= Table.TransformColumnTypes(#"Replaced Value", {{"Unit Cost ($)", Currency.Type}})
= Table.ReplaceValue(#"Changed Type", "$", "", Replacer.ReplaceText, {"List Price"})
= Table.TransformColumnTypes(#"Replaced Value1", {{"List Price", Currency.Type}})
= Table.Distinct(#"Changed Type1")
= Table.SplitColumn(#"Removed Duplicates", "Color/Size",
    Splitter.SplitTextByDelimiter(" / ", QuoteStyle.Csv), {"Color/Size.1", "Color/Size.2"})
= Table.RenameColumns(#"Split Column by Delimiter", {{"Color/Size.1", "Color"}, {"Color/Size.2", "Size"},
    {"Product Id", "ProductID"}, {"Product Name", "ProductName"}, {"Unit Cost ($)", "UnitCost"}, {"List Price", "ListPrice"}})
= Table.TransformColumnTypes(#"Renamed Columns", {{"ProductID", Int64.Type}, {"Weight_g", Int64.Type},
    {"LaunchDate", type date}, {"SKU", type text}, {"ProductName", type text}, {"Category", type text},
    {"Subcategory", type text}, {"Brand", type text}, {"Status", type text}, {"Color", type text}, {"Size", type text}})

// Part B, StoreBudget2026
= Table.UnpivotOtherColumns(#"Changed Type", {"StoreID"}, "Attribute", "Value")
= Table.RenameColumns(#"Unpivoted Other Columns", {{"Attribute", "Month"}, {"Value", "Budget"}})
= Table.ReplaceValue(#"Renamed Columns", "Budget ", "", Replacer.ReplaceText, {"Month"})
= Table.TransformColumnTypes(#"Replaced Value", {{"StoreID", type text}, {"Month", type text}, {"Budget", Int64.Type}})
```

Notes: `Currency.Type` is how M writes Fixed Decimal Number; `Int64.Type` is Whole Number. Step names such as `#"Trimmed Text1"` get a number suffix when the same action is repeated; yours may differ slightly depending on the order you worked in.

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A3 | Category: 7 distinct values | `value_counts()` after strip + title-case on the raw export |
| A5 | UnitCost: 12 empty (13 before dedup) | count of `N/A` in `products_export_raw.csv` after `drop_duplicates()` |
| A | Products: 343 rows; Water Sports 49; Count of UnitCost 331 | 361 raw rows − 18 duplicates; `products.csv` Category counts (Apparel 53, Camping 49, Water Sports 49, Hiking 48, Climbing 48, Footwear 48, Accessories 48) |
| B | StoreBudget2026: 480 rows; Sum of Budget 50,881,000; 12 distinct months | 40 × 12; sum of the 12 month columns in the wide file |
| C | Discount min 0, max 0.3, 7 distinct; LineTotal 0 empty, 0 error | pandas on `sales_all.csv` |
