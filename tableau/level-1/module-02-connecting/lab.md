# Lab 02: Sam's hand-over — union, relate, extract

**Course:** Tableau · Level 1 · Module 02
**Time:** 75–90 minutes (Parts A–E; the rename table in Part D is the slow part; stretch goals extra)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "I can only export sales one month at a time. Can you stitch the 58 monthly files together with the product, store, customer and date tables into one data source the whole team can reuse?"
**You will build:** a data source called **Meridian Sales**: a wildcard union of the 58 monthly sales files, related to Products, Stores, Customers and Dates, tidied, stored as an extract, and saved both inside a packaged workbook and as a reusable `.tdsx`.
**Start from:** `Meridian-L1-M01.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M02.twbx` (and `Meridian Sales.tdsx`)

## Before you start

- Files needed, all in `shared-data/data/L1-core/`:
  - `sales_monthly/sales_2022-01.csv` … `sales_2026-10.csv` (58 files, same 13 columns as `sales_all.csv`)
  - `products.csv` (343 rows), `stores.csv` (40), `customers.csv` (24,000), `dates.csv` (1,826)
  - `sales_all.csv` (used only to start the data source and as a reference total)
- Concepts from the lecture this lab exercises, in order: Data Source page anatomy and live vs extract (slides "Anatomy of the Data Source page", "Logical layer vs physical layer", "Live connection vs extract"); wildcard unions and the generated Path / Table Name fields ("Manual union vs wildcard union", "Building the wildcard union", "Fields Tableau generates for a union"); relationships, noodles and performance options ("The Meridian Sales data source", "What a noodle actually does", "Joins vs relationships", "Performance Options on a relationship"); renaming, hiding, extracts and saving .tds/.tdsx ("Fix fields at the source, not on every sheet", "Four file types you will save"); joins in the physical layer ("The four join types", "Where joins bite: duplication"; stretch goal only).
- Field names: Module 1 used the raw CSV headers (`OrderDate`, `LineTotal`). Part D of this lab renames every field with spaces (`Order Date`, `Line Total`), and every later module uses the spaced names. Steps before Part D still show the raw names because that is what you see on screen until you rename them.
- **Tableau Public users:** everything in Parts A–E works in Tableau Public. Two differences are marked with **[Public]** notes: Public always creates the extract itself when you save, and it saves to your Tableau Public profile instead of to a `.twbx` on disk.

### Rejoining if you don't have the previous file

Module 1 built a single sheet from `sales_all.csv`. If you do not have `Meridian-L1-M01.twbx`, open Tableau, choose **To a File → Text file**, pick `sales_all.csv`, click **Sheet 1**, drag **LineTotal** to Text (it should read **50,613,219.96**), and save as `Meridian-L1-M01.twbx`. That is all you need to start this lab.

---

## Part A: A new data source and the wildcard union (≈20 min)

1. Open `Meridian-L1-M01.twbx`. On any worksheet, choose **Data → New Data Source** (or click the cylinder-with-plus icon in the toolbar).
2. Under **To a File**, click **Text file**. Browse to `shared-data/data/L1-core/sales_all.csv` and click **Open**. Tableau opens the Data Source page with `sales_all.csv` already on the canvas.
3. Take thirty seconds to find each part of the page from the lecture: the data source name top-left (it reads *sales_all*, possibly with a number appended because the Module 1 data source has the same name), the **Live / Extract** radio buttons and **Filters: Add** on the right, the canvas in the middle, and the data grid below. Click the small grid icon on the left edge of the data grid to switch to the **metadata grid**, then click it again to switch back.
4. In the left pane, notice the **Use Data Interpreter** checkbox under the connection. Leave it **unticked**; this file is clean. You will use it in Module 3.
5. A wildcard union searches only the folder its connection points to, and the monthly files live in a subfolder. Add a second connection to that folder: in the left pane, click **Add** next to **Connections**, choose **Text file**, browse into `L1-core/sales_monthly/`, pick `sales_2022-01.csv` and click **Open**.
6. On the canvas, right-click the **sales_all.csv** table and choose **Remove**. The canvas is now empty.
7. In the left pane, make sure the `sales_2022-01` connection is selected (click its name) so its files are listed, then drag **sales_2022-01.csv** onto the empty canvas.
8. Right-click the `sales_2022-01.csv` table on the canvas and choose **Convert to Union…**.
9. In the Union dialog, click the **Wildcard (automatic)** tab. In the **Include** box under *Files*, type:

   ```text
   sales_*.csv
   ```

