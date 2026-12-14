# Lab 04: Ten views, one rule each

**Course:** Tableau · Level 1 · Module 04
**Time:** 75 minutes
**Stakeholder request:** Dana Whitfield, CEO, asks: "Which categories make the money, is it the same every year, and how many customers are actually buying from us?"
**You will build:** ten small worksheets from the **Meridian Sales** data source, each named for the grammar rule it demonstrates, with every number checked against the reference sheet.
**Start from:** `Meridian-L1-M03.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M04.twbx`

## Before you start

- Files needed: `Meridian-L1-M03.twbx`. If you are rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv`.
- Concepts from the lecture this lab exercises, in order: VizQL and dimensions vs measures (slides "VizQL in one slide", "Dimensions slice, measures aggregate", "Dimension or measure is a role, not a data type"); discrete vs continuous ("Discrete (blue) vs continuous (green)", "All four combinations exist", "Demo: watching a pill change"); aggregation, ATTR and Aggregate Measures ("The aggregation menu on a measure pill", "ATTR and the asterisk", "Seeing the rows: Analysis → Aggregate Measures"); level of detail ("The level of detail of a view is the set of dimensions in it", "Region on Color, then Region on Detail", "Same table, four different counts"); the Marks card ("Marks card properties"); sorting ("Five ways to sort"); Measure Names/Values ("Measure Names and Measure Values"); dates ("Date parts vs date values vs exact date", "The date hierarchy on a pill (+ sign)"); swap, fit and crosstab ("Three everyday tools", "Demo: duplicate as crosstab").
- Field names: Module 02 renamed every field with spaces (`Line Total`, `Order Date`, `Customer ID`, `Product Name`), and this lab uses those names throughout. If you rejoin below, do the same renames.
- **Tableau Public users:** everything in this lab works in Tableau Public. Save to your profile as "Meridian L1 M04" and untick *Show Viz on Profile*.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop. **Connect → To a File → Text file**, choose `sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` onto the canvas one at a time. Each creates a relationship (a "noodle"). Check the keys: ProductID = ProductID, StoreID = StoreID, CustomerID = CustomerID.
3. Rename the data source (click its name at the top left) to **Meridian Sales**, then rename the fields with spaces as in the Module 2 rename table (Lab 2, Part D step 28): `Order Date`, `Order ID`, `Order Line ID`, `Line Total`, `Line Cost`, `Customer ID`, `Product ID`, `Store ID`, `Product Name`, `Store Name`, `Unit Price`.
4. In the Data pane, right-click `Product ID` → **Convert to Dimension** if it is listed under Measures.
5. Optional: **Extract** (choose Extract on the Data Source page) so queries are fast. You do not need the Module 03 hierarchies or groups for this lab.

---

## Part A: Roles and pill types (views 1–3, ≈20 min)

### View 1: "Rule 1 – Dimensions slice, measures aggregate"

1. Click the **New Worksheet** tab at the bottom (or **Worksheet → New Worksheet**).
2. In the Data pane, drag **Category** to the **Rows** shelf. Seven headers appear.
3. Drag **Line Total** to the **Columns** shelf. Tableau writes `SUM(Line Total)` on the pill and draws seven bars.
4. Hover a bar. The tooltip shows Category and SUM(Line Total). Look at the bottom-left status bar: **7 marks**.
5. On the toolbar, click the **Sort Descending** button (the bar icon with a down arrow). Water Sports moves to the top.
6. Right-click the `SUM(Line Total)` pill on Columns and choose **Discrete**. The axis becomes a column of text headers. Note that you can no longer compare lengths. Press **Ctrl+Z** to undo.
7. Double-click the sheet tab name and rename it **Rule 1 – Dimensions slice, measures aggregate**.

> 📷 _Screenshot: seven horizontal bars sorted descending, Water Sports on top, the status bar reading "7 marks"._

> ✅ **Checkpoint A1:** Hover the Water Sports bar: SUM(Line Total) = **$19,838,886.94**. Accessories, at the bottom, = **$2,805,470.07**. (Both from REFERENCE_NUMBERS.md, Revenue by category.)

### View 2: "Rule 2 – A discrete date makes headers"

8. Right-click the sheet tab → **Duplicate**. Rename the copy **Rule 2 – A discrete date makes headers**.
9. Drag **Order Date** to the **Columns** shelf, dropping it to the **left** of `SUM(Line Total)`. Tableau creates a blue pill labelled `YEAR(Order Date)`.
10. The view now shows five panes, 2022 to 2026, each containing the seven category bars: a side-by-side bar chart. Count the marks in the status bar: **35**.
11. Notice the sort from view 1 survived: within each year the categories are in the order of their all-years total.

> ✅ **Checkpoint A2:** Hover Water Sports in the 2025 pane: **$4,634,831.55**. In 2026 (Jan–Oct only): **$4,601,405.60**.

### View 3: "Rule 3 – Continuous dates make an axis"

12. **New Worksheet**. Rename it **Rule 3 – Continuous dates make an axis**.
13. Drag **Line Total** to **Rows**.
14. Drag **Order Date** to **Columns**. It arrives as blue `YEAR(Order Date)` with five bars.
15. Right-click the `YEAR(Order Date)` pill. The menu has two blocks of Year / Quarter / Month / Day. Choose **Month** from the **second** block (the one whose Month shows an example like *May 2015*). The pill turns green, reads `MONTH(Order Date)`, and the view becomes a single line with 58 points on one time axis from January 2022 to October 2026.
16. Hover the highest point: July 2025.
17. Now right-click the pill again and choose **Month** from the **first** block (the example reads *May*). The pill turns blue, the axis becomes twelve headers, January to December, and the line now has twelve points: every July from all five years combined.
18. Drag **Order Date** from the Data pane to **Color**. Tableau adds it as blue `YEAR(Order Date)`. You now see five lines, one per year, each tracing the same summer peak and December bump. This is the seasonality view.
19. Leave the view in this state (discrete Month on Columns, Year on Color).

> 📷 _Screenshot: five colored lines over twelve month headers, all peaking in July, the 2026 line stopping at October._

> ✅ **Checkpoint A3:** In step 16, the July 2025 point reads **$1,590,105.83** (Monthly revenue 2025 table). In step 17, before adding Year to Color, the single July point is the sum of all five Julys: **$6,785,046.04** (computed as SUM of LineTotal where month = 7, all years).

---

## Part B: Aggregation and level of detail (views 4–8, ≈30 min)

### View 4: "Rule 4 – Dimensions set the level of detail"

20. Right-click the **Rule 1** tab → **Duplicate**. Rename the copy **Rule 4 – Dimensions set the level of detail**. Confirm the status bar reads **7 marks**.
21. Drag **Region** (from the Stores table) to **Color** on the Marks card. Each bar is cut into five colored segments and a Region legend appears. Status bar: **35 marks**.
22. Hover the Online segment of Water Sports.
23. Now drag the **Region** pill from **Color** to **Detail** on the Marks card. The legend disappears and every segment turns the same blue, but hover the bar: the segment borders are still there. Status bar: still **35 marks**.
24. Drag the **Region** pill off the Marks card and drop it anywhere on the Data pane. One solid bar per category again. Status bar: **7 marks**.
25. Put **Region** back on **Color** so the saved sheet shows the stacked version.

> ✅ **Checkpoint B4:** In step 22, Water Sports / Online = **$8,479,866.43** (computed as SUM of LineTotal where Category = Water Sports and Region = Online). The full Water Sports bar is still $19,838,886.94 at every step.

### View 5: "Rule 5 – Aggregation is a choice"

26. Right-click the **Rule 1** tab → **Duplicate**. Rename it **Rule 5 – Aggregation is a choice**.
27. Right-click the `SUM(Line Total)` pill on Columns → **Measure (Sum) → Average**. The pill reads `AVG(Line Total)` and the bars change dramatically: Water Sports is still first, but the gap to the others is now about the price of a kayak versus a headlamp, not total sales.
28. Drag a second copy of **Line Total** from the Data pane to the **Columns** shelf, to the right of the AVG pill. Leave it as SUM. You now have two bar charts side by side: average line value and total revenue.
29. Right-click the `SUM(Line Total)` axis at the bottom → **Edit Axis** and simply look at the range, then **Cancel**. The point is that the two measures are on different scales.
30. Discuss (write one sentence in a sheet caption via **Worksheet → Show Caption**): Why does Accessories sell the most units but earn the least?

> ✅ **Checkpoint B5:** Remove Category from Rows for a moment (drag it off): the single AVG(Line Total) bar reads **$298.60** and SUM reads $50,613,219.96. Put Category back. The method: $298.60 is the arithmetic mean of LineTotal across all 169,502 order lines ($50,613,219.96 ÷ 169,502 = $298.5995). This is **not** average order value ($465.64), which divides by orders, not lines. By category, Water Sports AVG = **$909.71**, Accessories AVG = **$112.73**.

### View 6: "Rule 6 – COUNT is not COUNTD"

31. **New Worksheet**. Rename it **Rule 6 – COUNT is not COUNTD**.
32. Drag **Order Line ID** to the **Text** property on the Marks card. Because it is a dimension, Tableau does not aggregate it; the view tries to list every ID. Press **Ctrl+Z**.
33. Instead, right-click **Order Line ID** in the Data pane → **Create → Calculated Field**. Name it `Line Count` and enter:

```tableau
COUNT([Order Line ID])
```

34. Click **OK**. Create two more calculated fields the same way:

```tableau
// Order Count
COUNTD([Order ID])
```

```tableau
// Customer Count
COUNTD([Customer ID])
```

35. Drag **Line Count** to **Text**. Then drag **Order Count** onto the number in the view; Tableau converts the view to Measure Names / Measure Values. Drag **Customer Count** onto the view as well.
36. Drag **Measure Names** from the Rows shelf to the **Columns** shelf if it is not already there, so the three numbers sit side by side.

> 💡 You could instead drag `Order ID` to Text and change the aggregation via the pill (**Measure → Count (Distinct)**). Tableau does this because you dropped a dimension onto a measure property. Both routes are valid; calculated fields are reusable.

> ✅ **Checkpoint B6:** Line Count = **169,502**; Order Count = **108,695**; Customer Count = **22,726** (Grand totals table). 22,726 of the 24,000 customers in `customers.csv` have bought at least once.

### View 7: "Rule 7 – Aggregate Measures hides the rows"

37. **New Worksheet**. Rename it **Rule 7 – Aggregate Measures hides the rows**.
38. Drag **Store Name** to the **Filters** shelf. In the dialog, tick only **Meridian Bozeman** and click **OK**.
39. Drag **Order Date** to the **Filters** shelf. Choose **Months** (not Month/Year), then tick only **February 2025**. If you see a list of months without years, choose **Month / Year** instead and tick **February 2025**. Click **OK**.
40. Drag **Line Total** to **Columns** and **Category** to **Rows**. You see a few bars. Status bar: **5 marks** (Bozeman sold Climbing, Apparel, Footwear, Hiking and Accessories that month).
41. On the menu bar, open **Analysis** and untick **Aggregate Measures**. The pill now reads `Line Total` with no SUM. Status bar: **8 marks**, one per order line. Apparel shows two overlapping bars ($59.99 and $492.98) and Footwear two ($109.99 and $112.49).
42. Change the mark type dropdown on the Marks card from **Automatic** to **Circle** so the overlapping lines are easier to see.
43. Hover each circle and read the individual line values.
44. Re-tick **Analysis → Aggregate Measures**. Back to 5 aggregated marks. Leave the view aggregated.

> 📷 _Screenshot: five category rows with eight circles total, Climbing's single circle far to the right at about $915._

> ✅ **Checkpoint B7:** The eight disaggregated marks sum to **$2,067.87**, with values $914.97, $59.99, $109.99, $112.49, $54.99, $299.97, $22.49, $492.98. Aggregated, Climbing = $914.97 and Apparel = $552.97. (Computed: rows in sales_all.csv where StoreID = S016 and OrderDate in February 2025.)

### View 8: "Rule 8 – ATTR shows * for mixed values"

45. **New Worksheet**. Rename it **Rule 8 – ATTR shows * for mixed values**.
46. Drag **Store Name** to **Rows**. Forty headers appear.
47. Drag **Region** to the **Text** property on the Marks card. Because Text is a Marks card property, Tableau wraps it: the pill reads `ATTR(Region)`. Every store shows its region: West, Mountain, Central, East, or Online for `meridianoutfitters.com`. No asterisks, because every store belongs to exactly one region.
48. Drag **Category** from the Data pane onto the `ATTR(Region)` pill on the Marks card to replace it. The pill reads `ATTR(Category)` and every row shows **\***. Every store sells more than one category, so there is no single value.
49. Now drag **Category** from the Marks card to the **Rows** shelf, to the right of Store Name. The asterisks vanish and the table grows: 40 stores × 7 categories = **280 rows**. A dimension pill changes the level of detail; ATTR does not.
50. Press **Ctrl+Z** to return to the asterisk version, then drag **Region** back to **Text** as well, so the sheet shows both: `ATTR(Region)` resolved and `ATTR(Category)` as **\***.

> ✅ **Checkpoint B8:** 40 rows, Region column fully populated, Category column entirely asterisks. In step 49 the status bar reads **280 marks**.

---

## Part C: Several measures, dates in tables, and the scatter (views 9–10, ≈20 min)

### View 9: "Rule 9 – Measure Names and Measure Values"

51. **New Worksheet**. Rename it **Rule 9 – Measure Names and Measure Values**.
52. Drag **Order Date** to **Rows**. It arrives as blue `YEAR(Order Date)`: five headers.
53. Drag **Line Total** to the **Text** property. Five numbers appear.
54. Drag **Line Cost** from the Data pane and drop it directly **onto the numbers** in the view (the cursor shows a small table icon). Tableau replaces the single measure with **Measure Values** on Text and adds **Measure Names** to Columns. A **Measure Values** card appears below the Marks card listing `SUM(Line Total)` and `SUM(Line Cost)`.
55. Drag **Quantity** onto the Measure Values card, below the other two. Three columns now.
56. In the Measure Values card, right-click `SUM(Line Total)` → **Format...** and set Numbers to **Currency (Standard)**. Do the same for Line Cost. Set Quantity to **Number (Standard)** with 0 decimals.
57. Click the **Swap Rows and Columns** toolbar button (or **Ctrl+W**) to see the measures as rows and years as columns, then swap back.
58. Open the **Fit** dropdown on the toolbar and choose **Entire View**.

> ✅ **Checkpoint C9:** The table should read:

| Year | Line Total | Line Cost | Quantity |
|---|---|---|---|
| 2022 | $8,207,620.96 | $4,438,423.07 | 34,633 |
| 2023 | $9,366,952.25 | $5,064,807.41 | 39,625 |
| 2024 | $10,465,846.94 | $5,650,220.33 | 44,211 |
| 2025 | $11,815,659.61 | $6,370,355.47 | 49,357 |
| 2026 | $10,757,140.20 | $5,796,635.62 | 42,398 |

(Revenue by year table in REFERENCE_NUMBERS.md; 2026 is January to October only.)

### View 10: "Rule 10 – Detail decides how many marks"

59. **New Worksheet**. Rename it **Rule 10 – Detail decides how many marks**.
60. Drag **Quantity** to **Columns** and **Line Total** to **Rows**. With two continuous measures and no dimension you get a single mark: one circle at (210,224, $50,613,219.96). Status bar: **1 mark**.
61. Drag **Product Name** to **Detail** on the Marks card. The single circle explodes into **343 marks**, one per product. The mark type is Circle (Tableau picked it automatically for two measures).
62. Hover the top-right-most circle: Expedition Paddle 330.
63. Drag **Category** from the Data pane onto the **Product Name** pill on the Marks card to replace it. Now **7 marks**, one per category. Water Sports is far up the revenue axis; Apparel is furthest right on units.
64. Drag **Category** from Detail to **Color** so the seven circles are distinguishable, then increase mark size with the **Size** slider.
65. Open **Show Me** (top right). Notice which charts are lit for one dimension and two measures, and that the scatter plot is one of them. Hover a greyed-out chart to read its requirements. Close Show Me without clicking anything.
66. Right-click the sheet tab → **Duplicate as Crosstab**. A text table appears with Category on Rows and the two measures. Rename it **Rule 10 – crosstab**. Compare the numbers to the Revenue by category table in REFERENCE_NUMBERS.md.

> 📷 _Screenshot: seven colored circles, Water Sports high and left-of-centre, Apparel low and far right._

> ✅ **Checkpoint C10:** In step 62, Expedition Paddle 330 = **569 units, $803,626.14**. In step 63, Water Sports = (**27,084**, **$19,838,886.94**) and Apparel = (**34,451**, **$5,172,548.28**). Status bar reads 343 marks then 7 marks.

## Wrap-up

- **File → Save As**, choose **Tableau Packaged Workbook (.twbx)**, name it `Meridian-L1-M04.twbx`. On Tableau Public: **File → Save to Tableau Public As...**, name "Meridian L1 M04", then on the web page untick *Show Viz on Profile*.
- What you built: eleven sheets (ten rules plus one crosstab) that together demonstrate dimension vs measure, discrete vs continuous, aggregation, ATTR, Aggregate Measures, level of detail via Color and Detail, Measure Names/Values, date parts vs date values, swap, fit and crosstab.
- What's next: Module 05 opens this file and turns views 1, 3, 4 and 10 into finished charts for Marcus's Sales Overview.

## Stretch goals

1. On a duplicate of **Rule 4**, put **Region** on Rows to the left of Category and apply a **nested** sort (right-click Category → Sort... → Nested, by Line Total descending). In which regions does the inner order differ from the overall order, and which two categories swap? — *Answer:* The overall order is Water Sports, Camping, Climbing, Apparel, Hiking, Footwear, Accessories. Hiking and Footwear differ by only $857.62 overall ($4,873,910.96 vs $4,873,053.34), and with a nested sort they swap in **West** (Footwear $904,052 > Hiking $866,881) and **Mountain** (Footwear $444,832 > Hiking $437,544); East, Central and Online keep the overall order. Verify with a crosstab of Region × Category.
2. On **Rule 1**, sort Category by **SUM(Quantity)** without adding Quantity to the view (right-click Category → Sort... → Field, Quantity, Sum, descending). Which category is now first and which last? — *Answer:* Apparel first (34,451 units), Water Sports last (27,084 units). Revenue and units rank almost in opposite order.
3. On **Rule 3**, change the continuous pill to **Exact Date** and read the status bar. How many marks, and why? — *Answer:* 1,765 marks, one per distinct order date between 2022-01-01 and 2026-10-31 (every day in the range has at least one sale; 4 years × 365 + 1 leap day + 304 days of 2026 = 1,765). Exact Date does no truncation at all.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Dragging Order Date to Columns gives five bars, not a line | The pill is the discrete YEAR date part (blue) | Right-click the pill and choose Month from the second (continuous, green) block, or Exact Date |
| Line Total on a shelf shows no SUM( ) and the view is slow or full of overlapping marks | Analysis → Aggregate Measures is unticked | Tick **Analysis → Aggregate Measures** |
| Region on Color produces no segments; all bars stay solid | You dropped Region on Tooltip or Filters instead of Color | Check the Marks card; drag the pill to the Color property |
| Count of Customer ID shows 169,502 | COUNT counts rows, not people | Use COUNTD (right-click pill → Measure → Count (Distinct)) |
| ATTR(Region) shows * for some stores | A store maps to two regions, usually because the relationship uses the wrong key | On the Data Source page confirm Sales–Stores relates on Store ID = Store ID only |
| Measure Values table shows one column per year instead of one per measure | Measure Names landed on Rows | Drag Measure Names from Rows to Columns, or Swap Rows and Columns |
| Field names look like `LineTotal` with no space | The data source did not get the Module 02 renames | Rename the fields (right-click → Rename) using the Module 2 table; the lab steps are otherwise identical |

## Answer key

All formulas used in this lab, in order:

```tableau
// Line Count
COUNT([Order Line ID])

