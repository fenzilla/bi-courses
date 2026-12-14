# Lab 02: Sam hands over the raw extracts

**Course:** Power BI · Level 1 · Module 02
**Time:** 75 minutes
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Stop building on that one-off `sales_all.csv`. Here are the real extracts: the four reference files, the workbook some teams still keep, and the folder our point-of-sale system drops a sales file into every month. Build on those so a new month just works."
**You will build:** a `.pbix` whose model holds five tables (Products, Stores, Customers, Dates, Sales) loaded from the CSV extracts, with Sales combined from the 58 monthly files in `sales_monthly/`, and the Module 1 card and column chart pointing at the new Sales table.
**Start from:** `Meridian-L1-M01.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M02.pbix`

## Before you start

- Files needed, all in `shared-data/data/L1-core/`:
  - `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`
  - `meridian_core.xlsx`
  - the folder `sales_monthly/` (58 files, `sales_2022-01.csv` … `sales_2026-10.csv`)
  - Stretch goal only: `shared-data/database/meridian.db`
- Copy the whole `L1-core` folder somewhere stable on your machine (for example `C:\Meridian\L1-core`). The Folder connector stores the full path, so do not move it afterwards.
- Concepts from the lecture this lab exercises, in order:
  - Text/CSV dialog: file origin, delimiter, data type detection (the "The Text/CSV dialog: three decisions" and "What type detection guesses for Meridian columns" slides)
  - Transform data vs Load; renaming the query before Close & Apply (the "Demo: connecting to products.csv" and "Load vs Transform data" slides)
  - Excel sheets in the Navigator; CSV vs Excel (the "Excel: sheets, tables and named ranges", "CSV or Excel?" and "Reading the Navigator" slides)
  - Folder connector → Combine & Transform Data; helper queries; `Source.Name` (the "Combine files, step by step", "The helper queries Combine files generates" and "What the main query looks like in M" slides)
  - Data source settings and Refresh (the "Data source settings, credentials and privacy levels" and "What happens when you click Refresh" slides)
  - Stretch only: ODBC with SQLite (the "Databases via ODBC: SQLite as the example" slide)

### Rejoining if you don't have the previous file

Open Power BI Desktop with a blank report and save it as `Meridian-L1-M01.pbix`. You do not need the Module 1 query; this lab deletes it anyway. In Part D, where the lab says to re-point the existing card and column chart, build them fresh instead (the steps tell you how). Everything else is identical.

---

## Part A: The four dimension files via Text/CSV (≈20 min)

A *dimension* is a reference table that describes things: products, stores, customers, dates. You load each from its own CSV, using the same routine four times.

1. Open `Meridian-L1-M01.pbix`.
2. **Home → Get data → Text/CSV**. Browse to `products.csv` and click **Open**.
3. Read the three drop-downs at the top of the dialog without changing them: **File Origin** should be *65001: Unicode (UTF-8)*, **Delimiter** should be *Comma*, **Data Type Detection** should be *Based on first 200 rows*.
4. Look at the preview. You should see 13 columns beginning with ProductID, SKU, ProductName, and dates in the form 2020-07-01. If instead you see one wide column, the delimiter guess is wrong: set it to Comma.
5. Click **Transform Data** (not Load). The Power Query editor opens.
6. In the **Query Settings** pane on the right, the **Name** box reads `products`. Change it to `Products` and press Enter.
7. In **Applied Steps** you should see *Source*, *Promoted Headers*, *Changed Type*. Click *Changed Type* and confirm in the column headers that **LaunchDate** shows a calendar icon (Date) and **UnitCost** shows the decimal icon (1.2).
8. In the status bar at the bottom left, if the row count is missing or says "based on top 1000 rows", click that text and choose **Column profiling based on entire data set**. The bar should read **343 rows**.

> 📷 _Screenshot: the Power Query editor with the Products query selected, Applied Steps showing Source / Promoted Headers / Changed Type, and the status bar reading 343 rows._

