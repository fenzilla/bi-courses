# Capstone solution walkthrough: Meridian Sales Performance dashboard

**Course:** Tableau · Level 1 · Module 12 (capstone)
**Audience:** instructors and graders; students only after submission
**Reference file:** `Meridian-L1-Capstone.twbx` as described below (one good answer, not the only one)

This document has five parts: (1) the data source as it should look, (2) every calculated field and parameter with its formula and expected value, (3) the three dashboards and the story, sheet by sheet, (4) the five findings the memo should contain, (5) a 15-minute grading walkthrough mapped to `rubric.md`.

All numbers come from `shared-data/REFERENCE_NUMBERS.md` or were computed with the method stated, using pandas on `shared-data/data/L1-core/sales_all.csv` joined to `stores.csv`, `products.csv` and `customers.csv` on StoreID / ProductID / CustomerID. Revenue = SUM(LineTotal); Cost = SUM(LineCost). Where a value is marked *computed*, the pandas expression is given so it can be reproduced. We cannot run Tableau here; field names are the Module 2 spaced names (`Line Total`, `Order Date`, `Store ID`, …); pandas expressions use the raw CSV headers.

---

## Part 1: The data source

Unchanged from Module 11. The Data Source page shows one data source, **Meridian Sales**, extract:

| Logical table | Rows | Notes |
|---|---|---|
| Sales | 169,502 | Wildcard union of `sales_monthly/sales_*.csv` (58 files). `Path` and `Table Name` hidden. |
| Products | 343 | Related on Product ID = Product ID |
| Stores | 40 | Related on Store ID = Store ID; 39 physical + WEB |
| Customers | 24,000 | Related on Customer ID = Customer ID |
| Dates | 1,826 | Related on Order Date = Date; used for Fiscal Year and Month Name |

All four relationships: Performance Options **Many to One** (Sales is the many side), referential integrity "Some records match". Data pane: folder *Calculations* (Module 7) plus the *Geography* and *Product attributes* folders from Module 3; hierarchies **Product** (Category > Subcategory > Product Name) and **Location** (Region > State > City); group **Brand Type** with members *House* (Meridian) and *Partner* (the other seven brands); geographic roles on City, State, Latitude, Longitude.

Quick check: a text table of SUM(Line Total) with no filters reads **$50,613,219.96**; with YEAR(Order Date) on Rows, 2025 = **$11,815,659.61**.

## Part 2: Calculated fields and parameters

Type each into **Analysis → Create Calculated Field**. Names are the field names; the formula follows.

### 2.1 Parameters

| Parameter | Data type | Allowable values | Current value |
|---|---|---|---|
| Top N | Integer | Range 5–25, step 5 (Module 6) | 10 |
| Select Measure | String | List: Revenue, Units, Gross Margin | Revenue |
| Margin Target | Float | Range 0.40–0.50, step 0.005, display as percentage | 0.46 (optional third parameter) |

### 2.2 Level 1 fields carried forward (Modules 5–8)

```text
// Gross Margin  (M5) — aggregate
SUM([Line Total]) - SUM([Line Cost])

// Margin %  (M5/M7) — aggregate; default format Percentage, 2 dp
[Gross Margin] / SUM([Line Total])

// Order Lead Time (days)  (M7) — row level
DATEDIFF('day', [Order Date], [Ship Date])

// Is Online  (M7) — row level, boolean
[Store ID] = "WEB"

// Discount Amount  (M7) — row level
[Quantity] * [Unit Price] * [Discount]

// Price Band  (M7)
IF [Unit Price] < 50 THEN "Under $50"
ELSEIF [Unit Price] < 150 THEN "$50–150"
ELSEIF [Unit Price] < 500 THEN "$150–500"
ELSE "$500+"
END

// Season  (M7)
CASE DATEPART('month', [Order Date])
    WHEN 12 THEN "Winter" WHEN 1 THEN "Winter" WHEN 2 THEN "Winter"
    WHEN 3 THEN "Spring"  WHEN 4 THEN "Spring" WHEN 5 THEN "Spring"
    WHEN 6 THEN "Summer"  WHEN 7 THEN "Summer" WHEN 8 THEN "Summer"
    WHEN 9 THEN "Fall"    WHEN 10 THEN "Fall"  WHEN 11 THEN "Fall"
END

// Average Order Value  (M7) — aggregate
SUM([Line Total]) / COUNTD([Order ID])

// Order Year Label  (M7) — fiscal year starting 1 October
"FY" + STR(
    IF DATEPART('month', [Order Date]) >= 10
    THEN YEAR([Order Date]) + 1
    ELSE YEAR([Order Date])
    END
)

// Selected Measure  (M6) — driven by the Select Measure parameter
CASE [Select Measure]
  WHEN "Revenue" THEN SUM([Line Total])
  WHEN "Units"   THEN SUM([Quantity])
  ELSE [Gross Margin]
END
```

