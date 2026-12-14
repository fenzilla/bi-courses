# Lab 05: Advanced table calculations

**Course:** Tableau · Level 2 · Module 05
**Time:** 80–90 minutes (Parts A–D ≈ 40 min; Parts E–H ≈ 45 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "I want a trailing twelve-month revenue line that does not lie at the start, year-over-year on the same monthly axis, a chart of how category ranks move each year, and a top-N-stores-per-region view I can change with a slider." Tomás Reyes, Merchandising Director, adds: "Show me how many products it takes to reach 80% of revenue, and flag the months where Meridian set an all-time record."
**You will build:** eight worksheets, each driven by a hand-written table calculation whose Compute Using you set yourself, plus two table-calc filters and one nested calculation with both pieces addressed.
**Start from:** `Meridian-L2-M04.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M05.twbx`

> **Sheet names matter.** Module 6 opens `Meridian-L2-M05.twbx` and expects worksheets named exactly **Rolling 12M**, **YoY Monthly**, **Bump Chart Ranks**, **Region Top N** and **Product Pareto**. Name them as you go. The other three sheets (**Label Last Point**, **Running Max**, **Moving Avg (Padded)**) are for this lab only.

## Before you start

- Files needed: nothing new. `Meridian-L2-M04.twbx` contains the Meridian multi-fact model (Sales related to Products, Stores, Customers, Dates; plus Returns, Targets, Inventory and Employees from Module 1). This lab uses only Sales, Products and Stores (and Customers for the stretch goal).
- Field names: this lab writes `[Line Total]`, `[Order Date]`, `[Store Name]`, `[Category]`, `[Region]`, `[Product Name]`, `[Customer ID]`. If your fields still carry their CSV names (`LineTotal`, `OrderDate`, `StoreName`, `ProductName`, `CustomerID`), use those.
- Concepts from the lecture this lab exercises, in deck order: nested calculations with one Compute Using per piece (slides "Nested calculations: one formula, several directions", "Writing the nesting by hand"); WINDOW_ with offsets ("The WINDOW family: aggregate a range of marks", "A window sliding over 2022: WINDOW_SUM(-2, 0)"); LOOKUP(-12) vs the Quick YoY calc ("LOOKUP: period-over-period at any granularity"); PREVIOUS_VALUE and RUNNING_ ("PREVIOUS_VALUE: a calculation that remembers", "The RUNNING_ family"); INDEX / FIRST / LAST / SIZE ("Four positional functions", "Positional patterns you will reuse"); RANK_DENSE ("The five RANK functions on a tie"); table-calc filters and the INDEX Top N ("Table-calc filters vs data filters", "Top N stores inside each region, interactive"); Show Missing Values and table calcs on a dual axis ("Show Missing Values and domain padding", "Table calcs on a dual axis").
- Tableau Public users: everything in this lab works in Tableau Public. Save to your profile as "Meridian L2 M05" and hide it from your gallery.
- All formulas are also in `snippets/table_calcs_2.txt`, with their Compute Using settings.
- **A habit for this whole lab:** after every table calculation, hover the Δ pill and read the *computed along* text. If it does not say what you expect, right-click → **Edit Table Calculation** and fix it before reading any number.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` from the left pane onto the canvas to create relationships: Sales–Products on **ProductID**, Sales–Stores on **StoreID**, Sales–Customers on **CustomerID**. Dates, Returns, Targets, Inventory and Employees are not needed for this lab.
3. Rename the fields you will use (right-click → **Rename**): `LineTotal` → **Line Total**, `OrderDate` → **Order Date**, `StoreName` → **Store Name**, `ProductName` → **Product Name**, `CustomerID` → **Customer ID**.
4. Optionally create an extract (**Data Source page → Extract**). Go to Sheet 1 and confirm a text table of SUM(Line Total) reads **$50,613,219.96**. You can now start Part A.

**How the checkpoint numbers were computed.** Every value below was computed in Python (pandas) over `sales_all.csv`, joined to `products.csv` on ProductID and `stores.csv` on StoreID, with monthly revenue = SUM(LineTotal) grouped by calendar month of OrderDate. Windows use the same inclusive offsets Tableau uses; ranks use dense ranking on the year × category sums; the Pareto sorts the 343 products by total LineTotal descending and accumulates share. Where a value also appears in `shared-data/REFERENCE_NUMBERS.md` the source is named.

---

## Part A: Rolling 12M (≈12 min)

A trailing twelve-month revenue line, with the misleading first eleven points hidden by a table-calc filter rather than a data filter.

1. Create a new worksheet and rename it **Rolling 12M**.
2. Drag **Order Date** to **Columns**. Right-click the pill → choose **Month** from the lower, **continuous** group (example *May 2015*). The green pill reads **MONTH(Order Date)**.
3. Drag **Line Total** to **Rows**. Hover October 2026: **$786,398.48**, the plain monthly value.
4. Create a calculated field (**Analysis → Create Calculated Field…**) named **Rolling 12M Revenue**:

```text
WINDOW_SUM(SUM([Line Total]), -11, 0)
```

5. Drag **Rolling 12M Revenue** onto the **SUM(Line Total)** pill on Rows to replace it. The pill shows the Δ triangle.
6. Right-click the Δ pill → **Edit Table Calculation** → **Compute Using: Specific Dimensions**, tick **Month of Order Date**. (With a single dimension in the view, Table (across) gives the same answer, but Specific Dimensions keeps it correct if you later add a dimension to Color.)
7. Hover **October 2026**: **$13,068,366.99**. Hover **January 2022**: **$351,772.19**, the same as the single month, because the window has only one mark to see. Hover **June 2022**: the window still only holds six months. The first eleven points of this line are a warm-up, not a trailing twelve months.
8. Create a calculated field **Position**:

```text
INDEX()
```

9. Drag **Position** to the **Filters** shelf. Tableau opens a filter dialog for a table calculation; choose the **Range of values** or **At least** option and set the minimum to **12** (equivalent to `INDEX() > 11`). Click **OK**.
10. Right-click the **Position** pill on Filters → **Edit Table Calculation** → **Compute Using: Specific Dimensions**, tick **Month of Order Date**.
11. The first visible point is now **December 2022**. Hover it: **$8,207,620.96**.

> 📷 _Screenshot: a single line starting at Dec 2022 and rising to Oct 2026; the Rows pill and the Filters pill both show the Δ triangle._

> ✅ **Checkpoint A:** Oct 2026 reads **$13,068,366.99** (REFERENCE_NUMBERS: *Rolling 12 months ending 2026-10-31*). Dec 2022 reads **$8,207,620.96** (the 2022 total: twelve months Jan–Dec 2022). Dec 2025 reads **$11,815,659.61** (the 2025 total) and Sep 2026 reads **$12,961,664.15** (FY2026, Oct 2025–Sep 2026). The line has **47** visible points (58 months − 11 hidden).
>
> **Prove the filter is a table-calc filter:** temporarily remove Position from Filters and instead drag **Order Date** to Filters as a **Range of Dates** starting 1 Dec 2022. Dec 2022 now reads **$1,072,145.08**, a single month, because the earlier months were removed from the query before the window ran. Undo (Ctrl+Z) until Position is back on Filters.

## Part B: YoY Monthly (≈10 min)

Year-over-year growth on the same continuous monthly axis, without the month × year crosstab from Level 1.

1. New worksheet named **YoY Monthly**.
2. **Order Date** to Columns as continuous **MONTH(Order Date)** (as in Part A, step 2).
3. Create a calculated field **YoY % (12 marks back)**:

```text
(SUM([Line Total]) - LOOKUP(SUM([Line Total]), -12))
  / ABS(LOOKUP(SUM([Line Total]), -12))
```

4. Drag it to **Rows**. Right-click the Δ pill → **Compute Using → Table (across)** (the default; with Month as the only dimension this equals Specific Dimensions: Month of Order Date).
5. Right-click the pill → **Format…** → Numbers → **Percentage**, 2 decimals.
6. Hover **January 2025**: **20.03%**. Hover any month in 2022: blank, because there is no mark twelve positions back. This is correct.
7. Compare with Level 1: open the **YoY Growth** sheet you built in Module 8 (if still present) and confirm the 2025 row shows the same 20.03% for January; that sheet needed Month across and Year down. This sheet does it on one axis.

> ✅ **Checkpoint B:** Jan 2025 = **20.03%** (REFERENCE_NUMBERS *Monthly revenue 2024 vs 2025*: 491,865.23 vs 409,789.24). Jun 2025 = **−2.32%**. Oct 2026 = **15.70%** (786,398.48 vs 679,695.64). Jan 2023 = **7.11%** (376,785.39 vs 351,772.19). All twelve 2022 points are null.

## Part C: Label Last Point (≈6 min)

Put a value label on the final point of the trend only.

1. Duplicate **Rolling 12M** (right-click the tab → **Duplicate**) and rename the copy **Label Last Point**. Remove **Position** from Filters and replace **Rolling 12M Revenue** on Rows with plain **Line Total** so you have the raw monthly line.
2. Create a calculated field **Last Point Label**:

```text
IF LAST() = 0 THEN SUM([Line Total]) END
```

3. Drag **Last Point Label** to **Label** on the Marks card. Right-click the Δ pill on Label → **Compute Using: Specific Dimensions**, tick **Month of Order Date**.
4. Click **Label** on the Marks card and tick **Show mark labels**. Only October 2026 is labelled.
5. Drag **Category** to **Color**. The sheet now has seven lines and, because Category is unticked (a partition), each line gets its own last-point label.

> ✅ **Checkpoint C:** With one line, the single label reads **$786,398.48** (Oct 2026). With Category on Color, **exactly seven labels** appear, all at October 2026, and no other point is labelled; the Water Sports label reads **$161,333.10** and the Apparel label **$134,811.91** (SUM of LineTotal for October 2026 by Category). (Remove Category from Color before moving on if you want a clean sheet; either state is fine for Module 6.)

## Part D: Bump Chart Ranks (≈10 min)

Rank the seven categories inside each year with RANK_DENSE. Module 6 turns this table into the bump chart.

1. New worksheet named **Bump Chart Ranks**.
2. **Order Date** to **Columns** as discrete **YEAR(Order Date)** (the default). **Category** to **Rows**. **Line Total** to **Text**. You have the *Revenue by year × category* grid from REFERENCE_NUMBERS.
3. Create a calculated field **Category Rank**:

```text
RANK_DENSE(SUM([Line Total]))
```

4. Drag **Category Rank** onto the **SUM(Line Total)** pill on Text to replace it.
5. Right-click the Δ pill → **Edit Table Calculation** → **Specific Dimensions**: tick **Category**, untick **Year of Order Date**. The highlight shrinks to a single year column: Category is addressing (the rank runs down the column), Year is partitioning (the rank restarts each year).
6. Read the table. Water Sports is 1 in every year. The movement is in the middle: Footwear and Hiking swap places in 2023–2024 and again in 2025, and in 2026 Apparel falls from 4th to 6th.

> 📷 _Screenshot: a 7 × 5 text table of integers 1–7; each column contains each integer exactly once._

> ✅ **Checkpoint D:** Dense rank of SUM(LineTotal) by Category within each calendar year:
>
> | Category | 2022 | 2023 | 2024 | 2025 | 2026 |
> |---|---|---|---|---|---|
> | Water Sports | 1 | 1 | 1 | 1 | 1 |
> | Camping | 2 | 2 | 2 | 2 | 2 |
> | Climbing | 3 | 3 | 3 | 3 | 3 |
> | Apparel | 4 | 4 | 4 | 4 | 6 |
> | Footwear | 5 | 6 | 6 | 5 | 5 |
> | Hiking | 6 | 5 | 5 | 6 | 4 |
> | Accessories | 7 | 7 | 7 | 7 | 7 |
>
> Because there are no ties in these sums, RANK gives the identical table; RANK_DENSE is still the right choice for Module 6's bump chart in case a future year does tie. 2026 is January–October only, which is why Apparel (strong in Nov–Dec) drops to 6th.

## Part E: Region Top N (≈12 min)

An INDEX()-based Top N of stores inside each region, driven by a parameter.

1. New worksheet named **Region Top N**.
2. **Region** to Rows, then **Store Name** to Rows to its right. **Line Total** to **Text**. 40 rows grouped in five regions.
3. Right-click the **Store Name** pill → **Sort…** → **Sort By: Field**, **Descending**, Field Name **Line Total**, Aggregation **Sum**. INDEX() follows sort order, so this step is not optional.
4. Create a parameter: right-click in the Data pane → **Create Parameter…**. Name **Top N**, Data type **Integer**, Allowable values **Range**, Minimum **1**, Maximum **13**, Step **1**, Current value **3**. Click OK, then right-click the parameter → **Show Parameter**.
5. Create a calculated field **In Top N**:

```text
INDEX() <= [Top N]
```

6. Drag **In Top N** to **Filters**. In the dialog tick **True** only.
7. Right-click the **In Top N** pill on Filters → **Edit Table Calculation** → **Specific Dimensions**: tick **Store Name**, untick **Region**. Each region now shows its first three stores; Online shows its only store.
8. Move the **Top N** slider to 5, then 1, and watch each region resize. Set it back to 3.
9. (Optional) Drag **Position** from Part A onto the table as Text next to Line Total, set its Compute Using the same way, to see the 1-2-3 explicitly.

> ✅ **Checkpoint E:** With Top N = 3 (SUM of LineTotal per store, sorted descending within Region):
>
> | Region | 1 | 2 | 3 |
> |---|---|---|---|
> | Central | Meridian Grand Rapids $823,480.17 | Meridian Columbus $786,872.32 | Meridian Minneapolis $773,866.04 |
> | East | Meridian Boston $802,016.83 | Meridian Philadelphia $799,340.73 | Meridian Asheville $782,548.38 |
> | Mountain | Meridian Colorado Springs $811,368.66 | Meridian Bozeman $811,083.59 | Meridian Denver $781,737.50 |
> | Online | meridianoutfitters.com $21,886,208.83 | — | — |
> | West | Meridian Flagstaff $784,552.54 | Meridian Los Angeles $782,301.61 | Meridian Salt Lake City $780,678.32 |
>
> The rank-1 stores match Level 1 Lab 8 Checkpoint D. With Top N = 5 the 4th and 5th stores are Chicago and St. Louis (Central), Atlanta and Charlotte (East), Santa Fe and Jackson (Mountain), San Diego and Seattle (West).
>
> **Contrast with Level 1.** In Module 6 you built Top N with a **Top** filter on Store Name and had to add Region to **Context** so the Top filter saw one region at a time. That version removes stores from the query, so a percent of total on the same sheet would re-base to the kept stores. This INDEX version runs last and only hides marks: add a Percent of Total quick calc on Line Total (Compute Using Store Name) and Grand Rapids still shows **13.43%** of Central's total with all eight stores in the denominator, not 34.54% of three.

## Part F: Product Pareto (≈12 min)

A nested running share of revenue by product with both pieces addressed, and a reference line at 80%.

1. New worksheet named **Product Pareto**.
2. **Product ID** (from Products) to **Columns** and **Product Name** to **Detail**, so the tooltip names each bar. **Line Total** to **Rows**. Right-click the **Product ID** pill → **Sort…** → Field, **Descending**, Line Total, Sum. 343 bars, tallest first (1166, Expedition Paddle 330, $803,626.14). Why Product ID rather than Product Name: two pairs of products share a name (Granite Sleeping Pad 860 and Trail Gloves & Hat 560), so Product Name gives 341 bars and a different crossing point; the whole level counts products by Product ID.
3. Create a calculated field **Share of Revenue** (the inner piece):

```text
SUM([Line Total]) / TOTAL(SUM([Line Total]))
```

4. Create a calculated field **Running Share** (the outer piece):

```text
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))
```

5. Drag **Running Share** onto the **SUM(Line Total)** pill on Rows to replace it. Right-click the Δ pill → **Edit Table Calculation**. At the top, the **Nested Calculations** drop-down lists two entries: the running sum and the `SUM([Line Total]) / TOTAL(...)` inside it. For **each** entry, set **Specific Dimensions** → tick **Product ID** and **Product Name** (both are in the view; each ID has one name, so addressing both equals addressing Product ID). Close the dialog.
6. Right-click the Δ pill → **Format…** → Percentage, 2 decimals. The last bar reads **100.00%**. If it does not, one of the two nested pieces is still on a layout default.
7. Create a calculated field **Product Position** = `INDEX()`. Drag it to **Columns**, right-click → **Continuous**, and set Compute Using the same way (Product ID and Product Name). Then move **Product ID** from Columns to **Detail**. The chart is now a curve from position 1 to 343. Change the mark type to **Line**.
8. Open the **Analytics** pane → drag **Reference Line** onto the view → **Entire Table** → Value: **Constant**, **0.8**, Label **Value**. The 80% line crosses the curve a little past position 170.
9. Hover the curve near the crossing: position **171** reads **79.94%**, position **172** reads **80.16%**.

> 📷 _Screenshot: a concave curve from (1, 1.59%) to (343, 100%); a horizontal reference line at 80% crosses it near position 172._

> ✅ **Checkpoint F:** Products sorted by total LineTotal descending, cumulative share: top product Expedition Paddle 330 = **1.59%**; after 5 products **7.23%**; after 69 products the curve first passes **50%**; position **130** reads **69.98%** (REFERENCE_NUMBERS ABC: the A class, top 70%, is 130 products); position **171** (Alpine Approach Shoe 880) reads **79.94%**; position **172** (Alpine Knives & Tool 890) reads **80.16%**, so **172 of 343 products** are needed to reach 80% of revenue; 90% is reached at product **227**. Tomás's takeaway: half of the catalogue carries 80% of revenue, a far flatter curve than the 80/20 rule. Products are counted by **Product ID** here and in Modules 6 and 12. If you built the sheet on Product Name you have 341 bars and the line crosses 80% at the **171st** name (170th = 79.94%, 171st = 80.16%); rebuild on Product ID so your numbers match the rest of the level.

## Part G: Running Max (≈10 min)

The staircase of record months, and a flag computed with PREVIOUS_VALUE.

1. New worksheet named **Running Max**.
2. **Order Date** to Columns as continuous **MONTH(Order Date)**; **Line Total** to Rows. Change the mark type to **Bar**.
3. Create a calculated field **Running Max**:

```text
RUNNING_MAX(SUM([Line Total]))
```

4. Drag **Running Max** to Rows next to Line Total, right-click it → **Dual Axis**, right-click the right axis → **Synchronize Axis**. On the Marks card, set the Running Max tab to **Line**. Set its Compute Using to **Specific Dimensions: Month of Order Date**. You see bars with a staircase line that steps up at every record.
5. Now write the same running max with PREVIOUS_VALUE, to see how the memory works. Create **Running Max PV**:

```text
MAX(SUM([Line Total]), PREVIOUS_VALUE(0))
```

   Drag it to **Detail** (Compute Using Month of Order Date) and hover a few months: it equals Running Max everywhere. `PREVIOUS_VALUE(0)` returns this calculation's own value for the previous month, and 0 on the first month.
6. Create **New Record**:

```text
IF SUM([Line Total]) > ZN(LOOKUP([Running Max PV], -1)) THEN "Record" END
```

   A month is a record when it beats the running max *as it stood one month earlier*. `ZN` turns the first month's null lookup into 0 so January 2022 counts as the first record.
7. Drag **New Record** to **Color** on the **SUM(Line Total)** (bars) marks tab. Right-click the Δ pill → **Edit Table Calculation**; the Nested Calculations drop-down lists the LOOKUP and the Running Max PV inside it; set **both** to Specific Dimensions → **Month of Order Date**. Record months are one colour, all others are Null (grey).

> ✅ **Checkpoint G:** Monthly revenue = SUM(LineTotal) by month; a month is a record when it exceeds the maximum of all earlier months. **13 record months**: Jan 2022 ($351,772.19), Mar 2022 ($444,051.59), Apr 2022 ($584,602.52), May 2022 ($806,739.05), Jun 2022 ($946,133.29), Jul 2022 ($1,029,966.03), Dec 2022 ($1,072,145.08), Jun 2023 ($1,122,255.94), Jul 2023 ($1,184,343.11), Dec 2023 ($1,186,589.91), Jun 2024 ($1,373,751.16), Jul 2025 ($1,590,105.83), **Jul 2026 ($1,667,118.48)**. The Running Max line ends at **$1,667,118.48** in Oct 2026. If you count 12, your New Record calc is missing `ZN` and January 2022 is null.

## Part H: Moving Avg (Padded) (≈8 min)

A moving-average dual axis on a sparse series, with Show Missing Values on.

1. New worksheet named **Moving Avg (Padded)**.
2. **Order Date** to Columns as continuous **MONTH(Order Date)**; **Line Total** to Rows, mark type **Bar**.
3. Drag **Store Name** to Filters and keep only **Meridian Portland** (S038, opened June 2025). Drag **Category** to Filters and keep only **Camping**. The bars now run from June 2025 to October 2026 and **April 2026 is missing**: there is a gap in the axis with no bar.
4. Create **3M Moving Avg**:

```text
WINDOW_AVG(SUM([Line Total]), -2, 0)
```

5. Drag it to Rows, right-click → **Dual Axis**, synchronize the axes, set its mark type to **Line**, and set Compute Using to **Specific Dimensions: Month of Order Date**.
6. Hover **May 2026** on the line: **$1,730.09**. That is the average of **February, March and May**: the window skipped the gap and called it three consecutive months.
7. Right-click the **MONTH(Order Date)** pill → **Show Missing Values**. April 2026 appears as an empty position on the axis.
8. Hover **May 2026** again: **$2,254.53** (exactly 2,254.535, so it may display as .54), the average of March and May only; the padded April is null and WINDOW_AVG skips nulls. Hover **April 2026**: the line shows **$1,402.44** (February and March averaged, exactly 1,402.445) even though there is no bar, because the padded mark exists for the table calc.

> 📷 _Screenshot: sixteen bars from Jun 2025 to Oct 2026 with an empty slot at Apr 2026; a line passes through the gap._

> ✅ **Checkpoint H:** Portland (S038) × Camping monthly revenue has sales in **16 of the 17 months** Jun 2025–Oct 2026; the missing month is **April 2026**. 3-month WINDOW_AVG at May 2026: **$1,730.09** without Show Missing Values (Feb $681.21, Mar $2,123.68, May $2,385.39), **$2,254.53** with it (Mar and May). At Jul 2026 both settings read **$2,501.23** because the window no longer touches the gap.

## Wrap-up

- Save as `Meridian-L2-M05.twbx` (**File → Save As**, Packaged Workbook).
- What you built: eight table-calc sheets with every Compute Using set explicitly; two table-calc filters (INDEX() > 11 and INDEX() <= [Top N]) that hide marks after the calculation; one nested calculation with both pieces addressed; a PREVIOUS_VALUE calculation that carries state; and a padded date axis.
- What's next: Module 6 opens this file and turns **Bump Chart Ranks**, **Product Pareto**, **Rolling 12M**, **YoY Monthly** and **Region Top N** into finished advanced charts and KPI tiles.

## Stretch goals

1. **RANK_PERCENTILE of customers by lifetime revenue.** New sheet; **Customer ID** to Rows, **Line Total** to Text. Create `Customer Percentile = RANK_PERCENTILE(SUM([Line Total]), 'asc')`, drop it on Text, Compute Using **Customer ID**. Sort Customer ID descending by Line Total. — *Answer:* 22,726 customers purchased (REFERENCE_NUMBERS). The top customer is **C014616** with **$12,636.23** lifetime revenue and reads **1.00** (100th percentile) with `'asc'`; with the default `'desc'` the same customer reads 0.00 and the smallest customer reads 1.00, so pass the direction explicitly. Median lifetime revenue is **$1,922.77**. The top 10% of customers (2,272 of them) generate **25.03%** of revenue. Expect this sheet to render slowly: a table calc over 22,726 marks is computed locally (slide "Performance: where table calcs run"). Note: 2,394 customers share a lifetime total with another customer, so exact percentile values on tied rows depend on Tableau's tie handling; check the top customer and the median, not individual ties.
2. **A "last 6 months" filter.** Duplicate **YoY Monthly**. Create `Last 6 Months = LAST() < 6`, drag it to Filters, keep **True**, Compute Using **Month of Order Date**. — *Answer:* the axis shows May–Oct 2026 only, and every point still has its YoY value because the twelve earlier marks are hidden, not removed. The six visible months sum to **$7,988,364.99** of revenue (add a SUM(Line Total) tooltip to see the monthly values: $1,327,478.47, $1,577,138.12, $1,667,118.48, $1,477,405.72, $1,152,825.72, $786,398.48). A date filter would have blanked all six YoY values.
3. **Share of the trailing year.** On **Rolling 12M**, add `SUM([Line Total]) / WINDOW_SUM(SUM([Line Total]), -11, 0)` as a tooltip (Compute Using Month of Order Date for the nested WINDOW_SUM). — *Answer:* Oct 2026 reads **6.02%** (786,398.48 / 13,068,366.99); Jul 2026 reads **13.18%** (1,667,118.48 / 12,644,368.53, the twelve months Aug 2025–Jul 2026).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Rolling 12M at Oct 2026 is not $13,068,366.99 | Offsets are −12, 0 (13 months), or a filter from Module 4 is still on the sheet | Use `-11, 0`; clear the Filters shelf except Position |
| Dec 2022 on Rolling 12M reads $1,072,145.08 | You filtered Order Date (a data filter) instead of Position (a table-calc filter) | Remove the date filter; put `INDEX()` on Filters with minimum 12 |
| YoY Monthly is blank everywhere, or compares adjacent months | Offset is −1, or Compute Using is not along Month | Use `-12`; Compute Using Table (across) / Month of Order Date |
| Bump ranks run 1–35 across the whole table | Year of Order Date is ticked (addressed) | Specific Dimensions: tick Category only |
| Region Top N shows three stores in total, not per region | Region is ticked, or Compute Using is Table (down) | Specific Dimensions: tick Store Name only |
| Top N shows the wrong stores (alphabetical) | Store Name is not sorted by Line Total | Sort Store Name by Field: Line Total, Sum, Descending |
| Product Pareto ends at a value other than 100% | The inner `TOTAL` piece is still on a layout default | Edit Table Calculation → Nested Calculations → set **both** entries to Product ID (and Product Name) |
| Product Pareto has 341 bars and crosses 80% at 171 | Product Name is on Columns; two pairs of products share a name | Put Product ID on Columns (Product Name on Detail): 343 bars, 172 at 80% |
| New Record flags 12 months, not 13 | `ZN` missing: January 2022 compares with null | Wrap the LOOKUP in `ZN(...)` |
| "Cannot mix aggregate and non-aggregate arguments" | A raw field inside a table function, e.g. `LOOKUP([Line Total], -12)` | Aggregate first: `LOOKUP(SUM([Line Total]), -12)` |
| Moving Avg (Padded) shows no gap at April 2026 | Show Missing Values is off, or the filters kept more than Portland × Camping | Right-click MONTH pill → Show Missing Values; check both filters |

## Answer key

All formulas used in this lab, in order:

```text
// Part A: Rolling 12M                     Compute Using: Month of Order Date
WINDOW_SUM(SUM([Line Total]), -11, 0)
// Position (Filters, at least 12 = INDEX() > 11)   Compute Using: Month of Order Date
INDEX()

