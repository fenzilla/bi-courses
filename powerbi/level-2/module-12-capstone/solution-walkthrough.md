# Capstone solution walkthrough: Meridian Executive Analytics

**Course:** Power BI · Level 2 · Module 12 (capstone)
**Audience:** instructors and graders; students only after submission
**Reference file:** `Meridian-L2-Capstone.pbip` as described below (one good answer, not the only one)

Seven parts: (1) the model, (2) every required measure with DAX and expected values, (3) calculation group, visual calculations and parameters, (4) the five pages visual by visual, (5) security and the RLS test matrix, (6) performance and lifecycle checks, (7) the six findings, then (8) the 20-minute grading walkthrough mapped to `rubric.md`.

**Where the numbers come from.** Values marked *REF* are quoted from `shared-data/REFERENCE_NUMBERS.md` (grand totals, by-year, by-category, Level 2 facts, time-intelligence checkpoints, inventory, regional managers, and the appendix of author-computed values: AOV by year, January–October 2025, Discount Amount, promo-line share, 2025 revenue by region, Tampa 2025). Everything else is marked *computed* and was produced with pandas over `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv` and `shared-data/data/L2-analyst/returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`, joined on ProductID / StoreID / CustomerID / OrderLineID. Conventions: Revenue = SUM(LineTotal); Cost = SUM(LineCost); Refunds = SUM(RefundAmount) **by ReturnDate**; Net Revenue = Revenue − Refunds; Return Rate = returns ÷ order lines; a year filter on Returns uses ReturnDate (12,937 returns match 12,937 Sales lines exactly, but by *order* year refunds would be 2025 = $638,798.82 instead of $635,939.99, which is the usual reason a student's returns-by-year differs); a "to date" target is a target month on or before the last sales date (2026-10-31); inventory closing balance = the snapshot on the last date in the filter context that has inventory rows.

---

## Part 1: The model

### 1.1 Tables

| Table | Rows | Type | Notes |
|---|---|---|---|
| Sales | 169,502 | Fact, order line | `Was Returned` and `Discount Band` columns from Module 8 allowed (and `Category` from Module 3). Hidden: ProductID, StoreID, CustomerID. OrderID and OrderLineID visible (needed for DISTINCTCOUNT and the `Was Returned` LOOKUPVALUE); a student who took Module 9's Option 2 has no `Sales[OrderLineID]`, which is fine |
| Returns | 12,937 | Fact, return | Hidden: ProductID, StoreID, CustomerID, OrderLineID. Visible: Reason, Condition, ReturnQuantity, RefundAmount |
| Targets | 16,800 | Fact, store × category × month | 40 stores × 7 categories × 60 months (Jan 2022–Dec 2026). Hidden: StoreID, Category (the text key), Year, Month |
| Inventory | 147,320 | Fact, store × product × month-end | 58 snapshots × 2,540 store-product rows. Hidden: StoreID, ProductID |
| Products | 343 | Dimension | |
| Category | 7 | Dimension (bridge) | `Category = DISTINCT ( Products[Category] )` |
| Stores | 40 | Dimension | Region has 5 values incl. Online; RLS filter lives here |
| Customers | 24,000 | Dimension | |
| Employees | 255 | Dimension, parent-child | Dana and Marcus have blank StoreID and Region "All" |
| Dates | 1,826 | Dimension, **marked as date table** | CALENDAR 2022-01-01 → 2026-12-31; Year, Quarter, MonthNumber, MonthName (sorted), YearMonth, FiscalYear (Oct start: FY2026 = Oct 2025–Sep 2026), FiscalQuarter |
| Security Region Access | 7 | Security lookup, **hidden**, unrelated (Module 10) | Email, Region |
| `_Measures` | 0 | Measure home | |
| Time Calculations | 6 items | Calculation group (Module 7) | Current, PY, YoY %, YTD, Rolling 12M, FYTD |
| Measure Selector | 6 | Field parameter (Module 7, extended with Net Revenue) | hidden |
| Dimension Selector | 4 | Field parameter (Module 7) | hidden; optional |
| Region Selector | 5 | Disconnected TREATAS selector (Module 7) | hidden; optional |
| Discount Scenario | 31 | What-if parameter (Module 7) | 0.00–0.30 step 0.01 |

### 1.2 Relationships (diagram description)

Picture Dates at the top centre, the four facts in a row beneath it, and the other dimensions along the bottom. Every arrow points from the "one" side into a fact; nothing points back.

| From (many) | To (one) | Active | Note |
|---|---|---|---|
| Sales[OrderDate] | Dates[Date] | Yes | |
| Sales[ShipDate] | Dates[Date] | **No** | `USERELATIONSHIP` only |
| Sales[ProductID] | Products[ProductID] | Yes | |
| Sales[StoreID] | Stores[StoreID] | Yes | |
| Sales[CustomerID] | Customers[CustomerID] | Yes | |
| Returns[ReturnDate] | Dates[Date] | Yes | |
| Returns[ProductID] / [StoreID] / [CustomerID] | Products / Stores / Customers | Yes | Returns relates only to dimensions (Module 1); there is **no** Returns → Sales relationship. Module 8's `Sales[Was Returned]` matches on OrderLineID with LOOKUPVALUE instead |
| Targets[TargetDate] | Dates[Date] | Yes | First of month |
| Targets[StoreID] | Stores[StoreID] | Yes | |
| Targets[Category] | Category[Category] | Yes | |
| Products[Category] | Category[Category] | Yes | Products is the *many* side of this one |
| Inventory[SnapshotDate] | Dates[Date] | Yes | |
| Inventory[StoreID] / [ProductID] | Stores / Products | Yes | |
| Employees[StoreID] | Stores[StoreID] | Yes | |

Why Category: Targets is set per category, not per product, so it cannot relate to Products (a many-to-many). The Category table sits above both: a Category slicer filters Products (and so Sales, Returns, Inventory) and Targets at the same time, with single-direction relationships everywhere. A Products[Subcategory] slicer still cannot filter Targets, which is correct: there is no target at that grain.

Bidirectional count: **0**. Model check: unfiltered cards read Total Revenue **$50,613,219.96**, Return Count **12,937**, Target Revenue **$57,267,737.00**, Units On Hand **134,219**.

## Part 2: The measures

All in `_Measures`. Formats in the table after each group.

### 2.1 Base (Level 1 carry-over)

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Customer Count = DISTINCTCOUNT ( Sales[CustomerID] )
```

| Measure | Format | Unfiltered | Source |
|---|---|---|---|
| Total Revenue | Currency 2 dp | $50,613,219.96 | REF |
| Total Cost | Currency 2 dp | $27,320,441.90 | REF |
| Gross Margin | Currency 2 dp | $23,292,778.06 | REF |
| Margin % | Percent 2 dp | 46.02% (2022 45.92 · 2023 45.93 · 2024 46.01 · 2025 46.09 · 2026 46.11) | REF |
| Units Sold | Whole | 210,224 | REF |
| Order Count | Whole | 108,695 | REF |
| Customer Count | Whole | 22,726 (2025: 15,233; 2026: 14,276) | REF / computed |

### 2.2 Returns

```dax
Refund Amount = SUM ( Returns[RefundAmount] )

Return Count = COUNTROWS ( Returns )

Net Revenue = [Total Revenue] - [Refund Amount]

Return Rate = DIVIDE ( [Return Count], COUNTROWS ( Sales ) )

Refund % of Revenue = DIVIDE ( [Refund Amount], [Total Revenue] )

Net Margin % = DIVIDE ( [Net Revenue] - [Total Cost], [Total Revenue] )
```

| Measure | Format | Unfiltered | Source |
|---|---|---|---|
| Refund Amount | Currency 2 dp | $2,828,135.51 | REF |
| Return Count | Whole | 12,937 | REF |
| Net Revenue | Currency 2 dp | **$47,785,084.45** | computed (50,613,219.96 − 2,828,135.51) |
| Return Rate | Percent 2 dp | 7.63% | REF (12,937 / 169,502) |
| Refund % of Revenue | Percent 2 dp | 5.59% | computed (2,828,135.51 / 50,613,219.96 = 5.5877%) |
| Net Margin % | Percent 2 dp | 40.43% | computed ((50,613,219.96 − 27,320,441.90 − 2,828,135.51) / 50,613,219.96) |

By year (*computed*; refunds by ReturnDate):

| Year | Revenue | Refunds | Net Revenue | Refund % | Returns | Return Rate | Net Margin % |
|---|---|---|---|---|---|---|---|
| 2022 | 8,207,620.96 | 454,291.29 | 7,753,329.67 | 5.53 | 1,991 | 7.13 | 40.39 |
| 2023 | 9,366,952.25 | 538,377.38 | 8,828,574.87 | 5.75 | 2,466 | 7.72 | 40.18 |
| 2024 | 10,465,846.94 | 601,624.34 | 9,864,222.60 | 5.75 | 2,758 | 7.71 | 40.26 |
| 2025 | 11,815,659.61 | 635,939.99 | 11,179,719.62 | 5.38 | 2,982 | 7.51 | 40.70 |
| 2026 | 10,757,140.20 | 597,902.51 | 10,159,237.69 | 5.56 | 2,740 | 8.01 | 40.56 |

By category (all years): Return Rate and Refund % are in REF ("Returns by category"). Net Margin % (*computed*): Climbing 44.24 · Water Sports 43.13 · Accessories 41.27 · Camping 40.31 · Hiking 40.25 · **Apparel 33.66 · Footwear 32.16**. Return reasons (*computed*): Wrong size 4,499 (34.78%) · Changed mind 2,589 · Defective 2,587 · Not as described 1,529 · Arrived late 1,066 · Duplicate order 667. Condition: Resellable 7,743 ($1,702,057.42) · Open Box 3,250 ($699,695.60) · Damaged 1,944 ($426,382.49). Online vs store return rate: 7.60% vs 7.65% (no channel effect).

Common error: `Return Rate = DIVIDE ( [Return Count], [Order Count] )` gives 11.90%; the brief defines the rate per order line.

### 2.3 Targets

```dax
Target Revenue = SUM ( Targets[TargetRevenue] )

Attainment % = DIVIDE ( [Total Revenue], [Target Revenue] )

Target Revenue To Date =
VAR LastSale =
    CALCULATE ( MAX ( Sales[OrderDate] ), REMOVEFILTERS () )
RETURN
    CALCULATE ( [Target Revenue], KEEPFILTERS ( Dates[Date] <= LastSale ) )

Attainment % To Date = DIVIDE ( [Total Revenue], [Target Revenue To Date] )
```

`REMOVEFILTERS ()` finds the last sales date in the whole model (2026-10-31) regardless of the visual's year or region; `KEEPFILTERS` then intersects "months up to that date" with whatever period the visual already shows. For 2022–2025 the two Attainment measures agree; for 2026 they differ, which is the point of Marcus's first question. Targets relate on TargetDate = first of month, so October 2026 (2026-10-01) is included and November is not.

| Measure | Format | Unfiltered | Source |
|---|---|---|---|
| Target Revenue | Currency 0 dp | $57,267,737.00 | computed (REF by-year table sums to this) |
| Attainment % | Percent 2 dp | 88.38% | computed |
| Target Revenue To Date | Currency 0 dp | $55,455,937.00 | computed (targets Jan 2022–Oct 2026) |
| Attainment % To Date | Percent 2 dp | 91.27% | computed |

By year (REF for Attainment %; To Date *computed*): 2022 86.97% · 2023 88.85% · 2024 91.36% · 2025 93.93% · 2026 **81.17%** naive vs **94.03%** to date ($10,757,140.20 / $11,440,687.00). 2026 attainment by month (*computed*): Jan 88.46 · Feb 89.06 · Mar 94.22 · Apr 98.18 · May 96.93 · Jun 91.95 · Jul 93.79 · Aug 95.20 · Sep 93.23 · Oct 95.49.

2025 by region (*computed*): Online 96.54% ($5,393,310.76 / $5,586,732) · West 93.65% · Central 93.10% · Mountain 92.69% · East 89.10%. 2025 by category: Apparel 94.90 · Hiking 94.58 · Water Sports 94.18 · Footwear 93.93 · Climbing 93.35 · Accessories 93.31 · Camping 92.85. 2025 by store: best Salt Lake City 97.53%, Minneapolis 97.04%, San Diego 96.92%; worst Portland ME (S038) **54.17%** ($100,981.11 vs $186,416: it opened 19 June 2025 but carries a full-year target), Boston 87.29%, Tampa 88.89%. **No store reached 100% in 2025.** 2026 to date by region: Online 95.03 · Central 93.16 · West 93.14 · East 93.08 · Mountain 92.86.

### 2.4 Time intelligence

```dax
Revenue PY =
CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )

Revenue YoY % =
DIVIDE ( [Total Revenue] - [Revenue PY], [Revenue PY] )

Revenue YTD = TOTALYTD ( [Total Revenue], Dates[Date] )

Revenue FYTD = TOTALYTD ( [Total Revenue], Dates[Date], "9/30" )

Revenue Rolling 12M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)

Revenue PY (to date) =
VAR LastSale =
    CALCULATE ( MAX ( Sales[OrderDate] ), REMOVEFILTERS () )
VAR LastSalePY =
    DATE ( YEAR ( LastSale ) - 1, MONTH ( LastSale ), DAY ( LastSale ) )
VAR PYDates = SAMEPERIODLASTYEAR ( Dates[Date] )
RETURN
    CALCULATE ( [Total Revenue], FILTER ( PYDates, Dates[Date] <= LastSalePY ) )

Revenue YoY % (to date) =
DIVIDE ( [Total Revenue] - [Revenue PY (to date)], [Revenue PY (to date)] )
```

| Measure | Context | Expected | Source |
|---|---|---|---|
| Revenue PY | Year = 2026 | $11,815,659.61 (all of 2025) | REF |
| Revenue YoY % | Year = 2025 / 2026 | 12.90% / −8.96% | REF |
| Revenue YTD | Dates ≤ 2025-06-30 | $4,921,695.53 | REF |
| Revenue YTD PY (via calc group) | same | $4,503,952.28; YoY 9.28% | REF |
| Revenue FYTD | Dates ≤ 2026-06-30 | $8,664,314.23 (Oct 2025–Jun 2026); same period FY2025 $7,593,611.00 | computed |
| Revenue FYTD | FiscalYear = 2026 (full) | $12,961,664.15 | REF |
| Revenue FYTD | FiscalYear = 2027 (Oct 2026 only) | $786,398.48 | computed |
| Revenue Rolling 12M | Dates ≤ 2026-10-31 | $13,068,366.99 | REF |
| Revenue Rolling 12M | Dates ≤ 2025-10-31 | $11,543,712.01 | computed |
| Revenue PY (to date) | Year = 2026 | $9,504,432.82 (Jan–Oct 2025) | REF appendix (= 11,815,659.61 − 784,688.57 − 1,526,538.22 from the monthly table) |
| Revenue YoY % (to date) | Year = 2026 | **13.18%** | computed |
| Revenue YoY % (to date) | Year = 2025 | 12.90% (identical to YoY %, as it should be for a complete year) | computed |

Fiscal years (*computed*): FY2023 $9,087,823.08 · FY2024 $10,200,281.80 · FY2025 $11,496,652.65 · FY2026 $12,961,664.15 (+12.74%) · FY2027 to date $786,398.48. FY2022 ($6,080,399.80) is nine months because data starts January 2022.

Common errors: Rolling 12M with `-365, DAY` ends on 2025-11-01 and gives a slightly different number; Rolling 12M with `LASTDATE ( Sales[OrderDate] )` instead of `MAX ( Dates[Date] )` works in a card but misbehaves in a Dates-driven line chart; Like-for-Like built as `DATEADD ( ..., -1, YEAR )` without the `<= LastSalePY` filter is just Revenue PY.

### 2.5 Semi-additive inventory

```dax
Units On Hand =
LASTNONBLANKVALUE ( Dates[Date], SUM ( Inventory[UnitsOnHand] ) )

