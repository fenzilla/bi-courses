# Lab 06: Advanced chart types

**Course:** Tableau · Level 2 · Module 06
**Time:** 90 minutes (Parts A–H ≈ 75 min; stretch ≈ 15 min)
**Stakeholder request:** Dana Whitfield, CEO, asks: "For the 2025 review I want one page I can read in a minute: how category ranks moved, which regions grew, how the year built up month by month, whether we have an 80/20 product problem, what our promo campaigns actually ran, every store against its target, the daily pattern, and three headline numbers with arrows."
**You will build:** eight worksheets (bump, slope, waterfall, Pareto, Gantt, bullet, calendar heat map, KPI tiles), each an ordinary mark type plus a recipe of shelves, dual axes and calculations, and each verified against a computed checkpoint.
**Start from:** `Meridian-L2-M05.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M06.twbx`

> **Sheet names matter.** Module 7 opens `Meridian-L2-M06.twbx` and expects worksheets named exactly **Bump: Category Rank by Year**, **Slope: Region 2024→2025**, **Waterfall: 2025 Monthly Change**, **Pareto: Products**, **Gantt: Promo Campaigns**, **Bullet: Store Revenue vs Target 2025**, **Calendar: 2025 Daily Revenue** and **KPI Tiles**. Name them as you go. (If your keyboard cannot type → use `->`; Module 7 tells you to match whatever you used.)

## Before you start

- Files needed: nothing new. `Meridian-L2-M05.twbx` already contains the Module 1 multi-fact model (Sales, Returns, Targets, Inventory, Employees, Category) with the Level 1 renames, plus the Module 3–5 calculations.
- Field names: this lab writes `[Line Total]`, `[Line Cost]`, `[Order Date]`, `[Order ID]`, `[Category]`, `[Subcategory]`, `[Region]`, `[Store Name]`, `[Open Date]`, `[Product Name]`, `[Promo Code]`, `[Channel]`, `[Target Revenue]`, `[Target Date]` and the Dates table's `[Year]`. If you skipped the renaming your fields are `LineTotal`, `OrderDate`, `PromoCode`, `TargetRevenue` and so on; use those instead.
- From Module 5 you may already have `RANK_DENSE(SUM([Line Total]))` and a Pareto sheet. Reuse them where the step says so; the formulas are repeated here in full anyway.
- Concepts from the lecture this lab exercises, in deck order: chart selection rule (slide "When does a chart earn its place?"); bump ("Bump chart: how did the ranks move?"), slope ("Slope chart: two periods, one line each"), waterfall ("Waterfall: the two calculations", "Waterfall recipe"); Pareto ("Pareto: which products make 80% of revenue?", "Pareto: making the x-axis a percent of products"), bullet ("Bullet graph: actual against a target band", demo "Build Marcus's bullet graph"), donut and lollipop ("Donut: two pies on a dual axis, and why it is a trick", "Lollipop vs barbell (DNA)"; stretch); Gantt ("Gantt: how long did each thing run?", "Gantt calculations: LOD start and DATEDIFF size"), sparklines and KPI tiles ("Sparklines and KPI tiles: one row, one number", "KPI tile calculations: ▲▼ via UNICHAR and color by sign"), calendar ("Calendar heat map"); trellis ("Trellis: a grid from INDEX() arithmetic", "Trellis recipe, start to finish"; stretch).
- All formulas are also in `snippets/charts.txt` with their Compute Using settings.
- Tableau Public users: everything in this lab works in Tableau Public.

### How the checkpoint values were computed