10. Leave **Expand search to subfolders** and **Expand search to parent folder** both **unticked** (the parent folder holds `sales_all.csv`, which also matches the pattern and would double every row). Click **OK**. The table on the canvas now shows a union icon and its name ends in `+`.
11. Right-click the union table and choose **Rename**. Name it `Sales`.
12. Switch to the **metadata grid** and scroll to the bottom of the field list. Confirm that Tableau has added **Path** and **Table Name** (you may also see **File Paths**, depending on your version). Switch back to the data grid.

> 📷 _Screenshot: the Data Source page with two connections in the left pane (sales_all and sales_2022-01), a single table named Sales with the union icon on the logical canvas, and Path / Table Name visible at the end of the metadata grid._

13. Click the **Sheet 1** tab at the bottom, then **Worksheet → New Worksheet**. Rename the new sheet `Union check` (double-click its tab). Make sure the new data source (*sales_all* for now) is selected at the top of the Data pane.
14. Drag **Sales (Count)** from the Data pane onto **Text** on the Marks card. It reads **169,502**.
15. Drag **Table Name** onto **Text** as well. Right-click the green *Table Name* pill on the Marks card and choose **Measure → Count (Distinct)**. It reads **58**.
16. Drag **LineTotal** onto **Text**. SUM(LineTotal) reads **50,613,219.96**.

> ✅ **Checkpoint A:** `Union check` shows **169,502** rows, **58** distinct Table Name values, and SUM(LineTotal) = **$50,613,219.96** — exactly what `sales_all.csv` gave you in Module 1. Doubled numbers mean the parent folder was included; smaller numbers mean the pattern missed files.

## Part B: Relationships to the four dimension tables (≈20 min)

17. Return to the **Data Source** tab. In the left pane, click the **sales_all** connection so its files (`customers.csv`, `dates.csv`, `products.csv`, `sales_all.csv`, `stores.csv`) are listed.
18. Drag **products.csv** onto the logical canvas, to the right of **Sales**, and release when a drop zone appears. A noodle connects the two tables and the relationship editor opens below the canvas. Tableau proposes **ProductID = ProductID** because the names match. Accept it.
19. In the relationship editor, expand **Performance Options**. Under *Cardinality*, set the **Sales** side to **Many** and the **products.csv** side to **One**. Under *Referential Integrity*, leave both sides at **Some records match**.
20. Right-click the `products.csv` table and **Rename** it `Products`.
21. Drag **stores.csv** onto the canvas, dropping it on the **Sales** table (so the noodle connects to Sales, not to Products). Accept the proposed **StoreID = StoreID**. Set cardinality **Many** (Sales) to **One** (stores.csv), referential integrity **Some records match**. Rename the table `Stores`.
22. Drag **customers.csv** onto **Sales**. Accept **CustomerID = CustomerID**. Set **Many** to **One**, **Some records match**. Rename it `Customers`.
23. Drag **dates.csv** onto **Sales**. This time the relationship editor says no matching fields were found, because Sales calls the field *OrderDate* and the table calls it *Date*. In the left dropdown choose **OrderDate**; in the right dropdown choose **Date**. Set **Many** (Sales) to **One** (dates.csv), **Some records match**. Rename the table `Dates`.

> 📷 _Screenshot: the logical canvas with Sales in the centre and four noodles to Products, Stores, Customers and Dates; the relationship editor below shows OrderDate = Date with Performance Options expanded._

> ✅ **Checkpoint B:** Four noodles, all starting at **Sales**. Click each noodle in turn and confirm the pairs: ProductID = ProductID, StoreID = StoreID, CustomerID = CustomerID, OrderDate = Date. If a noodle connects Products to Stores (or any two dimensions), drag the dimension table off the canvas and drop it onto Sales again.

## Part C: Describe check — row counts per table (≈10 min)

