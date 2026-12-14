# Lab 10: Performance

**Course:** Tableau · Level 2 · Module 10
**Time:** 90 minutes (Part A ≈ 25 min, Part B ≈ 40 min, Part C ≈ 10 min, Part D ≈ 15 min)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before I publish Marcus's store dashboards to two hundred people, show me where the time goes, what you changed, and the before-and-after numbers. One page."
**You will build:** a deliberately heavy **Slow Dashboard**, a performance recording of it, a tuned **Fast Dashboard** with eight measured optimizations plus an aggregated Store × Month extract, a Workbook Optimizer before/after comparison, and a one-page performance report.
**Start from:** `Meridian-L2-M09.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M10.twbx` (plus `perf-before.twbx`, `perf-after.twbx` and `perf-report.md`)

## Before you start

- Files needed: `Meridian-L2-M09.twbx`. For the aggregated extract and for rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv`.
- Fields this lab assumes exist in your Meridian data source (renamed with spaces in Level 1 or the Level 2 starter): `Order ID`, `Order Line ID`, `Order Date`, `Line Total`, `Line Cost`, `Quantity`, `Customer ID`, `Product ID`, `Store ID`, `Product Name`, `Category`, `Region`, `Store Name`, `Email`. The LOD `Order Value = {FIXED [Order ID] : SUM([Line Total])}` from Module 03.
- Concepts from the lecture this lab exercises, in order: the five stages and the Performance Recorder (slides "Five stages of every refresh", "What makes each stage slow", "Recording a session in Desktop", "Reading the recording: event types", "Reading habits that save time"; Part A), extract tuning, relationships and filter design ("Extract tuning: default vs tuned", "Relationships vs joins for speed", "Filter design for speed", "Materialize the expensive part at the source"; Part B fixes 3, 4, 6, 8 and the aggregate extract), calculation cost and dashboard design ("What calculations cost", "Dashboard design for speed", "Before and after: the lab's two dashboards"; fixes 1, 2, 5, 7), the Workbook Optimizer ("Running the Workbook Optimizer"; Part C), the tuning method ("The tuning method"; Parts B and D).
- Template for Part D: `snippets/perf_report_template.md`.
- **Tableau Public users:** Tableau Public cannot record performance (no **Settings and Performance → Start Performance Recording**). Everywhere this lab says "record", time the action with a stopwatch instead: run it three times and write down the median. Public always saves data as an extract, so fix 3 happens automatically; fixes 4, 8 and the aggregate extract use the Extract Data dialog, which Public does have. The Workbook Optimizer is part of the publish-to-Server flow and may not be available in Public; if the **Server** menu has no **Run Optimizer**, do Part C by hand using the rule list on the deck slide "Running the Workbook Optimizer" as a checklist.
- **Timing is relative.** Your absolute seconds depend on your laptop. Checkpoints in this lab are row and mark counts, which are identical for everyone; the timing columns are yours to fill in.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop. **Connect → To a File → Text file** → `sales_all.csv`. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` onto the canvas one at a time so they are **related** (not joined) to `sales_all.csv` on **ProductID**, **StoreID** and **CustomerID**. Leave the connection **Live** for now; Part B converts it.
2. Click **Sheet 1**. In the Data pane rename the fields you will use so they have spaces: `Order ID`, `Order Line ID`, `Order Date`, `Line Total`, `Line Cost`, `Customer ID`, `Product ID`, `Store ID`, `Product Name`, `Store Name`.
3. **Analysis → Create Calculated Field**:
   ```text
   Order Value = {FIXED [Order ID] : SUM([Line Total])}
   ```
4. Verify: a text table with `SUM(Line Total)` and no filters reads **$50,613,219.96**; `COUNTD(Order Line ID)` reads **169,502**. You can now start Part A; you will not have the Module 09 **Revenue Forecast** sheet for the optional demo repeat, which is fine.

---

## Part A: Build and record the Slow Dashboard (≈25 min)

You are going to build something bad on purpose. Every step below is a real mistake taken from real workbooks; recognising them later is the point.

### A1. Nine heavy sheets

