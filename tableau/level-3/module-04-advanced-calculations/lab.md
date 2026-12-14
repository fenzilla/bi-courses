# Lab 04: Advanced calculations and data scaffolding

**Course:** Tableau · Level 3 · Module 04
**Time:** 90 minutes (Parts A–C ≈ 45 min; Parts D–F ≈ 45 min; stretch goal optional)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Show me every month for every store, including the ones with nothing sold, and tell me how long each store-product line has been sitting at zero stock." Priya Natarajan, Head of E-commerce, adds: "I have eight campaigns with start and end dates; how many were live on any given day and what did we sell while they ran?" Lena Okafor wants a rolling-12-months and a fiscal-year-to-date figure that she can re-anchor to any month-end, Tomás Reyes wants the category code and the Pro flag pulled out of SKU and product name, and Dana Whitfield wants to see whether the customers acquired in 2024 keep coming back.
**You will build:** a scaffolded month view that contrasts Show Missing Values with real Dates rows; an inventory aging sheet driven by a FIXED last-movement date and an Anchor Date parameter; a Campaign Days table built from an inequality join to Dates; In Range / Same Period LY / FYTD measures driven by parameters; six regex and SPLIT parsing fields; a quarterly retention curve for the 2024 cohorts.
**Start from:** `Meridian-L3-M03.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L3-M04.twbx`

> **Field names matter.** The Module 10 capstone reuses the **Anchor Date** and **Months Back** parameters and **Revenue In Range** by name on its Stores tab, and Module 5 Part E opens this workbook to add its *Category bar* sheet. Name them exactly as written here.

## Before you start

