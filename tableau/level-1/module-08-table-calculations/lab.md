# Lab 08: Table calculations

**Course:** Tableau · Level 1 · Module 08
**Time:** 75–90 minutes (Part A–E ≈ 60 min; Parts F–G ≈ 20 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "For the dashboard next week I need cumulative revenue, month-on-month growth against last year, each category's share by year, where every store ranks in its region, and a smoothed trend line. Tomás also wants a first look at which subcategories make up 80% of revenue."
**You will build:** six worksheets, each driven by a table calculation whose direction you set deliberately, plus a filter that hides a row without re-basing percent of total.
**Start from:** `Meridian-L1-M07.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M08.twbx`

> **Sheet names matter.** Module 9 opens `Meridian-L1-M08.twbx` and expects worksheets named exactly **Running Total**, **YoY Growth**, **% of Total by Year**, **Store Rank in Region** and **3-Month Moving Avg**. Name them as you go.

## Before you start

- Files needed: nothing new. `Meridian-L1-M07.twbx` already contains the extract built from `shared-data/data/L1-core/` (sales union related to Products, Stores, Customers, Dates).
- Field names: this lab writes the Module 2 spaced names `[Line Total]`, `[Order Date]`, `[Store Name]`, `[Category]`, `[Subcategory]`, `[Region]`. If you rejoin, rename the fields the same way (step 3 below).
- Concepts from the lecture this lab exercises, in deck order: what a table calc is and the Δ pill (slides "A table calculation runs on the query result, not the data", "Order of operations: table calcs run last", "Aggregate calc vs table calc", "Demo: your first table calculation"); Quick Table Calculations and their functions ("Quick Table Calculations (1 of 2)", "Quick Table Calculations (2 of 2)", "What the quick calcs write: running total, difference", "More table functions: total, rank, window, position", "Difference and Percent Difference on yearly revenue"); Compute Using, Table (across/down), Specific Dimensions and the Edit Table Calculation dialog ("Partitioning vs addressing" through "Demo: rank of stores within region", in particular "The six Compute Using choices", "The Edit Table Calculation dialog" and "Specific Dimensions: the rules of thumb"); secondary calculations and the Pareto ("Nested table calcs: how a Pareto curve is built", "The same Pareto written by hand", "Pareto preview: Meridian's subcategories"); filtering with LOOKUP ("Filter without changing the calc: the LOOKUP trick").
- Tableau Public users: everything in this lab works in Tableau Public. Save to your profile as "Meridian L1 M08" and hide it from your public gallery.
- All formulas are also in `snippets/table_calcs.txt`.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv` and `stores.csv` onto the canvas to create relationships (Sales–Products on ProductID; Sales–Stores on StoreID). Dates and Customers are not needed for this lab.
3. Rename the data source **Meridian Sales** and rename the fields as in the Module 2 rename table, at minimum `LineTotal` → **Line Total**, `OrderDate` → **Order Date**, `StoreName` → **Store Name**, `StoreID` → **Store ID**. (Right-click the field → **Rename**.)
4. Optionally create an extract (**Data Source page → Extract**). Go to Sheet 1. You can now start Part A; the Module 7 calculated fields are not required here.

---

## Part A: Running Total (≈12 min)

A running total of monthly revenue, first over the whole period and then restarting each year.

1. Create a new worksheet (**Worksheet → New Worksheet**, or the "+" tab) and rename it **Running Total** (double-click the tab).
2. Drag **Order Date** to **Columns**. Right-click the pill → choose the **Month** option in the lower, continuous group (the one that shows *May 2015* as its example). The pill turns green and reads **MONTH(Order Date)**.
3. Drag **Line Total** to **Rows**. You have the monthly revenue line from Module 5, peaking every summer and December.
4. Hover the last point (October 2026) and confirm it reads **$786,398.48**. This is the plain monthly value before any table calc.
5. Right-click the **SUM(Line Total)** pill on Rows → **Quick Table Calculation → Running Total**.
6. Look at the pill: it now carries a small **Δ** triangle. Hover it and read the tooltip: *Running sum of SUM(Line Total) computed along Table (across)*.

```text
RUNNING_SUM(SUM([Line Total]))
```

> 📷 _Screenshot: the monthly line now climbs steadily from bottom-left to top-right, ending near $50M; the Rows pill shows the Δ triangle._

> ✅ **Checkpoint A1:** Hover the last point (October 2026). The running total reads **$50,613,219.96**, the grand total of `Line Total` (REFERENCE_NUMBERS: Revenue). Hover December 2022: **$8,207,620.96** (the 2022 total). Hover December 2023: **$17,574,573.21** (SUM of 2022 + 2023).

Now make it restart every year.

7. Drag **Order Date** from the Data pane onto **Color** on the Marks card. Tableau defaults to **YEAR(Order Date)**; keep that. The single line is now five coloured segments, one per year. Because your axis is a continuous month that includes the year, each year's segment sits in its own part of the axis.
8. Hover the Δ pill and read the tooltip. With Table (across), a dimension on Color is not on Columns, so Tableau usually treats Year as a partition already and the segments may restart on their own. Do not rely on that: a shelf-based setting changes meaning the moment a pill moves. Right-click the **SUM(Line Total)** Δ pill → **Edit Table Calculation**.
9. Under **Compute Using**, choose **Specific Dimensions**. Tick **Month of Order Date** and **untick Year of Order Date**. Tableau highlights one year's marks in yellow in the view to show the partition. (Tick both for a moment and watch every segment continue to the grand total; then untick Year again.)
10. Close the dialog. Each year's segment starts from zero in January and ends at that year's total: a sawtooth.

> ✅ **Checkpoint A2:** Hover December 2025: **$11,815,659.61** (REFERENCE_NUMBERS: 2025 revenue). Hover June 2025: **$4,921,695.53** (REFERENCE_NUMBERS: 2025 YTD through 30 June). October 2026 now reads **$10,757,140.20** (2026 Jan–Oct).

11. Hover the Δ pill again: the tooltip now reads *computed along Month of Order Date for each Year of Order Date*. "Along" is addressing; "for each" is partitioning.

## Part B: YoY Growth (≈12 min)

A month × year text table where each cell shows growth against the same month one year earlier.

1. New worksheet named **YoY Growth**.
2. Drag **Order Date** to **Columns**. Right-click → **Month** in the **upper, discrete** group (example *May*). The pill is blue and reads **MONTH(Order Date)**: January to December as headers.
3. Drag **Order Date** to **Rows**. Keep the default discrete **YEAR(Order Date)**: 2022 to 2026 as row headers.
4. Drag **Line Total** to **Text** on the Marks card. You have a 12 × 5 text table of monthly revenue (2026 is blank for November and December).
5. Right-click **SUM(Line Total)** on the Marks card → **Quick Table Calculation → Percent Difference**.
6. Read the result: the January column is blank and every other cell compares with the month to its left. That is month-over-month, because the default is **Table (across)**.
7. Right-click the Δ pill → **Compute Using → Table (down)**. Now the 2022 row is blank and every other cell compares with the same month in the row above: year-over-year.
8. Right-click the Δ pill → **Format…** if you want one decimal; the default percentage display is fine for the checkpoint.

```text
(ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
  / ABS(LOOKUP(ZN(SUM([Line Total])), -1))
```

> 📷 _Screenshot: a 12-column by 5-row text table; the 2022 row is empty; the 2025 row reads 20.0%, −0.2%, 17.0%, 11.7%, 18.2%, −2.3%, 21.1%, 16.6%, 17.6%, 7.4%, 12.4%, 13.8%._

> ✅ **Checkpoint B:** The **2025 row** matches the *Monthly revenue 2024 vs 2025* table in REFERENCE_NUMBERS:
>
> | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
> |---|---|---|---|---|---|---|---|---|---|---|---|
> | 20.03% | −0.17% | 16.95% | 11.69% | 18.24% | −2.32% | 21.06% | 16.61% | 17.62% | 7.44% | 12.39% | 13.83% |
>
> Sanity check on the yearly level: duplicate this sheet, remove MONTH(Order Date) from Columns, and the single column reads **14.13%** (2023), **11.73%** (2024), **12.90%** (2025), **−8.96%** (2026, a partial year, so ignore it). Delete the duplicate afterwards.

## Part C: % of Total by Year (≈10 min)

Each category's share of revenue, where every year's column sums to 100%.

1. New worksheet named **% of Total by Year**.
2. Drag **Category** to **Rows** and **Order Date** to **Columns** (discrete **YEAR**, the default).
3. Drag **Line Total** to **Text**. You have the year × category grid from REFERENCE_NUMBERS (*Revenue by year × category*).
4. Right-click **SUM(Line Total)** on the Marks card → **Quick Table Calculation → Percent of Total**.
5. Hover the Δ pill. The default here is **Table (across)**: each cell is its share of that **category's** five-year total, so each **row** sums to 100%. Water Sports 2022 reads 15.63%. That is not what Marcus asked for.
6. Right-click the Δ pill → **Compute Using → Table (down)**. Now each **column** (year) sums to 100%.
7. Show column totals to prove it: **Analysis → Totals → Show Column Grand Totals**. Every year reads 100.00%.

```text
SUM([Line Total]) / TOTAL(SUM([Line Total]))
```

> ✅ **Checkpoint C:** The **Water Sports** row reads **37.78%** (2022), **37.62%** (2023), **38.01%** (2024), **39.23%** (2025), **42.78%** (2026). Method: for each year, Water Sports revenue ÷ that year's total revenue from the *Revenue by year × category* table, e.g. 2025 = 4,634,831.55 ÷ 11,815,659.61 = 39.23%. (Across all years the Water Sports share is 39.20%; the per-year shares differ from that single figure, which is exactly why Marcus wants it by year.)

## Part D: Store Rank in Region (≈12 min)

Rank every store against the other stores in its region.

1. New worksheet named **Store Rank in Region**.
2. Drag **Region** to **Rows**, then **Store Name** to **Rows** to the right of Region. You get 40 rows grouped under five regions (Online contains only the web store).
3. Drag **Line Total** to **Text**.
4. Right-click **SUM(Line Total)** on the Marks card → **Quick Table Calculation → Rank**.
5. Read the result. With the default **Table (down)** all 40 stores form one list: the web store is **1**, Meridian Grand Rapids **2**, Meridian Colorado Springs **3**, Meridian Bozeman **4**.
6. Right-click the Δ pill → **Edit Table Calculation**. Under **Compute Using** choose **Specific Dimensions**. **Tick Store Name** and **untick Region**. The yellow highlight shrinks from the whole table to a single region: Region is now a partition and the rank restarts inside each one.
7. Close the dialog. Right-click the **Store Name** pill on Rows → **Sort… → Sort By: Field, Descending, Field Name: Line Total, Aggregation: Sum**. Rank 1 now sits at the top of each region.
8. To see revenue next to the rank, drag **Line Total** from the Data pane onto the table a second time (or use **Measure Names/Measure Values** as in Module 4) so you have both the rank and the dollar value.

```text
RANK(SUM([Line Total]))
```

> 📷 _Screenshot: five region blocks; the first store in each block shows rank 1; the Online block has a single row._

> ✅ **Checkpoint D:** Rank 1 in each region (computed from `sales_all.csv` joined to `stores.csv`, SUM of LineTotal per store, ranked within Region):
>
> | Region | Rank 1 store | Revenue |
> |---|---|---|
> | Central | Meridian Grand Rapids (S025) | $823,480.17 |
> | East | Meridian Boston (S029) | $802,016.83 |
> | Mountain | Meridian Colorado Springs (S015) | $811,368.66 |
> | Online | meridianoutfitters.com (WEB) | $21,886,208.83 |
> | West | Meridian Flagstaff (S011) | $784,552.54 |
>
> Also: Meridian Portland (S038) is rank **13 of 13** in East and Meridian Madison (S024) is **8 of 8** in Central (both appear in REFERENCE_NUMBERS *Bottom 5 stores*).

## Part E: 3-Month Moving Avg (≈12 min)

Actual monthly revenue and a three-month moving average on one chart.

1. New worksheet named **3-Month Moving Avg**.
2. Drag **Order Date** to **Columns**; right-click → continuous **Month** (lower group), as in Part A.
3. Drag **Line Total** to **Rows**. Then drag **Line Total** to **Rows** a second time, to the right of the first pill. You now have two identical line charts stacked vertically.
4. Right-click the **second** SUM(Line Total) pill → **Quick Table Calculation → Moving Average**. The lower chart smooths out.
5. Right-click that Δ pill → **Edit Table Calculation** and read the defaults: Calculation Type *Moving Calculation*, Summarize values using *Average*, **Previous values: 2**, **Next values: 0**, *Current value* ticked. That is exactly "previous two months plus this month". Leave **Null if there are not enough values** unticked so January and February 2022 average what is available. Close the dialog.
6. Right-click the second pill → **Dual Axis**. The two lines now share one chart with an axis on each side.
7. Right-click the **right-hand axis** → **Synchronize Axis**, then right-click it again and untick **Show Header** so only the left axis remains.
8. On the Marks card, both marks are now **All / SUM(Line Total) / SUM(Line Total) Δ**. Click the second one and change its colour (click **Color** → pick a darker shade) so the smoothed line stands out. Optionally make the first mark a **Bar** so bars show actuals and the line shows the trend.
9. Double-click the sheet title and change it to **Monthly revenue and 3-month moving average** so a reader knows which line is which (the Marks card legend shows both pills with the same name; that is acceptable for this lab).

```text
WINDOW_AVG(SUM([Line Total]), -2, 0)
```

> 📷 _Screenshot: a spiky monthly line (or bars) and a smoother line through it, one shared axis, 2022 to 2026._

> ✅ **Checkpoint E:** Hover **October 2026**: actual **$786,398.48**, moving average **$1,138,876.64** (= average of Aug $1,477,405.72, Sep $1,152,825.72, Oct $786,398.48). Hover **July 2025**: actual **$1,590,105.83** (REFERENCE_NUMBERS monthly table), moving average **$1,373,539.47** (= average of May $1,188,574.38, Jun $1,341,938.21, Jul $1,590,105.83). **January 2022** shows the same value for both, **$351,772.19**, because there are no earlier marks and nulls are not forced.

## Part F: Pareto preview for Tomás (≈10 min)

Running total of percent of total: a secondary calculation.

1. New worksheet named **Pareto Preview** (this name is not required by Module 9).
2. Drag **Subcategory** to **Columns** and **Line Total** to **Rows**. You have 35 bars.
3. Sort descending: click the **sort descending** button on the toolbar (or right-click Subcategory → Sort → By field, Descending, Line Total, Sum). Kayaks is first.
4. Right-click **SUM(Line Total)** on Rows → **Quick Table Calculation → Percent of Total**. Kayaks reads 9.69%.
5. Right-click the Δ pill → **Edit Table Calculation**. Tick **Add secondary calculation**. In the secondary panel choose **Running Total**, Summarize using **Sum**, Compute Using **Table (across)**. Notice the dialog now has two tabs: *Primary Calculation Type* and *Secondary Calculation Type*, each with its own Compute Using.
6. Close the dialog. The bars now climb from 9.69% at Kayaks to 100% at the last subcategory.
7. Add a reference line at 80%: **Analytics pane → Reference Line → drag onto the view → Entire Table**, Value **Constant** `0.8`, Label **Value**. The bars that cross the line tell Tomás how many subcategories make up 80% of revenue.
8. Change the mark type to **Line** on the Marks card if you prefer a curve, or keep bars.

```text
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))
```

> ✅ **Checkpoint F:** Hover the bars (computed from `sales_all.csv` joined to `products.csv`, revenue by Subcategory sorted descending, cumulative share): **Kayaks 9.69%**; after the fifth bar, **Paddles, 39.20%** (the five Water Sports subcategories, equal to the Water Sports category share); the **21st** bar, **Winter Boots, 79.55%**; the **22nd**, **Helmets, 81.50%**. So **22 of 35 subcategories** are needed to pass 80% of revenue. The last bar, Water Bottles, reads 100.00%.

## Part G: Filter without breaking the calc (≈8 min)

Hide Accessories from the % of Total sheet while the shares stay out of the full total.

1. Right-click the **% of Total by Year** tab → **Duplicate**. Rename the copy **% of Total (no Accessories)**.
2. First see the problem: drag **Category** to **Filters**, untick **Accessories**, click OK. Water Sports 2025 jumps from 39.23% to **41.62%** because the table calc now divides by a total that excludes Accessories. Remove the Category filter (drag it off the shelf).
3. Create a calculated field (**Analysis → Create Calculated Field…**) named **Hide Accessories**:

```text
LOOKUP(MIN([Category]), 0)
```

4. Click OK. Notice in the Data pane the new field has the **Δ** icon: it is a table calculation that returns each mark's own category.
5. Drag **Hide Accessories** to **Filters**. In the filter dialog untick **Accessories**, click OK.
6. The Accessories row disappears, but Water Sports 2025 still reads **39.23%** and the column totals (if still showing) read **94.26%** for 2025: the six visible rows add up to 100% minus Accessories' 5.74%.
7. Right-click the **Hide Accessories** pill on Filters → **Edit Table Calculation** → **Compute Using → Cell**, so each mark evaluates only itself regardless of future rearranging. Close.

> ✅ **Checkpoint G:** With `Hide Accessories` on Filters and Accessories unticked: Water Sports **39.23%** in 2025 and **42.78%** in 2026 (unchanged from Checkpoint C). With a normal Category filter instead: **41.62%** and **44.91%** (the wrong, re-based figures; method: Water Sports ÷ (year total − Accessories)).

## Wrap-up

- Save as `Meridian-L1-M08.twbx` (**File → Save As**, type *Packaged Workbook*). Tableau Public: **File → Save to Tableau Public As…** "Meridian L1 M08", then hide it from your profile.
- What you built: five dashboard-ready sheets (Running Total, YoY Growth, % of Total by Year, Store Rank in Region, 3-Month Moving Avg), each with a deliberately set Compute Using; a Pareto preview using a secondary calculation; a table-calc filter that hides a row without re-basing percent of total.
- What's next: Module 9 opens this file and assembles the five named sheets into Marcus's interactive Sales dashboard with filter and highlight actions.

## Stretch goals

1. **Overlay the years.** On *Running Total*, change the Columns pill from the continuous month date value to the **month date part made continuous**: right-click → choose **Month** from the upper (discrete) group, then right-click again → **Continuous**. The axis becomes January to December and the five yearly running totals overlay as five lines. — *Answer:* the 2025 line ends at **$11,815,659.61** in December and the 2026 line stops at October at **$10,757,140.20**. Compute Using is still *Month of Order Date for each Year of Order Date*; nothing about the calc changed, only the axis.
2. **Pareto curve with INDEX().** On *Pareto Preview*, create `Position = INDEX()`, drag it to Columns, right-click → **Continuous**, and set its Compute Using to **Subcategory**. Move Subcategory from Columns to **Detail**. — *Answer:* a smooth curve from (1, 9.69%) to (35, 100%); the 80% reference line is crossed between positions 21 and 22.
3. **Show Missing Values.** Duplicate *Running Total*, remove Year from Color, change the quick table calc to **Difference** (right-click Δ pill → Quick Table Calculation → Difference), then add **Store ID** = `S038` (Meridian Portland, Maine, opened 2025) and **Category** = `Camping` to Filters. This series has no sales in **April 2026**, so that month has no mark. Hover May 2026: the difference reads **+$261.71**, which is May ($2,385.39) minus **March** ($2,123.68); Tableau silently skipped the gap. Now right-click the MONTH pill → **Show Missing Values**. — *Answer:* April 2026 appears as an empty position on the axis, and the May 2026 difference becomes **null**, because the previous mark is now the (empty) April. Null is the honest answer; the +$261.71 was a two-month change dressed up as a one-month change.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Running total ends at a different value than $50,613,219.96 | A filter from Module 6/7 is still on the sheet, or the extract is incomplete | Clear the Filters shelf on this sheet; check **Data Source** shows 169,502 rows |
| After adding Year to Color, each year's segment still climbs to the grand total | Year of Order Date is ticked (addressed) in Specific Dimensions | Edit Table Calculation → untick **Year of Order Date** |
| YoY Growth shows month-over-month (January blank, others small) | Compute Using is still **Table (across)** | Right-click Δ pill → Compute Using → **Table (down)** |
| % of Total rows sum to 100% instead of columns | Compute Using is **Table (across)** | Compute Using → **Table (down)**; verify with **Analysis → Totals → Show Column Grand Totals** |
| Rank is 1–40 instead of restarting per region | Region is ticked in Specific Dimensions, or Compute Using is Table (down) | Specific Dimensions → tick **Store Name** only |
| Moving average line is on a separate chart | Dual Axis not applied, or applied but not synchronized | Right-click the second Rows pill → **Dual Axis**; right-click the right axis → **Synchronize Axis** |
| `LOOKUP(MIN([Category]), 0)` filter changes the percentages anyway | You left the ordinary Category filter on the shelf too | Remove the Category dimension filter; only the Δ filter should remain |
| "Cannot mix aggregate and non-aggregate" when writing a table calc | A raw field inside a table function, e.g. `LOOKUP([Category], 0)` | Wrap it in an aggregate: `LOOKUP(MIN([Category]), 0)` |

## Answer key

All formulas used in this lab, in order (Tableau writes the first six for you via Quick Table Calculations; you only type the last two):

```text
// Part A: Running Total
RUNNING_SUM(SUM([Line Total]))
// Compute Using → Specific Dimensions: Month of Order Date ticked, Year of Order Date unticked