1. Open `Meridian-L2-M09.twbx`. **File → Save As** → `Meridian-L2-M10.twbx` so Module 09's file stays intact.
2. New worksheet, rename **Slow Scatter**. Drag `Line Total` to **Columns** and `Line Cost` to **Rows**. Drag `Order Line ID` to **Detail** on the Marks card. Mark type **Circle**. Tableau now has to place one circle per order line.
   > 📷 _Screenshot: a dense scatter; the status bar at the bottom reads "169,502 marks"._
3. New worksheet, rename **Slow Crosstab**. Drag `Order Line ID` to **Rows** and `Category` to **Columns**. Drag `Line Total` to **Text**. If Tableau offers to add the field to the view without the row limit prompt, accept; this view has 169,502 rows and 7 columns.
4. New worksheet, rename **Slow Email**. **Analysis → Create Calculated Field**:
   ```text
   Email Upper LOD = {FIXED [Customer ID] : MAX(UPPER([Email]))}
   ```
   Drag `Email Upper LOD` to **Rows**, `Line Total` to **Columns**. Sort descending by `Line Total`. This is a string LOD across all 169,502 lines producing a 22,726-row bar chart.
5. New worksheet, rename **Slow Trend**. `Order Date` (continuous, **Day**: right-click the pill → **Day** in the lower, continuous group) on **Columns**, `SUM(Line Total)` on **Rows**, `Category` on **Color**. Line chart with 7 lines × 1,765 days.
6. New worksheet, rename **Slow Map**. Double-click `Latitude` then `Longitude`; drag `Store ID` and `Store Name` to **Detail**; `SUM(Line Total)` to **Size**; `Region` to **Color**. Set the map style to one with more layers (**Map → Map Layers**, tick **Streets, Highways, Routes**) and leave the zoom at default.
7. New worksheet, rename **Slow Category**. `Category` on **Rows**, `SUM(Line Total)` on **Columns**; add a **Grand Total** (**Analysis → Totals → Show Column Grand Totals**).
8. New worksheet, rename **Slow Running**. Duplicate **Slow Crosstab** (right-click tab → **Duplicate**), rename, and on the `SUM(Line Total)` pill choose **Quick Table Calculation → Running Total**. A table calculation over 169,502 cells.
9. New worksheet, rename **Slow Customers**. `Customer ID` on **Rows**, `COUNTD(Order ID)` on **Columns** (drag `Order ID`, then on the pill **Measure → Count (Distinct)**), sorted descending.
10. New worksheet, rename **Slow KPI**. Drag `Line Total` to **Text**; nothing else. One mark, included so you can see that even a one-mark sheet costs a query.

> ✅ **Checkpoint A1:** With **Slow Scatter** open, the status bar reads **169,502 marks**. With **Slow Crosstab** open, `COUNTD(Order Line ID)` dropped onto Text in a scratch sheet, or the status bar, confirms **169,502 rows**. **Slow Email** has **22,726** bars (the customers who have purchased).

### A2. Assemble the dashboard

11. **Dashboard → New Dashboard**. Rename it **Slow Dashboard**. In the **Size** drop-down on the Dashboard pane choose **Automatic**.
12. Drag all nine sheets onto the canvas as tiled objects, in any arrangement (three rows of three works).
13. Hover **Slow Category** → down arrow → **Filters → Category**. Repeat to add filter cards for **Region** (from Slow Map), **Year(Order Date)** (from Slow Trend; choose the discrete **Year** form), **Customer ID** (from Slow Customers), **Product Name** (from Slow Scatter: first drag `Product Name` to **Detail** on that sheet so it is offered) and **Store Name** (from Slow Map). That is six quick filters.
14. For every one of the six filter cards: down arrow → **Only Relevant Values**; and down arrow → **Apply to Worksheets → All Using This Data Source**. Leave Customer ID and Product Name as **Multiple Values (List)**.
15. **File → Save**.

> 📷 _Screenshot: Slow Dashboard with nine tiled sheets and six filter cards down the right, Size reading Automatic._

### A3. Record it