- Files needed: everything is already in your workbook's **Meridian Sales** data source (Sales, Dates, Products, Stores, Customers, Inventory). New in this lab: `snippets/campaigns.csv` (8 rows, invented campaigns) for Part C. Keep `shared-data/data/L1-core/dates.csv` and `sales_all.csv` nearby for Part C and for Rejoining.
- Field names: this lab writes `[Order Date]`, `[Line Total]`, `[Store ID]`, `[Product ID]`, `[Customer ID]`, `[Promo Code]`, `[Product Name]`, `[Snapshot Date]`, `[Units On Hand]`, `[Date]` (from Dates). If your fields were never renamed they are `OrderDate`, `LineTotal`, `StoreID`, `ProductID`, `CustomerID`, `PromoCode`, `ProductName`, `SnapshotDate`, `UnitsOnHand`; use those.
- If your Module 3 workbook is connected to the **published** certified data source (Module 1), you cannot add tables to it. Parts A, B, D, E and F work on the published source as-is; Part C creates its own small local data source, so nothing in the published source needs to change.
- Concepts from the lecture this lab exercises, in deck order: padding vs scaffold rows and the `ZN(LOOKUP())` trick (slides "Two kinds of densification", "When Tableau pads", "Padding vs real scaffold rows", "Making a padded cell show zero"); the Dates scaffold, events in progress and inventory aging ("The Dates scaffold in the Meridian model", "Four scaffold patterns", "Events in progress: the scaffold join", "Inventory aging with a FIXED LOD", demo "Portland × Camping: the missing April", "Row explosion: do the arithmetic before you scaffold"); Anchor Date vs TODAY(), In Range, LY and FYTD ("Anchor parameter vs TODAY()", "Dynamic range: last N months", "Same period last year and fiscal YTD"); regex functions ("Regular expression functions in Tableau", "Regex applied to Meridian strings", "Build a regex you can trust"); the retention recipe ("Retention curve recipe", "Retention: the calculations"); maintainable calcs ("Writing calculations your colleagues can maintain"); the Sankey mechanism ("Advanced: a Sankey-style flow from a union scaffold", "Advanced: the Sankey calculations", stretch only).
- All formulas are also in `snippets/calcs.txt`, in lab order, each with a `//` comment in the format the deck prescribes.
- **How the checkpoint values were computed.** Every number below was produced with Python (pandas) over `shared-data/data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv`, `shared-data/data/L2-analyst/inventory_snapshots.csv`, and `snippets/campaigns.csv`. Methods: monthly revenue = `groupby(month).LineTotal.sum()` re-indexed to the full month range with zero fill; last movement = `max(SnapshotDate where UnitsOnHand > 0)` per (StoreID, ProductID); months since = whole calendar months between that date and 2026-10-31; campaign revenue = sum of LineTotal for OrderDate between StartDate and EndDate inclusive; rolling windows use the same strict `>` start and inclusive `<=` end as the Tableau calc; regex counts use Python `re` with the same patterns; retention = distinct customers per (first-order quarter, order quarter) ÷ cohort size. Rolling 12 months ($13,068,366.99), FY2026 ($12,961,664.15), October 2026 ($786,398.48), rolling 12 ending 2025-10-31 ($11,543,712.01) and units on hand at 2026-10-31 (134,219) are also in `shared-data/REFERENCE_NUMBERS.md`.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop. **Connect → Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv`, `customers.csv` and `dates.csv` from the left pane onto the canvas, one at a time, so each is related to Sales. Confirm the relationship fields: Sales–Products **ProductID = ProductID**; Sales–Stores **StoreID = StoreID**; Sales–Customers **CustomerID = CustomerID**; Sales–Dates **OrderDate = Date**.
3. Add `shared-data/data/L2-analyst/inventory_snapshots.csv`: drag it onto **Stores** (StoreID = StoreID), then relate it to **Products** (ProductID = ProductID) and to **Dates** (SnapshotDate = Date). Rename the table **Inventory**.
4. Rename the data source **Meridian Sales**. Rename fields (right-click → **Rename**): `OrderDate` → **Order Date**, `LineTotal` → **Line Total**, `StoreID` → **Store ID**, `ProductID` → **Product ID**, `CustomerID` → **Customer ID**, `PromoCode` → **Promo Code**, `ProductName` → **Product Name**, `SnapshotDate` → **Snapshot Date**, `UnitsOnHand` → **Units On Hand**.
5. Create **First Order Date** (`{FIXED [Customer ID] : MIN([Order Date])}`), which Part F needs. Optionally **Data Source → Extract**. Go to Sheet 1. You are at the Module 3 end state as far as this lab needs.

---

## Part A: The Dates scaffold vs Show Missing Values (≈15 min)

Marcus's first request is the base pattern: every month, even the empty ones. Store **S038 Meridian Portland (ME)** opened on 19 June 2025 and sold no Camping in April 2026.

1. Open `Meridian-L3-M03.twbx`. **Worksheet → New Worksheet**; name it **Padding**.
2. Drag **Order Date** (Sales) to Columns. Right-click the pill → choose the **discrete Month** that shows "May 2015"-style labels (the second *Month* entry). Drag **Line Total** to Text.
3. Drag **Store ID** to Filters → tick **S038** only. Drag **Category** (Products) to Filters → tick **Camping** only. Read the columns: **16** months from June 2025 to October 2026. April 2026 is simply absent.
4. Right-click the **MONTH(Order Date)** pill → **Show Missing Values**. A 17th column, **April 2026**, appears with an empty cell. This is domain padding: Tableau filled the gap between the first and last month present; there is still no row behind it.
5. Double-click **SUM(Line Total)** on Text and change it to `ZN(SUM([Line Total]))`. April is still blank. ZN wrapped a SUM that was never evaluated.
6. Replace it with the table calculation below. Right-click the pill → **Compute Using → Table (across)**. April now reads **$0**.

```text
// Revenue (padded to zero): LOOKUP forces the padded cell to be evaluated
ZN(LOOKUP(SUM([Line Total]), 0))
```

7. Change the Store filter to **S037** (Burlington). The axis now runs from **June 2024**, Burlington's first sale: padding follows the data domain. Change it back to **S038**.
8. Duplicate the sheet (right-click the tab → **Duplicate**); name the copy **Scaffold**. Remove **MONTH(Order Date)** from Columns and drag **Date** from the **Dates** table to Columns, as the same discrete Month. Set Text back to plain `ZN(SUM([Line Total]))`.
9. Read the view: **60** columns, January 2022 to December 2026, almost all $0. Dates rows do not care about Sales filters; this is the power and the trap.
10. Drag **Date** (Dates) to Filters → **Range of Dates** → **1 June 2025** to **31 October 2026**. Now **17** months, April 2026 = **$0** with no table calculation. Change the Store filter to **S037** and back: the axis does not move.
11. Create a calculated field **Has Sales** and drop it on **Color**: April shows as "No sales", a true zero rather than missing data.

```text
// Has Sales: labels real scaffold months with no Sales rows
IF ISNULL(SUM([Line Total])) THEN "No sales" ELSE "Sales" END
```

> 📷 _Screenshot: the Scaffold sheet with 17 month columns, June 2025 to October 2026, April 2026 reading $0 and coloured "No sales"._

> ✅ **Checkpoint A:** S038 × Camping, June 2025 – October 2026: **17** months, **16** with sales, April 2026 = **$0**. Total for the window **$32,272.75** over **101** order lines (method: filter sales_all to StoreID S038 and Camping products, sum LineTotal, count rows). Spot values: Aug 2025 **$5,194.05**, Jan 2026 **$161.99**, Jul 2026 **$3,176.35**. With Date (Dates) on Columns and no date filter you see **60** months.

## Part B: Inventory aging with a scaffold and a FIXED LOD (≈15 min)

Inventory already relates to Dates on **Snapshot Date = Date** (Level 2, Module 1). The snapshots are dense: **2,540** store × product combinations × **58** month-ends = **147,320** rows. Aging asks how long each combination has sat at zero.

12. Create a parameter: right-click in the Data pane → **Create Parameter…**. Name **Anchor Date**, data type **Date**, current value **31/10/2026** (2026-10-31), allowable values **All**. Right-click it → **Show Parameter**.
13. Create **Last Movement Date**:

```text
// Last Movement Date: per store x product, the latest month-end with stock on hand
{FIXED [Store ID], [Product ID] :
    MAX(IF [Units On Hand] > 0 THEN [Snapshot Date] END)}