// Part B: YoY Monthly                     Compute Using: Table (across) / Month of Order Date
(SUM([Line Total]) - LOOKUP(SUM([Line Total]), -12))
  / ABS(LOOKUP(SUM([Line Total]), -12))

// Part C: Label Last Point (Label)        Compute Using: Month of Order Date
IF LAST() = 0 THEN SUM([Line Total]) END

// Part D: Bump Chart Ranks                Compute Using: Category (Year unticked)
RANK_DENSE(SUM([Line Total]))

// Part E: Region Top N (Filters, True)    Compute Using: Store Name (Region unticked)
// Parameter Top N: Integer, range 1–13, current 3
INDEX() <= [Top N]

// Part F: Product Pareto                  Product ID on Columns (Product Name on Detail); nested: both pieces Compute Using Product ID (+ Product Name)
SUM([Line Total]) / TOTAL(SUM([Line Total]))
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))
// Product Position (Columns, continuous)  Compute Using: Product ID (+ Product Name)
INDEX()

// Part G: Running Max                     Compute Using: Month of Order Date
RUNNING_MAX(SUM([Line Total]))
MAX(SUM([Line Total]), PREVIOUS_VALUE(0))
IF SUM([Line Total]) > ZN(LOOKUP([Running Max PV], -1)) THEN "Record" END