16. Close the dashboard tab's view by clicking any worksheet tab (so opening the dashboard is part of the recording).
17. **Help → Settings and Performance → Start Performance Recording**. Nothing visible happens; that is normal.
18. Click the **Slow Dashboard** tab and wait until all nine sheets have drawn.
19. In the **Region** filter, untick **(All)** and tick **West**. Wait. Then in **Category**, untick **(All)** and tick **Water Sports**. Wait. Then tick **(All)** in both to reset.
20. Click the **Slow Scatter** tab, then back to **Slow Dashboard**.
21. **Help → Settings and Performance → Stop Performance Recording**. Tableau opens a new workbook (the Performance Summary). In it: **File → Save As** → `perf-before.twbx`, in the same folder as your workbook.
22. In the summary, look at the **Timeline** at the top (one row per sheet, coloured by event type), then the **Events Sorted by Time** chart below it. Drag the **Events Over** (seconds) slider to **0** so short events show too.
23. Click the longest **Executing Query** bar. The **Query** text appears at the bottom. Read which fields it names.
24. Write the five longest events into the Part 3 table of `snippets/perf_report_template.md` (copy the template to `perf-report.md` first): event type, sheet, seconds, and in your own words what it was doing. Also count the **Executing Query** events that happened during the dashboard open (before the first filter change).

> ✅ **Checkpoint A3:** Your recording contains at least these event categories: **Executing Query**, **Compiling Query** and **Computing Layout**; most students also see **Connecting to Data Source** (a live CSV connection). The dashboard open produced **at least 9** Executing Query events (one per sheet) and, with Only Relevant Values on six cards, usually **12–20**. The longest single event is almost always on **Slow Scatter** or **Slow Crosstab**. _Tableau Public: skip; record the stopwatch median for "open dashboard" and "change Region to West" instead._

25. Repeat steps 16–21 once more and keep the second summary as `perf-before.twbx` (overwrite the first). The first run of a workbook includes reading the CSV files and cold caches; the second run is closer to what a viewer experiences.

---

## Part B: Eight optimizations, one at a time (≈40 min)

Work through the fixes in order. **After each fix**, repeat the same actions (open dashboard, Region → West, Category → Water Sports, reset) and write the time in the *After* column of the table below, then copy it into the report. Use the recorder's total elapsed time (or the stopwatch median on Public). The *Before* column of fix 1 is your Part A time; the *Before* of each later fix is the *After* of the previous one, so you attribute each saving to one change.

| # | Fix | Before (s) | After (s) | Saved (s) |
|---|---|---|---|---|
| 1 | Scatter → Order Value band × Category | | | |
| 2 | Remove Order Line ID crosstab (and Slow Running) | | | |
| 3 | Hide unused fields + extract (Logical Tables) | | | |
| 4 | Ops copy: extract filter Order Date ≥ 2024-01-01 | | | |
| 5 | String LOD → `Email Upper` on Customers | | | |
| 6 | Customer ID / Product Name filters → Region context + action filters | | | |
| 7 | Fixed size 1400 × 900 | | | |
| 8 | Compute Calculations Now | | | |
| 9 | Aggregate extract Store × Month for summary sheets | | | |

### Fix 1: replace the scatter with a binned, aggregated version

26. Duplicate **Slow Dashboard** (right-click tab → **Duplicate**) and rename the copy **Fast Dashboard**. You will tune the copy and keep the original for comparison.
27. New worksheet, rename **Fast Value Bands**. In the Data pane right-click `Order Value` → **Create → Bins…**. Name it **Order Value (bin)**, **Size of bins** `250`. Click **OK**.
28. Drag `Order Value (bin)` to **Columns**, `Category` to **Color**, `SUM(Line Total)` to **Rows**. Mark type **Bar**. This shows the same revenue-by-order-size story as the scatter with a few hundred marks instead of 169,502.
29. On **Fast Dashboard**, hover **Slow Scatter** → down arrow → **Remove from Dashboard**. Drag **Fast Value Bands** into the gap.
30. Re-run the timing actions and fill in row 1.

> ✅ **Checkpoint B1:** The status bar on **Fast Value Bands** reads **159 marks** (25 value bands of $250 × 7 categories, counting only band-category combinations that have sales; the largest order is $7,229.94 so the top band is $7,000). Method: Python, `floor(OrderValue/250)*250` per order, then count distinct (band, Category) pairs over order lines.

