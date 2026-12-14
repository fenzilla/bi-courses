# Capstone solution walkthrough: Meridian Executive Analytics

**Course:** Tableau · Level 2 · Module 12 (capstone)
**Audience:** instructors and graders; students only after submission
**Reference file:** `Meridian-L2-Capstone.twbx` as described below (one good answer, not the only one)

Seven parts: (1) the data source design, (2) every required calculation in full with expected values, (3) the five dashboards and the story, sheet by sheet with actions, (4) the RLS test matrix, (5) performance checks, (6) the six memo findings, (7) a 20-minute grading walkthrough mapped to `rubric.md`.

**Where the numbers come from.** Products are counted by Product ID throughout (343; 172 reach 80% of revenue). Values marked *REF* are in `shared-data/REFERENCE_NUMBERS.md` (main tables or appendix). Values marked *M0x* were published in the Level 2 Module 1, 3, 4, 5 or 9 decks and labs and are reused unchanged. Values marked *computed* were produced for this module with pandas over `shared-data/data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv`, `customers.csv`, and over `L2-analyst/returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`, `security_region_access.csv`; Revenue = SUM(LineTotal), Cost = SUM(LineCost), Orders = distinct OrderID, Year = calendar year of OrderDate unless stated. The pandas expression is given beside each computed value. We cannot run Tableau here: forecast and k-means results are reference fits with the method stated, and Tableau's own output will differ in detail (tolerances are given).

---

## Part 1: The data source

One data source, **Meridian Sales**, extract, ten logical tables:

| Logical table | Rows | Grain | Related to | Keys / notes |
|---|---|---|---|---|
| Sales | 169,502 | Order line | Products, Stores, Customers, Dates | Product ID, Store ID, Customer ID, Order Date = Date; Many to One toward Sales |
| Returns | 12,937 | Return event | Products, Stores, Customers, Dates | Product ID, Store ID, Customer ID, Return Date = Date; Many to One toward Returns, "Some records match". A **second base table** (M01): no noodle to Sales. The two facts meet through the shared dimensions, which is what lets Return Rate by Category (through Products) and Returns per Customer (through Customers) work without duplicating or dropping Sales lines |
| Targets | 16,800 | Store × Category × Month | Stores, Dates, **Category** | Store ID; Target Date = Date; Category = Category. No path to Products, so Target Revenue by Subcategory shows the unrelated asterisk (M01) |
| Category | 7 | Category | Products, Targets | A seven-row CSV built from the distinct Category values of products.csv (M01 lab). Products → Category on Category |
| Inventory | 147,320 | Store × Product × Month-end | Stores, Products, Dates | Snapshot Date = Date. Semi-additive: 2,540 store-product pairs × 58 month-ends |
| Employees | 255 | Person | Stores | Store ID; Region on Employees is also used for the headcount sheet |
| Products | 343 | Product | Sales, Returns, Inventory, Category | |
| Stores (+ Security) | 40 → 280 | Store | Sales, Returns, Targets, Inventory, Employees | Physical layer: Stores inner-joined to `security_region_access.csv` on the join calculation `1` = `1` (a cross join, 40 × 7 = 280 rows), fields *Email* and *Entitled Region* (M11). The RLS data source filter in Part 4 reduces it to one security row per store for the signed-in user |
| Customers | 24,000 | Customer | Sales, Returns | 1,274 customers never ordered (REF) |
| Dates | 1,826 | Day | Sales, Returns, Targets, Inventory | Fiscal Year column used for FY2026 |

Data pane folders: *LOD*, *Table calcs*, *Parameters*, *Security*, *KPI*. Hidden: raw keys, `Path`, `Table Name`, `Target Date` parts not used, the security table's `Email` (hidden but still filterable). **Hide All Unused Fields** run after the last sheet was built. Default colours: Category and Region from the Meridian palette. Default formats: Line Total, Refund Amount, Target Revenue `$#,##0`; all shares and attainment Percentage 1 dp; counts `#,##0`.

**Verification sheet (hidden, named *00 Totals*)**: a text table with Measure Names on Rows and Measure Values on Text, no filters, signed in as Dana or with Filter as User off:

| Measure | Expected | Source |
|---|---|---|
| SUM(Line Total) | $50,613,219.96 | REF |
| COUNTD(Order ID) | 108,695 | REF |
| COUNT(Return ID) | 12,937 | REF |
| SUM(Refund Amount) | $2,828,135.51 | REF |
| SUM(Target Revenue) | $57,267,737 | M01; computed `tgt.TargetRevenue.sum()` |
| COUNT(Employee ID) | 255 | REF |
| SUM(Units On Hand) (the wrong number, for the document) | 9,892,629 | REF |

If SUM(Line Total) is larger than $50,613,219.96, a fact was joined rather than related; the usual culprit is Targets joined on Store ID alone (M01 deck: 98× inflation); if SUM(Line Total) is *smaller*, Returns was inner-joined to Sales and only the 12,937 returned lines survived (M01 Checkpoint A4: $3,203,965.94).

## Part 2: Calculations

### 2.1 Parameters

| Parameter | Type | Values | Default | Used by |
|---|---|---|---|---|
| Trend Measure | String | Revenue, Margin %, Orders, Online Share | Revenue | Executive trend (set by parameter action) |
| Selected Year | Integer | List 2022–2026 | 2025 | Sales vs target attainment by Region / Category, bullet graph |
| CLV Threshold | Float | Range 500–10,000 step 500 | 5,000 | Customers: High Value flag |
| Products View | String | Chart, Table | Chart | Dynamic zone visibility on Products & returns |
| Top N | Integer | Range 5–20 step 5 | 10 | Optional: Top N products inside a region (M05 pattern) |

### 2.2 KPI fields (folder *KPI*) and the ▲▼ tiles