Inventory Value at Cost =
CALCULATE (
    SUMX ( Inventory, Inventory[UnitsOnHand] * RELATED ( Products[UnitCost] ) ),
    LASTNONBLANK ( Dates[Date], CALCULATE ( COUNTROWS ( Inventory ) ) )
)

Lines Below Reorder Point =
CALCULATE (
    COUNTROWS ( FILTER ( Inventory, Inventory[UnitsOnHand] < Inventory[ReorderPoint] ) ),
    LASTNONBLANK ( Dates[Date], CALCULATE ( COUNTROWS ( Inventory ) ) )
)
```

`LASTNONBLANKVALUE` walks the dates in the current filter context and returns the SUM on the last date that has inventory rows, so a Year = 2026 filter lands on 2026-10-31 even though Dates runs to December. In the two companion measures `LASTNONBLANK` restricts the filter context to that one date *before* the iterator runs, so `FILTER` sees 2,540 rows, not 147,320 (Module 9: the filter argument is applied first).

| Measure | Context | Expected | Source |
|---|---|---|---|
| Units On Hand | none / Year 2026 / Oct 2026 | **134,219** | REF |
| Units On Hand | Jan 2026 | 109,641 | REF |
| Units On Hand | Year 2025 (closes 2025-12-31) | 100,816 | computed |
| Units On Hand | Oct 2025 | 134,322 | computed |
| Units On Hand by Region at 2026-10-31 | | Online 56,838 (42.3%, REF) · East 25,585 · West 23,813 · Central 15,990 · Mountain 11,993 | computed |
| Units On Hand by Category at 2026-10-31 | | Apparel 20,749 · Hiking 20,640 · Footwear 19,421 · Accessories 19,121 · Camping 18,254 · Climbing 18,112 · Water Sports 17,922 | computed |
| Units On Hand by month 2026 | | Jan 109,641 · Feb 134,232 · Mar 169,210 · Apr 202,053 · May 226,651 · **Jun 236,141** · Jul 227,086 · Aug 202,128 · Sep 169,301 · Oct 134,219 | computed |
| Inventory Value at Cost | 2026-10-31 | $17,816,788.44 | computed (Σ UnitsOnHand × Products.UnitCost) |
| Lines Below Reorder Point | 2026-10-31 | 69 of 2,540 (West 26 · Central 20 · East 15 · Mountain 8 · Online 0); 90 at-or-below | computed |
| Naive SUM (must not appear) | none | 9,892,629 | REF |

### 2.6 % of total, ranking, iterator

```dax
% of Total Revenue =
DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products, Category ) ) )

Category Rank =
IF (
    ISINSCOPE ( Products[Category] ),
    RANKX ( ALL ( Products[Category] ), [Total Revenue] )
)