### Fix 2: remove the Order Line ID crosstab

31. On **Fast Dashboard**, remove **Slow Crosstab** and **Slow Running** (the running total over the same crosstab) from the dashboard.
32. If Marcus still needs line-level detail, add it behind an action: new worksheet **Fast Detail** with `Order Line ID`, `Order Date`, `Product Name`, `Quantity`, `Line Total` as a text table; put `Category` and `Store ID` on **Detail**; then **Dashboard → Actions → Add Action → Filter**, source **Fast Value Bands** (Select), target **Fast Detail**, clearing the selection **Exclude all values**. Place **Fast Detail** at the bottom of the dashboard. It is empty until a bar is clicked, so it costs nothing on open.
33. Re-run the timing actions and fill in row 2.

### Fix 3: hide unused fields and extract

34. Open the **Data Source** tab. Your chain workbook has used an **Extract** since Module 01; if you rejoined with a live connection, change **Live** to **Extract** at the top right. Click **Edit** next to Extract.
35. In the **Extract Data** dialog read the **Data Storage** section. **Logical Tables** (one stored table per logical table of the relationship model) is the default and the only option for a multi-table relationship model such as Meridian Sales; **Physical Tables** is offered only when a data source is a single logical table built from equality joins, and it switches off extract filters, aggregation and Top N. Leave **Logical Tables** selected and leave Filters empty for this main extract (fix 4 uses a filtered copy). Click **Hide All Unused Fields**. Click **OK**, then click a worksheet tab; Tableau asks where to save the `.hyper` file. Save it next to the workbook.
   > 📷 _Screenshot: Extract Data dialog with Logical Tables selected and the Hide All Unused Fields button highlighted._
36. In the Data pane, open the drop-down at the top → tick **Show Hidden Fields** to confirm that fields such as `Ship Date`, `SKU`, `Weight_g`, `Birth Date` are greyed out (hidden) and no longer in the extract.
37. Re-run the timing actions and fill in row 3. **Connecting to Data Source** should drop to near zero.

> ✅ **Checkpoint B3:** `COUNTD(Order Line ID)` on a scratch sheet still reads **169,502**; `SUM(Line Total)` still reads **$50,613,219.96**. Hiding fields removes columns, never rows.

### Fix 4: an "ops" copy with an extract filter

Marcus's operations views only ever look at 2024 onward. Rather than filter 2022–2023 out on every query, remove those rows from a second extract.

38. In the Data pane, right-click the data source name → **Duplicate**. Rename the copy **Meridian Ops (2024+)** (right-click → **Rename**).
39. With the copy selected, **Data → Meridian Ops (2024+) → Extract Data…**. **Data Storage → Logical Tables** (the default; extract filters and aggregation need it). Under **Filters** click **Add…** → `Order Date` → **Range of Dates** → start **1/1/2024**, leave the end open (**Starting date** option) → **OK**. Click **Extract**, save the `.hyper`.
40. Switch **Slow Trend** to the Ops data source: open the sheet, select **Meridian Ops (2024+)** in the Data pane; because field names match, Tableau keeps the pills. (If a pill goes red, drag the same-named field from the Ops source onto it.) Also change the trend's date to **Month** instead of Day: right-click the `Order Date` pill → continuous **Month**.
41. Re-run the timing actions and fill in row 4.

> ✅ **Checkpoint B4:** On a scratch sheet using **Meridian Ops (2024+)**, `COUNTD(Order Line ID)` reads **109,645** order lines, `COUNTD(Order ID)` reads **70,291** orders and `SUM(Line Total)` reads **$33,038,646.75**. Method: Python, `sales_all.csv` rows with OrderDate ≥ 2024-01-01 (35,749 + 39,694 + 34,202 lines for 2024, 2025 and 2026).

### Fix 5: replace the string LOD

Every customer has exactly one email, so `MAX(UPPER([Email]))` grouped by customer over 169,502 lines is wasted work.

42. In the Data pane, find the **Customers** table section and create a calculated field there (**Analysis → Create Calculated Field**):
    ```text
    Email Upper = UPPER([Email])
    ```
    Because `Email` comes from the Customers table, Tableau computes this over 24,000 customer rows, not 169,502 sales lines.
