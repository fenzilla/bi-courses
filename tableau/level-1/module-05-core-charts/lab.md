# Lab 05: Marcus's Sales Overview worksheets

**Course:** Tableau · Level 1 · Module 05
**Time:** 75–90 minutes (Part A ≈ 35 min, Part B ≈ 45 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Give me one worksheet per question: how revenue is trending, which categories and subcategories carry us, whether volume turns into margin, where my best stores are, and whether margin % is holding up as revenue grows."
**You will build:** seven named worksheets (Revenue Trend, Revenue by Category, Category × Year, Units vs Margin, Store Map, Revenue & Margin %, Subcategory Treemap) that Module 6 makes interactive and Module 9 assembles into a dashboard.
**Start from:** `Meridian-L1-M04.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M05.twbx`

## Before you start

- Files needed: none new. `Meridian-L1-M04.twbx` already contains the extract built from `shared-data/data/L1-core/` (`sales_monthly/` union related to `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`).
- Field names below are the spaced names from Module 2 (`Order Date`, `Line Total`, `Line Cost`, `Store Name`). If you rejoin, rename the fields the same way before you start.
- Concepts from the lecture this lab exercises, in order: choosing a chart by question (slides "From question to chart", "What Show Me needs before it will build each chart"); continuous vs discrete dates and axis formatting ("Horizontal vs vertical bars", "Stacked vs side-by-side bars", "Date parts, date values and exact dates", "Lines, areas and formatting the axes", "Demo: Marcus's revenue trend"); dual axis and the Synchronize decision ("Building a dual-axis combination chart", "When to synchronize, and when not", "Demo: revenue bars with a margin % line"); scatter, highlight table, treemap ("Scatter plots: two measures, one mark per thing", "Highlight table vs heat map", "Treemap vs packed bubbles"); geographic roles and symbol maps on provided coordinates ("How a field becomes a map", "Symbol map vs filled map", "Map layers, background styles and Map Options", "Generated vs provided coordinates, and unknown locations", "Demo: the store symbol map").
- **Tableau Public users:** everything in this lab works in Tableau Public. Save with **File → Save to Tableau Public As...** as "Meridian L1 M05" and, on your profile, toggle the viz to hidden.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv` and `stores.csv` from the left onto the canvas to create **relationships** (the orange "noodles"). Confirm the relationship fields are `ProductID` = `ProductID` and `StoreID` = `StoreID`.
3. Rename the fields with spaces as in the Module 2 rename table (right-click the field in the Data pane → **Rename**): at minimum `OrderDate` → `Order Date`, `LineTotal` → `Line Total`, `LineCost` → `Line Cost`, `StoreName` → `Store Name`, `StoreID` → `Store ID`. Name the data source **Meridian Sales**.
4. Click **Sheet 1**. You can now start Part A. You will not have the Module 3 hierarchies or groups; this lab does not need them.

---

## Part A: Trend, bars and the highlight table (≈35 min)

### A1. Revenue Trend (line chart)

1. Open `Meridian-L1-M04.twbx`. Click the **New Worksheet** icon at the bottom (or **Worksheet → New Worksheet**).
2. Drag **Order Date** from the Data pane to **Columns**. The pill reads `YEAR(Order Date)` and is blue.
3. Right-click the pill. Scroll to the **second** block of the menu (the green, continuous date values) and choose **Month** (the one shown as "May 2015" style, not "May"). The pill turns green and reads `MONTH(Order Date)`.
4. Drag **Line Total** to **Rows**. The Marks card should read **Automatic** and draw a line. If it does not, open the mark type dropdown on the Marks card and choose **Line**.
5. Right-click the vertical axis → **Format...**. In the Format pane, on the **Axis** tab under **Scale → Numbers**, choose **Currency (Custom)**, set **Decimal places** to 1 and **Display Units** to **Millions (M)**. The axis now reads $0.5M, $1.0M, $1.5M.
6. Right-click the date axis along the bottom → **Format...** → under **Scale → Dates** choose **Custom** and type `mmm yyyy`.
7. Double-click the sheet tab at the bottom and rename it **Revenue Trend**.

> 📷 _Screenshot: a single green line of 58 monthly points from Jan 2022 to Oct 2026, with a $-in-millions axis and visible summer peaks each year._

> ✅ **Checkpoint A1:** The line has **58** points (one per month, 2022-01 to 2026-10). Hover the **July 2025** point: the tooltip shows **$1,590,105.83** (REFERENCE_NUMBERS monthly table). The highest point is **July 2026 at $1,667,118.48** and the lowest is **February 2023 at $310,026.09** (SUM of Line Total by month, same method). If you see 12 points labelled January–December, you picked the discrete Month: go back to step 3.

### A2. Revenue by Category (sorted horizontal bar)

8. **Worksheet → New Worksheet**.
9. Drag **Category** to **Rows** and **Line Total** to **Columns**. Tableau draws horizontal bars.
10. Click the **Sort descending** button on the toolbar (the bar icon with a downward arrow), or hover the `Category` header and click the small sort icon until Water Sports is at the top.
11. On the Marks card click **Label** and tick **Show mark labels**. (Alternatively press the **T** button on the toolbar.)
12. Right-click **Line Total** in the Data pane → **Default Properties → Number Format → Currency (Custom)**, Decimal places 0. This formats the labels here and in every later sheet.
13. Rename the sheet **Revenue by Category**.

> ✅ **Checkpoint A2:** Seven bars, top to bottom: Water Sports **$19,838,887**, Camping **$7,476,683**, Climbing **$5,572,668**, Apparel **$5,172,548**, Hiking **$4,873,911**, Footwear **$4,873,053**, Accessories **$2,805,470** (REFERENCE_NUMBERS "Revenue by category", rounded to whole dollars by the format you set). Note how close Hiking and Footwear are; the sort still puts Hiking first.

### A3. Category × Year (highlight table)

14. **Worksheet → New Worksheet**.
15. Drag **Order Date** to **Columns**. Leave it as the blue, discrete `YEAR(Order Date)`.
16. Drag **Category** to **Rows**.
17. Drag **Line Total** onto the **Text** (label) target of the Marks card. You now have a 5 × 7 crosstab.
18. On the Marks card, change the mark type dropdown from **Automatic** to **Square**.
19. Drag **Line Total** from the Data pane onto **Color** on the Marks card. The cells fill with a sequential palette; the number stays visible. (Show Me's **highlight table** button does steps 17–19 in one click, but it may rearrange your shelves. Check that Year is still on Columns.)
20. Rename the sheet **Category × Year** (type the × with Alt+0215 on Windows, Option+Shift+V on Mac; copy it from this file if that is easier). Later modules refer to the sheet as **Category × Year**; if you typed a plain x, the name **Category x Year** means the same sheet, but rename it now so the names match exactly.

> 📷 _Screenshot: a 5-row by 7-column grid of coloured squares with dollar labels; the Water Sports column is darkest in every row._

> ✅ **Checkpoint A3:** The cells match the REFERENCE_NUMBERS "Revenue by year × category" table (your labels show whole dollars because of step 12):

| Year | Accessories | Apparel | Camping | Climbing | Footwear | Hiking | Water Sports |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2022 | 461,713.59 | 885,457.89 | 1,274,521.48 | 897,693.20 | 806,291.58 | 781,034.05 | 3,100,909.17 |
| 2023 | 551,256.78 | 999,704.63 | 1,428,997.29 | 1,041,064.40 | 909,307.05 | 912,583.97 | 3,524,038.13 |
| 2024 | 602,224.04 | 1,106,918.26 | 1,543,795.22 | 1,184,058.99 | 1,025,479.32 | 1,025,668.62 | 3,977,702.49 |
| 2025 | 678,701.53 | 1,247,188.08 | 1,718,974.56 | 1,286,883.95 | 1,127,845.58 | 1,121,234.36 | 4,634,831.55 |
| 2026 | 511,574.13 | 933,279.42 | 1,510,394.27 | 1,162,967.01 | 1,004,129.81 | 1,033,389.96 | 4,601,405.60 |

> The darkest cell is Water Sports 2025 ($4,634,831.55); the lightest is Accessories 2022 ($461,713.59). 2026 is Jan–Oct only, which is why most 2026 cells are lighter than 2025.

---

## Part B: Scatter, map, dual axis and treemap (≈45 min)

### B1. Two calculated fields

You need a margin measure for the scatter and for the dual-axis chart. These are **aggregate** calculations (every field is wrapped in SUM), which is why they are correct at any level of detail. Module 7 explains the mechanics; today just copy them exactly.

21. **Analysis → Create Calculated Field...**. Name it `Gross Margin` and enter:

```tableau
SUM([Line Total]) - SUM([Line Cost])
```

22. Click **OK**. Create a second calculated field named `Margin %`:

```tableau
[Gross Margin] / SUM([Line Total])
```

23. Right-click **Margin %** in the Data pane → **Default Properties → Number Format → Percentage**, Decimal places **2**.

> ✅ **Checkpoint B1:** On a blank worksheet, double-click **Gross Margin**: the single number is **$23,292,778** (grand total margin, REFERENCE_NUMBERS). Double-click **Margin %** on the same sheet: **46.02%**. Delete this scratch sheet (right-click the tab → **Delete Sheet**) or keep it; Module 6 does not mind extra sheets but the seven named ones must exist.

### B2. Units vs Margin (scatter plot)

24. **Worksheet → New Worksheet**.
25. Drag **Quantity** to **Columns**. The pill reads `SUM(Quantity)` and is green.
26. Drag **Gross Margin** to **Rows**. You see a single mark: the level of detail is the whole data set.
27. Drag **Subcategory** onto **Detail** on the Marks card. The view breaks into **35** marks, one per subcategory.
28. Drag **Category** onto **Color** on the Marks card. The marks take seven colours.
29. If the mark type is not already a circle, set the Marks card dropdown to **Circle**.
30. Open the **Analytics** pane (tab next to Data, top left). Drag **Trend Line** onto the view and drop it on the **Linear** box. A trend line appears. Right-click the line → **Describe Trend Model** to see the fit, then **Close**. (This is a preview; Module 10 covers analytics objects.)
31. Rename the sheet **Units vs Margin**.

> 📷 _Screenshot: 35 coloured circles, Water Sports marks far above the rest at the top of the chart, a faint linear trend line, SUM(Quantity) on the x-axis and Gross Margin on the y-axis._

> ✅ **Checkpoint B2:** 35 marks. Hover the top mark: **Kayaks** (Water Sports), **6,175 units**, Gross Margin **$2,363,493**. The lowest mark is **Water Bottles** (Accessories), **6,415 units**, Gross Margin **$211,865**. The right-most mark (most units) is **Fleece** (Apparel) at **7,291 units**. (SUM of Quantity and SUM(Line Total) − SUM(Line Cost) by Subcategory, same method as REFERENCE_NUMBERS.) Volume is remarkably flat across subcategories (about 5,000–7,300 units); margin is what separates them.

### B3. Store Map (symbol map on provided coordinates)

Meridian's Stores table already contains **Latitude** and **Longitude**. You will use them instead of letting Tableau geocode City or State.

32. **Worksheet → New Worksheet**.
33. In the Data pane, right-click **Latitude** → **Geographic Role → Latitude**. Right-click **Longitude** → **Geographic Role → Longitude**. Each field now shows a small globe icon.
34. Drag **Longitude** to **Columns** and **Latitude** to **Rows**. A background map appears with a single mark in the middle of the US (the pills read `AVG(Longitude)` and `AVG(Latitude)`: with nothing on Detail, Tableau averages all 40 stores into one point).
35. Drag **Store Name** onto **Detail** on the Marks card. You now have 40 marks.
36. Drag **Line Total** onto **Size**. One enormous circle swallows Denver. That is **WEB**: the online store has no physical location, so the Stores table carries Meridian's Denver head-office coordinates as a placeholder, and all $21,886,208.83 of online revenue lands on that one point. It would hide the Colorado stores and make every physical store look tiny.
37. Drag **Channel** to the **Filters** shelf. In the dialog, tick **Store** only (WEB is the only `Online` channel row) and click **OK**. 39 marks remain. (Alternative: right-click the WEB circle → **Exclude**.)
38. Drag **Region** onto **Color**.
39. Click **Size** on the Marks card and drag the slider left a little so bubbles in Colorado and California do not overlap too much.
40. **Map → Map Layers**. In the pane, set **Style** to **Light**, push **Washout** to about 50%, and under **Map Layers** keep only **Base**, **Coastlines** and **State/Province Borders** and **State/Province Names** ticked.
41. **Map → Map Options**: untick **Show Map Search** and **Show View Toolbar** (Marcus's dashboard does not need them); leave **Allow Pan and Zoom** ticked.
42. Rename the sheet **Store Map**.

> 📷 _Screenshot: a light grey US map with 39 circles in four colours (West, Mountain, Central, East), no mark over Denver larger than its neighbours, and no "unknown" indicator in the bottom-right corner._

> ✅ **Checkpoint B3:** **39** marks, no "n unknown" indicator (provided coordinates are never geocoded). The three largest circles, by SUM(Line Total): **Meridian Grand Rapids** (Central) **$823,480.17**, **Meridian Colorado Springs** (Mountain) **$811,368.66**, **Meridian Bozeman** (Mountain) **$811,083.59** (REFERENCE_NUMBERS "Top 10 stores", excluding WEB). The smallest is Meridian Portland at $242,526.19 (opened 2024).

### B4. Revenue & Margin % (dual-axis bar + line)

43. **Worksheet → New Worksheet**.
44. Drag **Order Date** to **Columns**; leave it as the blue discrete `YEAR(Order Date)`.
45. Drag **Line Total** to **Rows**. Set the Marks card type to **Bar** if it is not already.
46. Drag **Margin %** to **Rows**, dropping it to the right of the `SUM(Line Total)` pill. You now see two charts stacked vertically.
47. Right-click the **Margin %** pill on Rows → **Dual Axis**. The two charts merge and a second axis appears on the right. Both measures probably turn into circles or overlapping bars; that is expected.
48. On the Marks card you now have three tabs: **All**, **SUM(Line Total)** and **AGG(Margin %)**. Click the **SUM(Line Total)** tab and set the mark type to **Bar**. Click the **AGG(Margin %)** tab and set the mark type to **Line**.
49. Still on the **AGG(Margin %)** tab, click **Label** → tick **Show mark labels**. The line points read 45.92%, 45.93%, 46.01%, 46.09%, 46.11%.
50. If Tableau placed **Measure Names** on Color, leave it: it colours the bars and the line differently. Otherwise click **Color** on the AGG(Margin %) tab and choose a contrasting colour.
51. **Do not synchronize the axes.** Right-click the right-hand axis once and look at the menu: **Synchronize Axis** is there. Leave it unticked. Revenue is in dollars (up to $12M) and Margin % is a fraction (0.46); on one shared scale the line would sit flat on the zero baseline. Different units, independent axes.
52. Right-click the right-hand axis → **Edit Axis...** and set the title to `Margin %`. Close. Right-click the left axis → **Edit Axis...** → title `Revenue`.
53. Rename the sheet **Revenue & Margin %**.

> 📷 _Screenshot: five bars rising from 2022 to 2025 with a lower 2026 bar, a nearly flat line across the top labelled 45.92% through 46.11%, dollar axis on the left and percent axis on the right._

> ✅ **Checkpoint B4:** Bars read (hover): 2022 **$8,207,620.96**, 2023 **$9,366,952.25**, 2024 **$10,465,846.94**, 2025 **$11,815,659.61**, 2026 **$10,757,140.20** (Jan–Oct). Line labels: **45.92%, 45.93%, 46.01%, 46.09%, 46.11%** (REFERENCE_NUMBERS "Revenue by year", Margin % column). Margin is holding steady, which is Marcus's answer. If your line labels show 0.46, redo step 23.

### B5. Subcategory Treemap

54. **Worksheet → New Worksheet**.
55. In the Data pane, click **Subcategory**, then Ctrl-click (Cmd-click on Mac) **Line Total** so both are selected.
56. Open **Show Me** (top right) and click **treemap**. Tableau puts `SUM(Line Total)` on both **Size** and **Color**, and **Subcategory** on **Label** and **Detail**.
57. If labels are not showing, click **Label** on the Marks card and tick **Show mark labels**. Small rectangles will not fit a label; that is normal.
58. Optional: drag **Category** onto **Detail** above Subcategory to nest the rectangles by category. (If this changes the layout in a way you dislike, remove it; Module 6 only needs the subcategory level.)
59. Rename the sheet **Subcategory Treemap**.

> ✅ **Checkpoint B5:** **35** rectangles. Top-left (largest, darkest): **Kayaks $4,903,818**. Smallest: **Water Bottles $487,115**. Water Sports' five subcategories (Kayaks, Dry Bags, PFDs, and two more) together fill about 39% of the area, matching the 39.20% category share in REFERENCE_NUMBERS.

---

## Wrap-up

- **File → Save As...** → `Meridian-L1-M05.twbx` (choose **Tableau Packaged Workbook**). Tableau Public: **Save to Tableau Public As...** → "Meridian L1 M05", then hide it on your profile.
- Confirm the seven sheet tabs, left to right: **Revenue Trend**, **Revenue by Category**, **Category × Year**, **Units vs Margin**, **Store Map**, **Revenue & Margin %**, **Subcategory Treemap**.
- What you built: a chart for each of Marcus's questions, each chosen by the shape of the answer; two aggregate calculated fields reused across sheets; a map on provided coordinates with the WEB placeholder filtered out; a dual axis with deliberately independent axes.
- What's next: Module 6 opens this file and adds a Region filter applied to all seven worksheets, a Top N parameter, a context filter and a "Select measure" parameter.

## Stretch goals

1. **Stacked area of revenue by Category over month.** Duplicate **Revenue Trend** (right-click tab → **Duplicate**), set the mark type to **Area**, drag **Category** to **Color**. Tableau stacks the areas by default (**Analysis → Stack Marks → On**). — *Answer:* The top edge equals the single line from Revenue Trend. Hover the Water Sports band in **July 2025**: **$888,515.65** of that month's $1,590,105.83 (SUM of Line Total by month and category, same method). Notice how hard it is to compare the Hiking band ($134,437.32) across months when it floats on top of Camping; that is the stacked-chart weakness from the lecture.
2. **Filled map by State.** New worksheet; double-click **State** (it already has the State/Province geographic role). Tableau builds a symbol map; open **Show Me** and click **filled map**. Drag **Line Total** to **Color**. Add **Channel** to Filters = Store, so WEB's Colorado placeholder does not inflate CO. — *Answer:* **27** states shaded. Darkest: **California $3,095,628.83**, then **Colorado $2,318,657.84**, then **Pennsylvania $1,561,465.17** (SUM of Line Total by State, physical stores only). Without the Channel filter, Colorado would show $24.2M.
3. **Side-by-side years.** Duplicate **Revenue by Category**, drag **Order Date** (discrete Year) to **Rows** to the left of Category, then swap to put Year on Columns beside Category. — *Answer:* 35 bars; every bar starts at zero, so Climbing 2024 ($1,184,058.99) can be compared with Climbing 2025 ($1,286,883.95) directly, which the stacked version cannot do.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| **Dual Axis** is greyed out in the pill menu | Only one measure on the shelf, or you right-clicked the first pill | Make sure two measure pills sit on Rows; right-click the **second** one |
| **Synchronize Axis** is greyed out (if you try it in the stretch) | The two measures have different data types (e.g. integer Quantity vs decimal Line Total) | Wrap one in `FLOAT()` in a calculated field; for the lab chart you do not synchronize anyway |
| Map shows "**1 unknown**" or "**n unknown**" bottom-right | You mapped **City** or **State** and Tableau could not geocode a name, or a geographic role is wrong | Use the provided **Latitude/Longitude** (step 33); or click the indicator → **Edit Locations**. Never choose *Show Data at Default Position* |
| Map shows one mark in the middle of the country | Nothing on **Detail**, so AVG(Latitude)/AVG(Longitude) collapse to one point | Drag **Store Name** (or **Store ID**) to Detail |
| Trend line shows 12 months labelled January–December | Discrete **Month** date part chosen (blue pill) | Right-click the pill and pick **Month** from the second, green block |
| Scatter shows one dot | No dimension on Detail | Drag **Subcategory** to **Detail** |
| Margin % shows **0.46** or **4602%** | Default number format not set, or set as percentage on a field already multiplied | Right-click **Margin %** → Default Properties → Number Format → Percentage, 2 decimals; formula must be `[Gross Margin] / SUM([Line Total])` with no `* 100` |
| Wrong aggregation: axis labelled **AVG(Line Total)** or **CNT(Quantity)** | Default aggregation changed, or you dropped the field with the right mouse button | Right-click the pill → **Measure → Sum** |
| Error "Cannot mix aggregate and non-aggregate arguments" | `Gross Margin` written as `[Line Total] - [Line Cost]` (row-level) and then used inside `Margin %` | Use `SUM([Line Total]) - SUM([Line Cost])` exactly as in step 21 |

## Answer key

All formulas used in this lab, in order:

```tableau
// Gross Margin  (aggregate calculation)
SUM([Line Total]) - SUM([Line Cost])

// Margin %  (default number format: Percentage, 2 decimals)
[Gross Margin] / SUM([Line Total])
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | 58 monthly points; Jul 2025 = $1,590,105.83; peak Jul 2026 = $1,667,118.48; trough Feb 2023 = $310,026.09 |
| A2 | Water Sports $19,838,886.94 · Camping $7,476,682.82 · Climbing $5,572,667.55 · Apparel $5,172,548.28 · Hiking $4,873,910.96 · Footwear $4,873,053.34 · Accessories $2,805,470.07 |
| A3 | 5 × 7 grid matching the "Revenue by year × category" table; max Water Sports 2025 $4,634,831.55; min Accessories 2022 $461,713.59 |
| B1 | Gross Margin $23,292,778.06; Margin % 46.02% |
| B2 | 35 marks; Kayaks 6,175 units / $2,363,492.97; Water Bottles 6,415 units / $211,865.10; Fleece 7,291 units (most) |
| B3 | 39 marks, no unknowns; Grand Rapids $823,480.17, Colorado Springs $811,368.66, Bozeman $811,083.59 |
| B4 | Bars $8,207,620.96 / $9,366,952.25 / $10,465,846.94 / $11,815,659.61 / $10,757,140.20; line 45.92% / 45.93% / 46.01% / 46.09% / 46.11% |
| B5 | 35 rectangles; Kayaks $4,903,817.80 largest; Water Bottles $487,114.91 smallest |
| Stretch 1 | Water Sports, Jul 2025 = $888,515.65 |
| Stretch 2 | 27 states; CA $3,095,628.83, CO $2,318,657.84, PA $1,561,465.17 |
| Stretch 3 | 35 bars; Climbing 2024 $1,184,058.99 vs 2025 $1,286,883.95 |