Every number below was computed with Python (pandas) from `sales_all.csv`, `products.csv`, `stores.csv` and `targets_monthly.csv` by the same aggregation Tableau performs: revenue = SUM(LineTotal); margin % = (SUM(LineTotal) − SUM(LineCost)) / SUM(LineTotal); orders = count of distinct OrderID; dense rank = pandas `rank(method="dense", ascending=False)`; promo windows = MIN and MAX of OrderDate per PromoCode; attainment = SUM(LineTotal) / SUM(TargetRevenue) per StoreID for 2025. Where a value also appears in `shared-data/REFERENCE_NUMBERS.md` it is marked (REF).

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv` and `stores.csv` onto the canvas to create relationships (Sales–Products on ProductID; Sales–Stores on StoreID).
3. Drag `shared-data/data/L2-analyst/targets_monthly.csv` onto the canvas and relate it to **Stores** on StoreID (drag it onto the Stores table, not onto Sales). Part F also needs a year filter that reaches both facts: either add `dates.csv` related to Sales on OrderDate = Date and to Targets on TargetDate = Date (Module 1 shape), or use the simpler double filter described in Part F step 3.
4. Rename the fields you will use: `LineTotal` → **Line Total**, `LineCost` → **Line Cost**, `OrderDate` → **Order Date**, `OrderID` → **Order ID**, `StoreName` → **Store Name**, `OpenDate` → **Open Date**, `ProductName` → **Product Name**, `PromoCode` → **Promo Code**, `TargetRevenue` → **Target Revenue**, `TargetDate` → **Target Date**.
5. Optionally create an extract. Go to Sheet 1. You can now start Part A.

---

## Part A: Bump: Category Rank by Year (≈10 min)

How did the seven categories rank against each other in each year from 2022 to 2026?

1. New worksheet named **Bump: Category Rank by Year**.
2. Drag **Order Date** to **Columns**. Keep the default discrete **YEAR(Order Date)** (blue pill, headers 2022–2026).
3. Create a calculated field (**Analysis → Create Calculated Field…**) named **Category Rank**:

```text
RANK_DENSE(SUM([Line Total]))
```

4. Drag **Category Rank** to **Rows**. It arrives as a continuous table calculation (green pill with the Δ triangle).
5. Drag **Category** to **Color** on the Marks card. Change the mark type to **Line**.
6. Right-click the **Category Rank** pill on Rows → **Edit Table Calculation** → **Compute Using → Specific Dimensions** → tick **Category** only, leave **Year of Order Date** unticked. The tooltip on the pill should now read *computed along Category for each Year of Order Date*. The ranks run 1 to 7 within each year.
7. Right-click the rank axis on the left → **Edit Axis…** → under **Scale** tick **Reversed**. Rank 1 is now at the top.
8. Hold **Ctrl** (Cmd on Mac) and drag the **Category Rank** pill on Rows to the right of itself to duplicate it. Right-click the second pill → **Dual Axis**. Right-click the right-hand axis → **Synchronize Axis**. Then right-click it again → **Edit Axis…** → tick **Reversed** as well if it did not inherit it, and finally untick **Show Header** on the right axis.
9. On the Marks card you now have two cards. Set the second **Category Rank** card to **Circle**. Increase its size one notch so the circles sit on the line ends. Drag **Category Rank** from the Data pane onto **Label** on the circle card so each circle shows its rank.
10. Confirm the Compute Using setting on the second pill is also **Category** only (duplicating usually keeps it; check the tooltip).

> 📷 _Screenshot: five year columns, seven coloured lines with circles; Water Sports flat along rank 1 at the top, Accessories flat along rank 7 at the bottom; Footwear and Hiking cross between 2022 and 2023 and again between 2024 and 2025; Apparel drops to 6 in 2026._

> ✅ **Checkpoint A:** Hover the circles and compare with this table (dense rank of SUM(Line Total) within each year, computed with pandas). Water Sports is 1 and Accessories is 7 in every year.
>
> | Year | Water Sports | Camping | Climbing | Apparel | Footwear | Hiking | Accessories |
> |---|---|---|---|---|---|---|---|
> | 2022 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
> | 2023 | 1 | 2 | 3 | 4 | 6 | 5 | 7 |
> | 2024 | 1 | 2 | 3 | 4 | 6 | 5 | 7 |
> | 2025 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
> | 2026 | 1 | 2 | 3 | 6 | 5 | 4 | 7 |
>
> The 2026 Apparel drop is real but partly seasonal: 2026 has no November–December, Apparel's peak months. Say so if you show this to Tomás.

## Part B: Slope: Region 2024→2025 (≈8 min)

Which regions grew most from 2024 to 2025?

1. New worksheet named **Slope: Region 2024→2025**.
2. Drag **Order Date** to **Columns** (discrete **YEAR**). Drag **Order Date** to **Filters**, choose **Years**, tick **2024** and **2025** only.
3. Drag **Line Total** to **Rows**. Change the mark type to **Line**. Drag **Region** to **Color**. You have five lines, each joining a 2024 point to a 2025 point.
4. Drag **Region** onto **Label**, then drag **Line Total** onto **Label** as well. Click **Label** → tick **Show mark labels** → under **Marks to Label** choose **Line Ends**. Both ends of every line are labelled with region and value.
5. Clean up: right-click the axis → untick **Show Header**; **Format → Lines** → set Grid Lines to None; drag the right edge of the view wider so the slopes are shallow enough to read.
6. Optional: a tooltip-friendly growth field, so hovering a line shows the percentage:

```text
// Region Growth 2024→2025 (table calc, Compute Using: Table (across))
(ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
  / ABS(LOOKUP(ZN(SUM([Line Total])), -1))
```

   Drop it on **Tooltip**; it shows on the 2025 end of each line.

> 📷 _Screenshot: two columns labelled 2024 and 2025; five lines; Online far above the others and climbing steeply; East climbing almost as steeply; Central and Mountain nearly flat._

> ✅ **Checkpoint B:** The labelled values (SUM of Line Total per Region, computed with pandas; the 2024 and 2025 columns sum to the REF year totals 10,465,846.94 and 11,815,659.61):
>
> | Region | 2024 | 2025 | Growth |
> |---|---|---|---|
> | Online | $4,538,679.80 | $5,393,310.76 | +18.83% |
> | West | $1,888,763.99 | $1,985,814.16 | +5.14% |
> | East | $1,760,767.17 | $2,103,619.50 | +19.47% |
> | Central | $1,297,646.07 | $1,329,703.38 | +2.47% |
> | Mountain | $979,989.91 | $1,003,211.81 | +2.37% |
>
> Online (REF: channel table) and East are the growth story; Central and Mountain are flat.

## Part C: Waterfall: 2025 Monthly Change (≈12 min)

How did 2025 revenue build up month by month, and which months changed most against the month before?

**C1: contribution waterfall (each bar is a month's revenue; the running total ends at the year total).**

1. New worksheet named **Waterfall: 2025 Monthly Change**.
2. Drag **Order Date** to **Filters** → **Years** → tick **2025** only.
3. Drag **Order Date** to **Columns**. Right-click → **Month** in the **upper, discrete** group (Jan … Dec).
4. Drag **Line Total** to **Rows**. Right-click the pill → **Quick Table Calculation → Running Total**. Compute Using stays **Table (across)**.

```text
RUNNING_SUM(SUM([Line Total]))
```

5. Change the mark type to **Gantt Bar**. Each mark is now a thin line at the running total.
6. Create a calculated field **Neg Revenue** and drag it to **Size**:

```text
-SUM([Line Total])
```

   The bars now hang from each month's running total down to the previous month's running total. (Gantt draws from the axis value in the direction of Size; a negative size draws back down.)
7. **Analysis → Totals → Show Row Grand Totals**. A final bar appears at the right running from 0 to the year total.
8. Drag **Line Total** to **Label** so each bar shows its month's revenue.

> ✅ **Checkpoint C1:** Hover the top of the June bar: running total **$4,921,695.53** (REF: 2025 YTD through 30 June). Hover December: **$11,815,659.61** (REF: 2025 revenue); the Grand Total bar reads the same. The monthly values (REF: *Monthly revenue 2024 vs 2025*, 2025 column) and running totals, computed with pandas:
>
> | Month | Revenue | Running total |
> |---|---|---|
> | Jan | 491,865.23 | 491,865.23 |
> | Feb | 387,884.28 | 879,749.51 |
> | Mar | 661,355.77 | 1,541,105.28 |
> | Apr | 850,077.66 | 2,391,182.94 |
> | May | 1,188,574.38 | 3,579,757.32 |
> | Jun | 1,341,938.21 | 4,921,695.53 |
> | Jul | 1,590,105.83 | 6,511,801.36 |
> | Aug | 1,363,662.60 | 7,875,463.96 |
> | Sep | 949,273.22 | 8,824,737.18 |
> | Oct | 679,695.64 | 9,504,432.82 |
> | Nov | 784,688.57 | 10,289,121.39 |
> | Dec | 1,526,538.22 | 11,815,659.61 |

**C2: change waterfall (each bar is the month-over-month change; ups and downs).**

9. Duplicate the sheet (right-click the tab → **Duplicate**) and name the copy **Waterfall: 2025 MoM** (this one is not required by Module 7; keep it for your own reference).
10. Create **Change**:

```text
ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1)
```

11. Create **Neg Change** and replace **Neg Revenue** on Size with it:

```text
-[Change]
```

12. Replace the running total on Rows: drag **Change** to Rows, right-click → **Quick Table Calculation → Running Total**. Tableau now has a nested table calc (running sum of a difference); check both compute along **Table (across)**.
13. Create **Change Sign** and drag it to **Color**:

```text
IF [Change] >= 0 THEN "Up" ELSE "Down" END
```

14. Remove the grand total (**Analysis → Totals** → untick) because the sum of changes is not the year total. The January bar is empty (no previous month in the view).

> 📷 _Screenshot: January blank; Feb dips; Mar–Jul climb five months running; Aug–Oct fall three months running; Nov recovers; Dec jumps highest of all._

> ✅ **Checkpoint C2:** Month-over-month changes (2025 monthly revenue minus the previous month, computed from the REF monthly table): Feb **−103,980.95**; Mar **+273,471.49**; Apr **+188,721.89**; May **+338,496.72**; Jun **+153,363.83**; Jul **+248,167.62**; Aug **−226,443.23**; Sep **−414,389.38** (largest fall); Oct **−269,577.58**; Nov **+104,992.93**; Dec **+741,849.65** (largest rise). The running sum of changes at December is **1,034,672.99** = Dec revenue − Jan revenue (1,526,538.22 − 491,865.23). Four bars are coloured Down (Feb, Aug, Sep, Oct) and seven Up; January is blank.

## Part D: Pareto: Products (≈10 min)

How many of the 343 products does it take to reach 80% of all-years revenue?

1. New worksheet named **Pareto: Products**. (If your Module 5 Pareto sheet exists, you may duplicate it and skip to step 6.)
2. Drag **Product ID** (from Products) to **Columns** and **Product Name** to **Detail** (as in Module 5: two pairs of products share a name, so Product ID gives the true 343 bars). Drag **Line Total** to **Rows**. Right-click the **Product ID** pill → **Sort…** → **Sort By Field**, **Descending**, Field **Line Total**, Aggregation **Sum**.
3. Ctrl-drag **SUM(Line Total)** on Rows to duplicate it. Right-click the second pill → **Quick Table Calculation → Running Total**. Right-click it again → **Edit Table Calculation…** → tick **Add Secondary Calculation** → Secondary Calculation Type **Percent of Total**. Both compute along **Table (across)**.

```text
RUNNING_SUM(SUM([Line Total])) / TOTAL(SUM([Line Total]))
```

4. Right-click the second pill → **Dual Axis**. On the Marks card set the first **SUM(Line Total)** card to **Bar** and the second to **Line**. Do **not** synchronize the axes (dollars and percent).
5. Right-click the right axis → **Edit Axis…** → **Fixed** from 0 to 1 so the line reads as a clean 0–100%.
6. Make the x-axis a percent of products. Create **Pct of Products**:

```text
INDEX() / SIZE()
```

   Drag it to **Columns**, to the right of Product ID. Right-click it → make sure it is **Continuous** (green). Right-click → **Edit Table Calculation → Specific Dimensions → Product ID** (and Product Name). Now drag **Product ID** from Columns onto **Detail** on both marks cards (drop it on the All card). The axis runs 0 to 1 and there is still one mark per product.
7. Open the **Analytics** pane. Drag **Reference Line** onto the view and drop it on the **right-hand (percent) axis** → scope **Entire Table**, Value **Constant** 0.8, Label **Custom** "80% of revenue". Repeat for the **bottom axis** with Constant 0.2, label "20% of products".
8. Hover the point where the line crosses 0.8.

> 📷 _Screenshot: steep bars on the left falling to a long flat tail; a cumulative line that crosses the 80% reference line at roughly the middle of the x-axis, well right of the 20% line._

> ✅ **Checkpoint D:** The cumulative line reaches 80% at the **172nd** product (*Alpine Knives & Tool 890*, cumulative **80.16%**; the 171st, *Alpine Approach Shoe 880*, is at 79.94%). 172 of 343 products = **50.15%** of the catalogue; Pct of Products reads 0.5015 there. At the 20% reference line (69 products) the cumulative share is only **50.02%**. Method: pandas sort of SUM(LineTotal) per ProductID descending, cumulative sum / grand total 50,613,219.96 (REF). Compare with REF ABC classification: A (top 70%) = 130 products. Meridian does **not** follow 80/20. (Built on Product Name instead, the sheet has 341 bars and crosses 80% at the 171st name; the level counts by Product ID.)

## Part E: Gantt: Promo Campaigns (≈10 min)

When did each promo code run? Priya wants the campaign windows, and the data lets you derive them: the first and last Order Date on which each code was used.

1. New worksheet named **Gantt: Promo Campaigns**.
2. Create two LOD fields (Module 3) so the start and end are row-level values you can use anywhere in the view:

```text
// Promo Start
{FIXED [Promo Code] : MIN([Order Date])}
```

```text
// Promo End
{FIXED [Promo Code] : MAX([Order Date])}
```

3. Create **Promo Days**:

```text
DATEDIFF('day', [Promo Start], [Promo End])
```

4. Drag **Promo Code** to **Rows**. Drag **Promo Code** to **Filters** and untick **Null** (the roughly half of lines sold without a code).
5. Drag **Promo Start** to **Columns**. Right-click the pill → choose **Exact Date** (continuous, green). The pill reads **Promo Start** with no date part; one mark per code.
6. Change the mark type to **Gantt Bar**. Drag **Promo Days** to **Size**; because it is a row-level integer Tableau aggregates it as SUM, and since every row of a code has the same value the sum is wrong. Right-click the **SUM(Promo Days)** pill on Size → **Measure → Minimum**. The bars now span start to end in days.
7. Drag **Promo Days** to **Label**, change its aggregation to **Minimum** too.

> ✅ **Checkpoint E1:** All five bars are identical: start **2022-01-01**, end **2026-10-31**, **1,764 days** (pandas MIN/MAX of OrderDate per PromoCode). SPRING10's span is 2022-01-01 → 2026-10-31 like the others. This is correct and it is the finding for Priya: Meridian's promo codes are **always-on discounts**, not campaigns. (For the curious: each code accounts for about 10% of order lines in every month of the year, so there is no seasonal window either.)

8. Add the year grain to see the LOD version pay off. Drag **Order Date** to **Rows** to the right of Promo Code (discrete **YEAR**). The bars still span 2022–2026 because the FIXED LOD ignores Year. Now create **Promo Start (Year)** and **Promo End (Year)** that include the year in the FIXED declaration, and a matching DATEDIFF; swap them in:

```text
{FIXED [Promo Code], YEAR([Order Date]) : MIN([Order Date])}
{FIXED [Promo Code], YEAR([Order Date]) : MAX([Order Date])}
DATEDIFF('day', [Promo Start (Year)], [Promo End (Year)])
```

> ✅ **Checkpoint E2:** Each code × year bar spans the full calendar year: **364** days for 2022, 2023 and 2025, **365** for 2024 (leap year), and **303** for 2026 (1 Jan → 31 Oct). Remove **YEAR(Order Date)** from Rows and restore the first three fields before you save, so Module 7 gets the simple version.

9. A Gantt with real variation: duplicate the sheet and name it **Gantt: Store Openings**. Replace Promo Code on Rows with **Store Name**, drag **Open Date** to **Filters** → **Range of dates** → from **2024-01-01**; put **Open Date** on Columns as **Exact Date**; on Size put a new field **Days Trading**:

```text
DATEDIFF('day', [Open Date], #2026-10-31#)
```

   with aggregation **Minimum**.

> ✅ **Checkpoint E3:** Three bars (pandas: 2026-10-31 minus OpenDate): **Meridian Burlington** opened 2024-06-02, **881** days; **Meridian Tampa** 2024-07-19, **834** days; **Meridian Portland** 2025-06-19, **499** days. Portland's short bar explains its target problem in Part F.

## Part F: Bullet: Store Revenue vs Target 2025 (≈12 min)

Marcus's question: for 2025, where does each store sit against its target, with 60/80/100% bands?

1. New worksheet named **Bullet: Store Revenue vs Target 2025**.
2. Drag **Store Name** to **Rows**. Drag **Line Total** to **Columns**. Mark type **Bar**.
3. Filter to 2025 in a way that reaches **both** facts. In the Module 1 model, drag the Dates table's **Year** (the dimension both Sales and Targets relate to through Order Date and Target Date) to **Filters** and tick **2025**. If you rejoined without a Dates table, instead add two filters: **Order Date → Years → 2025** and **Target Date → Years → 2025**. Either way, check step 7's target total before trusting the chart.
4. Drag **Target Revenue** (from Targets) onto **Detail** on the Marks card. Nothing visible changes yet; the Analytics pane can now see it.
5. Open the **Analytics** pane. Drag **Reference Line** into the view and drop it on **Cell**. In the dialog: Scope **Per Cell**, Value **SUM(Target Revenue)**, Aggregation **Sum**, Label **None**, Line **thick**. A vertical tick appears in every row at that store's target.
6. Drag **Distribution Band** from the Analytics pane and drop it on **Cell**. Scope **Per Cell**; Computation **Percentages** `60,80,100`; Percent of **SUM(Target Revenue)**; Label **None**; Fill **Below**, a grey palette. Each row now shows three shaded bands behind the bar.
7. Create **Attainment**:

```text
SUM([Line Total]) / SUM([Target Revenue])
```

   Drag it to **Tooltip**, format as percentage with 2 decimals, and sort Store Name **descending by Attainment** (right-click the Store Name pill → **Sort…** → Field, Descending, Attainment). Also hover any bar and read SUM(Target Revenue) in the tooltip; with the filter correct, add a quick check sheet or read the total: the 2025 target across all stores is **12,578,883** (REF).

> 📷 _Screenshot: forty rows, WEB far longer than the rest; every bar ends short of its target tick, inside the 80–100% band, except Portland whose bar ends in the 60% band._

**Alternative with Show Me:** on a blank sheet Ctrl-click **Store Name**, **Line Total** and **Target Revenue** in the Data pane, open **Show Me**, choose **bullet graph**. If Tableau draws the target as the bar and revenue as the tick, right-click the axis → **Swap Reference Line Fields**. You still need the year filter and the attainment sort.

> ✅ **Checkpoint F:** Attainment (pandas: SUM(LineTotal) / SUM(TargetRevenue) per StoreID, 2025 only). Total: $11,815,659.61 / $12,578,883 = **93.93%** (REF). **No store reaches 100%**; 39 stores sit in the 80–100% band and 1 below 80%.
>
> | Rank | Store | 2025 revenue | 2025 target | Attainment |
> |---|---|---|---|---|
> | 1 | Meridian Salt Lake City | $167,482.23 | $171,723 | **97.53%** |
> | 2 | Meridian Minneapolis | $171,196.04 | $176,423 | **97.04%** |
> | 3 | Meridian San Diego | $152,174.91 | $157,014 | **96.92%** |
> | … | meridianoutfitters.com (WEB) | $5,393,310.76 | $5,586,732 | 96.54% |
> | 38 | Meridian Tampa | $197,521.51 | $222,198 | **88.89%** |
> | 39 | Meridian Boston | $174,364.10 | $199,742 | **87.29%** |
> | 40 | Meridian Portland | $100,981.11 | $186,416 | **54.17%** |
>
> Portland opened 19 June 2025 but carries a full-year target (Part E3), so Marcus should read 54% as a target-setting problem, not a store problem.

## Part G: Calendar: 2025 Daily Revenue (≈8 min)

What does a year of daily revenue look like on a calendar?

1. New worksheet named **Calendar: 2025 Daily Revenue**.
2. Drag **Order Date** to **Filters** → **Years** → **2025**.
3. Drag **Order Date** to **Columns**. Right-click → **More → Weekday** (discrete). Headers Sunday … Saturday.
4. Drag **Order Date** to **Rows**. Right-click → **Month** (upper, discrete). Drag **Order Date** to **Rows** again, to the right → **More → Week Number** (discrete).
5. Change the mark type to **Square**. Drag **Line Total** to **Color**. Drag **Order Date** to **Label** → right-click → **More → Day** (discrete).
6. Right-click the **WEEK(Order Date)** header → untick **Show Header**. Click **Color** → **Edit Colors…** → choose a single-hue sequential palette (for example Blue or Orange, not Orange-Blue Diverging). Use **Standard** fit and drag the view so the cells are roughly square.

> 📷 _Screenshot: twelve month blocks, each a 7-column mini calendar with day numbers; the Saturday and Sunday columns darker in every month; the darkest cell on 7 December._

> ✅ **Checkpoint G:** Hover the darkest cell: **Sunday 7 December 2025, $91,067.30** (pandas: SUM(LineTotal) per OrderDate in 2025, max). Next: Sat 6 Dec $78,783.22; Sat 13 Dec $75,595.37. Palest: Tue 25 Feb $5,775.02. All 365 days have sales. Weekday totals for 2025: Sat **$2,041,492.95** and Sun **$2,070,230.74** against Mon $1,494,696.07, the weekend lift the data dictionary promises.

## Part H: KPI Tiles (≈10 min)

Three headline numbers for Dana with YoY arrows: revenue, orders and margin %, 2025 against 2024.

1. New worksheet named **KPI Tiles**. Leave Rows and Columns empty; set the mark type to **Text**.
2. Create the calculations below (**Analysis → Create Calculated Field…**, one each):

```text
// Revenue CY
SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
```

```text
// Revenue PY
SUM(IF YEAR([Order Date]) = 2024 THEN [Line Total] END)
```

```text
// Revenue YoY
[Revenue CY] / [Revenue PY] - 1
```

```text
// Revenue Arrow
IF [Revenue YoY] >= 0 THEN UNICHAR(9650) ELSE UNICHAR(9660) END
```

```text
// Revenue Sign
IF [Revenue YoY] >= 0 THEN "Up" ELSE "Down" END
```

3. Drag **Revenue CY**, **Revenue YoY** and **Revenue Arrow** to **Label**. Drag **Revenue Sign** to **Color**. Click **Label → ...** (the text editor) and arrange: `Revenue 2025` on line 1, `<AGG(Revenue CY)>` large on line 2, `<AGG(Revenue Arrow)> <AGG(Revenue YoY)> vs 2024` on line 3. Format Revenue CY as currency with 0 decimals and Revenue YoY as percentage with 2 decimals (right-click the field in the Data pane → **Default Properties → Number Format**).
4. Click **Color → Edit Colors…**: Up = green or blue, Down = orange or red. The whole tile text takes the color; if you prefer only the arrow coloured, keep the arrow on its own sheet and use the two-sheet trick from the Module 7 dashboard, which is acceptable here.
5. Duplicate the sheet twice and name the copies **KPI Tiles - Orders** and **KPI Tiles - Margin**. Replace the five calculations with the Orders and Margin versions:

```text
// Orders CY
COUNTD(IF YEAR([Order Date]) = 2025 THEN [Order ID] END)
// Orders PY
COUNTD(IF YEAR([Order Date]) = 2024 THEN [Order ID] END)
// Orders YoY
[Orders CY] / [Orders PY] - 1
```

```text
// Margin % CY
(SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
 - SUM(IF YEAR([Order Date]) = 2025 THEN [Line Cost] END))
 / SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
// Margin % PY: same with 2024
// Margin Change (percentage POINTS, a difference not a ratio)
[Margin % CY] - [Margin % PY]
```

   For the arrow and sign fields, copy the Revenue versions and swap in `[Orders YoY]` and `[Margin Change]`.
6. Optional dashboard: **Dashboard → New Dashboard**, drop the three tiles in a horizontal container. Module 7 will add a parameter action to them.

> ✅ **Checkpoint H:** (REF: *Revenue by year* 2024 and 2025 rows)
>
> | Tile | 2025 | 2024 | Change | Arrow |
> |---|---|---|---|---|
> | Revenue | $11,815,659.61 | $10,465,846.94 | **+12.90%** | ▲ |
> | Orders | 25,485 | 22,860 | **+11.48%** | ▲ |
> | Margin % | 46.09% | 46.01% | **+0.07 pts** (46.0855 − 46.0128 = 0.0727; shows as 0.08 if you subtract the rounded figures) | ▲ |
>
> All three arrows point up. Method: pandas SUM(LineTotal), COUNTD(OrderID) and (SUM(LineTotal) − SUM(LineCost)) / SUM(LineTotal) per year.

## Wrap-up

- Save as `Meridian-L2-M06.twbx` (**File → Save As**, type *Tableau Packaged Workbook*). Check the eight required sheet names.
- What you built: eight advanced charts from ordinary marks: a rank table calc with a reversed dual axis (bump), two-period lines (slope), Gantt bars on a running sum (waterfall), a nested table calc on a dual axis with reference lines (Pareto), DATEDIFF-sized Gantt bars from FIXED LODs (Gantt), reference line plus distribution band from a second fact (bullet), date-part squares (calendar) and UNICHAR arrows coloured by sign (KPI tiles).
- Findings for the stakeholders: Water Sports and Accessories never move (Tomás); Online and East grew ~19% while Central and Mountain were flat (Dana); September was 2025's biggest monthly fall and December its biggest rise (Lena); half the catalogue is needed to reach 80% of revenue (Tomás); promo codes are always-on, not campaigns (Priya); no store hit its 2025 target and Portland's 54% is a target-setting artefact (Marcus).
- What's next: Module 7 opens this file and makes these sheets interactive with sets, set actions, parameter actions and dynamic zone visibility.

## Stretch goals

1. **Donut: Channel Share.** New sheet. Type `MIN(0)` into Rows twice (double-click the Rows shelf to type). Right-click the second → **Dual Axis**; right-click an axis → **Synchronize Axis**; hide both headers. First marks card: **Pie**, **Channel** on Color, **SUM(Line Total)** on Angle, Size large. Second marks card: **Pie**, remove Color, set its color to white, Size smaller, **Line Total** on Label. — *Answer:* Online = **43.24%** of all-years revenue ($21,886,208.83 of $50,613,219.96, REF), Store = 56.76%. Be ready to say why this is a trick: MIN(0) invents an axis so two pies can be stacked; the inner pie is just a cover.
2. **Lollipop: Subcategories.** New sheet. **Subcategory** on Rows, sorted descending by SUM(Line Total). **Line Total** on Columns twice; second → **Dual Axis** → **Synchronize Axis**. First card **Bar** with Size at the minimum; second card **Circle**. — *Answer:* 35 lollipops; top three Kayaks **$4,903,817.80**, Dry Bags $4,387,992.34, PFDs $3,799,266.50; bottom three Sunglasses $557,167.23, Headlamps $500,403.16, Water Bottles **$487,114.91** (pandas SUM(LineTotal) per Subcategory).
3. **Trellis: Category Trends (2 × 4).** Create **Trellis Col** = `(INDEX() - 1) % 4` and **Trellis Row** = `INT((INDEX() - 1) / 4)`; right-click each → **Convert to Discrete**. Trellis Col on Columns, Trellis Row on Rows; **Edit Table Calculation** on both → **Specific Dimensions** → tick **Category** only. Then **MONTH(Order Date)** (continuous) to Columns, **SUM(Line Total)** to Rows, **Category** to Detail and to Label (Line Ends), mark type Line. Hide the Col/Row headers. — *Answer:* a grid of 7 panels in 2 rows of 4 (the eighth cell empty), categories in alphabetical order: row 0 = Accessories, Apparel, Camping, Climbing; row 1 = Footwear, Hiking, Water Sports. Every panel shows a summer peak; Water Sports' line is roughly four times taller than Camping's until you set **Edit Axis → Independent axis ranges for each row or column**.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Bump chart shows ranks 1–35 or a single rank of 1 | Compute Using addresses Year (or Table across) instead of Category | Edit Table Calculation → Specific Dimensions → tick Category only, on both rank pills |
| Rank 1 is at the bottom | Axis not reversed, or only one of the two dual axes reversed | Edit Axis → Scale → Reversed on both axes, then Synchronize |
| Waterfall bars all point the wrong way or float above the running total | Size is the positive revenue/change | Size must be `-SUM([Line Total])` or `-[Change]` |
| Waterfall grand total bar is tiny | Grand total computed with a table calc that has no previous value in a different way, or Size not negative | Check Size is negative; the total's running sum equals its own sum so it spans 0 to the year total |
| Pareto line ends at a value far above 100% or runs flat | Secondary calculation missing, or Compute Using changed when Product ID moved to Detail | Edit Table Calculation → Add Secondary Calculation → Percent of Total; set both to Compute Using Product ID |
| Gantt bars are hair-thin or span the whole screen | Size in the wrong units (months) or aggregated as SUM of the LOD | Use DATEDIFF('day', …) and set the Size aggregation to Minimum |
| Bullet graph target tick is the same for every store | Reference line scope is Entire Table or Per Pane | Edit the reference line → Scope **Per Cell** |
| Bullet graph attainment near 25% for every store | Year filter reached Sales but not Targets | Filter on the Dates table Year, or add a second filter on Target Date; confirm total target = 12,578,883 |
| KPI tile shows a box instead of ▲ | Font without the glyph (rare), or UNICHAR typed as a string "9650" | Use `UNICHAR(9650)` with no quotes; switch the font to Tableau Book or Arial |
| Calendar has a 53rd week row or days in the wrong column | Week start day differs | Right-click the data source → Date Properties → Week Start = Sunday; cosmetic only |

## Answer key

All formulas used in this lab, in order (also in `snippets/charts.txt`):

```text
// Part A: Bump
Category Rank            = RANK_DENSE(SUM([Line Total]))
                           Compute Using: Specific Dimensions → Category only

// Part B: Slope (optional tooltip)
Region Growth 2024→2025  = (ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
                             / ABS(LOOKUP(ZN(SUM([Line Total])), -1))      Table (across)

// Part C: Waterfall
Running Total (quick TC) = RUNNING_SUM(SUM([Line Total]))                   Table (across)
Neg Revenue              = -SUM([Line Total])
Change                   = ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1)
Neg Change               = -[Change]
Change Sign              = IF [Change] >= 0 THEN "Up" ELSE "Down" END

// Part D: Pareto
Cumulative % (quick TC)  = RUNNING_SUM(SUM([Line Total])) / TOTAL(SUM([Line Total]))
Pct of Products          = INDEX() / SIZE()                                  Compute Using: Product ID (Product Name on Detail)
Reference lines          = Constant 0.8 (percent axis), Constant 0.2 (Pct of Products axis)

// Part E: Gantt
Promo Start              = {FIXED [Promo Code] : MIN([Order Date])}
Promo End                = {FIXED [Promo Code] : MAX([Order Date])}
Promo Days               = DATEDIFF('day', [Promo Start], [Promo End])      Size, aggregation MIN
Promo Start (Year)       = {FIXED [Promo Code], YEAR([Order Date]) : MIN([Order Date])}
Promo End (Year)         = {FIXED [Promo Code], YEAR([Order Date]) : MAX([Order Date])}
Days Trading             = DATEDIFF('day', [Open Date], #2026-10-31#)

// Part F: Bullet
Attainment               = SUM([Line Total]) / SUM([Target Revenue])
Reference line           = Per Cell, SUM(Target Revenue)
Distribution band        = Per Cell, Percentages 60,80,100 of SUM(Target Revenue)

// Part G: Calendar — no calcs; WEEKDAY on Columns, MONTH + WEEK on Rows, DAY on Label

// Part H: KPI tiles
Revenue CY               = SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
Revenue PY               = SUM(IF YEAR([Order Date]) = 2024 THEN [Line Total] END)
Revenue YoY              = [Revenue CY] / [Revenue PY] - 1
Revenue Arrow            = IF [Revenue YoY] >= 0 THEN UNICHAR(9650) ELSE UNICHAR(9660) END
Revenue Sign             = IF [Revenue YoY] >= 0 THEN "Up" ELSE "Down" END
Orders CY / PY           = COUNTD(IF YEAR([Order Date]) = 2025 / 2024 THEN [Order ID] END)
Orders YoY               = [Orders CY] / [Orders PY] - 1
Margin % CY              = (SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
                            - SUM(IF YEAR([Order Date]) = 2025 THEN [Line Cost] END))
                            / SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
Margin Change            = [Margin % CY] - [Margin % PY]

// Stretch
Donut                    = MIN(0) on Rows twice, Dual Axis, Pie + Pie
Lollipop                 = SUM([Line Total]) on Columns twice, Dual Axis, Bar + Circle
Trellis Col              = (INDEX() - 1) % 4          Discrete, Compute Using: Category
Trellis Row              = INT((INDEX() - 1) / 4)     Discrete, Compute Using: Category
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Water Sports rank 1 and Accessories rank 7 every year; Footwear/Hiking 5/6 in 2022 and 2025, 6/5 in 2023–2024; 2026: Hiking 4, Footwear 5, Apparel 6 |
| B | Online 4,538,679.80 → 5,393,310.76 (+18.83%); East 1,760,767.17 → 2,103,619.50 (+19.47%); West +5.14%; Central +2.47%; Mountain +2.37% |
| C1 | Running total June = $4,921,695.53; December and Grand Total = $11,815,659.61 |
| C2 | Largest fall Sep −414,389.38; largest rise Dec +741,849.65; running sum of changes at Dec = 1,034,672.99; 4 Down months (Feb, Aug, Sep, Oct) |
| D | 172 of 343 products (50.15%) reach 80% (80.16% at Alpine Knives & Tool 890); top 20% of products = 50.02% of revenue |
| E1 | All five codes 2022-01-01 → 2026-10-31, 1,764 days |
| E2 | Per code × year: 364 / 364 / 365 / 364 / 303 days |
| E3 | Burlington 881 d, Tampa 834 d, Portland 499 d (to 2026-10-31) |
| F | Total 93.93%; top: Salt Lake City 97.53%, Minneapolis 97.04%, San Diego 96.92%; bottom: Tampa 88.89%, Boston 87.29%, Portland 54.17%; none ≥ 100% |
| G | Sun 7 Dec 2025 = $91,067.30 (highest); Tue 25 Feb 2025 = $5,775.02 (lowest) |
| H | Revenue ▲ 12.90%; Orders ▲ 11.48% (25,485 vs 22,860); Margin % ▲ 0.07 pts (46.09% vs 46.01%) |
| Stretch | Online 43.24%; Kayaks $4,903,817.80 top subcategory, Water Bottles $487,114.91 bottom; 7 panels in a 2 × 4 grid |