24. Create a new worksheet and rename it `Table counts`.
25. In the Data pane, **double-click** each of these fields in turn: **Products (Count)**, **Stores (Count)**, **Customers (Count)**, **Dates (Count)**, **Sales (Count)**. Tableau builds a text table with *Measure Names* on Rows and *Measure Values* on Text automatically.
26. Read the five numbers.

> ✅ **Checkpoint C:** Products **343**, Stores **40**, Customers **24,000**, Dates **1,826**, Sales **169,502**. Because these are relationships, each table reports its *own* row count; nothing has been multiplied or dropped.

## Part D: Tidy, rename, extract, save (≈25 min)

27. Return to the **Data Source** tab. In the data grid, hover over the **Path** column header, click the dropdown arrow and choose **Hide**. Do the same for **Table Name** (and **File Paths** if it is present). Hidden fields leave the Data pane and are excluded from the extract.
28. Rename every field so it reads as English. On the Data Source page click a column header in the data grid (or switch to the **metadata grid**, which is faster for many fields), choose **Rename**, and type the new name. Work through the five tables; the table below is the complete list. Fields not listed (Quantity, Discount, SKU, Category, Subcategory, Brand, Color, Size, Status, Channel, Format, City, State, Region, Country, Latitude, Longitude, Email, Gender, Segment, Date, Year, Quarter) keep their names. Every later module refers to these spaced names, so spell them exactly.

    | Table | Rename |
    |---|---|
    | Sales | `OrderID` → **Order ID** · `OrderLineID` → **Order Line ID** · `OrderDate` → **Order Date** · `ShipDate` → **Ship Date** · `CustomerID` → **Customer ID** · `ProductID` → **Product ID** · `StoreID` → **Store ID** · `UnitPrice` → **Unit Price** · `LineTotal` → **Line Total** · `LineCost` → **Line Cost** · `PromoCode` → **Promo Code** |
    | Products | `ProductID` → **Product ID** · `ProductName` → **Product Name** · `UnitCost` → **Unit Cost** · `ListPrice` → **List Price** · `Weight_g` → **Weight (g)** · `LaunchDate` → **Launch Date** |
    | Stores | `StoreID` → **Store ID** · `StoreName` → **Store Name** · `OpenDate` → **Open Date** · `SquareFeet` → **Square Feet** |
    | Customers | `CustomerID` → **Customer ID** · `FirstName` → **First Name** · `LastName` → **Last Name** · `BirthDate` → **Birth Date** · `JoinDate` → **Join Date** · `LoyaltyTier` → **Loyalty Tier** · `MarketingOptIn` → **Marketing Opt-In** |
    | Dates | `DateKey` → **Date Key** · `YearQuarter` → **Year Quarter** · `MonthNumber` → **Month Number** · `MonthName` → **Month Name** · `MonthShort` → **Month Short** · `YearMonth` → **Year Month** · `DayOfWeek` → **Day Of Week** · `DayName` → **Day Name** · `IsWeekend` → **Is Weekend** · `FiscalYear` → **Fiscal Year** · `FiscalQuarter` → **Fiscal Quarter** |

    Then fix the one role Tableau guesses wrong. **Product ID** is a whole number, so on a worksheet it sits under Measures. Go to any sheet, right-click **Product ID** in the Sales table → **Convert to Dimension**, and do the same for **Product ID** in the Products table. An ID is something you group by, never something you add up. Renaming a field here changes its display name everywhere in the workbook; the metadata grid still shows the *Remote Field Name* so you can trace it back to the CSV header.

29. Click the data source name top-left (*sales_all*) and rename it:

    ```text
    Meridian Sales
    ```

30. Top-right, click **Extract**. Nothing happens yet; Tableau creates the extract when you leave the page.
31. Click the **Table counts** sheet tab. The **Save Extract As** dialog appears. Save `Meridian Sales.hyper` in the same folder as your workbook. Wait for the extract to finish (a few seconds).
    **[Public]** Tableau Public skips this dialog; the extract is created automatically when you save, and you cannot choose where it lives.