9. Without leaving the editor, add the next file: **Home → New Source → Text/CSV**, browse to `stores.csv`, **Open**, read the three drop-downs, click **OK**. (Inside the editor the button is OK rather than Transform Data, because you are already in the editor.)
10. Rename the new query `Stores`. Check **OpenDate** is a Date and **Latitude** / **Longitude** are Decimal Numbers. Row count: **40**.
11. Repeat for `customers.csv`: **Home → New Source → Text/CSV**, rename to `Customers`. Check **BirthDate** and **JoinDate** are Dates and **MarketingOptIn** is True/False (the checkbox icon). Row count: **24,000**.
12. Repeat for `dates.csv`: rename to `Dates`. Check **Date** is a Date type, **DateKey** a Whole Number, **IsWeekend** True/False. Row count: **1,826**.
13. **Home → Close & Apply**. Watch the load dialog; four new tables appear in the **Data** pane in Report view alongside the Module 1 query.

> ✅ **Checkpoint A:** In **Table view** (the grid icon on the left), click each table and read the status bar: Products **343 rows**, Stores **40 rows**, Customers **24,000 rows**, Dates **1,826 rows**. All four query names in the Data pane are capitalised exactly: `Products`, `Stores`, `Customers`, `Dates`.

## Part B: The Excel workbook, and why we don't use it (≈10 min)

Some Meridian teams maintain `meridian_core.xlsx` by hand. You will load one sheet, compare it with the CSV, and then remove it. The point is to see how an Excel sheet arrives differently from a CSV.

14. **Home → Get data → Excel workbook**. Browse to `meridian_core.xlsx` and click **Open**.
15. The **Navigator** lists five items with the worksheet icon: Products, Stores, Customers, Dates, Sales_2026. Tick **Stores** only. The right pane previews it.
16. Click **Transform Data**.
17. In the editor, look at the Applied Steps for the new query: *Source*, *Navigation*, *Promoted Headers*, *Changed Type*. The *Navigation* step is the one that picked the sheet; a CSV has no such step.
18. Rename the query `StoresExcel`.
19. Count the columns: **13**. Compare with the `Stores` query, which has **12**. The extra column is **ManagerEmployeeID**, which the workbook owners added and the system extract does not carry. Both have **40 rows**.
20. In the Queries pane, right-click **StoresExcel → Delete**. Confirm. We standardise on the CSV extracts for Level 1; the Excel workbook is a second, hand-maintained copy that could drift from the system.
21. **Home → Close & Apply**.

> ✅ **Checkpoint B:** The Data pane shows Products, Stores, Customers, Dates and your Module 1 sales query, and nothing called StoresExcel or Stores (2). You can state the one column difference between the sheet and the CSV: `ManagerEmployeeID`.

## Part C: Sales from the folder of monthly files (≈25 min)

22. **Home → Get data → More…**, type `folder` in the search box, select **Folder**, click **Connect**.
23. Click **Browse…**, select the `sales_monthly` folder (the folder itself, not a file inside it), click **OK**, then **OK** again.
24. A dialog lists the files in the folder. Scroll: there should be **58** rows, `sales_2022-01.csv` through `sales_2026-10.csv`, each with Extension `.csv`. If you see other files (for example a stray `.xlsx` or `desktop.ini`), stop and remove them from the folder before continuing.
25. Click the arrow on the **Combine** button and choose **Combine & Transform Data**.
26. The **Combine Files** dialog opens. It shows a sample file (**First file**, `sales_2022-01.csv`) and the familiar three drop-downs: File Origin *65001*, Delimiter *Comma*, Data Type Detection *Based on first 200 rows*. Check the preview shows 13 columns starting with OrderID, OrderLineID, OrderDate. Click **OK**.
27. The Power Query editor opens. In the Queries pane on the left you now see a group **Transform File from sales_monthly** containing a sub-folder **Helper Queries** with four items: **Parameter1 (Sample File Parameter1)**, **Sample File**, **Transform File**, **Transform Sample File**. These are the generated recipe. Do not delete or rename them.
28. Select the main query, named `sales_monthly`. Rename it `Sales` in the Query Settings pane.
29. Read its Applied Steps: *Source*, *Filtered Hidden Files1*, *Invoke Custom Function1*, *Renamed Columns1*, *Removed Other Columns1*, *Expanded Table Column1*, *Changed Type*. Click the last step.
30. Scroll the columns. The first column is **Source.Name** (the file each row came from), followed by the 13 sales columns. Confirm **OrderDate** and **ShipDate** are Dates, **Quantity** a Whole Number, **UnitPrice**, **Discount**, **LineTotal**, **LineCost** Decimal Numbers, and **ProductID** a Whole Number.
31. Click **Home → Close & Apply**. The load dialog processes all 58 files; this takes a few seconds.