| Field | Expected, no filters | Source |
|---|---|---|
| Gross Margin | $23,292,778.06 | REFERENCE_NUMBERS grand totals |
| Margin % | 46.02% | same |
| Order Lead Time (days), AVG, WEB only | 2.29 days | same ("Average WEB ship lag") |
| Is Online = True, SUM(Line Total) | $21,886,208.83 | same (Online region) |
| Discount Amount, SUM | $3,982,066.65 | computed: `(Quantity*UnitPrice*Discount).sum()`, the row-level formula students write (Module 7). Gross − net (Σ Quantity×UnitPrice − Σ LineTotal) gives $3,982,188.11, which is $121.46 more because each LineTotal is rounded to cents in the source file; a student who quotes that figure should be able to explain the gap, but the answer key value is $3,982,066.65 |
| Average Order Value | $465.64 | REFERENCE_NUMBERS |
| Order Year Label = FY2026 | $12,961,664.15 | same (FY2026 checkpoint) |
| Selected Measure, Revenue | $50,613,219.96 | same |

### 2.3 Table calculations carried forward (Module 8)

These are the three-plus table calculations the rubric requires. Each is listed with the view it lives in and the Compute Using setting that makes it right.

```text
// Running Total (sheet "Running Total") — on the monthly trend (continuous MONTH(Order Date) on Columns)
RUNNING_SUM(SUM([Line Total]))
// Compute Using: Table (across). Last point Oct 2026 = $50,613,219.96.
// With YEAR(Order Date) on Color: Compute Using → Specific Dimensions →
// Month of Order Date only, so it restarts each January.

// Percent Difference (sheet "YoY Growth") — Month × Year text table or line, years side by side
(ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
  / ABS(LOOKUP(ZN(SUM([Line Total])), -1))
// Compute Using: Table (down) with Year on Rows and Month on Columns,
// or Specific Dimensions → Year of Order Date. 2025 vs 2024 = 12.90%.

// Percent of Total (sheet "% of Total by Year") — Category × Year highlight table
SUM([Line Total]) / TOTAL(SUM([Line Total]))
// Compute Using: Table (down) with Category on Rows and Year on Columns
// (Specific Dimensions → Category). Each year column sums to 100%.
// Water Sports = 39.20% over all years; 39.23% in 2025.

// Rank (sheet "Store Rank in Region") — Region, Store Name on Rows
RANK(SUM([Line Total]))
// Compute Using: Specific Dimensions → Store Name only (Region partitions).
// Central: Meridian Grand Rapids $823,480.17 = 1. Online: WEB = 1 (partition of one).

// Moving Average (sheet "3-Month Moving Avg") — dual axis against monthly revenue
WINDOW_AVG(SUM([Line Total]), -2, 0)
// Compute Using: Table (across). First two months average fewer points;
// say so in the tooltip.
```

A fourth-or-later table calc that earns the Exemplary level in C2: the Pareto pair from Module 8 on Subcategory,

```text
// Cumulative share (secondary calc on % of total), sorted descending
RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))
// Compute Using: Table (down) on Subcategory sorted by SUM(Line Total) descending
```

and the filter that does not break a % of Total (Module 8): `LOOKUP(MIN([Category]), 0)` on the Filters shelf instead of `[Category]`, because table calculations run after dimension filters.

### 2.4 The new fields

The three the brief recommends, then four alternatives. All values computed with pandas as stated.