Average Order Value (X) =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )
```

`Average Order Value (X)` is Module 5's measure; Level 1's `Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )` stays in the model and returns the same value in every context (every order has revenue). The brief asks for the iterator form because the rubric checks that the student can explain context transition over `VALUES ( Sales[OrderID] )`.

| Measure | Context | Expected | Source |
|---|---|---|---|
| % of Total Revenue | Category rows | Water Sports 39.20 · Camping 14.77 · Climbing 11.01 · Apparel 10.22 · Hiking 9.63 · Footwear 9.63 · Accessories 5.54; total 100% | REF |
| % of Total Revenue | Year 2026, Water Sports | 42.78% (2025: 39.23%) | computed |
| Category Rank | Category rows | Water Sports 1 · Camping 2 · Climbing 3 · Apparel 4 · Hiking 5 · Footwear 6 · Accessories 7; blank at total | REF order |
| Average Order Value (X) | none | $465.64 | REF |
| Average Order Value (X) | 2025 / 2026 | $463.63 / $490.16 | REF appendix |
| Average Order Value (X) | Online / Store | $464.06 / $466.86 | computed |

`REMOVEFILTERS ( Products, Category )` clears both tables because a Category slicer may filter through either. A student using `ALL ( Products )` only is correct under a Products[Category] slicer and wrong under a Category[Category] slicer; accept at Proficient. A wrong AOV of $298.60 is `SUM / COUNTROWS ( Sales )` (per line, not per order).

### 2.7 Channel, promo, customers

```dax
Online Share % =
DIVIDE ( [Online Revenue], [Online Revenue] + [Store Revenue] )    -- Module 4; Level 1's Online Share = DIVIDE ( [Online Revenue], [Total Revenue] ) reads the same

Promo Revenue % =
DIVIDE ( CALCULATE ( [Total Revenue], NOT ISBLANK ( Sales[PromoCode] ) ), [Total Revenue] )

Discount Amount =
SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )

New Customers =
VAR PeriodStart = MIN ( Dates[Date] )
VAR PeriodEnd = MAX ( Dates[Date] )
VAR FirstOrders =
    ADDCOLUMNS (
        VALUES ( Sales[CustomerID] ),
        "@FirstOrder", CALCULATE ( MIN ( Sales[OrderDate] ), REMOVEFILTERS ( Dates ) )
    )
RETURN
    COUNTROWS (
        FILTER ( FirstOrders, [@FirstOrder] >= PeriodStart && [@FirstOrder] <= PeriodEnd )
    )

Returning Customers = [Customer Count] - [New Customers]

New Customer Revenue =
VAR PeriodStart = MIN ( Dates[Date] )
VAR PeriodEnd = MAX ( Dates[Date] )
RETURN
    CALCULATE (
        [Total Revenue],
        FILTER (
            VALUES ( Sales[CustomerID] ),
            VAR f = CALCULATE ( MIN ( Sales[OrderDate] ), REMOVEFILTERS ( Dates ) )
            RETURN f >= PeriodStart && f <= PeriodEnd
        )
    )