43. Open **Slow Email**, rename it **Fast Email**, and replace the `Email Upper LOD` pill on Rows with `Email Upper`. Add `Customer ID` to **Filters → Top → By field → Top 20 by SUM(Line Total)** so the sheet shows 20 bars, not 22,726. Confirm the dashboard copy updated.
44. Prep-side alternative (if you have Tableau Prep Builder from Module 02): in your Module 02 flow add a Clean step on the Customers input, **Create Calculated Field** `UPPER([Email])` named `EmailUpper`, output to `customers_clean.hyper`, and connect to that instead. Source-side alternative: ask Sam to add the column to the `Customers` table or to `vw_SalesDetail` in `meridian.db`. Either way Tableau only reads the column.
45. Delete `Email Upper LOD` from the Data pane (right-click → **Delete**) if nothing else uses it.
46. Re-run the timing actions and fill in row 5.

> ✅ **Checkpoint B5:** `COUNTD(Email Upper)` on a scratch sheet reads **24,000** (one per customer in the Customers table); `COUNTD(Email Upper)` with `Order ID` on Detail or any Sales measure present reads **22,726** (customers who have purchased). The Top 20 bar is **the same customer** whether you use the LOD or the row-level field.

### Fix 6: context filter plus action filters instead of high-cardinality quick filters

47. On **Fast Dashboard**, remove the **Customer ID**, **Product Name** and **Store Name** filter cards (down arrow → **Remove from Dashboard**). Also open each worksheet and remove those fields from the **Filters** shelf (removing the card alone leaves the filter in place on the sheet).
48. On the **Region** filter card: down arrow → untick **Only Relevant Values** (choose **All Values in Database**). Then open any sheet on the dashboard, right-click `Region` on the Filters shelf → **Add to Context**. The pill turns grey. Because the filter is applied to **All Using This Data Source**, it becomes a context filter on every sheet.
49. Do the same for the **Category** and **Year(Order Date)** cards: switch from **Only Relevant Values** to **All Values in Database**. Change Year to **Single Value (Dropdown)**. On the Region card, down arrow → **Customize → Show Apply Button**.
50. Add action filters for what the removed cards did: **Dashboard → Actions → Add Action → Filter**, source **Slow Map** (Select), target all other sheets, clearing → **Show all values**; name it **Store filters all**. Add a second: source **Slow Category** (Select), target all others; name it **Category filters all**.
51. Re-run the timing actions (now: open, Region → West → **Apply**, click Water Sports bar, reset) and fill in row 6.

> ✅ **Checkpoint B6:** Fast Dashboard shows **3** filter cards (Region, Category, Year) and none uses Only Relevant Values. With Region = **West** applied, `SUM(Line Total)` on Slow KPI reads **$9,223,765.26**; with Region = **Mountain**, **$4,652,022.13** (REFERENCE_NUMBERS, revenue by region). The recording's Executing Query count on open drops to roughly the number of sheets.

### Fix 7: fixed size

52. On **Fast Dashboard**, **Size** drop-down → **Fixed size** → **Custom** → width **1400**, height **900** (the Level 2 standard from Module 07; the capstone uses the same). Tidy the layout so nothing scrolls.
53. Re-run the timing actions and fill in row 7. In Desktop the saving is small; on Tableau Cloud a fixed size also lets the server reuse rendered output between viewers, which you cannot measure here but should note in the report.

### Fix 8: Compute Calculations Now

54. In the Data pane, right-click the main data source → **Extract → Compute Calculations Now**. Tableau rewrites the `.hyper` with the results of row-level calculated fields (such as `Email Upper` and any Module 03–06 row-level calcs) stored as columns. Repeat for **Meridian Ops (2024+)**.
55. Re-run the timing actions and fill in row 8.

### Aggregate extract: Store × Month for the summary dashboard

The KPI, category and map sheets never need order-line grain. Build a third data source that holds one row per store per month.