```

14. Create **Months Since Last Movement** and **Aging Bucket**:

```text
// Months Since Last Movement: 0 = in stock at the anchor
DATEDIFF('month', [Last Movement Date], [Anchor Date])
```

```text
// Aging Bucket
IF [Months Since Last Movement] = 0 THEN "0 - In stock"
ELSEIF [Months Since Last Movement] <= 2 THEN "1-2 months"
ELSEIF [Months Since Last Movement] <= 6 THEN "3-6 months"
ELSE "7+ months" END
```

15. New worksheet **Inventory aging**. Drag **Months Since Last Movement** to Rows; right-click the pill → **Dimension** and **Discrete**. Drag **Inventory (Count)** to Text, then right-click it → change to a count of distinct combinations instead: replace it with the calculation `COUNTD([Store ID] + "|" + STR([Product ID]))` named **Combos**. Add **Snapshot Date** to Filters → single date **31 October 2026** so each combination is counted once.
16. Read the rows: **0** months → **2,498** combos; **1** → **36**; **2** → **5**; **4** → **1**. The 42 combinations with any months since are exactly the ones with zero units at the anchor.
17. Create **Units at Anchor** and **Zero-Stock Combos**:

```text
// Units at Anchor: closing balance; a SUM over time is meaningless
SUM(IF [Snapshot Date] = [Anchor Date] THEN [Units On Hand] END)
```

```text
// Zero-Stock Combos: store x product rows with no units on the snapshot in view
SUM(IF [Units On Hand] = 0 THEN 1 ELSE 0 END)
```

18. New worksheet **Zero stock trend**. Drag **Date** (Dates) to Columns as discrete Month, **Zero-Stock Combos** to Rows, **Date** (Dates) to Filters → Range **1 November 2025** to **31 October 2026**. Twelve bars. Because the axis comes from the Dates scaffold, a month with no snapshot (none exist in Meridian, but a late load would create one) would still appear.
19. Add **Units at Anchor** to the tooltip or a separate sheet: **134,219**. Change **Anchor Date** to 30 September 2026 and watch both the aging counts and Units at Anchor (**169,301**) move. Set it back to 2026-10-31.

> 📷 _Screenshot: Inventory aging text table with four rows (0, 1, 2, 4 months) and the Zero stock trend bar chart from Nov 2025 to Oct 2026._

> ✅ **Checkpoint B:** Combinations with zero units on 2026-10-31 = **42** (West 15 · Central 12 · East 10 · Mountain 5 · Online 0). Months since last movement: **2,498 / 36 / 5 / 1** for 0 / 1 / 2 / 4 months (no other values). Zero-stock combos by month-end Nov 2025 → Oct 2026: **52, 57, 59, 33, 17, 7, 9, 4, 7, 9, 18, 42**. Units at Anchor (2026-10-31) = **134,219** (REFERENCE_NUMBERS). Method: inventory_snapshots.csv grouped by (StoreID, ProductID); last movement = max SnapshotDate with UnitsOnHand > 0; months since = calendar-month difference to 2026-10-31.

## Part C: Events in progress: the campaign scaffold (≈15 min)

Priya's eight campaigns are one row each with a start and an end. To count how many were live on a day you need one row per campaign per day: a scaffold join to Dates. This part builds a small local data source so nothing in the published source changes.

20. Open `snippets/campaigns.csv` in a text editor to see the shape: `CampaignID, CampaignName, Owner, StartDate, EndDate`, eight rows, 2–6 weeks each, March 2025 to August 2026. Two of them (Black Friday Week, Holiday Gift Guide) overlap for seven days in December 2025.
21. **Data → New Data Source → Text file** → `shared-data/data/L1-core/dates.csv`. On the Data Source page, double-click the **dates.csv** logical table to open its physical layer.
22. Drag `snippets/campaigns.csv` from the left pane into the physical layer, next to dates.csv. In the join dialog choose **Inner**. For the first clause pick **StartDate** on the Campaigns side and **Date** on the Dates side, then click the **=** between them and change the operator to **<=**. Click **Add new join clause**: **EndDate** on the Campaigns side, operator **>=**, **Date** on the Dates side. The logical condition is:

```text
// Join condition (entered as two clauses in the join dialog)
[Start Date] <= [Date] AND [End Date] >= [Date]
```

23. Close the physical layer. Rename the logical table **Campaign Days**. Check the row count on the data grid or with a quick sheet: **220** rows (8 campaigns × 1,826 days = 14,608 candidates; only in-window days survive).
24. Back on the canvas, drag `sales_all.csv` next to Campaign Days to create a relationship: **Date = OrderDate**. Rename the data source **Meridian Campaigns** and rename `StartDate` → **Start Date**, `EndDate` → **End Date**, `CampaignID` → **Campaign ID**, `CampaignName` → **Campaign Name**, `LineTotal` → **Line Total**.
25. New worksheet **Active campaigns**. Drag **Date** to Columns as continuous **Day** (green). Create **Active Campaigns** = `COUNTD([Campaign ID])` and drag it to Rows. A step-like line: 0 most days, 1 during a campaign, **2** only from **1 to 7 December 2025**.

```text
// Active Campaigns: concurrent campaigns on a day
COUNTD([Campaign ID])
```

26. New worksheet **Campaign revenue**. Drag **Campaign Name** to Rows, **Line Total** to Text, and add **Campaign Days** = `DATEDIFF('day', MIN([Start Date]), MIN([End Date])) + 1` beside it. Sort by Line Total descending.

```text
// Campaign Days
DATEDIFF('day', MIN([Start Date]), MIN([End Date])) + 1
```

27. Read the totals. Note that the grand total **$8,791,874.83** counts the seven overlap days twice (once per campaign). Revenue on days with at least one live campaign, counted once, is **$8,364,409.10**; the difference, **$427,465.73**, is 1–7 December 2025.

> 📷 _Screenshot: Campaign revenue table with eight rows sorted descending, Summer Trail 2026 at the top with $2,324,024.33 and 42 days._

> ✅ **Checkpoint C:** Campaign Days has **220** rows. Days 2025-01-01 to 2026-10-31 (669): **456** with no campaign, **206** with one, **7** with two. Revenue by campaign (method: sum LineTotal for OrderDate between Start and End inclusive): Summer Trail 2026 **$2,324,024.33** (42 days) · Summer Trail **$2,062,060.44** (42) · Holiday Gift Guide **$1,304,570.15** (24) · Fall Layers **$749,281.30** (28) · Black Friday Week **$701,055.49** (14) · Spring Kickoff **$640,060.18** (28) · Memorial Day Paddle **$543,946.57** (14) · New Year Reset **$466,876.37** (28). Average daily revenue inside a campaign $39,269.53 vs $31,158.75 outside.

## Part D: Dynamic date ranges with parameters (≈15 min)

Back in the **Meridian Sales** data source. Lena wants rolling and fiscal windows she can re-anchor without editing a calculation.

28. The **Anchor Date** parameter from Part B is workbook-wide; reuse it. Create a second parameter **Months Back**: data type **Integer**, current value **12**, allowable values **Range** 1 to 36, step 1. Show both parameters.
29. Create **In Range**, **Revenue In Range**:

```text
// In Range: last N months ending on the anchor day (strict > excludes the day 12 months back)
[Order Date] > DATEADD('month', -[Months Back], [Anchor Date])
AND [Order Date] <= [Anchor Date]
```

```text
// Revenue In Range
SUM(IF [In Range] THEN [Line Total] END)
```

30. New worksheet **Dynamic range**. Drag **Revenue In Range** to Text. It reads **$13,068,366.99**: November 2025 to October 2026. Change **Months Back** to 3: **$3,416,629.92**; to 6: **$7,988,364.99**; back to 12.
31. Create **In Range LY**, **Revenue In Range LY** and **Range Growth %**:

```text
// In Range LY: the same window shifted back one year
[Order Date] > DATEADD('year', -1, DATEADD('month', -[Months Back], [Anchor Date]))
AND [Order Date] <= DATEADD('year', -1, [Anchor Date])
```

```text
// Revenue In Range LY
SUM(IF [In Range LY] THEN [Line Total] END)
```

```text
// Range Growth %
([Revenue In Range] - [Revenue In Range LY]) / [Revenue In Range LY]
```

32. Add both to the sheet: LY **$11,543,712.01**, growth **13.21%**.
33. Create **Fiscal Year Start**, **In FYTD**, **Revenue FYTD** (Meridian's fiscal year starts 1 October):

```text
// Fiscal Year Start: 1 October of the fiscal year containing the anchor
IF MONTH([Anchor Date]) >= 10
THEN MAKEDATE(YEAR([Anchor Date]), 10, 1)
ELSE MAKEDATE(YEAR([Anchor Date]) - 1, 10, 1) END
```

```text
// In FYTD
[Order Date] >= [Fiscal Year Start] AND [Order Date] <= [Anchor Date]
```

```text
// Revenue FYTD
SUM(IF [In FYTD] THEN [Line Total] END)
```

34. Add **Revenue FYTD**. With the anchor at 2026-10-31 it reads **$786,398.48**: October 2026 is the first month of FY2027. Change **Anchor Date** to **30 September 2026**: **$12,961,664.15**, the full FY2026. Set the anchor back to 2026-10-31.
35. In the Data pane, right-click any field → **Group by → Folder**, then create folders **Dates & Ranges**, **Inventory**, **Parsing**, **Retention** and drag today's fields into them. Open each calculation and confirm the `//` comment line is there (copy from `snippets/calcs.txt` if not).