```

| Measure | Context | Expected | Source |
|---|---|---|---|
| Online Share % | none | 43.24% | computed (21,886,208.83 / 50,613,219.96) |
| Online Share % | by year | 36.04 · 39.77 · 43.37 · 45.65 · **49.00** | REF |
| Online Share % | 2026 by month | Jan 49.08 · Feb 49.09 · Mar 48.92 · **Apr 50.56** · May 48.30 · Jun 47.42 · Jul 47.38 · Aug 49.96 · **Sep 52.22** · Oct 48.38 | computed |
| Promo Revenue % | none | 47.13% (promo lines are 50.09% of lines, REF appendix) | computed |
| Discount Amount | none | **$3,982,066.65** (of which promo codes $3,553,646.36) | REF appendix (SUMX). Gross list value Σ Qty × UnitPrice = $54,595,408.07 minus revenue gives $3,982,188.11, $121.46 more, because each LineTotal is rounded to the cent; accept either if the student states the definition |
| New Customers | Year 2025 | **1,892** | REF ("customers whose first order was in 2025") |
| New Customers | none | 22,726 (sanity check: every buyer is new once) | computed |
| New Customers | by year | 2022 11,410 · 2023 5,288 · 2024 2,853 · 2025 1,892 · 2026 1,283 | computed |
| Returning Customers | Year 2025 | 13,341 (15,233 − 1,892) | computed |
| New Customer Revenue | Year 2025 | $1,448,347.65 (12.26% of 2025); returning $10,367,311.96 | computed |

Promo table (*computed*, all years):

| Code | Revenue | Lines | Avg discount | Discount Amount | Margin % | AOV | Return Rate |
|---|---|---|---|---|---|---|---|
| (none) | 26,759,378.54 | 84,591 | 1.59% | 428,420.29 | 49.16 | 493.55 | 7.70 |
| BF25 | 4,080,750.16 | 16,905 | 25% | 1,360,259.15 | 33.16 | 377.29 | 7.37 |
| FALL10 | 5,033,168.95 | 17,262 | 10% | 559,243.32 | 44.51 | 457.06 | 7.38 |
| LOYAL5 | 5,160,483.19 | 16,939 | 5% | 271,604.93 | 47.34 | 473.83 | 7.67 |
| SPRING10 | 5,017,757.78 | 17,202 | 10% | 557,530.97 | 44.26 | 458.16 | 7.81 |
| SUMMER15 | 4,561,681.34 | 16,603 | 15% | 805,007.99 | 41.20 | 422.14 | 7.60 |

Units per line is 1.24 for every code, and the monthly shape of every code follows the company's seasonality (BF25 peaks in July, not November): in the synthetic data promo codes are applied uniformly, so they change price, not behaviour. That *is* the insight.

### 2.8 What-if parameter

**Modeling → New parameter → Numeric range**: name *Discount Scenario*, Decimal, 0 to 0.3, increment 0.01, default 0.1, add slicer. Desktop generates:

```dax
Discount Scenario = GENERATESERIES ( 0, 0.3, 0.01 )
Discount Scenario Value = SELECTEDVALUE ( 'Discount Scenario'[Discount Scenario], 0.1 )
```

```dax
Projected Revenue =
SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * ( 1 - [Discount Scenario Value] ) )
```

| Scenario | Expected | Source |
|---|---|---|
| 0% | $54,595,408.07 (gross list value) | computed |
| 10% (default) | $49,135,867.26 | computed (× 0.9) |
| 7% | $50,773,729.51 | computed; close to the real $50,613,219.96 because the actual average line discount is 7.29% |
| 30% | $38,216,785.65 | computed |

## Part 3: Calculation group, visual calculations, field parameter

### 3.1 Calculation group *Time Calculations* (Model view → Calculation groups)

| Item | Expression | Format string expression |
|---|---|---|
| Current | `SELECTEDMEASURE ()` | (inherit) |
| PY | `CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )` | (inherit) |
| YoY % | `VAR cur = SELECTEDMEASURE () VAR py = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) ) RETURN DIVIDE ( cur - py, py )` | `"0.0%"` |
| YTD | `CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date] ) )` | (inherit) |
| Rolling 12M | `CALCULATE ( SELECTEDMEASURE (), DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )` | (inherit) |
| FYTD | `CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date], "9/30" ) )` | (inherit) |

Expected on the Executive summary matrix, rows = base measures, columns = calculation items, Year slicer = 2025 (*computed*):

| Base measure | Current | PY | YoY % |
|---|---|---|---|
| Total Revenue | 11,815,659.61 | 10,465,846.94 | 12.9% |
| Net Revenue | 11,179,719.62 | 9,864,222.60 | 13.3% |
| Units Sold | 49,357 | 44,211 | 11.6% |
| Units On Hand | 100,816 | 100,080 | 0.7% |

YTD and Rolling 12M applied to Units On Hand return the closing balance of the period, which is fine; applied to Attainment % they are meaningless. Students should say so in the model document rather than hide the items.

### 3.2 Visual calculations (Home → New visual calculation)

| Where | Visual calculation | Check |
|---|---|---|
| Sales vs target store table (Year slicer 2025) | `Store Rank = RANK ( DENSE, ORDERBY ( [Total Revenue], DESC ) )` | WEB 1 · Tampa 2 ($197,521.51) · Grand Rapids 3 ($193,156.01) · Asheville 4 · St. Louis 5. Switch to all years: Grand Rapids 2 ($823,480.17), Colorado Springs 3 |
| Customers page monthly online share | `Online % 3M Avg = MOVINGAVERAGE ( [Online Share %], 3 )` | Oct 2026 = (49.96 + 52.22 + 48.38) / 3 = 50.19% |
| Executive summary monthly revenue 2025 | `Running Revenue = RUNNINGSUM ( [Total Revenue] )` | June 2025 = $4,921,695.53 (equals Revenue YTD); December = $11,815,659.61 |

Ranking stores by `Stores[StoreName]` fails because two stores are called *Meridian Portland* (S002, OR, West; S038, ME, East). Rank on StoreID or add City/State to the visual.

### 3.3 Field parameter (Modeling → New parameter → Fields)

Module 7's `Measure Selector` (Total Revenue, Gross Margin, Units Sold, Order Count, Return Count with a `Group` column) extended with one row:

```dax
Measure Selector = {
    ( "Total Revenue", NAMEOF ( '_Measures'[Total Revenue] ), 0, "Sales" ),
    ( "Net Revenue",    NAMEOF ( '_Measures'[Net Revenue] ),   1, "Sales" ),
    ( "Gross Margin",   NAMEOF ( '_Measures'[Gross Margin] ),  2, "Sales" ),
    ( "Units Sold",     NAMEOF ( '_Measures'[Units Sold] ),    3, "Sales" ),
    ( "Order Count",    NAMEOF ( '_Measures'[Order Count] ),   4, "Sales" ),
    ( "Return Count",   NAMEOF ( '_Measures'[Return Count] ),  5, "Returns" )
}
```

Used in the Executive summary's "by region" bar with a slicer; optional second parameter for Category / Region / Brand.

## Part 4: The pages

Theme, nav bar (five page buttons + Reset bookmark), synced Year slicer top-right on pages 1, 2, 3 and 5 (page 4 uses a month slicer instead): as in Level 1. Every visual has an insight title and alt text.

### Page 1: Executive summary

| Visual | Fields | Insight title (reference) |
|---|---|---|
| Cards × 6 | Total Revenue · Net Revenue · Margin % · Attainment % To Date · Online Share % · Units On Hand | "$50.6M revenue, $47.8M after refunds" etc. |
| Matrix | Rows: Total Revenue, Net Revenue, Units Sold (as values); Columns: Time Calculations; filtered by the Year slicer | "2025 grew 12.9% gross and 13.3% net; units +11.6%" |
| Line | X: Dates[YearMonth]; Y: Total Revenue; **visual calc** Running Revenue as a second line or in tooltip | "Revenue peaks every July and December; 2025 closed at $11.8M" |
| Bar | Y: Stores[Region]; X: the field parameter | "Online is $21.9M, 2.4× the largest region (West $9.2M)" |
| Smart narrative | auto, edited | Module 8 analytics feature #1 |

### Page 2: Sales vs target (Fiscal Year slicer in addition to Year)

| Visual | Fields | Insight title |
|---|---|---|
| Combo (columns + line) | X: Dates[YearMonth] (2026); columns: Total Revenue, Target Revenue; line: Attainment % | "2026 attainment runs 88–98% by month; April best at 98.2%" |
| Bar | Y: Stores[Region]; X: Attainment % To Date | "Online leads attainment at 96.5% in 2025; East trails at 89.1%" |
| Table | Stores[StoreID], StoreName, State, Total Revenue, Target Revenue To Date, Attainment % To Date, **Store Rank (visual calc)** | "No store hit 100% of target in 2025; Salt Lake City came closest at 97.5%" |
| Cards × 3 | Revenue FYTD · Revenue Rolling 12M · Revenue YoY % (to date) | "Rolling 12 months: $13.07M" / "Like-for-like 2026 is +13.2%, not −9%" |
| Anomaly detection on the monthly revenue line or a 6-month forecast | Module 8 analytics feature #2 | |

### Page 3: Products & returns

| Visual | Fields | Insight title |
|---|---|---|
| Clustered bar | Y: Category; X: Total Revenue, Net Revenue | "Refunds take $669k from Water Sports and $669k from Footwear, but Footwear is a quarter the size" |
| Line + clustered column or table | Category; Margin %, Net Margin % | "Footwear's margin falls from 45.9% to 32.2% after refunds; Climbing keeps 44.2%" |
| Bar | Y: Category; X: Return Rate; tooltip Refund % of Revenue | "Footwear (15.5%) and Apparel (13.7%) return three to five times more than other categories" |
| Bar | Y: Returns[Reason]; X: Return Count | "Wrong size is 35% of all returns (4,499)" |
| Table | Category, Total Revenue, % of Total Revenue, Category Rank | "Water Sports is 39.2% of revenue; 2026: 42.8%" |
| Decomposition tree | Analyze: Refund Amount; Explain by: Category → Subcategory → Reason | Module 8 feature #3 |

### Page 4: Inventory (Dates month slicer, default Oct 2026)

| Visual | Fields | Insight title |
|---|---|---|
| Cards | Units On Hand · Inventory Value at Cost · Lines Below Reorder Point | "134,219 units ($17.8M at cost) on hand at 31 Oct 2026" |
| Bar | Y: Stores[Region]; X: Units On Hand | "The web warehouse holds 42% of units (56,838)" |
| Bar | Y: Category; X: Units On Hand | "Stock is flat across categories (17.9k–20.7k) while revenue is not" |
| Line | X: Dates[YearMonth]; Y: Units On Hand | "Stock peaks at 236,141 in June ahead of the summer season and halves by October" |
| Table | StoreName, State, Products[ProductName], UnitsOnHand, ReorderPoint; filter Lines Below Reorder Point > 0 | "69 store-product lines are below reorder point; 26 of them in the West" |

The line chart is the proof of the semi-additive pattern: a SUM would draw a line at millions.

### Page 5: Customers (Discount Scenario slicer)

| Visual | Fields | Insight title |
|---|---|---|
| Column | X: Dates[Year]; Y: Online Share % | "Online share: 36% → 49% in five years" |
| Line | X: Dates[YearMonth] (2025–2026); Y: Online Share %; **visual calc** Online % 3M Avg | "Online passed 50% in April and September 2026; the 3-month average is 50.2%" |
| Table | Sales[PromoCode], Total Revenue, Discount Amount, Margin %, Return Rate, Average Order Value (X) | "BF25 earns a 33% margin against 49% on full-price lines; promo baskets are no bigger and return no less" |
| Card + slicer | Projected Revenue; Discount Scenario | "At a flat 10% discount revenue would be $49.1M" |
| Clustered column | X: Dates[Year]; Y: New Customers, Returning Customers | "1,892 new customers in 2025 (12% of buyers) brought $1.45M" |
| Cards | Average Order Value (X) · Customer Count | "$465.64 average order; $490 in 2026" |
| Key influencers (What influences Was Returned to be True) | Module 8 feature #4 (optional) | |

## Part 5: Security

### 5.1 Roles (Modeling → Manage roles): Module 10's three roles, filters on **Stores**

**Region Manager** (table Stores)

```dax
VAR userRegions =
    CALCULATETABLE (
        VALUES ( 'Security Region Access'[Region] ),
        'Security Region Access'[Email] = USERPRINCIPALNAME ()
    )