```text
// Revenue YTD  — 2026 Jan–Oct
SUM(IF YEAR([Order Date]) = 2026 THEN [Line Total] END)

// Revenue PY same period — 2025 Jan–Oct (like-for-like with the partial year)
SUM(IF YEAR([Order Date]) = 2025 AND MONTH([Order Date]) <= 10 THEN [Line Total] END)

// Revenue YoY %
([Revenue YTD] - [Revenue PY same period]) / [Revenue PY same period]

// Arrow  — UNICHAR(9650) is ▲, UNICHAR(9660) is ▼
IF [Revenue YoY %] >= 0 THEN UNICHAR(9650) ELSE UNICHAR(9660) END

// Arrow Colour (on Color of the arrow text)
IF [Revenue YoY %] >= 0 THEN "Up" ELSE "Down" END

// Gross Margin, Margin %, Online Share (carried from Level 1)
SUM([Line Total]) - SUM([Line Cost])
[Gross Margin] / SUM([Line Total])
SUM(IF [Store ID] = "WEB" THEN [Line Total] END) / SUM([Line Total])
```

Expected tile values (computed: `s[s.Year==2026]` vs `s[(s.Year==2025)&(s.OrderDate.dt.month<=10)]`):

| Tile | 2026 Jan–Oct | 2025 Jan–Oct | Change | Arrow |
|---|---|---|---|---|
| Revenue | $10,757,140.20 (REF) | $9,504,432.82 (REF appendix) | **+13.18%** | ▲ |
| Margin % | 46.11% (REF) | 46.09% (full-year 2025, REF; Jan–Oct 2025 rounds the same) | +0.02 pts | ▲ |
| Orders | 21,946 (REF) | 19,266 (computed `nunique OrderID`) | +13.91% | ▲ |
| Online share | 49.00% (REF) | 45.65% full-year 2025 (REF); like-for-like Jan–Oct 2025 is within 0.1 pt | +3.3 pts | ▲ |

Students who compare 2026 Jan–Oct with full-year 2025 get a ▼ on revenue (−8.96%, REF) and lose C3 points: the brief and Dana's note both say "same months last year". A parameter-driven version (`[Selected Year]` instead of 2026) is Exemplary.

```text
// Trend Measure (switched by the parameter action)
CASE [Trend Measure]
  WHEN "Revenue"      THEN SUM([Line Total])
  WHEN "Margin %"     THEN [Margin %]
  WHEN "Orders"       THEN COUNTD([Order ID])
  WHEN "Online Share" THEN [Online Share]
END
```

### 2.3 The LOD expressions (folder *LOD*)

```text
// L1  First Order Date  (M03)
{FIXED [Customer ID] : MIN([Order Date])}

// L1b Cohort Year
YEAR([First Order Date])

// L2  Customer Status  (M04)
IF YEAR([Order Date]) = [Cohort Year] THEN "New" ELSE "Returning" END

// L3  Order Value  (M03)
{FIXED [Order ID] : SUM([Line Total])}

// L3b Order Value Band
IF [Order Value] < 100 THEN "Under $100"
ELSEIF [Order Value] < 500 THEN "$100–500"
ELSEIF [Order Value] < 1000 THEN "$500–1,000"
ELSE "$1,000+" END

// L4  Orders per Customer / Is Repeat Customer / Repeat Purchase Rate  (M04)
{FIXED [Customer ID] : COUNTD([Order ID])}
[Orders per Customer] >= 2
COUNTD(IF [Is Repeat Customer] THEN [Customer ID] END) / COUNTD([Customer ID])

// L5  Lines per Order  (M04)   — basket; divide by COUNTD, never AVG the FIXED
{FIXED [Order ID] : COUNT([Order Line ID])}
COUNT([Order Line ID]) / COUNTD([Order ID])      // 1.56
SUM([Quantity]) / COUNTD([Order ID])             // 1.93

// L6  Customer Lifetime Revenue / CLV Band / High Value  (M04)
{FIXED [Customer ID] : SUM([Line Total])}
IF [Customer Lifetime Revenue] < 500 THEN "<$500"
ELSEIF [Customer Lifetime Revenue] < 2000 THEN "$500–2k"
ELSEIF [Customer Lifetime Revenue] < 5000 THEN "$2k–5k"
ELSE "$5k+" END
[Customer Lifetime Revenue] >= [CLV Threshold]

// L7  Top Product per Subcategory  (M04, nested)
{FIXED [Subcategory], [Product Name] : SUM([Line Total])}            // Product Revenue in Subcategory
{FIXED [Subcategory] : MAX({FIXED [Subcategory], [Product Name] : SUM([Line Total])})}   // Top Product Revenue in Subcategory
[Product Revenue in Subcategory] = [Top Product Revenue in Subcategory]              // Is Top Product (row-level boolean)

// L8  Returns per Customer / Ever Returned / Share Who Ever Returned  (M04, cross-fact)
// fix on the Customers table's key: Sales and Returns both reach it; the Sales copy is unrelated to Returns
{FIXED [Customer ID (Customers)] : COUNT([Return ID])}
ZN([Returns per Customer]) > 0
COUNTD(IF [Ever Returned] THEN [Customer ID] END) / COUNTD([Customer ID])

// L9  Latest Snapshot / Units On Hand (latest)  — inventory, semi-additive
{FIXED : MAX([Snapshot Date])}
SUM(IF [Snapshot Date] = [Latest Snapshot] THEN [Units On Hand] END)
// Per store-product, the last snapshot in the *filtered* view:
// {FIXED [Store ID], [Product ID] : MAX([Snapshot Date])}  with the date filter in context

// L10 Store Target Attainment  — ratio of sums; Lena's rule
SUM([Line Total]) / SUM([Target Revenue])
// A wrong version graders will see: AVG({FIXED [Store ID] : SUM([Line Total])} / {FIXED [Store ID] : SUM([Target Revenue])})

// L11 Return Rate by Category (cross-fact, for the Products & returns bar)
COUNT([Return ID]) / COUNT([Order Line ID])
```