> ✅ **Checkpoint D:** Anchor 2026-10-31, Months Back 12: Revenue In Range **$13,068,366.99**; LY **$11,543,712.01**; growth **13.21%**. Months Back 3 → **$3,416,629.92**; 6 → **$7,988,364.99**. Revenue FYTD at anchor 2026-10-31 = **$786,398.48**; at anchor 2026-09-30 = **$12,961,664.15**. Anchor 2025-12-31 with 12 back = **$11,815,659.61** (calendar 2025). Method: sum LineTotal with `OrderDate > anchor − N months` and `OrderDate <= anchor`.

## Part E: String parsing with regular expressions (≈12 min)

Tomás wants structure pulled out of codes and names. One line each.

36. Create the six fields below (all in the **Parsing** folder):

```text
// SKU Category Code: MO-CAM-1001 -> CAM
REGEXP_EXTRACT([SKU], 'MO-([A-Z]{3})-')
```

```text
// Promo Pct: BF25 -> 25, LOYAL5 -> 5, blank -> NULL
INT(REGEXP_EXTRACT([Promo Code], '(\d+)$'))
```

```text
// Promo Family: strip the trailing digits
REGEXP_REPLACE([Promo Code], '\d+$', '')
```

```text
// Email Domain: negative token counts from the right
SPLIT([Email], '@', -1)
```