> 📷 _Screenshot: the Queries pane showing the "Transform File from sales_monthly" group with its four helper queries, and the Sales query selected with Source.Name as the first column._

32. Switch to **Table view**, select the **Sales** table. The status bar reads **169,502 rows**.
33. Click the **Source.Name** column header. The status bar now also reports the number of distinct values for the selected column: **58**.
34. Alternative check (also useful later): in **Report view**, add a **Card** visual and drag **Sales → Source.Name** into its field well. Click the field's drop-down arrow and choose **Count (Distinct)**. The card reads **58**. Delete the card afterwards or keep it on a scratch page.

> ✅ **Checkpoint C:** Sales has **169,502 rows** (identical to `sales_all.csv` from Module 1, because the 58 monthly files are the same data split by month) and **58 distinct Source.Name values**. If the row count is higher, a file was read twice or an extra file is in the folder (step 24). If lower, open the Power Query editor and look for an Error in the Transform File column.

## Part D: Retire the Module 1 query and re-point the visuals (≈15 min)

35. **Home → Transform data** to open the editor. In the Queries pane, right-click the Module 1 query, which is named `sales_all` (Power BI named it after the file in Lab 1) → **Delete**. Power BI warns that the table is used in the report; confirm.
36. **Home → Close & Apply**.
37. Back in Report view, the Module 1 card and column chart show errors or empty field wells, because their table no longer exists. For each visual:
    - Select the card. In the **Visualizations → Build visual** pane, remove the broken field (hover → X) and drag **Sales → LineTotal** into the field well. The default aggregation is Sum. The card reads **$50,613,219.96**. (If it shows 50.61M, that is the same number in compact format.)
    - Select the column chart. Remove the broken fields. Drag **Sales → OrderDate** to the **X-axis** and **Sales → LineTotal** to the **Y-axis**. If the X-axis shows a date hierarchy, click the drop-down on the OrderDate field and choose **OrderDate** rather than Date Hierarchy, then right-click the axis field and choose **Year**, or simply drill the hierarchy to Year level with the hierarchy buttons; either way you want one column per year.
    - If you are rejoining without the Module 1 file, build the card and the column chart fresh with the same fields.
38. Hover the 2025 column: the tooltip reads **$11,815,659.61** (shown as 11,815,659.61 or 11.82M depending on format).
39. Optional tidy-up: **Home → Transform data (arrow) → Data source settings**. Note that the file lists each CSV path and the folder path separately, and that the Excel workbook is gone. Close.
40. **Home → Refresh**. Watch the dialog refresh every table; it should finish without error. This is what will pick up `sales_2026-11.csv` when Sam's system produces it.
41. **File → Save As** → `Meridian-L1-M02.pbix`.

> ✅ **Checkpoint D:** The Data pane shows exactly five tables: **Products, Stores, Customers, Dates, Sales**. The card reads **$50,613,219.96** (Sum of LineTotal, no filters). The 2025 column reads **$11,815,659.61**. Refresh completes with no errors.

## Wrap-up

- Save as `Meridian-L1-M02.pbix`.
- What you built:
  - Four dimension tables from CSV extracts, each inspected and renamed before loading.
  - A Sales table combined from 58 monthly files with the Folder connector, verified against the Module 1 single-file total.
  - A model with no dependency on the one-off `sales_all.csv`, ready to pick up new months on Refresh.
- What's next: Module 3 opens this file and expects queries named Products, Stores, Customers, Dates and Sales. You will replace Products with a cleaned version of a messy ERP export inside the Power Query editor.

## Stretch goals