56. **Data → New Data Source → Text file** → `sales_all.csv`; drag `stores.csv` onto the canvas to relate on **StoreID**. Rename the data source **Meridian Store Month**.
57. Hide every field you do not need: in the Data pane select `Order ID`, `Order Line ID`, `Ship Date`, `Customer ID`, `Product ID`, `Unit Price`, `Discount`, `Promo Code` and all Stores columns except `Store ID`, `Store Name`, `Region`, `Channel`, `Format`, `City`, `State`, `Latitude`, `Longitude`; right-click → **Hide**. Keep `Order Date`, `Quantity`, `Line Total`, `Line Cost`.
58. Switch the data source to **Extract** → **Edit**. **Data Storage → Logical Tables**. Tick **Aggregate data for visible dimensions** and tick **Roll up dates to → Month**. Click **OK** and save the `.hyper` as `meridian_store_month.hyper`.
59. Point **Slow KPI**, **Slow Category** and **Slow Map** at **Meridian Store Month** (open each, select the data source in the Data pane; pills stay because names match). Rename them **Fast KPI**, **Fast Category**, **Fast Map**. On **Fast Map**, in **Map → Map Layers**, untick **Streets, Highways, Routes**; **Map → Map Options**, untick **Allow Pan and Zoom** so viewers cannot request high-zoom tiles.
60. Re-run the timing actions and fill in row 9. Then **File → Save**.

> ✅ **Checkpoint B9:** On a scratch sheet using **Meridian Store Month**, `COUNT(Line Total)` (number of rows in the extract) reads **2,214** and `SUM(Line Total)` still reads **$50,613,219.96**. Method: Python, distinct (StoreID, year-month) pairs with sales: 36 stores × 58 months = 2,088, plus S024 Madison 52 months (opened 2022-07), S037 Burlington 29, S039 Tampa 28 and S038 Portland 17 = **2,214**. If you see **15,269**, `Category` (via Products) is still visible, which multiplies the rows; hide it. If you see 169,502, aggregation did not apply: check that storage is Logical Tables and the Aggregate box is ticked.

> 📷 _Screenshot: Fast Dashboard at 1400 × 900 with Fast KPI, Fast Category, Fast Map, Fast Value Bands, Fast Email (Top 20) and the empty Fast Detail panel; three filter cards; the Region card with an Apply button._

61. Final recording: repeat the Part A3 recording on **Fast Dashboard** (same actions: open, Region → West → Apply, click Water Sports, reset, switch tabs). Save the summary as `perf-after.twbx`. Record the total elapsed time and the five longest events in the report.

---

## Part C: Workbook Optimizer before and after (≈10 min)

62. Before you change anything else, run the Optimizer on the workbook as it now stands: **Server → Run Optimizer**. (If you are signed in to a Tableau Cloud site, the same check is offered as a **Run Optimizer** option in **Server → Publish Workbook**; do not publish yet, Module 11 does that.) The results pane groups rules into **Take action**, **Needs review** and **Passed**, and lists the sheets, fields or data sources each rule found.
63. Because **Slow Dashboard** still exists in the workbook, several rules will still fail. Write them into the Part 5 table of your report as the *Before* column. Expect, at minimum: **Dashboard size not fixed** (Slow Dashboard), **Filter uses "Only relevant values"** (Slow Dashboard's six cards), **Number of views in dashboard**, **Number of filters**, **Number of workbook sheets** (about 50 after Modules 01–09 plus today's), and, if any calculated field is not yet materialized, **Non-materialized calculations**. The exact thresholds behind each rule are Tableau's and change between releases; copy the rule text as the Optimizer shows it.
64. Now delete **Slow Dashboard** and the sheets only it used (**Slow Scatter**, **Slow Crosstab**, **Slow Running**, **Slow Customers**, **Slow Trend** if you replaced it) — right-click tab → **Delete**. Keep `perf-before.twbx` as the evidence that they existed.
65. **Server → Run Optimizer** again. Record the *After* column: rules that moved to **Passed** and any that remain in **Needs review** (**Number of workbook sheets** probably stays there because of Modules 01–09; **Number of LOD calculations** may too). For each remaining item write one line saying whether you will act on it or accept it, and why.