Expected values, nothing filtered:

| # | Check | Expected | Source |
|---|---|---|---|
| L1 | COUNTD(Customer ID) where First Order Date is not null | 22,726 | REF |
| L1b | Customers per Cohort Year 2022→2026 | 11,410 · 5,288 · 2,853 · **1,892** · 1,283 | REF (2025); computed `first.dt.year.value_counts()` |
| L2 | 2025 revenue New / Returning | $1,448,347.65 / $10,367,311.96 | M04 |
| L2 | New share of revenue 2022→2026 | 100 · 40.6 · 20.5 · 12.3 · 8.9% | M04 |
| L2 | 2025 revenue by cohort: 2022 cohort | $6,007,868.57 (50.8% of 2025) | computed `s[Year==2025].groupby(Cohort).sum()` |
| L3 | Orders with Order Value > $1,000; their revenue share | 12,367; 39.1% | M03 |
| L3 | AVG([Order Value]) (the trap) vs true AOV | $590.85 vs $465.64 | M03 / REF |
| L4 | Repeat Purchase Rate | 92.2% (20,959 / 22,726) | REF |
| L5 | Lines per order; units per order; AVG([Lines per Order]) trap | 1.56; 1.93; 1.98 | REF / M04 |
| L6 | Customers and revenue per CLV band | <$500: 2,338 / $648,744.79 · $500–2k: 9,515 / $11,906,063.47 · $2k–5k: 9,510 / $29,625,640.81 · $5k+: 1,363 / $8,432,770.89 | M04 ($2k–5k, $5k+); others computed `pd.cut(clv,[0,500,2000,5000,inf])` |
| L6 | Largest single customer; mean; median | $12,636.23; $2,227.11; $1,922.77 | M04 / REF / computed |
| L7 | Winners: Paddles / Dry Bags / PFDs / Kayaks | Expedition Paddle 330 $803,626.14 · Thermal Dry Bag 270 $760,446.93 · Summit PFD 410 $682,404.39 · Expedition Kayak 960 $662,568.73; 35 winners in total | REF top-10 table; M04; computed `pp.loc[pp.groupby('Subcategory').idxmax()]` |
| L8 | Customers who ever returned; share of buyers; share of all customers | 9,483; 41.7%; 39.5% | M04 |
| L9 | Units On Hand (latest) at 2026-10-31; WEB share | 134,219; 42.3% (56,838 units) | REF; computed |
| L9 | Units at 2026-01-31; naive SUM | 109,641; 9,892,629 | REF |
| L10 | Attainment 2025 / 2026 Jan–Oct / FY2026 | 93.93% / 94.03% / 93.71% | REF; computed `a26.sum()/t26[t26.Month<=10].sum()`; computed FY = Oct 2025–Sep 2026 both sides ($12,961,664.15 / $13,831,126) |
| L11 | Return rate Footwear / Apparel / Climbing; overall | 15.49% / 13.65% / 3.01%; 7.63% | REF |

### 2.4 The table calculations (folder *Table calcs*)

Each with the view it lives in and the Compute Using that makes it right (M05 snippet `table_calcs_2.txt` has the same formulas).

```text
// T1 Rolling 12M Revenue  — continuous MONTH(Order Date) on Columns
WINDOW_SUM(SUM([Line Total]), -11, 0)        // Compute Using: Month of Order Date
INDEX() > 11                                 // on Filters, keep True: hides the 11 warm-up months

// T2 YoY % (LOOKUP)  — same axis; Show Missing Values on
(SUM([Line Total]) - LOOKUP(SUM([Line Total]), -12)) / ABS(LOOKUP(SUM([Line Total]), -12))

// T3a Category Rank  — bump chart: YEAR(Order Date) on Columns, Category on Color
RANK_DENSE(SUM([Line Total]))                // Compute Using: Specific Dimensions → Category (Year unticked)
// T3b Rank within Region  — Region, Store Name on Rows
RANK(SUM([Line Total]))                      // Compute Using: Specific Dimensions → Store Name

// T4 Pareto  — Product ID (or Product Name) on Columns sorted by SUM(Line Total) desc
SUM([Line Total]) / TOTAL(SUM([Line Total]))                 // Share of Revenue, Compute Using: Product
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))    // Running Share: BOTH nested pieces → Product
INDEX()                                                      // Product Position (continuous, Columns)

// T5 3M Moving Avg  — dual axis against monthly revenue
WINDOW_AVG(SUM([Line Total]), -2, 0)         // Compute Using: Month of Order Date

// T6 Running Max and record flag
RUNNING_MAX(SUM([Line Total]))               // Compute Using: Month of Order Date
MAX(SUM([Line Total]), PREVIOUS_VALUE(0))    // same result via PREVIOUS_VALUE
IF SUM([Line Total]) > ZN(LOOKUP([Running Max PV], -1)) THEN "Record" END

// Waterfall helper (Products & returns / Sales vs target)
SUM([Line Total]) - LOOKUP(SUM([Line Total]), -1)   // Monthly Change, Compute Using: Month
RUNNING_SUM([Monthly Change])                       // for the Gantt bar start (see 3.2)
```

Expected values:

| # | Check | Expected | Source |
|---|---|---|---|
| T1 | Rolling 12M at Oct 2026; at Oct 2025; growth | $13,068,366.99; $11,543,712.01; +13.21% | REF; L1 M12 walkthrough / computed `mon.iloc[-12:].sum()` |
| T2 | YoY % Jan 2025; Jun 2025; Oct 2026 | 20.03%; −2.32%; **15.70%** ($786,398.48 vs $679,695.64) | REF monthly table; computed `mon/mon.shift(12)-1` |
| T2 | YoY % May–Oct 2026 | 11.69 · 17.53 · 4.84 · 8.34 · 21.44 · 15.70% | computed |
| T3a | Category rank by year | Water Sports 1, Camping 2, Climbing 3 every year; Apparel 4 (2022–25) → **6** (2026); Hiking 6/5 → **4** (2026); Footwear 5/6 → 5; Accessories 7 | computed `yc.rank(axis=1, ascending=False)` from the REF year × category table |
| T3b | Rank within Region = 1 | Central: Grand Rapids $823,480.17; Mountain: Colorado Springs; East: Boston; West: Los Angeles; Online: WEB | REF top-10 stores |
| T4 | Products to reach 80% / 50% of revenue (by Product ID) | **172** / 69 | M05 (172); computed `(cs<=0.8).sum()+1`. By Product Name 171, because two products share a name; accept either with the reason |
| T4 | Share of revenue from the top 69 products (20% of 343) | 50.13% | computed |
| T5 | 3M Moving Avg at Oct 2026 | $1,138,876.64 (Aug–Oct 2026: $1,477,405.72 + $1,152,825.72 + $786,398.48 ÷ 3) | computed |
| T6 | Record months; latest record; all-time high month | 13; **Jul 2026 $1,667,118.48**; same | M05 (13); computed `mon > mon.cummax().shift(1)` |

### 2.5 Advanced chart data

**Waterfall, 2025 month-on-month change** (computed `mon['2025-01':'2025-12'].diff()`; start bar is Dec 2024 $1,341,078.74, REF):

| Month | Change | Month | Change |
|---|---|---|---|
| Jan | −$849,213.51 (vs Dec 2024) | Jul | +$248,167.62 |
| Feb | −$103,980.95 | Aug | −$226,443.23 |
| Mar | +$273,471.49 | Sep | −$414,389.38 |
| Apr | +$188,721.89 | Oct | −$269,577.58 |
| May | +$338,496.72 | Nov | +$104,992.93 |
| Jun | +$153,363.83 | Dec | **+$741,849.65** |

End bar Dec 2025 = $1,526,538.22 (REF); net change over the year +$185,459.48. Largest rise December, largest fall September. A student who starts the waterfall at Jan 2025 (no Dec 2024 bar) shows the same 11 inner bars; accept.

**Bullet graph, 2025 store attainment** (computed `a25.groupby(StoreID).sum() / t25.groupby(StoreID).sum()`): no store reached 100%. Top: Salt Lake City 97.53%, Minneapolis 97.04%, San Diego 96.92%, WEB 96.54%, Asheville 96.52%. Bottom: **Portland ME (S038) 54.17%** (opened June 2025 but targeted for the full year: $100,981.11 vs $186,416), Boston 87.29%, Tampa 88.89%, Chicago 89.11%, St. Louis 89.42%. Attainment by Region 2025: Online 96.54 · West 93.65 · Central 93.10 · Mountain 92.69 · **East 89.10** (computed). By Category 2025: Apparel 94.90 · Hiking 94.58 · Water Sports 94.18 · Footwear 93.93 · Climbing 93.35 · Accessories 93.31 · Camping 92.85 (computed). 2026 monthly attainment ranges from 88.46% (Jan) to 98.18% (Apr) (computed); November and December 2026 have targets ($905,900 each) and no actuals, which the Year filter on Order Date must not hide: filter Targets by Target Date instead.

**Calendar heat map, 2025** (computed `s[Year==2025].groupby(OrderDate).sum()`): 365 cells; darkest **Sunday 7 December 2025 $91,067.30**; lightest 25 February $5,775.02. Weekend days average $39,259 (Sat) and $39,812 (Sun) against $28,744–$29,928 on weekdays, so every weekend column reads darker; the late-November/December block is the visible peak. Build: Columns `WEEKDAY(Order Date)` discrete, Rows `MONTH(Order Date)` and `WEEK(Order Date)` discrete, Marks square, Color SUM(Line Total), Label `DAY(Order Date)`.

**Bump chart**: see T3a. **Pareto**: see T4. **KPI tiles**: see 2.2.

### 2.6 Map, forecast, cluster

**Map (two layers).** Layer 1: filled map, State (geographic role State/Province), Color SUM(Line Total), filter Channel = Store. 27 states (computed `s[StoreID!='WEB'].State.nunique()`). Top: **CA $3,095,628.83**, CO $2,318,657.84, PA $1,561,465.17, NC $1,559,552.21, AZ $1,538,535.43 (computed). Layer 2 (drag Longitude onto the **Add a Marks Layer** drop zone): circles at Latitude/Longitude from Stores, Detail Store Name, Size SUM(Line Total), Color Store Target Attainment (diverging, centre 1.0 or 0.9393). Caption: "Online $21,886,208.83 (43.2%) has no geography." Optional third layer: `BUFFER(MAKEPOINT([Latitude],[Longitude]), 50, 'km')`. If students colour States by 2025-vs-2024 YoY: OH −16.99%, IL −8.31%, WA −7.61% at the bottom; FL +48.32% and VT +53.09% at the top because Tampa and Burlington opened mid-2024; ME is null in 2024 (computed).

**Forecast.** Sheet: continuous MONTH(Order Date) on Columns, SUM(Line Total) on Rows, **Analytics → Forecast**, options: forecast length **Exactly 6 months**, ignore last 0 months (October 2026 is complete), model Automatic (Describe Forecast should report *Multiplicative Trend, Multiplicative Season* or *Additive Trend, Multiplicative Season* with a 12-month season), prediction intervals 95%. We cannot run Tableau's Holt-Winters here; the reference is the naive seasonal estimate "same month last year × 1.12" (the generator's growth rate, M09 `stats_check.py` Part A), which had a 5.8% MAPE on 2026 Jan–Oct:

| Month | Reference | Month | Reference |
|---|---|---|---|
| Nov 2026 | $878,851.20 | Feb 2027 | $590,570.87 |
| Dec 2026 | **$1,709,722.81** | Mar 2027 | $883,182.81 |
| Jan 2027 | $574,939.55 | Apr 2027 | $1,052,335.01 |

Six-month total ≈ **$5.69M**. Accept a Tableau point forecast for December 2026 anywhere in $1.5M–$1.9M and a six-month total in $5.0M–$6.3M; the shape (December peak, January–February trough) must be present. A forecast without seasonality gives a flat line near $1.1M and fails E1 Developing.

**Cluster.** Sheet: Store Name on Detail (filter Channel = Store, WEB excluded because it is 27× any store), SUM(Line Total) on Columns, SUM(Quantity) on Rows, AOV (`SUM([Line Total]) / COUNTD([Order ID])`) on Detail; **Analytics → Cluster**, variables the three measures, **k = 3**. Reference k-means on standardised variables (M09 `stats_check.py` Part C, best of 50 restarts): Cluster A, 25 stores, mean revenue $778,435 (Grand Rapids, Colorado Springs, Bozeman, Boston, …); Cluster B, 11 stores, mean $744,723, slightly lower AOV (Portland OR, Bend, San Francisco, San Diego, Tucson, Boulder, Jackson, Austin, St. Louis, New York, Richmond); Cluster C, **3 stores, mean $358,059: Burlington, Portland ME, Tampa**. Tableau's k-means may swap a few stores between A and B; the three new stores forming their own cluster is the stable result to grade. Drag the Clusters pill to the Data pane → group *Store Cluster*; rename members *Established – higher AOV*, *Established – lower AOV*, *New stores (2024–25)*.

## Part 3: Dashboards and story

All five dashboards fixed 1400 × 900, built with layout containers, title with the selected year inserted where relevant, navigation buttons across the top, ≤ 3 quick filters each. Hidden feeder sheets are prefixed with the dashboard number (*1 KPI Revenue*, *2 Bullet*, …).

### 3.1 Executive (Dana)

| Sheet | Build | Expected |
|---|---|---|
| 1 KPI Revenue / Margin / Orders / Online | Text marks: value, arrow (Color: Arrow Colour, green/grey not red/green alone), change % | $10.8M ▲ +13.2%; 46.1% ▲; 21,946 ▲ +13.9%; 49.0% ▲ |
| 1 Trend | Columns MONTH(Order Date) continuous; Rows [Trend Measure]; title "Monthly <Trend Measure>" | Switches on KPI click |
| 1 Rolling 12M | Columns MONTH; Rows T1; INDEX() > 11 filter; label last point `IF LAST() = 0 THEN …` | Oct 2026 $13,068,366.99 |
| 1 Forecast | As 2.6; Color Forecast Indicator (Actual/Estimate) | Dec 2026 peak with bands |
| 1 Record Months | Columns MONTH; Rows SUM(Line Total); Color/Shape: Record flag | 13 records, last Jul 2026 |

Actions: **Set trend measure** (Change Parameter; source the four KPI sheets, target parameter *Trend Measure*, field a per-tile calculated string field *Tile Name*, run on Select; clearing keeps the current value). **Go to Sales vs target** navigation button. Year filter deliberately absent here: the tiles are YTD by definition.

### 3.2 Sales vs target (Marcus, Lena)

| Sheet | Build | Expected |
|---|---|---|
| 2 Attainment by Year | Columns YEAR(Target Date); Rows [Store Target Attainment]; reference line 100%; a second row for Fiscal Year | 86.97 · 88.85 · 91.36 · 93.93 · 81.17 (2026 incl. Nov–Dec targets, REF) ; FY2026 93.71 |
| 2 Attainment by Region / by Category | Rows Region (or Category); filter YEAR(Target Date) = [Selected Year]; bar with 100% line | 2025: Online 96.5 … East 89.1 |
| 2 Bullet | Rows Store Name sorted; Columns SUM(Line Total); **Analytics → Bullet graph** uses SUM(Target Revenue) as the reference line with 60%/80% distribution bands; filter Selected Year | Portland ME shortest bar vs target |
| 2 Waterfall | Columns MONTH(Order Date) discrete (filter 2025 plus Dec 2024); Rows RUNNING_SUM(SUM(Line Total)); Marks Gantt Bar; Size = −[Monthly Change]; Color sign | Dec +$741,849.65 tallest green |
| 2 Map | Two layers as 2.6 | CA darkest |
| 2 Category Brush | Rows Category; Columns SUM(Line Total) (grey, full) and SUM(IF [Selected Regions] THEN [Line Total] END) (coloured, overlaid) | West + Mountain selected: coloured total $13,875,787.39; Water Sports 39.0% within |

Actions: **Add region to selection** (Change Set Values; source 2 Map store layer or Region bar, target set *Selected Regions* on Region, run on Select, *Add values to set*; clearing: *Keep set values*). **Highlight region** (hover). Set *Selected Regions* created on Region with all members in by default.

### 3.3 Products & returns (Lena, Dana)

| Sheet | Build | Expected |
|---|---|---|
| 3 Pareto | T4; bars SUM(Line Total) per product + line Running Share dual axis; reference line 0.8 | 172 products at 80% |
| 3 Bump | Columns YEAR; Rows T3a (axis reversed); Color Category; line + circle dual axis | Apparel 4→6, Hiking 6→4 in 2026 |
| 3 Return Rate & Refund % | Rows Category; Columns L11 and SUM(Refund Amount)/SUM(Line Total) side by side | Footwear 15.49% / 13.73%; Apparel 13.65% / 12.08% |
| 3 Reasons | Rows Reason sorted; Columns COUNT(Return ID) | Wrong size 4,499 (34.8%) · Changed mind 2,589 · Defective 2,587 · Not as described 1,529 · Arrived late 1,066 · Duplicate order 667 (computed) |
| 3 Top Product per Subcategory | Rows Subcategory; Columns SUM(Line Total); filter Is Top Product = True | 35 bars; Expedition Paddle 330 first |
| 3 Subcategory Chart / 3 Subcategory Table | Same fields; two containers | Toggle |

