# Lab 08: Marcus's Sales Overview

**Course:** Power BI · Level 1 · Module 08
**Time:** 75–90 minutes (Part A ≈ 35 min, Part B ≈ 40 min, Part C ≈ 10 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "I want one place where I can see how sales are doing overall, by month, by category and by store, and then a second page that lets me dig into products. I need to be able to pick a year and a region."
**You will build:** a two-page report, **Overview** and **Products**, using the core visuals from the Module 8 lecture, formatted and filtered.
**Start from:** `Meridian-L1-M07.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M08.pbix`

## Before you start

- Files needed: only `Meridian-L1-M07.pbix`. No new data is loaded in this lab.
- Concepts from the lecture this lab exercises, in the order you will use them:
  - Choosing a visual by question type (the "Six kinds of question" and "Question to visual: the reference mapping" slides)
  - The Visualizations pane and field wells; card visuals (the "The Visualizations pane" and "One number, three visuals" slides)
  - Bar vs column; line chart with a date hierarchy (the "Bar or column?", "Lines, areas and the combo chart" and "Demo: revenue by month as a line chart" slides)
  - Donut charts and when they are acceptable (the "Pie, donut and treemap: use sparingly" slide)
  - Table vs matrix; stepped layout; slicer styles (the "Table vs matrix", "Building the Category by Year matrix" and "Slicer styles" slides)
  - Bubble map and data categories (the "Map visuals" and "Data categories" slides)
  - Format pane; titles, data labels, axes, legends, gridlines; conditional formatting (the "Anatomy of the Format pane", "Five formatting elements on every chart" and "Conditional formatting on tables and matrices" slides)
  - Filter scopes and types, including Top N (the "Three filter scopes" and "Four filter types" slides)
- Your model must have these measures in the `_Measures` table from Module 7: **Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Line Count, Average Order Value, Lines per Order, Average Discount, Customer Count, Revenue per Customer**.
- Module 9 opens the file you save here and expects two pages named exactly **Overview** and **Products**. Spell them that way.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` from `shared-data/data/L1-core/` with **Home → Get data → Text/CSV** (five separate queries, **Load** each).
2. In **Model view**, create the four relationships: `Sales[ProductID] → Products[ProductID]`, `Sales[StoreID] → Stores[StoreID]`, `Sales[CustomerID] → Customers[CustomerID]`, `Sales[OrderDate] → Dates[Date]`. All many-to-one, single direction.
3. Select the Dates table and use **Table tools → Mark as date table** on `Dates[Date]`. Turn off auto date/time in **File → Options and settings → Options → Current file → Data load**.
4. In the Dates table, select `MonthName` and set **Column tools → Sort by column → MonthNumber**. Create a hierarchy: right-click `Dates[Year]` → **Create hierarchy**, then drag `Quarter` and `MonthName` into it. Rename it **Calendar**, the name Module 6 gave it.
5. Create a measure table: **Home → Enter data**, one column, name it `_Measures`, **Load**. Then create at least these measures (right-click `_Measures` → **New measure**):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Average Discount = AVERAGE ( Sales[Discount] )
```

6. Format `Total Revenue`, `Total Cost` and `Gross Margin` as Currency with 2 decimals, `Margin %` and `Average Discount` as Percentage with 2 decimals, `Units Sold` and `Order Count` as Whole number with thousands separator. Save as `Meridian-L1-M07.pbix` and continue.

---

## Part A: the Overview page (≈35 min)

### A1. Set up the page and the four cards

1. Open `Meridian-L1-M07.pbix`. In **Report view**, double-click the tab of the first page at the bottom of the canvas and rename it **Overview**. (If you have leftover visuals from Module 7 on it, delete them or add a new page with the **+** button and rename that one.)
2. Click an empty part of the canvas so nothing is selected. In the **Visualizations** pane, click the **Card** icon. (Use the classic card; if your release shows both **Card** and **Card (new)**, either is fine, but use the same one for all four.)
3. In the **Data** pane, expand `_Measures` and tick **Total Revenue**. It lands in the card's **Fields** well.
4. Repeat steps 2–3 three more times to make cards for **Gross Margin**, **Margin %** and **Order Count**. Line the four cards up in a row across the top of the page.
5. Select the Total Revenue card. Open **Format visual** (the paintbrush icon in the Visualizations pane) → **Visual → Callout value** and set **Display units** to **Millions** and **Value decimal places** to **2**. Do the same for the Gross Margin card. Leave Margin % and Order Count on **Auto**.
6. With each card selected, go to **Format visual → General → Title**, turn Title **On**, and type a title: `Total Revenue`, `Gross Margin`, `Margin %`, `Orders`. Then under **Visual → Category label**, turn the category label **Off** so the title is the only label.

> 📷 _Screenshot: four cards across the top reading $50.61M, $23.29M, 46.02% and 108,695._

> ✅ **Checkpoint A1:** With nothing selected and no slicers yet, the cards read **$50.61M**, **$23.29M**, **46.02%** and **108,695** (SUM of LineTotal, SUM of LineTotal − SUM of LineCost, their ratio, DISTINCTCOUNT of OrderID). Hover a card to see the full value **$50,613,219.96** in the tooltip.

### A2. Revenue by month: the line chart (repeat of the demo)

7. Click an empty part of the canvas, then click the **Line chart** icon.
8. Tick **Total Revenue** in `_Measures`. It lands in **Y-axis**.
9. In the **Data** pane, expand **Dates** and drag the **Calendar** hierarchy (Year > Quarter > MonthName, built in Module 6) into the **X-axis** well. The chart shows five points, one per year.
   - *If the hierarchy is missing:* drag `Dates[Year]`, then `Dates[Quarter]`, then `Dates[MonthName]` into **X-axis** in that order. Three fields in one well behave as a hierarchy.
10. In the visual header (hover the top-right of the chart), click the **Expand all down one level in the hierarchy** icon (the forked arrow) **twice**. The axis now shows 58 month points, from 2022 Qtr 1 Jan to 2026 Qtr 4 Oct.
11. Open **Format visual → Visual → X-axis**. Look at **Type**. If **Continuous** is offered, select it so months are spaced by time; if only **Categorical** is available (this happens when the expanded level is a text column such as MonthName), leave it as Categorical. Either is acceptable for this lab; the checkpoint is the same.
12. Still in **X-axis**, turn **Title** off. Under **Y-axis**, set **Display units** to **Millions** and **Value decimal places** to **1**; turn the Y-axis **Title** off.
13. Under **Visual → Gridlines**, set the horizontal gridline **Color** to a light gray. Under **Visual → Legend**, turn Legend **Off** (there is one series).
14. Under **General → Title**, type `Revenue by month, 2022 to 2026`.
15. Resize the chart so it spans the left two-thirds of the page under the cards.

> 📷 _Screenshot: a line with a summer hump and a December spike each year; the highest point is July 2025._

> ✅ **Checkpoint A2:** Hover the July 2025 point. The tooltip shows **Total Revenue $1,590,105.83** (SUM of LineTotal for OrderDate in July 2025). The Jan 2024 point is **$409,789.24**.

### A3. Revenue by category: the clustered bar

16. Click an empty part of the canvas, then click the **Clustered bar chart** icon (horizontal bars).
17. Tick **Total Revenue** (→ **X-axis**) and then expand **Products** and tick **Category** (→ **Y-axis**).
18. Hover the visual header and click **More options (…) → Sort axis**. Make sure **Total Revenue** is the sort field and the order is **Sort descending**. Water Sports should be the top bar.
19. **Format visual → Visual → Data labels**: turn **On**; set **Display units** to **Millions** and **Value decimal places** to **1**.
20. **Visual → X-axis**: turn the whole X-axis **Off** (the labels now carry the values). **Visual → Y-axis → Title**: off. **Visual → Gridlines**: off.
21. **General → Title**: `Revenue by category`.
22. Place the bar chart to the right of the line chart.

> 📷 _Screenshot: seven horizontal bars, Water Sports longest at $19.8M, Accessories shortest at $2.8M._

> ✅ **Checkpoint A3:** With no filters, hover the **Water Sports** bar: **$19,838,886.94**. The full set (SUM of LineTotal by Products[Category]) is:

| Category | Total Revenue |
|---|---|
| Water Sports | $19,838,886.94 |
| Camping | $7,476,682.82 |
| Climbing | $5,572,667.55 |
| Apparel | $5,172,548.28 |
| Hiking | $4,873,910.96 |
| Footwear | $4,873,053.34 |
| Accessories | $2,805,470.07 |

### A4. Revenue by store city: the bubble map

23. First, confirm the data categories. In the **Data** pane, select `Stores[City]`. On the ribbon, **Column tools → Data category**: set to **City**. Select `Stores[State]` and set **Data category** to **State or Province**. Select `Stores[Country]` and set it to **Country**. (Module 5 may have already set these; a small globe icon beside the column name means it is done.)
24. Click an empty part of the canvas, then click the **Map** icon (the bubble map, not Filled map).
25. Drag `Stores[State]` into the **Location** well, then drag `Stores[City]` into **Location** *below* State. Two fields make a location hierarchy. State above City matters here: Meridian has a Portland store in Oregon (S002) and another in Maine (S038), and a City-only map would merge them into one bubble.
26. Tick **Total Revenue**; it lands in **Bubble size**.
27. In the visual header, click **Expand all down one level in the hierarchy** once so bubbles are drawn per city rather than per state.
28. The online store `WEB` is recorded with Meridian's head-office address in Denver, CO, so without a filter it would add $21.9M to the Denver bubble and dwarf every store. Exclude it. With the map selected, open the **Filters** pane (the arrow at the right edge of the canvas). Under **Filters on this visual**, drag `Stores[Channel]` from the Data pane into the **Add data fields here** box, keep **Basic filtering**, and tick **Store** only.
29. Drag `Stores[StoreName]` into the **Tooltips** well so a hover names the store.
30. **General → Title**: `Revenue by store`. Place the map below the line chart, filling the lower left.

> 📷 _Screenshot: bubbles over 39 US cities, two separate Portland bubbles, and a modest Denver bubble (the WEB store excluded)._

> ✅ **Checkpoint A4:** Hover the **Grand Rapids** bubble: **$823,480.17**, the largest physical store (SUM of LineTotal by StoreID = S025). Hover **Denver**: it should show only the physical store's revenue, **$781,737.50** (Meridian Denver, S013; Module 9 uses this store for its drill-through test), not $21.9M. If it shows a huge Denver bubble or a single Portland bubble, see Troubleshooting.

### A5. Year and Region slicers

31. Click an empty part of the canvas, then click the **Slicer** icon. Tick `Dates[Year]`. It arrives as a **Between** range slider.
32. **Format visual → Visual → Slicer settings → Options → Style**: choose **Dropdown**. Under **Slicer settings → Selection**, turn **Single select** **On** and **Show "Select all" option** **Off**.
33. **General → Title**: on, text `Year`. Resize to a single line and place it at the top-right of the page, beside the cards.
34. Click an empty part of the canvas, click **Slicer** again, and tick `Stores[Region]`. It appears as a vertical **List** with five values: Central, East, Mountain, Online, West.
35. Keep the List style. Under **Selection**, leave **Multi-select with Ctrl** on and turn **Show "Select all" option** **On**. **General → Title**: `Region`. Place it under the Year slicer, to the right of the bar chart.
36. Test: in the Year dropdown choose **2025**. Every visual on the page changes. Clear it with the eraser icon in the slicer header.

> 📷 _Screenshot: Overview page with four cards, line chart, bar chart, map, a Year dropdown and a Region list._

> ✅ **Checkpoint A5:** With **Year = 2025** selected in the dropdown and no Region selected, the Total Revenue card reads **$11.82M** and its tooltip reads **$11,815,659.61** (SUM of LineTotal for Year 2025). Hover the Water Sports bar: **$4,634,831.55** (2025 revenue by category). With Year cleared and **Region = Online** selected, the Total Revenue card reads **$21,886,208.83** and the map is empty (WEB is filtered out of the map by its visual-level filter).

37. Clear both slicers. **File → Save** (keep the name for now; you will Save As at the end).

---

## Part B: the Products page (≈40 min)

### B1. New page and the Category by Year matrix

38. Click the **+** tab at the bottom of the canvas to add a page. Double-click its tab and rename it **Products**.
39. Click the **Matrix** icon in the Visualizations pane.
40. Drag `Products[Category]` into **Rows**, then `Products[Subcategory]` into **Rows** below it.
41. Drag `Dates[Year]` into **Columns**.
42. Tick **Total Revenue** and then **Margin %** so both appear in **Values**, in that order.
43. In the visual header, click **Expand all down one level in the hierarchy** once. Every category now shows its five subcategories.
44. **Format visual → Visual → Row headers → Options**: turn **Stepped layout** **Off**. Category and Subcategory now sit in two separate columns.
45. **Visual → Row subtotals**: leave **On** so each Category has a total row. **Visual → Column subtotals**: leave **On** so a **Total** column appears at the right.
46. **Visual → Values**: set **Font size** to 10 if the matrix is cramped. **Visual → Specific column**: not needed.
47. Add data bars. **Format visual → Visual → Cell elements**. In the **Series** dropdown choose **Total Revenue**. Turn **Data bars** **On**. Click the **fx** button beside it; in the dialog leave **Show bar only** unticked and the colors on defaults; click **OK**.
48. **General → Title**: `Revenue and margin by category, subcategory and year`. Resize the matrix to fill the left half of the page.

> 📷 _Screenshot: a matrix with Category and Subcategory as two separate columns, years 2022–2026 across the top, each year showing Total Revenue with a blue data bar and Margin %._

> ✅ **Checkpoint B1:** The cell **Water Sports × 2025 × Total Revenue** (the Water Sports subtotal row) reads **$4,634,831.55**. The row grand total under **Total** reads **$50,613,219.96**. The 2025 column total is **$11,815,659.61**. Grand-total Margin % reads **46.02%**.

### B2. Top 10 products bar with a Top N filter

49. Click an empty part of the canvas, then click **Clustered bar chart**.
50. Tick **Total Revenue** (→ X-axis) and `Products[ProductName]` (→ Y-axis). The chart tries to show all 343 products.
51. With the chart selected, open the **Filters** pane. Under **Filters on this visual**, find the **ProductName** card (it is already there because ProductName is in the visual). Open its **Filter type** dropdown and choose **Top N**.
52. Set **Show items**: **Top**, **10**. Drag **Total Revenue** from `_Measures` into the **By value** box. Click **Apply filter**.
53. Sort descending by Total Revenue (**… → Sort axis → Total Revenue**, **Sort descending**) if it is not already.
54. **Visual → Data labels**: On, Display units **Thousands**, 0 decimals. **Visual → X-axis**: Off. **Visual → Y-axis → Title**: Off. **Gridlines**: Off.
55. **General → Title**: `Top 10 products by revenue`. Place it top-right.

> 📷 _Screenshot: ten horizontal bars, Expedition Paddle 330 on top at $804K._

> ✅ **Checkpoint B2:** With no slicers (this page has none), the ten bars are, top to bottom (SUM of LineTotal by ProductName, top 10):

| # | ProductName | Total Revenue |
|---|---|---|
| 1 | Expedition Paddle 330 | $803,626.14 |
| 2 | Thermal Dry Bag 270 | $760,446.93 |
| 3 | Storm Paddle 160 | $751,826.08 |
| 4 | Summit PFD 410 | $682,404.39 |
| 5 | Expedition Kayak 960 | $662,568.73 |
| 6 | Expedition Kayak 220 | $660,685.28 |
| 7 | Storm Dry Bag 630 | $655,480.60 |
| 8 | Trail Kayak 330 | $644,974.96 |
| 9 | Alpine PFD 270 | $643,947.90 |
| 10 | Storm Kayak 710 | $615,770.19 |

All ten are Water Sports products, which is itself a finding for Marcus.

### B3. Brand donut

56. Click an empty part of the canvas, then click **Donut chart**.
57. Tick `Products[Brand]` (→ **Legend**) and **Total Revenue** (→ **Values**). Eight slices appear, which is the upper limit from the lecture.
58. **Format visual → Visual → Detail labels**: On. Set **Label contents** to **Category, percent of total**. Set **Display units** to Millions if values are shown.
59. **Visual → Legend**: Off (the labels already name each brand). **General → Title**: `Revenue by brand`.
60. Place it under the Top 10 bar, on the right.

> 📷 _Screenshot: a donut with eight slices; Meridian is the largest at 31.6%._

> ✅ **Checkpoint B3:** Hover each slice (SUM of LineTotal by Brand):

| Brand | Total Revenue | Share |
|---|---|---|
| Meridian | $15,987,709.41 | 31.59% |
| NorthForge | $7,770,625.62 | 15.35% |
| Summit Ridge | $6,675,922.57 | 13.19% |
| Cascadia Gear | $5,383,729.93 | 10.64% |
| TrailWorks | $4,702,297.92 | 9.29% |
| Granite Peak | $3,866,329.75 | 7.64% |
| Blue Fjord | $3,619,840.49 | 7.15% |
| Aurora | $2,606,764.27 | 5.15% |

(Shares are each brand's revenue ÷ $50,613,219.96; the percent labels on the donut round to one decimal.)

### B4. Subcategory detail table

61. Click an empty part of the canvas, then click **Table**.
62. Tick, in this order: `Products[Subcategory]`, **Units Sold**, **Total Revenue**, **Average Discount**. They land in **Columns** in that order.
63. Click the **Total Revenue** column header once to sort descending by revenue.
64. **Format visual → Visual → Style presets**: choose **Minimal** (or leave Default). **Visual → Column headers**: set **Font size** 10, **Bold**. **Visual → Totals**: On.
65. **General → Title**: `Subcategory detail`. Place it under the matrix, filling the bottom of the page. It has 35 rows and will scroll; that is expected for a detail table.

> 📷 _Screenshot: a four-column table sorted by Total Revenue with a totals row._

> ✅ **Checkpoint B4:** The **Total** row reads **Units Sold 210,224**, **Total Revenue $50,613,219.96**, **Average Discount 7.29%** (SUM of Quantity, SUM of LineTotal, AVERAGE of Discount over all 169,502 lines). The table has **35** rows plus the total.

### B5. Formatting pass

66. On each page, select every visual in turn and check the five elements from the lecture: **Title** (on, plain English), **Data labels** (on for bars and cards, off for the line), **Axes** (display units set, value axis starting at zero), **Legend** (off where there is one series), **Gridlines** (light or off).
67. On the **Overview** page, drag visuals so nothing overlaps and the cards align along the top. Use **View → Gridlines** and **Snap to grid** on the ribbon to help.
68. Return to each page and confirm the page names read exactly **Overview** and **Products**.

---

## Part C: save and verify (≈10 min)

69. On **Overview**, select **Year = 2025** and check the Total Revenue card once more: **$11,815,659.61** in the tooltip. Clear the slicer.
70. On **Products**, confirm the matrix grand total is **$50,613,219.96** and the Top 10 bar starts with Expedition Paddle 330.
71. **File → Save as** → `Meridian-L1-M08.pbix`.

> ✅ **Checkpoint C:** The file saves with two pages, **Overview** (4 cards, line, bar, map, 2 slicers = 9 visuals) and **Products** (matrix, bar, donut, table = 4 visuals).

## Wrap-up

- Save as `Meridian-L1-M08.pbix`.
- What you built:
  - An **Overview** page answering Marcus's four questions: how are we doing (cards), how is it trending (line by month), which category leads (sorted bar), where do sales come from (bubble map), with Year and Region slicers.
  - A **Products** page with a cross-tab matrix (stepped layout off, data bars), a self-maintaining Top 10 bar (Top N filter), a brand donut and a subcategory detail table.
  - A formatting pass on every visual and a visual-level filter that keeps the online store off the map.
- What's next: Module 9 opens this file and makes the visuals interact: a Store detail drill-through page, a product tooltip page, navigation buttons, a reset bookmark, synced slicers, and Edit interactions so the slicer stops filtering the cards.

## Stretch goals

1. **Combo chart.** On **Overview** (or a scratch page), add a **Line and clustered column chart**. X-axis: the **Calendar** hierarchy, expanded to month (twice). Column y-axis: **Units Sold**. Line y-axis: **Margin %**. In **Format visual → Visual → Secondary y-axis**, turn **Title** on. Title the visual `Units and margin by month`. — *Answer:* The columns show the same seasonal shape as the revenue line (peak July 2025); the Margin % line is almost flat, between roughly 45% and 47% every month, because Meridian's margin is stable at 46.02% overall. Yearly Margin % runs 45.92% (2022), 45.93%, 46.01%, 46.09%, 46.11% (2026). Units Sold total is **210,224**; 2025 units are **49,357**.

2. **KPI visual.** Add a **KPI** visual: **Value** = Total Revenue, **Trend axis** = `Dates[Year]`, **Target** = a new measure that fixes a target. Create it in `_Measures`:

   ```dax
   Revenue Target (fixed) = 12000000
   ```

   — *Answer:* The KPI colors its value by comparing the **last point on the trend axis** to the target. With Year as the trend axis the last point is 2026 ($10,757,140.20, January to October only), which is below $12M, so the value shows red. Add a visual-level Basic filter Year = 2025 and the last point becomes 2025 ($11,815,659.61): still red against $12M, green if you change the target measure to `11000000`. Real targets arrive in Level 2 with `targets_monthly.csv`.

3. **Exact map placement.** Replace the map's Location fields with **Latitude** = `Stores[Latitude]` and **Longitude** = `Stores[Longitude]` (set their Data categories to Latitude and Longitude first). — *Answer:* All 39 stores plot exactly with no geocoding; Portland lands in Oregon. The WEB filter is still needed because WEB carries the Denver head-office coordinates and would inflate the Denver bubble.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Clicking a visual icon changed an existing visual instead of adding a new one | A visual was still selected | Click an empty area of the canvas first, then click the icon |
| The line chart shows only five points and the expand icon is greyed out | The Calendar hierarchy is not on the X-axis, or a single field was used | Drag the hierarchy (or Year, Quarter, MonthName together) into X-axis; the forked arrow then becomes active |
| **Continuous** is not offered under X-axis → Type | The expanded level is a text column (MonthName) | Leave Categorical; it is acceptable here. Continuous needs a date or number at the leaf level |
| Months appear alphabetically (Apr, Aug, Dec…) | MonthName is not sorted by MonthNumber | Select `Dates[MonthName]` → **Column tools → Sort by column → MonthNumber** |
| One huge Denver bubble (~$22M) | WEB store not excluded; its address is Denver | Add the visual-level filter Channel = Store |
| Only one Portland bubble, or a bubble in the wrong state | City data category missing, or State not above City in Location | Set Data category City / State or Province; put State above City in Location and expand one level |
| The Top N filter option is missing from the dropdown | The field card is under Page or All pages, or the field is a measure | Top N is only on column cards under **Filters on this visual**; use ProductName, not Total Revenue, as the filtered field |
| Cards show wrong numbers after you finish | A slicer selection is still active | Click the eraser icon in each slicer's header |
| Matrix shows only categories, no subcategories | Hierarchy not expanded | Click **Expand all down one level in the hierarchy** in the visual header |

## Answer key

All formulas used in this lab, in order (only needed if you rejoined or did the stretch goals):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Average Discount = AVERAGE ( Sales[Discount] )
Revenue Target (fixed) = 12000000
```

Visual configuration summary:

| Page | Visual | Wells | Filters / formatting |
|---|---|---|---|
| Overview | Card ×4 | Total Revenue; Gross Margin; Margin %; Order Count | Display units Millions on the two currency cards; titles on |
| Overview | Line chart | Y: Total Revenue; X: Calendar hierarchy expanded to Month | Legend off; Y display units Millions; title `Revenue by month, 2022 to 2026` |
| Overview | Clustered bar | X: Total Revenue; Y: Category | Sort descending; data labels in $M |
| Overview | Map | Location: State, City; Bubble size: Total Revenue; Tooltips: StoreName | Visual filter Channel = Store; data categories City / State or Province |
| Overview | Slicer | Dates[Year] | Dropdown, single select, title `Year` |
| Overview | Slicer | Stores[Region] | List, Select all on, title `Region` |
| Products | Matrix | Rows: Category, Subcategory; Columns: Year; Values: Total Revenue, Margin % | Stepped layout off; data bars on Total Revenue; subtotals on |
| Products | Clustered bar | X: Total Revenue; Y: ProductName | Visual filter Top 10 ProductName by Total Revenue |
| Products | Donut | Legend: Brand; Values: Total Revenue | Detail labels: category and percent |
| Products | Table | Subcategory, Units Sold, Total Revenue, Average Discount | Sorted by Total Revenue; totals on |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | Cards: $50,613,219.96 · $23,292,778.06 · 46.02% · 108,695 |
| A2 | July 2025 = $1,590,105.83; Jan 2024 = $409,789.24 |
| A3 | Water Sports = $19,838,886.94 (no filter); seven values as tabled |
| A4 | Grand Rapids = $823,480.17; Denver = $781,737.50 |
| A5 | Year 2025: Total Revenue = $11,815,659.61; Water Sports 2025 = $4,634,831.55; Region Online: $21,886,208.83 |
| B1 | Water Sports × 2025 = $4,634,831.55; grand total $50,613,219.96; 2025 column $11,815,659.61; Margin % 46.02% |
| B2 | Top 10 list as tabled; #1 Expedition Paddle 330 = $803,626.14 |
| B3 | Meridian = $15,987,709.41 (31.59%); Aurora = $2,606,764.27 (5.15%) |
| B4 | Totals: 210,224 units · $50,613,219.96 · 7.29%; 35 rows |
| C | Two pages, Overview (9 visuals) and Products (4 visuals), saved as Meridian-L1-M08.pbix |