> ✅ **Checkpoint C:** **Dashboard size not fixed** and **Filter uses "Only relevant values"** are in **Passed** after step 65. **Unused fields** passes for the two extracts where you clicked Hide All Unused Fields. If **Non-materialized calculations** still fails, re-run **Extract → Compute Calculations Now** on the data source it names. _Tableau Public: tick each rule by hand against the list on the deck slide "Running the Workbook Optimizer"._

---

## Part D: the one-page report for Sam (≈15 min)

66. Open `perf-report.md` (your copy of `snippets/perf_report_template.md`). Fill sections 1–6 from your two recordings, your Part B table and your Part C lists. Keep it to one page: numbers, not adjectives.
67. In section 6, recommend which data source Module 11 should publish for Marcus's team (the Store × Month aggregate for the summary, the detail extract for drill-through), a refresh schedule (incremental on `Order Date` nightly, full refresh weekly), and a default filter state (Region = All, Year = 2026) so that viewers hit the server cache.
68. Save the report next to the workbook. **File → Save** `Meridian-L2-M10.twbx`.

## Wrap-up

- Save as `Meridian-L2-M10.twbx`, with `perf-before.twbx`, `perf-after.twbx` and `perf-report.md` beside it.
- What you built: a **Fast Dashboard** (fixed 1400 × 900, 5–6 sheets, 3 filter cards, a Region context filter, two action filters, a 159-mark band chart and a drill-through detail panel); three data sources (detail extract with hidden fields and materialized calcs, **Meridian Ops (2024+)** with 109,645 lines, **Meridian Store Month** with 2,214 rows); two performance recordings and an Optimizer before/after; a one-page report.
- What's next: Module 11 publishes this workbook and the **Meridian Store Month** / detail data sources to Tableau Cloud, adds row-level security, refresh schedules and alerts. Keep all three `.hyper` files.

## Stretch goals

1. **Incremental refresh.** On **Meridian Ops (2024+)**: **Data → Meridian Ops (2024+) → Extract Data…** → tick **Incremental refresh** → identify new rows using `Order Date`. Then add `shared-data/data/L1-core/sales_monthly/sales_2026-10.csv`'s rows conceptually: explain what an incremental refresh would add and what it would miss. — *Answer:* Incremental refresh appends rows whose `Order Date` is later than the current maximum (2026-10-31), so a new month's file would be added without re-reading 109,645 lines; it would **miss** corrections to existing rows and any late-arriving rows dated earlier than the maximum, which is why the report recommends a weekly full refresh.
2. **Count the queries.** In `perf-after.twbx`, count the **Executing Query** events on the Fast Dashboard open and compare with `perf-before.twbx`. — *Answer:* Before: at least 9 (one per sheet) plus one per Only-Relevant-Values filter card (6), typically 15–20. After: about one per sheet (5–6), because no card uses Only relevant values and the action-filtered **Fast Detail** sheet runs no query until clicked.
3. **INCLUDE vs FIXED.** Create `{INCLUDE [Store ID] : SUM([Line Total])}` and put `AVG` of it on a Region bar chart on **Meridian Store Month**; record a refresh while changing Year. Then replace it with a FIXED version at Store × Year and record again. — *Answer:* The INCLUDE version issues a second query at Region × Store grain each time Year changes; the FIXED version `{FIXED [Store ID], YEAR([Order Date]) : SUM([Line Total])}` is a single stable subquery. Both give the same average store revenue per region when the view is Region × Year (e.g. Mountain, all years: $4,652,022.13 / stores in Mountain) because the grains coincide; the difference is only in the recording.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| **Start Performance Recording** is missing from Help → Settings and Performance | Tableau Public, or Tableau Reader | Use the stopwatch method; Public cannot record |
| The Performance Summary shows only two or three events | **Events Over** slider is at its default (0.1 s) and your laptop is fast | Drag the slider to 0; also record the second run, not the first |
| Slow Scatter status bar shows far fewer than 169,502 marks | `Order Line ID` is not on Detail, or a filter from Module 09 is still on the sheet | Drag `Order Line ID` to Detail; clear the Filters shelf |
| Extract Data dialog greys out **Filters** and **Aggregate data for visible dimensions** | Data Storage is **Physical Tables** | Switch to **Logical Tables** for the Ops and Store Month extracts |
| Meridian Store Month has 15,269 or 169,502 rows | A product-level field (Category) is still visible, or Aggregate was not ticked | Hide fields from Products (or remove the Products table), tick Aggregate, re-extract |
| Removing a filter card did not speed anything up | The field is still on the worksheet's Filters shelf | Open the sheet and remove the pill from Filters; the card is only a display |
| **Add to Context** is missing from the Region pill's menu | You right-clicked the card on the dashboard, not the pill on a worksheet | Open any sheet that has Region on Filters and right-click the pill there |
| **Server → Run Optimizer** is missing | Desktop older than 2022.1, or Tableau Public | Update Desktop, or use the rule list on the deck slide "Running the Workbook Optimizer" by hand |
| Optimizer still reports **Non-materialized calculations** | Compute Calculations Now was run on one data source only | Run it on every extract the rule names |