```text
// Online Revenue Share — aggregate; default format Percentage, 2 dp
SUM(IF [Store ID] = "WEB" THEN [Line Total] END) / SUM([Line Total])
```
Expected, no filters: **43.24%** = 21,886,208.83 / 50,613,219.96. By year (matches the "Revenue by channel and year" table in REFERENCE_NUMBERS): 2022 **36.04%** · 2023 **39.77%** · 2024 **43.37%** · 2025 **45.65%** · 2026 **49.00%**.

Why the IF inside the SUM: the numerator must count online revenue *inside* a view that is not filtered to online. `IF … THEN [Line Total] END` returns Null for store rows, and SUM ignores Nulls, so the numerator is online-only while the denominator keeps the view's own filters. `SUM(IIF([Is Online], [Line Total], 0))` is equivalent and also accepted. A student who instead filters the sheet to WEB gets 100% and has not written a share.

```text
// Revenue per Store — aggregate; default format Currency
SUM([Line Total]) / COUNTD([Store ID])
```
Expected, no filters: **$1,265,330.50** = 50,613,219.96 / 40 (all 40 stores including WEB have sales). With Channel = Store on Filters: **$736,590.03** = 28,727,011.13 / 39, where 28,727,011.13 = 50,613,219.96 − 21,886,208.83. By year, physical stores only (computed: `ph.groupby(Year).apply(lambda g: g.LineTotal.sum()/g.StoreID.nunique())`):

| Year | Physical stores with sales | Revenue per store |
|---|---|---|
| 2022 | 36 | $145,817.13 |
| 2023 | 36 | $156,722.10 |
| 2024 | 38 | $155,978.08 |
| 2025 | 39 | $164,675.61 |
| 2026 (Jan–Oct) | 39 | $140,668.79 |