32. Remove the Module 1 scaffolding so **Meridian Sales** is the only data source in the workbook: right-click each of the Module 1 sheet tabs (**Total Revenue**, **Revenue by Year**, **Discrete vs Continuous**) → **Delete Sheet**, then in the Data pane right-click the Module 1 data source (*sales_all*, the one without the extract icon) → **Close**. Tableau refuses to close a data source a sheet still uses, which is why the sheets go first. The capstone rubric deducts a point for a leftover data source, and Module 11 reuses the sheet name *Revenue by Year*.
33. **File → Save As**, choose **Tableau Packaged Workbook (*.twbx)** and save as `Meridian-L1-M02.twbx`.
    **[Public]** **File → Save to Tableau Public As…**, name it `Meridian L1 M02`, then on your profile set it to hidden.
34. In the Data pane, right-click the **Meridian Sales** data source name and choose **Add to Saved Data Sources…**. Keep the type **Tableau Packaged Data Source (*.tdsx)** and save as `Meridian Sales.tdsx`. It now appears under **Saved Data Sources** on the Start page.
    **[Public]** This menu item is not available in Tableau Public; skip this step.

> ✅ **Checkpoint D:** The Data pane shows exactly one data source, **Meridian Sales**, with a small extract icon (two cylinders) next to it; Path and Table Name are no longer listed; fields read **Order Date**, **Line Total**, **Store Name** (no raw `OrderDate`-style names remain); **Product ID** is a dimension; `Meridian-L1-M02.twbx` and `Meridian Sales.tdsx` exist on disk.

## Part E: Verify revenue by Region and Category (≈10 min)

35. Create a new worksheet, rename it `Revenue check`.
36. Drag **Line Total** to **Text**. SUM(Line Total) = **50,613,219.96**.
37. From the **Stores** table, drag **Region** to **Rows**. Five rows appear.
38. Choose **Analysis → Totals → Show Column Grand Totals**. The grand total still reads 50,613,219.96.
39. Drag **Region** off the Rows shelf. From the **Products** table, drag **Category** to **Rows**. Seven rows appear.

> ✅ **Checkpoint E:** Revenue by Region: Online **$21,886,208.83**, West **$9,223,765.26**, East **$8,720,854.58**, Central **$6,130,369.16**, Mountain **$4,652,022.13**. Revenue by Category: Water Sports **$19,838,886.94** (top), Accessories $2,805,470.07 (bottom). Grand total **$50,613,219.96** in both views. If the total is larger than this with Category on Rows, a dimension was joined instead of related; see Troubleshooting.

40. **File → Save** (Ctrl+S / Cmd+S).

## Wrap-up

- Saved: `Meridian-L1-M02.twbx` and `Meridian Sales.tdsx`.
- What you built: a data source **Meridian Sales** whose single logical table Sales is a wildcard union of 58 monthly files, related many-to-one to Products, Stores, Customers and Dates, with technical fields hidden, every field renamed with spaces (`Order Date`, `Line Total`, `Store Name`), stored as a `.hyper` extract.
- What's next: Module 3 opens `Meridian-L1-M02.twbx`, adds Tomás's messy product export with the Data Interpreter, and fixes data types, splits and hierarchies on this data source. Meridian Sales, with the spaced field names from Part D, is the data source every remaining Level 1 module uses.

## Stretch goals