## Answer key

All formulas used in this lab, in order:

```text
-- Rejoining / Module 03 (reused)
Order Value      = {FIXED [Order ID] : SUM([Line Total])}

-- Part A (deliberately slow)
Email Upper LOD  = {FIXED [Customer ID] : MAX(UPPER([Email]))}
-- Slow Running: Quick Table Calculation → Running Total on SUM([Line Total])
-- Slow Customers: COUNTD([Order ID]) by Customer ID

-- Part B
-- Fix 1: Bins on Order Value, size 250  →  Order Value (bin)
Email Upper      = UPPER([Email])            -- Fix 5, on the Customers table
-- Fix 5 Prep alternative (Clean step calculated field): UPPER([Email])  →  EmailUpper
-- Fix 6: Region on Filters → Add to Context; filter cards → All Values in Database;
--        Region card → Customize → Show Apply Button
-- Fix 4 extract filter: Order Date, Range of Dates, starting 1/1/2024
-- Store Month extract: Aggregate data for visible dimensions, Roll up dates to Month

-- Stretch 3
Store Rev (INCLUDE) = {INCLUDE [Store ID] : SUM([Line Total])}
Store Rev (FIXED)   = {FIXED [Store ID], YEAR([Order Date]) : SUM([Line Total])}
```

Dashboard actions on Fast Dashboard:

| Name | Type | Source | Run on | Target / detail |
|---|---|---|---|---|
| Bands show detail | Filter | Fast Value Bands | Select | Fast Detail; clearing → Exclude all values |
| Store filters all | Filter | Slow Map / Fast Map | Select | All other sheets; clearing → Show all values |
| Category filters all | Filter | Slow Category / Fast Category | Select | All other sheets; clearing → Show all values |

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A1 | 169,502 marks (scatter); 169,502 rows (crosstab); 22,726 bars (Slow Email) | DATA_DICTIONARY order lines; distinct CustomerID in sales_all.csv |
| A3 | Event categories present: Executing Query, Compiling Query, Computing Layout (usually Connecting to Data Source); ≥ 9 Executing Query events on open, typically 12–20 | Recorder; one query per sheet + one per relevant-values card |
| B1 | 159 marks | Python: distinct (floor(OrderValue/250)·250, Category) pairs; 25 bands, max order $7,229.94 |
| B3 | 169,502 lines; $50,613,219.96 | Unchanged by hiding fields |
| B4 | 109,645 lines; 70,291 orders; $33,038,646.75 | Python: OrderDate ≥ 2024-01-01 (2024: 35,749; 2025: 39,694; 2026: 34,202) |
| B5 | COUNTD(Email Upper) = 24,000 alone; 22,726 with a Sales field in the view | Customers table rows; customers who purchased |
| B6 | 3 filter cards; West = $9,223,765.26; Mountain = $4,652,022.13 | REFERENCE_NUMBERS revenue by region |
| B9 | 2,214 rows; $50,613,219.96 | Python: distinct (StoreID, month): 36×58 + 52 + 29 + 28 + 17 |
| C | Dashboard size not fixed → Passed; Only relevant values → Passed | Workbook Optimizer after deleting Slow Dashboard |
| Stretch 2 | Before 15–20 queries on open; after ≈ number of sheets | perf-before vs perf-after |