Dynamic zone visibility: **Products View** parameter; two Boolean fields `[Products View] = "Chart"` and `[Products View] = "Table"`; select each container → Layout pane → **Control visibility using value** → the matching field. Filter action **Filter to category** from 3 Bump to the rest of the dashboard.

### 3.4 Inventory (Marcus)

| Sheet | Build | Expected |
|---|---|---|
| 4 Units Now | Text: L9 Units On Hand (latest); subtitle Latest Snapshot | 134,219 at 2026-10-31 |
| 4 Units by Month-end | Columns MONTH(Snapshot Date); Rows SUM(Units On Hand) (correct here: one snapshot per month) | Peak Jun 2026 236,141; trough Dec 2025 100,816; all-time max Jun 2024 236,216, min Dec 2024 100,080 (computed) |
| 4 By Category / By Region (latest) | Rows Category; Columns L9 | Apparel 20,749 · Hiking 20,640 · Footwear 19,421 · Accessories 19,121 · Camping 18,254 · Climbing 18,112 · Water Sports 17,922; Online 56,838 · East 25,585 · West 23,813 · Central 15,990 · Mountain 11,993 (computed) |
| 4 Below Reorder | Rows Store Name, Product Name; filter Snapshot Date = latest and `[Units On Hand] < [Reorder Point]` | **69** of 2,540 pairs (2.72%); 42 at zero stock; Apparel 16, Camping 14 most; S001, S020, S026, S030 have 5 each (computed) |
| 4 WEB Share | L9 for WEB ÷ L9 | 42.3% |
| 4 Store Cluster | Rows Store Cluster group, Store Name; Columns L9 and SUM(Line Total) | New-store cluster holds the least stock |

Caption: "Months of cover at October 2026 sales: 134,219 ÷ 3,963 units sold in October = 33.9 months (October is a seasonal low; June 2026 sold 5,482 units, 1.4× October's 3,963)". Quick filter: Snapshot Date (single value, default latest) applied to the by-category sheets only.

### 3.5 Customers (Priya)

| Sheet | Build | Expected |
|---|---|---|
| 5 Cohorts | Columns Cohort Year; Rows COUNTD(Customer ID) | 11,410 · 5,288 · 2,853 · 1,892 · 1,283 |
| 5 New vs Returning | Columns YEAR(Order Date); Rows SUM(Line Total); Color Customer Status; label New share | 8.9% new in 2026 |
| 5 Repeat / Basket tiles | Text: Repeat Purchase Rate; lines per order; units per order | 92.2% · 1.56 · 1.93 |
| 5 CLV Bands | Rows CLV Band; Columns COUNTD(Customer ID) and SUM(Line Total); High Value colour from CLV Threshold | $2k–5k 9,510 / $29.6M |
| 5 Ever Returned | Text: Share Who Ever Returned | 41.7% (9,483) |
| 5 Calendar 2025 | As 2.5 | 7 Dec darkest |
| 5 Moving Average | Columns MONTH; Rows SUM(Line Total) + T5 dual axis synchronised | Oct 2026 MA $1,138,876.64 |

Actions: **Filter to cohort** (5 Cohorts → New vs Returning, CLV Bands). CLV Threshold parameter control shown.

### 3.6 Story: Meridian in six points

Caption boxes, one per memo finding (Part 6), in the order Executive → Sales vs target → Products & returns → Inventory → Customers → Forecast sheet.

## Part 4: RLS test matrix

Data source filter (Data Source page → **Filters: Add** → the calculated field *RLS Filter*, keep True), the Module 11 design and names:

```text
// RLS Filter  (folder Security)
[Email] = USERNAME()
AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")
```

Because the security table is cross-joined inside the Stores logical table (Part 1), the filter leaves exactly one security row per visible store, and Sales, Returns, Targets, Inventory and Employees are all restricted through their own relationship to Stores. Test on Tableau Cloud: sign in (**Server → Sign In**), then the status bar's **Filter as User** (available once the users exist on the site, or after publishing, in the browser via the *Filter as User* control for site admins). Students without site users may add the seven emails as unlicensed-free Viewer accounts on the dev site, or demonstrate with a *Test User* parameter substituted for USERNAME() and say so.

| Filter as User | Entitled Region | SUM(Line Total), all years | 2025 revenue | 2025 target | Orders |
|---|---|---|---|---|---|
| catherine.king@meridianoutfitters.example | West | **$9,223,765.26** | $1,985,814.16 | $2,120,542 | 19,901 |
| kari.anderson@meridianoutfitters.example | Mountain | **$4,652,022.13** | $1,003,211.81 | $1,082,348 | 9,829 |
| stacie.ross@meridianoutfitters.example | Central | **$6,130,369.16** | $1,329,703.38 | $1,428,293 | 13,117 |
| luis.brown@meridianoutfitters.example | East | **$8,720,854.58** | $2,103,619.50 | $2,360,968 | 18,686 |
| benjamin.garcia@meridianoutfitters.example | Online | **$21,886,208.83** | $5,393,310.76 | $5,586,732 | 47,162 |
| marcus.oyelaran@meridianoutfitters.example | All | **$50,613,219.96** | $11,815,659.61 | $12,578,883 | 108,695 |
| dana.whitfield@meridianoutfitters.example | All | **$50,613,219.96** | $11,815,659.61 | $12,578,883 | 108,695 |
| any other user | (no row) | blank | blank | blank | 0 |