// Part H: Moving Avg (Padded)             Compute Using: Month of Order Date; Show Missing Values ON
WINDOW_AVG(SUM([Line Total]), -2, 0)

// Stretch
RANK_PERCENTILE(SUM([Line Total]), 'asc')
LAST() < 6
SUM([Line Total]) / WINDOW_SUM(SUM([Line Total]), -11, 0)
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Oct 2026 = $13,068,366.99; Dec 2022 = $8,207,620.96; Dec 2025 = $11,815,659.61; Sep 2026 = $12,961,664.15; 47 visible points |
| B | Jan 2025 = 20.03%; Jun 2025 = −2.32%; Oct 2026 = 15.70%; Jan 2023 = 7.11%; 2022 null |
| C | One label, $786,398.48 at Oct 2026; seven labels with Category on Color |
| D | Rank table above; Water Sports 1 and Accessories 7 every year; Apparel 6 in 2026; Hiking 4 in 2026 |
| E | Top 3 per region as tabled; rank-1 stores Grand Rapids, Boston, Colorado Springs, WEB, Flagstaff |
| F | 172 of 343 products by Product ID reach 80% (79.94% at 171, 80.16% at 172); 69.98% at 130; 50% at 69; 90% at 227 (by Product Name: 341 bars, 171 at 80%) |
| G | 13 record months, last Jul 2026 = $1,667,118.48 |
| H | May 2026 moving avg $1,730.09 unpadded, $2,254.53 padded; gap at Apr 2026 |