The denominator counts stores *with sales in the current view*, which is why 2022 divides by 36 (S037–S039 had not opened). Students should be able to explain that. A version using a hard-coded `/ 40` gives the same unfiltered number but is wrong in every filtered view: Developing. (The "proper" fix, a store count that ignores the view's filters, is `{FIXED : COUNTD([Store ID])}`, an LOD expression: Level 2.)

```text
// Avg Units per Order — aggregate; default format Number, 2 dp
SUM([Quantity]) / COUNTD([Order ID])
```
Expected, no filters: **1.93** = 210,224 / 108,695 = 1.9341. Stable by year (1.93–1.94). Compare Lines per Order = 169,502 / 108,695 = 1.56: customers buy about 1.56 distinct products per order and about 1.93 units.

Alternatives (any three new fields of this difficulty satisfy B3):

```text
// House Brand Share
SUM(IF [Brand] = "Meridian" THEN [Line Total] END) / SUM([Line Total])
```
Expected: **31.59%** = 15,987,709.41 / 50,613,219.96 ("Revenue by brand" table). House-brand Margin % is **45.08%** vs **46.45%** for the partner brands (computed: margin by Brand; partner figure = (R − R_Meridian − C + C_Meridian)/(R − R_Meridian)), a reasonable sixth insight.

```text
// Revenue per Customer
SUM([Line Total]) / COUNTD([Customer ID])
```
Expected: **$2,227.11** = 50,613,219.96 / 22,726 (computed). Same COUNTD caveat as Revenue per Store.

```text
// Realized Unit Price
SUM([Line Total]) / SUM([Quantity])
```
Expected: **$240.76** = 50,613,219.96 / 210,224 (computed). Not the same as AVG([Unit Price]) = $259.42, which ignores quantity and discount; a student who writes that should name it "Average List Price".

```text
// Loyalty Tier Label — row level; customers.csv has a blank tier for "None"
IFNULL([Loyalty Tier], "No tier")
```
Expected shares of revenue (computed, `groupby(LoyaltyTier, dropna=False)`): No tier **44.92%** ($22,734,648.05) · Bronze **30.29%** · Silver **16.95%** · Gold **7.85%**. REFERENCE_NUMBERS lists only the three named tiers, so the blank-tier revenue is the difference from the grand total. Revenue per buying customer is almost identical across tiers ($2,213–$2,245), which is itself a finding: loyalty tier does not predict spend in this data.

```text
// Is New Store — row level; the three stores opened 2024–2025
[Store ID] IN ("S037", "S038", "S039")
// or, without hard-coding:  YEAR([Open Date]) >= 2024

// Store Revenue Share = 1 - [Online Revenue Share]   (trivial; Developing on its own)
```

New-store revenue by year (computed):

| Store | Opened | 2024 | 2025 | 2026 (Jan–Oct) |
|---|---|---|---|---|
| S037 Meridian Burlington | 2024-06-02 | $113,336.13 | $173,505.38 | $127,075.51 |
| S039 Meridian Tampa | 2024-07-19 | $78,595.44 | $197,521.51 | $141,616.71 |
| S038 Meridian Portland | 2025-06-19 | — | $100,981.11 | $141,545.08 |

**Not accepted (B5):** any formula containing `{FIXED`, `{INCLUDE` or `{EXCLUDE`. A student who writes `SUM([Line Total]) / {FIXED : COUNTD([Store ID])}` has the right instinct and the wrong level: mark B5 Developing and tell them it is the first thing Level 2 teaches.

## Part 3: The dashboards and the story

Workbook-level formatting (**Format → Workbook**): font Tableau Book 10 pt body, 14 pt titles; the Meridian palette from the Module 10 `Preferences.tps` assigned as the default colour for Category and Region (**Default Properties → Color**). Default number formats set on the fields (**Default Properties → Number Format**): Line Total currency `$#,##0`; Margin % and all shares Percentage 1 dp; counts Number with separators. All dashboards **Fixed size 1200 × 800**. A **Year** filter (YEAR(Order Date), multiple values list) is shown on every dashboard and applied to **All Using This Data Source**. Hidden sheets are hidden; the three dashboards and the story are the only visible tabs.

### Dashboard 1: Executive summary (phone layout required)

| Sheet | Rows / Columns | Marks | Notes |
|---|---|---|---|
| KPI Revenue | Text: SUM(Line Total) | Text; format `$#,##0.0,,"M"` → $50.6M | Title "Revenue" |
| KPI Margin % | Text: Margin % | Text | 46.0%; title "Margin %" |
| KPI Orders | Text: COUNTD(Order ID) | Text | 108,695 |
| KPI Online Share | Text: Online Revenue Share | Text | 43.2% |
| KPI Customers | Text: COUNTD(Customer ID) | Text | 22,726 (optional 5th tile) |
| Revenue Trend | Columns: MONTH(Order Date) continuous; Rows: SUM(Line Total) and WINDOW_AVG(SUM(Line Total), -2, 0) dual axis, synchronised | Line (revenue, thin) + line (3-month moving average, thick) | Title "Monthly revenue and 3-month moving average, Jan 2022 – Oct 2026 (2026 partial)" |
| Category Share | Rows: Category sorted desc; Columns: SUM(Line Total) | Bar; Label: % of Total (TOTAL table calc, Table down) | Water Sports 39.2% |
| Online vs Store by Year | Columns: YEAR(Order Date); Rows: SUM(Line Total); Color: Channel | Stacked bar; Label: Online Revenue Share on the online segment, or a second sheet "Online Share by Year" as a line | 36.0% → 49.0% |
| Year filter card | YEAR(Order Date) | — | Applied to all |

Layout: a vertical container; row 1 = horizontal container with the 4–5 KPI tiles (distribute evenly); row 2 = Revenue Trend full width; row 3 = horizontal container with Category Share and Online vs Store by Year. Dashboard title "Meridian Sales Performance — <Year>" using **Insert → Year of Order Date** (shows "All" when nothing is selected). Navigation buttons to the other two dashboards (**Objects → Navigation**) top right.

**Phone layout:** **Dashboard pane → Device Preview → Add Phone Layout**, set to Custom, default fit **Fit width**. Stack: title, KPI tiles two per row, Revenue Trend, Category Share; drop Online vs Store by Year from the phone layout (it is on the story). Check nothing is clipped in Device Preview.

### Dashboard 2: Products & brands (Viz in Tooltip here)

| Sheet | Rows / Columns | Marks | Notes |
|---|---|---|---|
| Category Revenue & Margin | Columns: Category sorted by SUM(Line Total) desc; Rows: SUM(Line Total) and Margin % dual axis (not synchronised: different units) | Bar (revenue, Category colour) + circle (Margin %); reference line on the Margin % axis at the *Margin Target* parameter | Margin % range: Camping 44.7% to Climbing 47.0% |
| Brand Share | Rows: Brand Type then Brand; Columns: SUM(Line Total) | Bar, Color: Brand Type; Label: % of Total (table calc, Table down) | House 31.6%; partner 68.4% |
| Top N Products | Rows: Product Name; Columns: Selected Measure | Bar; Filters: Product Name Top N by SUM(Line Total) using the *Top N* parameter; Region on Filters as **context** filter so Top N respects it | Default 10: Expedition Paddle 330 $803,626.14 first. Sort desc |
| Category × Year share | Rows: Category; Columns: YEAR(Order Date); Text and Color: % of Total (Table down) | Highlight table (square) | Each column 100%; Water Sports rising 37.8% (2022) → 42.8% (2026) |
| Subcategory Pareto (optional) | Columns: Subcategory sorted desc (or INDEX()); Rows: RUNNING_SUM(% of Total) | Line | Top 5 subcategories are all Water Sports |
| Monthly Trend by Category (hidden; tooltip only) | Columns: MONTH(Order Date); Rows: SUM(Line Total) | Line, small; fit entire view | Inserted in the Category Revenue & Margin tooltip: **Tooltip → Insert → Sheets → Monthly Trend by Category**, maxwidth 400, maxheight 200 |

Parameter controls *Top N* and *Select Measure* sit in a horizontal container above Top N Products. Actions: **Filter by Category** (source Category Revenue & Margin, on Select, targets the other sheets on this dashboard, clearing shows all values); **Highlight Brand group** (optional).

### Dashboard 3: Stores & customers

| Sheet | Rows / Columns | Marks | Notes |
|---|---|---|---|
| Store Map | Longitude on Columns, Latitude on Rows (the Stores table's own coordinates, Module 5); Detail: Store Name; Size: SUM(Line Total); Color: Region; Filters: Channel = Store | Circle; WEB excluded by the Channel filter (it carries Denver head-office placeholder coordinates) with a caption "Online: $21.9M, shown separately" | 39 marks |
| Store Rank in Region | Rows: Region, Store Name (sorted by SUM(Line Total) desc, nested); Columns: SUM(Line Total); Label: the Module 8 Rank table calc (Specific Dimensions → Store Name) | Bar, Color: Region | Grand Rapids 1 in Central; Colorado Springs 1 in Mountain; Boston 1 in East; Flagstaff 1 in West ($784,552.54); WEB 1 in Online |
| Revenue per Store by Year | Columns: YEAR(Order Date); Rows: Revenue per Store; Filters: Channel = Store | Bar with labels `$#,##0,"K"` | $146K → $165K → $141K (partial) |
| New Stores | Columns: YEAR(Order Date); Rows: SUM(Line Total); Color: Store Name; Filters: Is New Store = True | Line or side-by-side bar | Table in 2.4 |
| Revenue by Loyalty Tier | Rows: Loyalty Tier Label sorted desc; Columns: SUM(Line Total); Label: % of Total | Bar | No tier 44.9% |
| Revenue by Segment | Rows: Segment sorted desc; Columns: SUM(Line Total); Label: % of Total | Bar | Weekend Warrior 35.2% |
| KPI Customers | Text: COUNTD(Customer ID) | Text | 22,726 |

Actions: **Filter by Store** (source Store Map and Store Rank in Region, on Select, targets Revenue by Loyalty Tier, Revenue by Segment, KPI Customers; "Show all values" when cleared); **Highlight Region** (source Store Rank in Region, target Store Map, on Hover); **Open store page** URL action `https://www.meridianoutfitters.example/stores/<Store ID>` on Menu. Dana's "pick a year and everything follows" is the shared Year filter card.

### Story: Meridian in five points

Navigator style **Caption boxes**. One dashboard or sheet per point, each caption one sentence:

1. *Executive summary*, all years: "Meridian has sold $50.6M since 2022 at a 46.0% margin, and margin has held between 45.9% and 46.1% every year."
2. *Revenue Trend* sheet: "Revenue grows about 12% a year; 2026 is on pace to beat 2025 (Jan–Oct 2026 is 13.2% ahead of Jan–Oct 2025), the summer peak is the whole story."
3. *Online vs Store by Year*: "Online went from 36.0% of revenue in 2022 to 49.0% in 2026 and will pass stores in 2027 on this trend."
4. *Products & brands*: "Water Sports is 39.2% of revenue, more than the next three categories combined; the house brand is 31.6%."
5. *Stores & customers*: "Grand Rapids is the top physical store at $823K; the three new stores are ramping, and customers with no loyalty tier are 44.9% of revenue."

## Part 4: The five findings (the memo)

Reference wording. A student's memo needs the substance and a correct number, not these words.

1. **Size and health (Q1).** Meridian has recorded **$50,613,219.96** of revenue and **$23,292,778.06** of gross margin since January 2022, a **46.02%** margin. Margin is stable: 45.92% in 2022, 46.11% in 2026 (Jan–Oct), and every category sits between 44.7% (Camping) and 47.0% (Climbing). Online (45.96%) and stores (46.07%) earn essentially the same margin.
2. **Growth (Q2).** Revenue grew **14.13%** in 2023, **11.73%** in 2024 and **12.90%** in 2025, a compound **12.9%** a year from 2022 to 2025 (computed: (11,815,659.61 / 8,207,620.96)^(1/3) − 1). 2026 is **not** down: the year-to-date total of $10,757,140.20 covers Jan–Oct only and is **13.18%** ahead of Jan–Oct 2025 ($9,504,432.82, computed). The 12 months to October 2026 total $13,068,366.99, up 13.21% on the prior 12 months (computed: $11,543,712.01). June–August bring 37.8% of a year's revenue; December another 10.1% (computed, revenue share by calendar month, all years).
3. **What sells (Q3).** Water Sports is **39.20%** of all revenue ($19,838,886.94), more than Camping, Climbing and Apparel combined (36.0%), and its share is rising: 37.8% in 2022 to 42.8% in 2026 (computed). All ten top products are Water Sports; the top 10 together are 13.6% of revenue (computed). The house brand Meridian is **31.59%** of revenue at a slightly lower margin (45.08% vs 46.45%).
4. **Online (Q4).** Online revenue share rose every year: **36.04% → 39.77% → 43.37% → 45.65% → 49.00%** (2022–2026), about 3 points a year; **43.24%** over the whole period. On that slope it passes 50% during 2027, so Priya is right. Online orders are the same size as store orders ($464 vs $467 average order value, computed), so the shift is in order count, not basket.
5. **Stores and customers (Q5, Q6).** **Meridian Grand Rapids** (Central) is the top physical store at **$823,480.17**, with Colorado Springs and Bozeman within $12K; the Mountain region's 6 stores average the most per store ($775K vs East's $671K, computed). The three new stores are ramping: Burlington $113K (2024, 7 months) → $174K (2025); Tampa $79K → $198K; Portland (opened June 2025) $101K → $142K in Jan–Oct 2026. **22,726** of 24,000 customers have bought (94.7%), averaging **$2,227** each; **44.9%** of revenue comes from customers with no loyalty tier, and spend per customer barely differs by tier ($2,213–$2,245), so the loyalty programme is not yet changing behaviour.

Caveat line: "2026 covers January to October only; all figures are from Meridian's synthetic training dataset."

Acceptable substitutes for any one finding: weekend days are 28.6% of days but 35.3% of revenue (computed, OrderDate weekday ≥ 5); half of order lines carry a promo code and they are 47.1% of revenue (computed); Weekend Warriors are 35.2% of revenue; Accessories sell the most units (30,848) but the least revenue (5.54%).

## Part 5: The 15-minute grading walkthrough

Open `Meridian-L1-Capstone.twbx` in Tableau Desktop (or the Public URL). Keep `rubric.md` beside you. Times are cumulative.

**0:00–2:00 Data source (A1–A5).** Click the data source tab. One data source? Four noodles, Sales on the left? Open each relationship: keys and Many to One. Data pane: are `Path`, `Table Name`, raw keys hidden? Hierarchies *Product* and *Location* and the *Brand Type* group present? New sheet: SUM(Line Total) on Text → $50,613,219.96; add YEAR(Order Date) → 2025 = $11,815,659.61. Score A.

**2:00–5:00 Calculations (B1–B5).** Expand the *Calculations* folder and count. Right-click each field → **Edit** for the three new ones and read the formula: look for `COUNTD` in the per-store ratio and `IF … THEN … END` (or IIF) inside SUM for the share. In the Data pane search box type `{`: any hit is an LOD (B5). Drop Online Revenue Share, Revenue per Store and Avg Units per Order onto a blank sheet's Text: 43.24% · $1,265,330.50 · 1.93. Check both parameters show and change a sheet (B4). Score B.

**5:00–8:00 Charts and table calcs (C1–C5).** Open the sheets behind *Products & brands* and *Stores & customers*. Hover each pill with a Δ: read "computed along …". Store Rank in Region must say Store Name (Specific Dimensions); check Grand Rapids = 1 in Central. % of Total Table (down): click any year column, values sum to 100%. Running Total last point $50,613,219.96; YoY 2025 = 12.90%. Filter the Year card to 2025 and watch whether the percentages still sum to 100% (C3). Chart types versus questions (C1); 2026 flagged as partial (C4); Top N follows the parameter and the region context (C5). Score C.

**8:00–11:00 Dashboards (D1–D6).** Tabs: three dashboards in order, story present, nothing else visible. **Dashboard → Actions**: count, kinds, names. Test each: click a category on *Products & brands* (others filter; click again, they return); hover a region bar (map highlights); click a store (customer sheets filter); navigation button; parameter action if present. Hover a category bar: Viz in Tooltip appears. **Dashboard pane → Size**: Fixed 1200 × 800 on all three. **Device Preview** on *Executive summary*: Phone layout exists, nothing clipped. Year filter present on all three and applied to all. Score D.

**11:00–13:00 Design (E1–E5).** Same Category colours on every dashboard? One font? Revenue shows `$50.6M` or `$50,613,220`, never `50613219.96`? Margin % as 46.0%, not 0.46? Titles descriptive, tooltips in sentences? Any chart where colour is the only encoding and unlabelled? Anything on a dashboard a CEO would not use? Score E.

**13:00–15:00 Publishing and memo (F1–F4).** Open the URL in a browser: Public viz hidden (open the profile in a private window; it should not be listed) or correct Cloud project; tabs on; test the Year filter and one action online. Read the memo: five numbered insights, each with a figure; tick each against Part 4 or REFERENCE_NUMBERS; caveat line; one page. Check the `.twbx` opened without a file prompt (F2). Score F.

Total the six areas on the score sheet. Add one sentence of feedback per area; name the single change that would have earned the most points. Return the self-check with the grader's level written beside the student's.

### Common grading judgement calls

| Situation | Decision |
|---|---|
| Online Revenue Share built as a sheet filtered to WEB showing 100% | B3 Developing: not a share. Explain the IF-inside-SUM pattern. |
| Revenue per Store divides by a typed 40 | B3 Developing for that field; accept if a second new field is correct. |
| `{FIXED : COUNTD([Store ID])}` used | B5 Developing (1 of 2) even though the number is right; praise the instinct. |
| Rank computed Table (down) across all 40 stores but labelled "within region" | C2 Developing: the label promises a partition the calc does not have. |
| % of Total correct unfiltered, breaks to 100% per cell when filtered by Category | C3 Developing unless the student can explain the order of operations and the LOOKUP fix. |
| Four dashboards, all good | D1 Proficient (2), E5 unaffected if none is crowded; remind them the brief said three. |
| Tableau Public: viz visible on profile | F1 Proficient (2): published and works, hiding missed. |
| Memo has six insights | F3 full marks if all six are correct; note that Dana asked for five. |
| Memo says "2026 is down 9%" | F3 Developing: the number is real but the conclusion ignores the partial year the brief flagged. |