RETURN
    IF ( "All" IN userRegions, TRUE (), Stores[Region] IN userRegions )
```

**Store Manager** (table Employees, then table Stores)

```dax
PATHCONTAINS ( Employees[Path], LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () ) )
```

```dax
VAR me = LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
RETURN
    Stores[StoreID]
        IN CALCULATETABLE ( VALUES ( Employees[StoreID] ), FILTER ( ALL ( Employees ), PATHCONTAINS ( Employees[Path], me ) ) )
```

**Executive**: no filter on any table.

Because Stores filters Sales, Returns, Targets, Inventory and Employees through single-direction relationships, one Stores filter secures all five. `Security Region Access` is unrelated and hidden; `CALCULATETABLE` reads it directly. A Region Manager member with no security row sees nothing (fail closed); Marcus and Dana carry `All` and see everything through Region Manager, and *Executive* exists so that a Viewer can be granted everything explicitly without touching the table (roles are unioned). An acceptable alternative is a dynamic Executive role, `CALCULATE ( COUNTROWS ( 'Security Region Access' ), 'Security Region Access'[Email] = USERPRINCIPALNAME (), 'Security Region Access'[Region] = "All" ) > 0`, as long as Region Manager still handles `All` or the two roles are assigned together. A static per-region role set (five roles with hard-coded regions) is Level 1 thinking and scores Developing.

Side effects to document: Dana and Marcus have blank StoreID in Employees, so regional managers do not see them in an org chart; the Category and Dates tables are unfiltered, so a region manager still sees all seven category names (with blank values for other regions' targets if the visual does not hide blanks).

### 5.2 RLS test matrix (Modeling → View as → Other user, tick the role)

| Email (View as) | Role | Total Revenue | Net Revenue | Units On Hand (2026-10-31) | 2025 Revenue |
|---|---|---|---|---|---|
| catherine.king@meridianoutfitters.example | Region Manager (West) | $9,223,765.26 | $8,701,545.47 | 23,813 | $1,985,814.16 |
| kari.anderson@meridianoutfitters.example | Region Manager (Mountain) | $4,652,022.13 | $4,403,965.18 | 11,993 | $1,003,211.81 |
| stacie.ross@meridianoutfitters.example | Region Manager (Central) | $6,130,369.16 | $5,783,434.91 | 15,990 | $1,329,703.38 |
| luis.brown@meridianoutfitters.example | Region Manager (East) | $8,720,854.58 | $8,237,753.21 | 25,585 | $2,103,619.50 |
| benjamin.garcia@meridianoutfitters.example | Region Manager (Online) | $21,886,208.83 | $20,658,385.68 | 56,838 | $5,393,310.76 |
| marcus.oyelaran@meridianoutfitters.example | Region Manager (All) or Executive | $50,613,219.96 | $47,785,084.45 | 134,219 | $11,815,659.61 |
| dana.whitfield@meridianoutfitters.example | Region Manager (All) or Executive | $50,613,219.96 | $47,785,084.45 | 134,219 | $11,815,659.61 |
| nobody@meridianoutfitters.example | Region Manager | (blank) | (blank) | (blank) | (blank) |
| heidi.lee@meridianoutfitters.example (optional) | Store Manager (S001) | $772,687.47 | | | |

Regional revenue and emails: REF; Net Revenue, Units On Hand by region and 2025 revenue: *computed*. The five regions sum to the totals, which is the quickest grader check. Refunds by region (*computed*): Online $1,227,823.15 · West $522,219.79 · East $483,101.37 · Central $346,934.25 · Mountain $248,056.95.

## Part 6: Performance and lifecycle checks

### 6.1 Performance Analyzer procedure

1. **Optimize → Performance Analyzer → Start recording**. Clear slicers. On each page, **Refresh visuals**; open **Optimize → Optimization presets** only if you want to pause visuals while editing.
2. Expand the slowest visual: *DAX query*, *Visual display*, *Other*. The budget is on the total (≤ 1,500 ms) and the DAX query (≤ 1,000 ms).
3. **Export** → `PerformanceAnalyzer.json`, commit it. Repeat once after closing and reopening the file so the first-run (cold cache) numbers are the ones you report.
4. Model size: Desktop does not show it directly in a PBIP; use the size of `Meridian-L2-Capstone.SemanticModel/.pbi/cache.abf`, or DAX Studio → **Advanced → View Metrics** (VertiPaq Analyzer) for the total and the largest columns. Expect the two text keys `Sales[OrderLineID]` and `Returns[OrderLineID]` (169,502 and 12,937 distinct values) to be the biggest columns; they are the price of the LOOKUPVALUE-based `Was Returned` flag (Returns is not related to Sales) and are allowed. A student who took Module 9's Option 2 (flag computed in Power Query, `Sales[OrderLineID]` dropped) has a smaller model, which is also fine.

We cannot run Desktop in this repository, so this walkthrough does not quote measured timings. In the reference design the slowest visuals are expected to be the decomposition tree on page 3 and the store table with the RANK visual calculation on page 2; both should sit comfortably under 1,500 ms on a laptop for a model of this size. The 40 MB budget is deliberately generous for a model with 169,502 + 147,320 + 16,800 + 12,937 fact rows; a file far above it almost always means a datetime column that was not split, `Dates` imported from CSV in addition to the DAX table, or a leftover Level 3 table. If a submission is over budget, grade on whether the student found the cause with VertiPaq Analyzer and described it (F1 Proficient), not on the raw number alone.

Red flags to look for in measures: `FILTER ( Sales, ... )` where a boolean filter would do; `SUMX ( Sales, [Some Measure] )` (context transition per row); `IF ( ISBLANK ( x ), 0, ... )` that turns sparse results dense; `CALCULATE ( ..., ALL ( Sales ) )` to compute a share.

### 6.2 Git and pipeline

Expected `git log --oneline` shape (five or more):

```
f3a1c2d Final: memo, model documentation, self-check
9d7e4b1 Performance pass: export PA json; replace FILTER in Lines Below Reorder Point
5c2b8e0 RLS: Region Manager, Store Manager, Executive roles carried from M10; test matrix verified
1a9f6d3 Pages 1-5, visual calcs, field parameter, what-if
7b3d0a9 Measures: returns, targets, TI, inventory verified against reference
e0c4f17 Initial PBIP from M11; .gitignore for .pbi cache
```

`.gitignore` must contain `**/.pbi/cache.abf` and `**/.pbi/localSettings.json`. Pipeline: **Workspaces → Deployment pipelines → Create pipeline**, assign *Meridian Analytics (Dev)* to Development, create or assign a Test workspace, **Deploy**, then on the Test stage **Deployment settings → Parameter rules → DataFolder** = the Test path. The semantic model, the report and (if present) the thin report should show as deployed; the lineage view in Test should show Test's own copy.

## Part 7: The six findings

A reference memo. One finding per stakeholder at least; each a claim, then numbers, then what to ask. REF unless marked *computed*.

**1. (Lena) Refunds cost 5.6% of revenue and take six points off the margin.** Revenue since 2022 is $50,613,219.96; refunds are $2,828,135.51 (5.59%, *computed*), leaving net revenue of $47,785,084.45 (*computed*). Gross margin is 46.02%; after refunds it is 40.43% (*computed*). The problem is concentrated: Footwear returns 15.49% of lines and Apparel 13.65%, against 3–6% elsewhere, and their net margins fall to 32.16% and 33.66% (*computed*) versus 44.24% for Climbing. "Wrong size" is 34.78% of all returns (4,499, *computed*). → Ask: a size guide and a fit-tolerant exchange policy would be worth more than any promo.

**2. (Lena, Dana) 2026 is up 13%, not down 9%.** Calendar 2026 shows $10,757,140.20 against $11,815,659.61 for 2025 (−8.96%), but 2026 has ten months. January–October 2025 was $9,504,432.82 (*computed*), so like for like 2026 is +13.18% (*computed*). Rolling twelve months to 31 Oct 2026 is $13,068,366.99, and fiscal 2026 (Oct 2025–Sep 2026) closed at $12,961,664.15, up 12.74% on FY2025's $11,496,652.65 (*computed*). → Ask: the board pack should carry the like-for-like and fiscal numbers, never the calendar-year total mid-year.

**3. (Marcus) Target attainment improves every year and no store has yet hit 100%.** Attainment rose from 86.97% (2022) to 88.85%, 91.36% and 93.93% in 2025. For 2026 the naive figure is 81.17% because targets run to December; against targets to October it is 94.03% ($10,757,140.20 of $11,440,687.00, *computed*). In 2025 Online attained 96.54% and East 89.10%; the best store was Salt Lake City at 97.53% and the worst Portland, Maine at 54.17%, a store that opened on 19 June 2025 with a full-year target (*computed*). → Ask: are the targets a stretch by design, and should new stores get pro-rated targets?

**4. (Marcus) We hold 134,219 units worth $17.8M at cost, and stock is seasonal by design.** Units on hand at 31 Oct 2026 were 134,219 (adding up the monthly snapshots gives 9,892,629, which is meaningless), valued at $17,816,788.44 at cost (*computed*). Stock peaked at 236,141 units in June 2026 before the summer season and halved by October (*computed*). The web warehouse holds 42.3% of units (56,838). 69 of 2,540 store-product lines are below their reorder point, 26 of them in the West and none online (*computed*). → Ask: why are West stores running short while the warehouse holds two-fifths of the stock?

**5. (Priya) Online has already crossed 50% in individual months.** Online share rose every year: 36.04% (2022), 39.77%, 43.37%, 45.65% and 49.00% in 2026 to date. In 2026 it passed 50% in April (50.56%) and September (52.22%) (*computed*); the three-month average to October is 50.19% (*computed*). Online baskets are the same size as store baskets ($464.06 vs $466.86 average order, *computed*) and return at the same rate (7.60% vs 7.65%, *computed*). → Ask: Priya's 2027 forecast is already conservative; what does the store estate look like at 55% online?

**6. (Priya) Promo codes change the price, not the behaviour.** Promo lines are 50.09% of all lines and 47.13% of revenue (*computed*); discounts cost $3,982,066.65, of which $3,553,646.36 came through codes (REF appendix / *computed*). Lines with BF25 earn a 33.16% margin against 49.16% on full-price lines, yet promo baskets hold the same 1.24 units per line and return at the same 7.4–7.8% (*computed*). Meanwhile 1,892 new customers in 2025 were 12.4% of buyers and brought $1,448,347.65, 12.26% of the year (*computed*); 92.2% of all buyers have ordered at least twice. → Ask: if codes do not grow baskets or win new customers, are they a loyalty cost we should price explicitly?

Alternative acceptable findings: Water Sports is 39.20% of revenue and rising to 42.78% in 2026 (*computed*); Mountain has the highest revenue per store; average order value rose to $490.16 in 2026 (*computed*); Bronze members bring $15.3M vs Gold $4.0M. Any six correct, quantified, actionable claims covering all four stakeholders satisfy G1–G2.

Caveats line: "Data covers 1 Jan 2022 – 31 Oct 2026; 2026 is ten months. Targets exist to Dec 2026. Refunds are dated by return date. Inventory is month-end snapshots; totals are closing balances, not sums."

## Part 8: The 20-minute grading walkthrough

Open the PBIP in Desktop, the repo in a terminal, the memo, the model document and this file.

| Min | Do this | Rubric | Pass looks like |
|---|---|---|---|
| 0–3 | **Model view.** Count tables against Part 1.1. Click each relationship line: cardinality, direction, active. Find Targets → Category ← Products. Check Dates is marked (Table tools). **Manage relationships**: sort by cross-filter direction; any "Both"? | A1–A3 | Exact table set; 0 bidirectional; ShipDate inactive; marked |
| 3–4 | **Data pane.** View hidden on: keys hidden? Security hidden? `_Measures` count ≥25? | A4, B1 | Yes / yes / ≥25, all with formats |
| 4–8 | **Scratch page.** Table of: Total Revenue, Net Revenue, Return Count, Return Rate, Refund % of Revenue, Net Margin %, Target Revenue, Attainment %, Target Revenue To Date, Attainment % To Date, Units On Hand, Inventory Value at Cost, Lines Below Reorder Point, Average Order Value (X), Online Share %, Promo Revenue %, Discount Amount. Compare with Parts 2.1–2.7 unfiltered. Add Dates[Year] as rows: 2025 Attainment 93.93%, 2026 To Date 94.03%, Units On Hand 2025 100,816, New Customers 2025 1,892. Add Products[Category]: Water Sports 39.20% / rank 1. Delete the page. | A5, B2–B5, C3 | All match within rounding |
| 8–10 | **Time intelligence.** Same scratch approach with Dates[Year]: Revenue PY 2026 $11,815,659.61; YoY 2025 12.90%; PY (to date) 2026 $9,504,432.82; FYTD by FiscalYear 2026 $12,961,664.15; Rolling 12M card filtered to Oct 2026 $13,068,366.99. Read the DAX of Rolling 12M and Revenue PY (to date). | C1, C2 | Match; sensible DAX |
| 10–12 | **Calculation group, parameters.** Model view: items and the YoY % format string. On Executive summary, read the matrix (3+ base measures × items). Move the Discount Scenario slicer to 10%: Projected Revenue $49,135,867.26? Field parameter slicer switches the bar? | B6 | All work |
| 12–15 | **Pages.** Names and order. Per page: minimum visuals present, titles are sentences with numbers, one alt text spot-check. Page 2: change the Year slicer and watch the store RANK re-order. Page 4: move the month slicer to Jun 2026, Units On Hand 236,141? Page 5: visual calc present. Count analytics features (≥2). | D1–D5 | Minimums met; visual calcs react; features present |
| 15–17 | **Security.** Manage roles: three roles (Region Manager, Store Manager, Executive); read the DAX; every filter on Stores (and Employees for Store Manager)? **View as** → Other user `luis.brown@…` + Region Manager: Total Revenue $8,720,854.58, Units On Hand 25,585. `dana.whitfield@…` + Region Manager: $50,613,219.96 (and Executive alone: everything). `nobody@…`: blank. Compare with the student's matrix. | E1–E3 | Three re-tests match; Security hidden; limitations noted |
| 17–18 | **Performance & Git.** Open `PerformanceAnalyzer.json` or screenshots: max duration ≤ 1,500 ms? Model doc states size ≤ 40 MB? `git log --oneline`: ≥5 descriptive commits; `.gitignore` present; no `cache.abf` tracked (`git ls-files | grep cache.abf` is empty). Pipeline screenshot or notes. | F1–F4 | Evidence present; checklist complete |
| 18–20 | **Memo and model doc.** Six insights, one per stakeholder; spot-check two numbers against Part 7; claims not descriptions; ≤500 words; caveats. Model doc: three sections, measure dictionary complete, RLS matrix, size, PA max. | G1–G4 | Six correct claims; complete doc |

Typical distribution: strong students separate on B3/C2 (the "to date" and like-for-like logic) and E1 (dynamic "All" handling); most lose a point on C3 (a companion inventory measure iterating the whole table) and D5 (alt text); students who read the rubric score full marks on G.

Feedback template for the three ranked fixes:

1. e.g. "Attainment % shows 81.17% for 2026 everywhere; add Target Revenue To Date with `KEEPFILTERS ( Dates[Date] <= LastSale )` (B3 +2, D2 +1, G1 +1: the memo's finding 3 is currently wrong)."
2. e.g. "Region Manager role filters Sales[StoreID], so Returns and Inventory leak for Luis: Net Revenue reads $47.8M instead of $8.2M. Move the filter to Stores (E1 +2, E2 +1)."
3. e.g. "Units On Hand uses `LASTDATE ( Dates[Date] )`, blank for 2026 because 2026-12-31 has no snapshot; use LASTNONBLANKVALUE (C3 +2)."