```text
// Is Pro Product: \b is a word boundary
REGEXP_MATCH([Product Name], '\bPro\b')
```

```text
// SKU Number: the last four digits, equals Product ID
INT(REGEXP_EXTRACT([SKU], '-(\d{4})$'))
```

37. New worksheet **Parsing check**. Drag **SKU Category Code** to Rows, **Category** to Rows, **Products (Count)** to Text. Seven rows, each code paired with exactly one category: ACC 48, APP 53, CAM 49, CLI 48, FOO 48, HIK 48, WAT 49.
38. Clear the sheet. **Promo Pct** to Rows (discrete), **Line Total** to Text. Four rows plus Null. Add `AVG([Discount])` beside it: Promo Pct ÷ 100 equals the average discount on every row, a free data-quality check.
39. Clear. **Email Domain** to Rows, **Customers (Count)** to Text: three domains.
40. Clear. **Is Pro Product** to Rows, **Products (Count)** and **Line Total** to Text: **32** True.

> ✅ **Checkpoint E:** SKU Category Code: 7 codes, one category each (CAM 49 · APP 53 · WAT 49 · ACC/CLI/FOO/HIK 48). Promo Pct revenue: 5 → **$5,160,483.19** · 10 → **$10,050,926.73** (SPRING10 + FALL10) · 15 → **$4,561,681.34** · 25 → **$4,080,750.16**; Promo Pct ÷ 100 = Discount on 100% of promo lines. Email Domain: **mail.example.org 8,014 · example.com 8,010 · inbox.example.net 7,976** (= 24,000). Is Pro Product: **32** products, revenue **$4,191,487.08**. Method: Python `re` with the same patterns over products.csv, sales_all.csv and customers.csv.