1. **The join alternative, and undo.** Switch the data source to **Live** first (otherwise every structural change forces a re-extract). On the Data Source page, **double-click** the **Sales** table to open its physical layer. From the *sales_all* connection, drag **products.csv** into the physical layer next to the union. In the join dialog, keep **Inner** and set the clause to **ProductID = ProductID**. Go to `Table counts`: Sales (Count) is still **169,502**. Why no duplication? Because `products.csv` has exactly one row per ProductID (343 unique keys), each sales line matches exactly one product row. Now imagine joining the Level 2 *Returns* table (12,937 rows keyed by OrderLineID): a sales line with two return records would appear twice and SUM(LineTotal) would rise. Also note the join's inner type: Products with no sales would vanish from the merged table, whereas the relationship keeps them. **Undo:** back on the Data Source page, inside the physical layer, click the `products.csv` box's dropdown and choose **Remove**, close the physical layer, switch back to **Extract** and re-save. — *Answer:* 169,502 rows both ways for Products; duplication appears only when the right-hand table has several rows per key value.
2. **How many days actually have sales?** On a new sheet, drag **Order Date** to Text and change its aggregation to **Count (Distinct)** (right-click the pill → Measure → Count (Distinct)). — *Answer:* **1,765** of the 1,826 dates in the Dates table; the 61 missing days are 1 Nov – 31 Dec 2026, which Dates covers but sales do not. That is why we chose *Some records match* for the Dates relationship.
3. **A temporary data source filter.** On the Data Source page click **Filters: Add → Add…**, pick **Order Date**, choose **Years**, tick only **2025**, OK. `Revenue check` now totals **$11,815,659.61**. Then remove the filter (Filters: Edit → select the filter → Remove) so the full history is back. — *Answer:* $11,815,659.61 is the 2025 revenue from REFERENCE_NUMBERS; the filter applied to every sheet at once, which is the point of a data source filter.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Sales (Count) shows 339,004 | The wildcard union included `sales_all.csv` (parent-folder expansion ticked, or the connection points at `L1-core` instead of `sales_monthly`) | Right-click the Sales table → Edit Union; untick the expansion boxes; confirm the search folder is `sales_monthly` |
| COUNTD(Table Name) is less than 58 | Typo in the pattern, or you built a manual union with a few files | Edit Union → Wildcard tab → pattern exactly `sales_*.csv` |
| Dragging dates.csv proposes no fields, and OK is greyed out | Field names differ (OrderDate vs Date) | Pick **OrderDate** on the left and **Date** on the right in the relationship editor |
| A noodle connects Products to Stores | You dropped a dimension onto another dimension | Drag the table off the canvas, then drop it directly onto **Sales** |
| Revenue by Category totals more than $50,613,219.96 | A table was joined in the physical layer instead of related, or a relationship uses the wrong fields | Open the Sales physical layer and remove any joined table; check each noodle's field pair |
| "Products (Count)" is missing from the Data pane | The table was not renamed, so the field is called *products.csv (Count)* | Rename the logical table on the Data Source page; the count field follows |
| Tableau keeps re-extracting after each change | You set Extract before finishing the structure | Switch to Live while editing, then back to Extract when done |

## Answer key

This lab uses no calculated fields. Aggregations set via the pill menu:

```text
Union check:    COUNT([Sales])          -> 169,502
                COUNTD([Table Name])    -> 58
                SUM([LineTotal])        -> 50,613,219.96   (before the Part D rename; SUM([Line Total]) afterwards)
Stretch 2:      COUNTD([Order Date])    -> 1,765
Wildcard union pattern:   sales_*.csv
Relationships:  Sales.ProductID  = Products.ProductID   (Many to One)
                Sales.StoreID    = Stores.StoreID       (Many to One)
                Sales.CustomerID = Customers.CustomerID (Many to One)
                Sales.OrderDate  = Dates.Date           (Many to One)
Referential integrity on all four: Some records match
Renames (Part D): every CamelCase header becomes a spaced name, e.g. OrderDate -> Order Date,
                LineTotal -> Line Total, StoreID -> Store ID, ProductName -> Product Name,
                BirthDate -> Birth Date (full table in step 28); Product ID converted to Dimension
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | 169,502 rows; 58 distinct Table Name; SUM(LineTotal) $50,613,219.96 |
| B | Four relationships from Sales: ProductID, StoreID, CustomerID, OrderDate = Date |
| C | Products 343; Stores 40; Customers 24,000; Dates 1,826; Sales 169,502 |
| D | One data source, Meridian Sales, extract icon shown; Path / Table Name hidden; fields renamed with spaces; Product ID a dimension; `.twbx` and `.tdsx` saved |
| E | Region: Online $21,886,208.83; West $9,223,765.26; East $8,720,854.58; Central $6,130,369.16; Mountain $4,652,022.13. Category: Water Sports $19,838,886.94. Total $50,613,219.96 |
| Stretch 1 | 169,502 rows after the inner join to Products |
| Stretch 2 | 1,765 distinct order dates |
| Stretch 3 | 2025 revenue $11,815,659.61 |