1. **Connect to the SQLite database via ODBC.** Install the 64-bit **SQLite ODBC Driver** by Christian Werner (sqliteodbc). Then **Home → Get data → More… → Other → ODBC → Connect**. Leave **Data source name (DSN)** as *(None)*, expand **Advanced options**, and paste this connection string, adjusting the path:

   ```text
   Driver={SQLite3 ODBC Driver};Database=C:\Meridian\database\meridian.db;
   ```

   Click **OK**. On the credentials prompt choose **Default or Custom**, leave both boxes blank, click **Connect**. In the Navigator, tick **Stores** and click **Transform Data**; rename the query `StoresDB`, then disable its load (right-click → untick **Enable load**) so it does not enter the model.
   *Answer:* StoresDB shows **40 rows** and the same 12 columns as the CSV plus **ManagerEmployeeID** (13 columns), matching the Excel sheet. If you get "Data source name not found and no default driver specified", the driver name inside the braces does not match what is installed: open Windows **ODBC Data Sources (64-bit)** → **Drivers** tab and copy the exact name (it is usually `SQLite3 ODBC Driver`).

2. **Prove the folder is self-updating.** Create a copy of `sales_2026-10.csv` in another folder, then temporarily move it into `sales_monthly/` and click **Home → Refresh**. Check the Sales row count and the card, then move the file back out and refresh again.
   *Answer:* With the duplicate present, Sales has **172,703 rows** (169,502 + the 3,201 lines in `sales_2026-10.csv`), Source.Name has **59** distinct values, and the card rises to **$51,399,618.44** (an extra $786,398.48, October 2026 counted twice). After moving the copy out and refreshing, the count returns to **169,502** and the card to **$50,613,219.96**. The lesson: the folder is read in full on every refresh, so folder hygiene matters.

3. **Find the file behind a number.** Add a **Table** visual with **Source.Name** and **LineTotal**. Sort by LineTotal descending.
   *Answer:* The top file is `sales_2025-07.csv` at **$1,590,105.83** (July 2025, the busiest month in REFERENCE_NUMBERS); `sales_2024-07.csv` shows **$1,313,512.59**. This is why `Source.Name` is worth keeping.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Text/CSV preview shows one wide column | Delimiter guessed wrong | Set **Delimiter** to Comma in the dialog |
| Table loaded but the Data pane shows a name like `sales_monthly` or `products` | Query not renamed before Close & Apply | **Home → Transform data**, rename in Query Settings, **Close & Apply** |
| New queries do not appear after editing | You clicked Close instead of Close & Apply | Reopen the editor and click **Home → Close & Apply** |
| Sales row count is not 169,502 | Extra or duplicated file in the folder, or a file failed to read | Check the folder has exactly 58 `.csv` files; in the editor, look for Error values in the Sales query and click one to read the message |
| Combine Files dialog shows wrong columns | Sample file is not a sales file | Choose a different sample from the drop-down, or clean the folder |
| "Could not find file" or "The folder path doesn't exist" on Refresh | Folder moved after connecting | **Home → Transform data (arrow) → Data source settings → Change Source…** and browse to the new location |
| Card shows a blank or an error after deleting the old query | Visual still references the deleted table | Remove the broken field from the field well and drag `Sales[LineTotal]` in |

## Answer key

No DAX or M was written in this lab. The only code is the optional ODBC connection string:

```text
Driver={SQLite3 ODBC Driver};Database=C:\Meridian\database\meridian.db;
```

Query names expected at the end: `Products`, `Stores`, `Customers`, `Dates`, `Sales` (plus the four helper queries in the *Transform File from sales_monthly* group, which do not load).

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A: Products / Stores / Customers / Dates rows | 343 / 40 / 24,000 / 1,826 |
| B: Columns in Excel Stores sheet vs stores.csv | 13 vs 12; extra column `ManagerEmployeeID` |
| C: Sales rows | 169,502 |
| C: Distinct Source.Name | 58 |
| D: Card, Sum of LineTotal | $50,613,219.96 |
| D: 2025 column | $11,815,659.61 |
| Stretch 1: StoresDB rows / columns | 40 / 13 |
| Stretch 3: top file by LineTotal | sales_2025-07.csv, $1,590,105.83 |