## Part F: Retention curve with a FIXED cohort and the Dates scaffold (≈15 min)

Dana wants to know whether 2024's new customers come back. **First Order Date** exists from Level 2 Module 3 (or Rejoining step 5).

41. Create the four fields (folder **Retention**):

```text
// Cohort Quarter: the quarter of the customer's first order
DATETRUNC('quarter', [First Order Date])
```

```text
// Cohort Size: fixed so quarter filters cannot shrink it
{FIXED [Cohort Quarter] : COUNTD([Customer ID])}
```

```text
// Quarters Since Cohort
DATEDIFF('quarter', [Cohort Quarter], [Order Date])
```

```text
// Retention %: distinct active customers over the fixed cohort size
COUNTD([Customer ID]) / MIN([Cohort Size])
```

42. New worksheet **Retention**. Drag **Quarters Since Cohort** to Columns (right-click → **Dimension**, **Discrete**). Drag **Retention %** to Rows; format as percentage with 1 decimal. Drag **Cohort Quarter** to Color (as the discrete **Quarter** of a date, e.g. "Q1 2024").
43. Drag **Cohort Quarter** to Filters → **Range of Dates** → **1 January 2024** to **31 December 2024**. Four lines, all starting at 100% at quarter 0.
44. Add **Cohort Size** to Detail and to the tooltip: Q1 2024 **560**, Q2 **845**, Q3 **737**, Q4 **711**.
45. The last point of each line (2026-Q4) is October 2026 only. Create **Partial Quarter** = `[Order Date] > #2026-09-30#` and drop it on Shape, or simply annotate the point. Do not delete it: Dana should see that the drop is a partial quarter, not churn.
46. Where is the scaffold? Every 2024 cohort is active in every later quarter, so no quarter is missing from this view. If a cohort went silent, the mark would vanish; replacing **Quarters Since Cohort** with **Quarter of Date (Dates)** on Columns keeps the quarter as a real row with a zero. Try it: the axis changes to calendar quarters and nothing disappears.

> 📷 _Screenshot: four retention lines from quarter 0 at 100% dropping to 20–30% and oscillating, with a dip at every Q1 and a flagged partial last point._

> ✅ **Checkpoint F:** 2024-Q1 cohort = **560** customers. Retention % by quarters since cohort 1 → 11: **22.9, 25.9, 27.1, 20.0, 27.0, 29.1, 28.4, 18.2, 26.2, 29.3, 9.5** (last = partial 2026-Q4). Active counts: 128, 145, 152, 112, 151, 163, 159, 102, 147, 164, 53. Cohort sizes Q2–Q4 2024: **845 / 737 / 711**; their quarter-1 retention 26.2% / 27.0% / 19.0%. Method: first order per CustomerID, cohort = its quarter; distinct customers per (cohort, order quarter) ÷ cohort size.

## Wrap-up

- Save as `Meridian-L3-M04.twbx` (**File → Save As**, type **Tableau Packaged Workbook**; it must include the `Meridian Campaigns` data source and `campaigns.csv`).
- What you built: a scaffolded month view (Padding vs Scaffold), inventory aging with a FIXED last-movement date and an Anchor Date parameter, a 220-row Campaign Days scaffold with Active Campaigns and campaign revenue, In Range / LY / FYTD measures driven by Anchor Date and Months Back, six parsing fields, and a retention curve for the 2024 cohorts; all calcs commented and in folders.
- What's next: Module 5 opens `Meridian-L3-M04.twbx` to add the *Category bar* sheet and the *Extension test* dashboard (saved as `Meridian-L3-M05.twbx`); its embed page, REST, Metadata and VizQL Data Service parts run against your Cloud site. The capstone reuses **Anchor Date**, **Months Back** and **Revenue In Range** by name.

## Stretch goals