// Order Count
COUNTD([Order ID])

// Customer Count
COUNTD([Customer ID])
```

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A1 | Water Sports $19,838,886.94; Accessories $2,805,470.07 | REFERENCE_NUMBERS, revenue by category |
| A2 | Water Sports 2025 $4,634,831.55; 2026 $4,601,405.60 | REFERENCE_NUMBERS, year × category |
| A3 | July 2025 $1,590,105.83; all Julys $6,785,046.04 | REFERENCE_NUMBERS monthly table; SUM(LineTotal) where month = 7 |
| B4 | Water Sports / Online $8,479,866.43 | SUM(LineTotal) where Category = Water Sports and Region = Online |
| B5 | AVG(Line Total) $298.60; Water Sports $909.71; Accessories $112.73 | Mean of LineTotal over 169,502 lines (and per category) |
| B6 | 169,502 / 108,695 / 22,726 | REFERENCE_NUMBERS grand totals |
| B7 | 8 marks summing to $2,067.87 | Rows where StoreID = S016 and OrderDate in Feb 2025 |
| B8 | 40 rows; Region resolved, Category = *; 280 marks with Category on Rows | 40 stores × 7 categories |
| C9 | Yearly table above | REFERENCE_NUMBERS revenue by year (Line Cost = Cost column, Quantity = Units) |
| C10 | 343 marks then 7; Expedition Paddle 330 = 569 units, $803,626.14 | Products table has 343 rows, all sold; top product from REFERENCE_NUMBERS |