Revenue and orders by region are REF; 2025 revenue by region is REF appendix; 2025 targets by region are computed (`t25.merge(stores).groupby('Region').TargetRevenue.sum()`). The last row is the important one: a user not in the entitlement table sees nothing, which is the secure default. A region manager must also see only their stores on the map (12 West, 6 Mountain, 8 Central, 13 East, REF appendix) and only their employees (West 67, Mountain 44, Central 41, East 92, Online 9; computed from `employees.csv`; the two *All* rows are Dana and Marcus).

Why not a worksheet or dashboard filter: a Viewer with web-edit or download rights can remove it; a data source filter travels with the data source and is applied before any sheet. Why not a user filter (manual sets): it is per-workbook and silently breaks when a manager changes. On a published data source the filter is enforced for every workbook that connects.

## Part 5: Performance checks

Budget (deck slide "Performance budget"): *Executive* under 5 s on Cloud; no sheet over 5,000 marks; ≤ 3 quick filters per dashboard; extract; fixed size.

| Check | How | Pass condition |
|---|---|---|
| Workbook Optimizer | **Server → Publish Workbook → Run Optimizer** (or **File → Publish…** in web authoring) | 0 *Take action*. Typical *Needs review* items to justify: "Dashboard has 8 sheets" (Inventory: 7 sheets, one of them a 1-mark text tile); "Uses LOD calculations" (expected, extract); "Non-materialised calculations" (fixed by **Data → Extract → Compute Calculations Now**) |
| Performance Recorder | **Help → Settings and Performance → Start Performance Recording**, open *Executive*, stop | Longest query < 2 s. Before/after note: the common 10+ s culprit is the calendar sheet built with Order Date (day) on Detail across all years (1,765 marks) plus a Year quick filter with Only Relevant Values; fixing it to 2025 and removing Only Relevant Values brought a reference build from ~11 s to ~3 s. Report what you measured, not these numbers |
| Marks count | status bar on each sheet | Calendar 365; Pareto 343; Bullet 40; Map 27 + 39; Cohorts 5; nothing near 5,000 |
| Extract | Data Source page | Extract; **Hide All Unused Fields** before creating; aggregate extract not used because the LODs need order-line grain (say so in the document) |
| Filters | Dashboard pane | ≤ 3 quick filters; Selected Year is a parameter, not a filter, so one query not two |
| Calculations | Data pane | No string-building LODs; Arrow fields are aggregate text, cheap; COUNTD only where needed (Orders tile, repeat rate) |

## Part 6: The six findings (the memo)

Reference wording; the student's memo needs the substance and a correct number.