1. **Category → Channel flow (Sankey-style) via a union scaffold.** Recipe, in the Meridian Sales source or a copy: (a) On the Data Source page, drag `sales_all.csv` onto the Sales table to create a **Union** of Sales with itself; Tableau adds a **Table Name** field. (b) Create **Path** = `IF [Table Name] = "sales_all.csv" THEN 1 ELSE 49 END`, then right-click it → **Create → Bins**, size **1**. (c) New sheet: **Path (bin)** to Columns, right-click → **Show Missing Values**; 49 columns appear although only two exist in the data. That is deliberate densification. (d) Create **T** = `(INDEX() - 25) / 4`, **Sigmoid** = `1 / (1 + EXP(1) ^ -[T])`, **Left Position** = `RUNNING_SUM(SUM([Line Total])) / TOTAL(SUM([Line Total]))` computed along **Category**, **Right Position** = the same computed along **Channel**, **Curve** = `[Left Position] + ([Right Position] - [Left Position]) * [Sigmoid]`. (e) Put **Curve** on Rows, **Category** and **Channel** on Detail, Marks = Line, **Size** = `SUM([Line Total])`, and set each table calc's **Compute Using**: T along Path (bin); Left Position along Category (restart none); Right Position along Channel. — *Answer:* 14 ribbons. Widest: Water Sports → Store **$11,359,020.51** (22.4% of revenue), then Water Sports → Online **$8,479,866.43**. Thinnest: Accessories → Online **$1,216,313.58**. A production Sankey uses polygons and a line-width calc; the learning goal here is that 47 of the 49 points per ribbon are padded cells that only table calcs can see.
2. **Live anchor.** Add a string parameter **Anchor Mode** with values "Use today" / "Pick a date" and **Effective Anchor** = `IF [Anchor Mode] = "Use today" THEN TODAY() ELSE [Anchor Date] END`; swap it into In Range. — *Answer:* with today after 2026-10-31 the rolling 12 falls month by month because data ends on 2026-10-31; anchoring on `DATEADD('day', -1, DATETRUNC('month', TODAY()))` (last complete month-end) is the usual fix.
3. **Aging at another anchor.** Set Anchor Date to **2026-01-31** and read Zero-Stock Combos and Units at Anchor. — *Answer:* **59** zero-stock combinations, **109,641** units (REFERENCE_NUMBERS).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| April 2026 still blank after wrapping in ZN | The cell is padded (Show Missing Values); SUM was never evaluated | Use `ZN(LOOKUP(SUM([Line Total]), 0))` with Compute Using → Table (across), or put **Date (Dates)** on the shelf instead of Order Date |
| Scaffold sheet shows 60 months from 2022 | Dates rows ignore Sales filters | Filter on **Date (Dates)** as a range; never filter the scaffold with a Sales field |
| Join dialog only offers `=` | Cross-database join (campaigns.csv in a different connection) | Add campaigns.csv to the **same** text-file connection (the dates.csv connection's left pane); or join on a calculation `1 = 1` and add a data source filter `[Date] >= [Start Date] AND [Date] <= [End Date]`; both give 220 rows |
| Campaign Days shows 14,608 rows | Operators left at `=` or one clause missing | Re-open the join: clause 1 **StartDate <= Date**, clause 2 **EndDate >= Date** |
| "Cannot mix aggregate and non-aggregate" on Retention % | Cohort Size used bare | Wrap it: `COUNTD([Customer ID]) / MIN([Cohort Size])` |
| Retention % reads 100% in every quarter | Denominator computed in the view, not FIXED | Cohort Size must be `{FIXED [Cohort Quarter] : COUNTD([Customer ID])}` |
| Promo Pct sorts 10, 15, 25, 5 | REGEXP_EXTRACT returns text | Wrap in `INT()` |
| Months Since Last Movement is Null for some rows | Last Movement Date is Null (never any stock) or Anchor earlier than all snapshots | None in Meridian; check the Anchor Date parameter value |

## Answer key

All calculations used in this lab, in order (also in `snippets/calcs.txt`):

```text
// Part A
ZN(SUM([Line Total]))
ZN(LOOKUP(SUM([Line Total]), 0))                       // Compute Using: Table (across)
IF ISNULL(SUM([Line Total])) THEN "No sales" ELSE "Sales" END

// Part B   (parameter Anchor Date: Date, default 2026-10-31)
{FIXED [Store ID], [Product ID] : MAX(IF [Units On Hand] > 0 THEN [Snapshot Date] END)}
DATEDIFF('month', [Last Movement Date], [Anchor Date])
IF [Months Since Last Movement] = 0 THEN "0 - In stock"
ELSEIF [Months Since Last Movement] <= 2 THEN "1-2 months"
ELSEIF [Months Since Last Movement] <= 6 THEN "3-6 months" ELSE "7+ months" END
COUNTD([Store ID] + "|" + STR([Product ID]))
SUM(IF [Snapshot Date] = [Anchor Date] THEN [Units On Hand] END)
SUM(IF [Units On Hand] = 0 THEN 1 ELSE 0 END)

// Part C   (join Campaigns to Dates: [Start Date] <= [Date] AND [End Date] >= [Date])
COUNTD([Campaign ID])
DATEDIFF('day', MIN([Start Date]), MIN([End Date])) + 1

// Part D   (parameter Months Back: Integer, default 12, range 1-36)
[Order Date] > DATEADD('month', -[Months Back], [Anchor Date]) AND [Order Date] <= [Anchor Date]
SUM(IF [In Range] THEN [Line Total] END)
[Order Date] > DATEADD('year', -1, DATEADD('month', -[Months Back], [Anchor Date]))
AND [Order Date] <= DATEADD('year', -1, [Anchor Date])
SUM(IF [In Range LY] THEN [Line Total] END)
([Revenue In Range] - [Revenue In Range LY]) / [Revenue In Range LY]
IF MONTH([Anchor Date]) >= 10 THEN MAKEDATE(YEAR([Anchor Date]), 10, 1)
ELSE MAKEDATE(YEAR([Anchor Date]) - 1, 10, 1) END
[Order Date] >= [Fiscal Year Start] AND [Order Date] <= [Anchor Date]
SUM(IF [In FYTD] THEN [Line Total] END)

// Part E
REGEXP_EXTRACT([SKU], 'MO-([A-Z]{3})-')
INT(REGEXP_EXTRACT([Promo Code], '(\d+)$'))
REGEXP_REPLACE([Promo Code], '\d+$', '')
SPLIT([Email], '@', -1)
REGEXP_MATCH([Product Name], '\bPro\b')
INT(REGEXP_EXTRACT([SKU], '-(\d{4})$'))

// Part F
DATETRUNC('quarter', [First Order Date])
{FIXED [Cohort Quarter] : COUNTD([Customer ID])}
DATEDIFF('quarter', [Cohort Quarter], [Order Date])
COUNTD([Customer ID]) / MIN([Cohort Size])
[Order Date] > #2026-09-30#

// Stretch 1 (Sankey)
IF [Table Name] = "sales_all.csv" THEN 1 ELSE 49 END
(INDEX() - 25) / 4
1 / (1 + EXP(1) ^ -[T])
RUNNING_SUM(SUM([Line Total])) / TOTAL(SUM([Line Total]))
[Left Position] + ([Right Position] - [Left Position]) * [Sigmoid]
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | S038 × Camping Jun 2025–Oct 2026: 17 months, 16 with sales, Apr 2026 = $0; window total $32,272.75 (101 lines); 60 months without a Dates filter |
| B | 42 zero-unit combos at 2026-10-31 (W 15 · C 12 · E 10 · M 5); months since 0/1/2/4 = 2,498/36/5/1; zero-stock by month Nov 25→Oct 26 = 52, 57, 59, 33, 17, 7, 9, 4, 7, 9, 18, 42; Units at Anchor 134,219 |
| C | 220 Campaign Days rows; 456/206/7 days with 0/1/2 campaigns; Summer Trail 2026 $2,324,024.33 · Summer Trail $2,062,060.44 · Holiday Gift Guide $1,304,570.15 · Fall Layers $749,281.30 · Black Friday Week $701,055.49 · Spring Kickoff $640,060.18 · Memorial Day Paddle $543,946.57 · New Year Reset $466,876.37; total $8,791,874.83, deduped $8,364,409.10 |
| D | Rolling 12 $13,068,366.99; LY $11,543,712.01; +13.21%; 3 months $3,416,629.92; 6 months $7,988,364.99; FYTD @2026-10-31 $786,398.48; @2026-09-30 $12,961,664.15 |
| E | 7 SKU codes (CAM 49, APP 53, WAT 49, others 48); Promo Pct 5/10/15/25 → $5,160,483.19 / $10,050,926.73 / $4,561,681.34 / $4,080,750.16; domains 8,014 / 8,010 / 7,976; 32 Pro products, $4,191,487.08 |
| F | 2024-Q1 cohort 560; retention Q+1…Q+11 = 22.9, 25.9, 27.1, 20.0, 27.0, 29.1, 28.4, 18.2, 26.2, 29.3, 9.5 (partial); cohorts Q2–Q4 = 845 / 737 / 711 |