// Part B: Percent Difference, Compute Using → Table (down)
(ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
  / ABS(LOOKUP(ZN(SUM([Line Total])), -1))

// Part C: Percent of Total, Compute Using → Table (down)
SUM([Line Total]) / TOTAL(SUM([Line Total]))

// Part D: Rank, Compute Using → Specific Dimensions: Store Name only
RANK(SUM([Line Total]))

// Part E: Moving Average, previous 2, next 0, current included
WINDOW_AVG(SUM([Line Total]), -2, 0)

// Part F: Percent of Total with secondary Running Total
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))

// Part G: table-calc filter (typed by you)
// Hide Accessories
LOOKUP(MIN([Category]), 0)

// Stretch 2 (typed by you)
// Position
INDEX()
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | Running total at Oct 2026 = $50,613,219.96; Dec 2022 = $8,207,620.96; Dec 2023 = $17,574,573.21 |
| A2 | Restarting per year: Dec 2025 = $11,815,659.61; Jun 2025 = $4,921,695.53; Oct 2026 = $10,757,140.20 |
| B | 2025 row: 20.03, −0.17, 16.95, 11.69, 18.24, −2.32, 21.06, 16.61, 17.62, 7.44, 12.39, 13.83 (%); yearly 14.13 / 11.73 / 12.90 |
| C | Water Sports: 37.78% (2022), 37.62% (2023), 38.01% (2024), 39.23% (2025), 42.78% (2026) |
| D | Rank 1: Grand Rapids (Central), Boston (East), Colorado Springs (Mountain), WEB (Online), Flagstaff (West) |
| E | Oct 2026 MA = $1,138,876.64 vs actual $786,398.48; Jul 2025 MA = $1,373,539.47 vs actual $1,590,105.83 |
| F | Kayaks 9.69%; cumulative 39.20% after 5 bars; 79.55% at bar 21 (Winter Boots); 81.50% at bar 22 (Helmets); 22 subcategories to pass 80% |
| G | Water Sports 2025 stays 39.23% with the LOOKUP filter; 41.62% with a normal filter |