1. **Executive: growth is intact.** January–October 2026 revenue is **$10,757,140.20**, **13.18%** ahead of the same months of 2025 ($9,504,432.82); the rolling 12 months to October total **$13,068,366.99**, up 13.21% on the prior 12 months. July 2026 was the best month Meridian has ever had, **$1,667,118.48**, the 13th record month in the series. Margin is steady at 46.11%. Orders are up 13.9% and average order value rose from $463.63 to $490.16, so growth is coming from both more orders and bigger orders.
2. **Sales vs target: 94% is the ceiling.** Attainment was **93.93%** in 2025 and is **94.03%** for January–October 2026 (FY2026: 93.71%). Not one of the 40 stores reached its 2025 target; the best, Salt Lake City, hit 97.53%, Online 96.54%. East is the weakest region at **89.10%**, pulled down by Boston (87.29%) and the two new East stores, Tampa (88.89%) and Portland ME (**54.17%**, targeted for a full year but open only from June). Either targets are set 6% too high across the board, or the plan should state which stores are expected to miss.
3. **Products & returns: footwear and apparel come back.** **12,937** items were returned for **$2,828,135.51** in refunds, **7.63%** of order lines and 5.6% of revenue. Footwear (**15.49%** of lines) and Apparel (13.65%) return at four to five times the rate of Climbing (3.01%) and Water Sports (3.83%); Winter Boots are worst at 16.45%. "Wrong size" is the reason for **4,499** returns (34.8%), so a size guide is the single cheapest fix. The rate is improving: 7.78% of 2022 lines against 7.12% of 2026 lines. On the sales side, **172 of 343 products** make 80% of revenue and 69 make half; in 2026 Apparel slipped from the 4th to the 6th category by revenue while Hiking rose from 6th to 4th.
4. **Inventory: 134,219 units, and the right number is the last one.** Stock at 31 October 2026 is **134,219 units**, 42.3% of it in the web warehouse; the naive SUM across snapshots reports 9,892,629 and is meaningless. Stock swings seasonally between about 100,000 units in December and 236,000 in June ahead of the Water Sports peak. Only **69** of 2,540 store-product pairs (2.72%) are below their reorder point and 42 are at zero, concentrated in Apparel (16) and Camping (14); four stores (Seattle, Dallas, Columbus, Pittsburgh) hold five each.
5. **Customers: the base is loyal and ageing.** **92.2%** of the 22,726 buyers have ordered at least twice, averaging 4.78 orders. New customers brought 40.6% of revenue in 2023 but only **8.9%** in 2026 (1,283 acquired so far this year against 1,892 in 2025 and 11,410 in 2022); the 2022 cohort alone still produced $6,007,868.57, half of 2025 revenue. The typical order has 1.56 lines and 1.93 units; 12,367 orders over $1,000 are 11.4% of orders and 39.1% of revenue. 9,510 customers in the $2k–5k lifetime band generate $29.6M (58.5% of all revenue); 1,363 customers above $5k generate $8.4M. 41.7% of buyers have returned at least one item.
6. **Forecast: plan for a $1.7M December.** The seasonal model projects roughly **$5.7M** for November 2026–April 2027, with December 2026 near **$1.7M** (quote the workbook's 95% interval beside it; it will be several hundred thousand dollars wide) and a January–February trough around $0.6M a month. Treat it as a model, not a plan: the naive "last year × 1.12" rule had a 5.8% error on 2026 so far, and the forecast ignores the two 2026 openings' ramp.

Caveats: 2026 is January–October; the forecast is a statistical projection with the interval shown; all figures are from Meridian's synthetic training dataset.

Acceptable substitutes for one finding: online share 49.00% in 2026 versus 36.04% in 2022 (REF); weekends are 28.6% of days and 35.3% of revenue (REF appendix); best day of 2025 was Sunday 7 December at $91,067.30 (computed); online return rate 7.60% versus store 7.65% (computed), so the channel is not the problem Priya feared.

## Part 7: The 20-minute grading walkthrough

Open `Meridian-L2-Capstone.twbx` in Tableau Desktop signed in to the dev site. Keep `rubric.md` open. Times are cumulative.

**0:00–3:00 Data model (A1–A4).** Data Source tab: ten logical tables; open each noodle: Returns → Products / Stores / Customers / Dates (a second base table, no noodle to Sales), Targets → Stores / Dates / Category, Inventory → three dims, Employees → Stores. Double-click Stores: the security cross join is there. Open *00 Totals* (unhide if needed): five numbers match Part 1. Drop Subcategory beside SUM(Target Revenue): asterisk appears (ask why). Data pane: folders, hidden fields, extract. Score A.

**3:00–7:00 LODs (B1–B6).** Expand *LOD*; count. Edit L4, L5, L7, L8 and read them. New sheet: Cohort Year on Columns, COUNTD(Customer ID): 1,892 under 2025. Repeat Purchase Rate on Text: 92.2%. Is Top Product = True filter, Subcategory on Rows, Product Name on Detail: 35 rows, Kayaks → Expedition Kayak 960. Share Who Ever Returned: 41.7%. Ask one "why FIXED and not a table calc" question (B6). Score B.

**7:00–11:00 Table calcs and charts (C1–C5).** Open the Rolling 12M, Pareto and Bump feeder sheets; hover each Δ pill: addressing named; Pareto nested pieces both on Product. Last point Rolling 12M $13,068,366.99; Running Share crosses 0.8 at product 172; bump shows Apparel 6 and Hiking 4 in 2026. Open the waterfall: Dec 2025 tallest positive. Bullet: Portland ME shortest. Calendar: 365 squares, 7 Dec darkest. KPI tiles: +13.18% ▲ (if −8.96% ▼, C3 loses two points and the memo is checked for the same error). Filter the Bump to 2024–2026: ranks re-partition (C2). Map: two layers in the Marks card. Score C.

**11:00–14:00 Interactivity and design (D1–D4).** **Dashboard → Actions** on each dashboard: names, kinds. On *Sales vs target* click West then Mountain on the map: Category Brush coloured segments grow to $13,875,787.39 total, grey bars unchanged. On *Executive* click the Margin % tile: trend switches. On *Products & returns* flip *Products View*: table replaces chart, no blank zone. Tabs: five dashboards in order, story with six captions. Palette, formats, titles, tooltips, ≤ 3 quick filters. Score D.

**14:00–16:00 Analytics (E1–E3).** Forecast sheet: right-click the forecast → **Describe Forecast**: seasonal model, 12-month season, 6 months; December 2026 point between $1.5M and $1.9M with bands shown. Cluster sheet: **Describe Clusters** (k = 3, three measures); *Store Cluster* group exists and the new stores sit together; used on *Inventory*. Reference lines present and labelled. Memo forecast sentence mentions uncertainty. Score E.

**16:00–18:30 Security and performance (F1–F3).** Data Source page → Filters: *RLS Filter* present; read it. Status bar **Filter as User** → kari.anderson: *00 Totals* shows $4,652,022.13; dana.whitfield: $50,613,219.96; a user not in the table: blank. Open the Optimizer result or note; Performance Recorder note with before/after. Marks counts on the three biggest sheets. Score F.

**18:30–20:00 Publishing, memo, documentation (G1–G4).** Browser: project, tabs, RLS as Kari. **Watch → Subscriptions** shows Dana weekly Monday; **Watch → Alerts** shows the attainment or revenue alert. Memo: six numbered findings, each ticked against Part 6; caveats; one page. `Data-source.md`: one page, RLS and two limitations present. Packaged workbook opened without a prompt. Score G.

Total the seven areas; one sentence of feedback per area; name the single change worth the most points. Return the self-check with the grader's level beside the student's.

### Common grading judgement calls

| Situation | Decision |
|---|---|
| Attainment built as AVG of a row-level ratio; 2025 shows 93.6% | A3 Developing (2): wrong grain even though close. Show the Online row: must be 96.54% |
| Inventory tile uses `SUM` with a Snapshot Date filter set to the latest month | A3 Proficient: correct number, but ask what happens when the filter is removed; L9 earns Exemplary |
| KPI arrows compare 2026 Jan–Oct with full-year 2025 (▼ −8.96%) | C3 6 and G2 checked: if the memo says 2026 is down, G2 Developing |
| Pareto reports 171 products | Full marks if the student says Product Name has duplicates; otherwise ask |
| Repeat rate 92.2% but computed as COUNT not COUNTD in numerator | B2 Proficient (5): number happens to match; explain why it would not in a filtered view |
| Set action configured as *Assign values to set* so a second click replaces the first | D1 Proficient (3); the brief said "add to a selection" |
| RLS filter is `[Email] = USERNAME()` only; Dana sees one region or nothing | F1 Developing (2): "All" rows not handled |
| RLS tested with a parameter because the dev site has no users | F1 Proficient (4) with the matrix filled; Exemplary needs Filter as User |
| Forecast on YEAR axis, 2 years ahead | E1 Developing (2): seasonality lost; ask them to rebuild on months |
| WEB left in the cluster | E2 Proficient (2): WEB becomes a cluster of one and compresses the rest |
| Six dashboards | D3 Proficient (2) and D4 unaffected if none is crowded; remind them the brief said five |
| Memo has seven insights | G2 full marks if all correct; Dana asked for six |
