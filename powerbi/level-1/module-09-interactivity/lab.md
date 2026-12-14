# Lab 09: Interactivity

**Course:** Power BI · Level 1 · Module 09
**Time:** 75 minutes (Parts A–E; stretch goals extra)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "When I click a category I want the trend to show just that category, I want to right-click a city and see that store's page, I want a hover on a product to tell me more, and I want a Reset button because I keep losing track of which filters I set."
**You will build:** Edited visual interactions, a "Store detail" drill-through page, a "Product tooltip" report page tooltip, two bookmarks with a Reset button and a navigation row, and a Year slicer synced across pages.
**Start from:** `Meridian-L1-M08.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M09.pbix`

## Before you start

- Files needed: none beyond `Meridian-L1-M08.pbix`. To rejoin: `shared-data/data/L1-core/products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv`.
- Concepts from the lecture this lab exercises, in lab order: cross-filter vs cross-highlight and Edit interactions (the "Cross-highlight vs cross-filter", "Edit interactions: the three icons" and "Changing an interaction" slides), drill-through pages (the "How a drill-through page works" and "Demo: build the Store detail drill-through page" slides), report page tooltips (the "Report page tooltips in three settings" slide), bookmarks, buttons, navigator and hidden pages (the "What a bookmark captures", "The bookmark workflow", "Button types and actions" and "Button states and the navigator visual" slides), Sync slicers (the "Sync slicers and hidden pages" slide), Q&A (the "The Q&A visual in two minutes" slide, stretch only).
- Your Module 8 file should have two pages. **Overview:** four cards (Total Revenue, Gross Margin, Margin %, Order Count), a revenue-by-month line chart, a revenue-by-category bar chart, a bubble map of revenue by store (Location = State > City, with a visual-level filter `Stores[Channel]` = Store that keeps the online store off the map), and Year and Region slicers. **Products:** a matrix (Category/Subcategory × Year), a Top 10 products bar chart, a brand donut and a subcategory table.
- Reminder for the whole lab: in Power BI Desktop, buttons and the drill-through back button need **Ctrl + click**. In the Service a plain click works.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop, **Home → Get data → Text/CSV** and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` (rename the last query **Sales**).
2. In **Model view**, create one-to-many relationships: `Sales[ProductID] → Products[ProductID]`, `Sales[StoreID] → Stores[StoreID]`, `Sales[CustomerID] → Customers[CustomerID]`, `Sales[OrderDate] → Dates[Date]`. Select `Dates`, then **Table tools → Mark as date table** on the `Date` column. Select `Dates[MonthName]`, **Column tools → Sort by column → MonthNumber**.
3. **Home → Enter data**, name the table `_Measures`, load it, and create these measures on it (**Table tools → New measure**):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
```

4. Build a page **Overview** with: four cards (Total Revenue, Gross Margin, Margin %, Order Count), a line chart (X-axis `Dates[Year]` then `Dates[MonthName]` as a hierarchy, Y-axis `Total Revenue`), a clustered bar chart (Y-axis `Products[Category]`, X-axis `Total Revenue`), a map (Location `Stores[City]`, Bubble size `Total Revenue`), a slicer on `Dates[Year]` and a slicer on `Stores[Region]`.
5. Build a page **Products** with: a matrix (Rows `Products[Category]`, `Products[Subcategory]`; Columns `Dates[Year]`; Values `Total Revenue`), a clustered bar chart (Y-axis `Products[ProductName]`, X-axis `Total Revenue`, with a visual-level **Top N** filter: Top 10 by `Total Revenue`), a donut (Legend `Products[Brand]`, Values `Total Revenue`) and a table of `Products[Subcategory]`, `Total Revenue`, `Units Sold`.
6. Check the Total Revenue card reads **$50,613,219.96**. Save as `Meridian-L1-M08.pbix` and continue. Budget about 20 extra minutes.

---

## Part A: Edit interactions (≈10 min)

Marcus wants two changes on **Overview**: clicking a Category bar should **filter** the revenue-by-month line (not highlight it), and clicking a city on the map should **not** change the four cards.

1. Open `Meridian-L1-M08.pbix` and go to the **Overview** page.
2. Click the **Revenue by Category** bar chart once to select it. This is the *source* visual.
3. **Format → Edit interactions** (the Format tab appears in the ribbon when a visual is selected). Small icons appear at the top edge of every other visual.
4. On the revenue-by-month **line chart**, click the **funnel (Filter)** icon. It becomes shaded; the highlight icon turns grey.
5. Leave the other targets as they are. Click a bar (for example **Water Sports**) to test: the line chart should redraw to show Water Sports revenue only, and the cards should change to the Water Sports totals.

> 📷 _Screenshot: the Overview page in Edit interactions mode with the Category bar selected and the funnel icon shaded on the line chart._

6. Click the **map** once to make it the source. The interaction icons move to reflect the new source.
7. On **each of the four cards**, click the **None** icon (the circle with a slash). Repeat for all four.
8. **Format → Edit interactions** again to leave the mode.
9. Test: click a bubble on the map. The line and bar charts change; the four cards stay at their company totals. Click the same bubble again to clear the selection.

> ✅ **Checkpoint A:** With no slicer selections, click the **Water Sports** bar. The line chart now shows only Water Sports revenue and the Total Revenue card reads **$19.84M** (hover it: **$19,838,886.94**, REFERENCE_NUMBERS, revenue by category). Then click an empty part of the bar chart to clear, click any city bubble on the map, and confirm the Total Revenue card still reads **$50,613,219.96**.

## Part B: The "Store detail" drill-through page (≈25 min)

### B1. Prepare the map

The Module 8 map plots `Stores[State]` > `Stores[City]`. A drill-through page keyed on `Stores[StoreName]` is only offered when the clicked data point contains `StoreName`, so the map needs to know about store names. One thing to keep: the online store `WEB` is headquartered in Denver and shares Denver's coordinates, so without the Module 8 visual-level filter (`Stores[Channel]` = Store) a "Denver" bubble would include $21.9M of online revenue. You will re-point the map and confirm the filter survived.

1. On **Overview**, select the **map**.
2. In the **Visualizations** pane field wells, drag `Stores[StoreName]` onto the **Location** well, replacing `State` and `City` (drag them out if they do not replace automatically).
3. Drag `Stores[Latitude]` into the **Latitude** well and `Stores[Longitude]` into the **Longitude** well. If either shows as a sum or average, click its dropdown arrow and choose **Don't summarize**. Bubbles now plot by exact coordinates, with the store name as the label.
4. With the map still selected, open the **Filters** pane. Under **Filters on this visual**, the `Stores[Channel]` card from Module 8 should still read **Store**. If it is missing, drag `Stores[Channel]` in and tick **Store** only. The online store stays off the map.

> 📷 _Screenshot: the map with 39 bubbles, Location = StoreName, Latitude/Longitude filled, and a Channel visual filter set to Store._

### B2. Create the page

5. Click the **+** tab at the bottom of the canvas to add a page. Double-click the new tab and rename it **Store detail**.
6. With nothing selected on the new page, look at the bottom of the **Visualizations** pane. Under **Drill through**, drag `Stores[StoreName]` into **Add drill-through fields here**. Leave **Keep all filters** on and **Cross-report** off.
7. Notice that Power BI has placed a **back button** (a left arrow) at the top-left of the page. Leave it there.
8. Create a measure on the `_Measures` table (**Table tools → New measure**):

```dax
Selected Store = SELECTEDVALUE ( Stores[StoreName], "All stores" )
```

9. **Insert → Card**. Put `Selected Store` in the card's **Fields** well. In **Format visual → Callout value**, set the font size to about 28 and in **General → Title** turn the title **Off**. Place it across the top of the page, to the right of the back button. This is the page title and shows the store's name.
10. **Insert → Card** twice more: one with `Total Revenue`, one with `Order Count`. Place them in a row under the title.
11. **Insert → Line chart**. X-axis: `Dates[Year]` then `Dates[MonthName]` (both fields, so you get a drillable hierarchy; use the **Expand next level** header icon until months appear). Y-axis: `Total Revenue`. Title: **Revenue by month**.
12. **Insert → Clustered bar chart**. Y-axis: `Products[Category]`. X-axis: `Total Revenue`. Title: **Revenue by category**.
13. Arrange the visuals so nothing overlaps. Save.

> 📷 _Screenshot: the Store detail page showing "All stores" in the title card, two KPI cards, a line chart and a bar chart, with the back button at top-left._

### B3. Test the drill-through

14. Go to **Overview**. Clear any slicer selections (hover over a slicer and click its eraser icon).
15. **Right-click the Denver bubble** on the map → **Drill through → Store detail**. (If the bubble is hard to find, hover bubbles in Colorado; Denver is the one labelled *Meridian Denver*.)
16. The page opens. The title card reads **Meridian Denver**. The **Filters** pane shows a drill-through filter *StoreName is Meridian Denver*.
17. **Ctrl + click** the back button to return to Overview.
18. Set the Year slicer to **2025** and drill through on Denver again. Because **Keep all filters** is on, the Year filter travels with you.

> ✅ **Checkpoint B:** After drilling through on Denver with no slicers set, Total Revenue reads **$781,737.50** and Order Count reads **1,650**. Method: SUM of `LineTotal` and DISTINCTCOUNT of `OrderID` over all rows of `sales_all.csv` where `StoreID = S013` (Meridian Denver), all years, computed in Python against the CSVs. The bar chart's longest bar is Water Sports at **$309,397.54**. With Year = 2025 carried over, Total Revenue reads **$182,726.87** and Order Count **374**.

If the drill-through option is missing from the right-click menu, re-check step 2: `StoreName` must be a field on the map, not just in the Stores table.

## Part C: The "Product tooltip" page (≈15 min)

Tomás would like a hover on the Top 10 products bar to show more than one number.

1. Add a new page and rename it **Product tooltip**.
2. With nothing selected, open **Format page** (the paintbrush in the Visualizations pane while no visual is selected). Under **Canvas settings**, set **Type** to **Tooltip**. The canvas shrinks to 320 × 240.
3. Still in Format page, under **Page information**, turn **Allow use as tooltip** to **On**.
4. **View → Page view → Actual size** so you can work on the small canvas comfortably.
5. **Insert → Card** with `Products[ProductName]` in Fields. Turn its title off and reduce the callout font to about 16. Place it across the top.
6. **Insert → Multi-row card** with `Total Revenue`, `Units Sold` and `Margin %` in Fields. Place it under the name. (Three separate cards work too; the multi-row card fits the small canvas better.)
7. Go to the **Products** page and select the **Top 10 products** bar chart.
8. **Format visual → General → Tooltips**. Set **Type** to **Report page** and **Page** to **Product tooltip**.
9. Hover over the longest bar (**Expedition Paddle 330**). The small page appears with the product's numbers.

> 📷 _Screenshot: hovering over the Expedition Paddle 330 bar on the Products page, with the Product tooltip page floating beside it._

> ✅ **Checkpoint C:** Hovering **Expedition Paddle 330** shows Total Revenue **$803,626.14** (REFERENCE_NUMBERS, top 10 products), Units Sold **569** and Margin % **50.87%**. Method for units and margin: SUM of `Quantity` and (SUM `LineTotal` − SUM `LineCost`) ÷ SUM `LineTotal` for `ProductID = 1166` in `sales_all.csv`, all years.

## Part D: Bookmarks, buttons and navigation (≈20 min)

### D1. The "Reset view" bookmark

1. Go to **Overview**. Clear the Year and Region slicers (eraser icon on each). Click an empty part of the canvas so no data point is selected.
2. **View → Bookmarks** to open the Bookmarks pane. Click **Add**. A bookmark named *Bookmark 1* appears.
3. Double-click it and rename it **Reset view**.
4. Click the **three dots** next to *Reset view*. Make sure **Data** is ticked and **Display** is ticked. **Untick Current page** so the bookmark can be applied from any page without jumping to Overview. Leave **All visuals** selected.
5. Test it: select **2025** in the Year slicer and **West** in Region, then click the **Reset view** bookmark in the pane. Both slicers clear.

### D2. The "Water Sports focus" bookmark

6. Still on Overview, click the **Water Sports** bar so the page cross-filters to Water Sports.
7. In the Bookmarks pane click **Add**, rename to **Water Sports focus**, and in its three-dot menu make sure **Data** is ticked. (Leave **Current page** ticked for this one; it is meant to take the reader to Overview.)
8. Click an empty part of the bar chart to clear the selection, then click the **Water Sports focus** bookmark to confirm the Water Sports selection comes back. If you ever change what the bookmark should show, set the page the way you want it and choose **Update** from the three-dot menu; bookmarks do not update themselves.

> 📷 _Screenshot: the Bookmarks pane listing Reset view and Water Sports focus, with the three-dot menu open showing Data ticked and Current page unticked._

### D3. The Reset button

9. On Overview, **Insert → Buttons → Bookmark**. A button appears.
10. With the button selected, **Format button → Action**: **Type** = *Bookmark*, **Bookmark** = *Reset view*.
11. **Format button → Style → Text**: change the text to **Reset**. Under **Style**, open the **State** dropdown and set a different fill for **On hover** so readers can see it is clickable.
12. Place it top-right next to the slicers. Test with **Ctrl + click** after setting a slicer.
13. **Copy** the button (Ctrl+C), go to **Products** and **paste** it (Ctrl+V) in the same position. Because *Current page* is unticked, Reset works here too and, after Part E, clears the synced Year slicer on both pages.

### D4. The navigation row

Use the page navigator (recommended) **or** three individual buttons.

**Option 1: Page navigator**

14. On **Overview**, **Insert → Buttons → Navigator → Page navigator**. A row of buttons appears, one per page.
15. **Store detail** and **Product tooltip** appear in it for now. In **Format visual → Pages**, you can also toggle **Show hidden pages** off (it is off by default); after step 21 both pages disappear from the navigator automatically.
16. In **Format visual → Grid layout** set **Orientation** to *Horizontal*. Place the navigator along the top-left of the page. Copy it to the **Products** page in the same position.

**Option 2: Individual buttons**

14. **Insert → Buttons → Page navigation**. In **Format button → Action**, set **Destination** = *Overview*. Change the button text to **Overview**.
15. Repeat for **Products**. You do not need a button for *Store detail*: it is a drill-through page and readers reach it by right-clicking a store, so it stays out of the navigation row.
16. Place the two buttons side by side at the top-left and copy them to the **Products** page.

### D5. Hide the detail pages

17. Right-click the **Store detail** page tab → **Hide page**. The tab shows a hidden-page icon.
18. Right-click the **Product tooltip** page tab → **Hide page**.
19. Go back to Overview and confirm the page navigator (if you used it) now shows only **Overview** and **Products**.
20. Verify that hidden pages still work: right-click a store on the map → Drill through → Store detail still opens; hovering the Top 10 bar still shows the tooltip.
21. Save.

> ✅ **Checkpoint D:** On the **Products** page, set Year to **2024** in whatever slicer is there (if Products has no Year slicer yet, do this check after Part E). Ctrl + click **Reset**: the slicer clears and you stay on Products. Ctrl + click the **Water Sports focus** bookmark button or apply it from the pane: you land on Overview with Water Sports selected and the Total Revenue card reading **$19,838,886.94**. The page tabs show **Store detail** and **Product tooltip** with the hidden icon, and they no longer appear in the navigator.

## Part E: Sync the Year slicer (≈5 min)

1. On **Overview**, select the **Year** slicer.
2. **View → Sync slicers**. The Sync slicers pane opens with a row per page and two columns: **Sync** and **Visible**.
3. Tick **Sync** and **Visible** for both **Overview** and **Products**. Leave Store detail and Product tooltip unticked (the drill-through page already receives the Year filter through *Keep all filters*).
4. Go to **Products**. A copy of the Year slicer has appeared; move it next to the Reset button.
5. Select **2025** on Products, switch to Overview: the Year slicer shows 2025 there too.
6. Ctrl + click **Reset**: both slicers clear. Save as `Meridian-L1-M09.pbix`.

> ✅ **Checkpoint E:** With Year = **2025** selected on Products, the Overview Total Revenue card reads **$11,815,659.61** (REFERENCE_NUMBERS, revenue by year) and the matrix on Products shows only the 2025 column. After Reset, the card returns to **$50,613,219.96**.

## Wrap-up

- Save as `Meridian-L1-M09.pbix`.
- What you built: a Category bar that filters the trend and a map that leaves the KPI cards alone; a hidden **Store detail** drill-through page keyed on `Stores[StoreName]` with a `Selected Store` title; a hidden **Product tooltip** page assigned to the Top 10 products bar; **Reset view** and **Water Sports focus** bookmarks with a Reset button and a navigation row on both main pages; a Year slicer synced across Overview and Products.
- What's next: Module 10 opens this file and applies a Meridian theme, a layout grid, insight titles and a mobile layout to it. It expects the Store detail page, the Product tooltip page, the navigation buttons, the Reset bookmark and the synced slicers to be present.

## Stretch goals

1. **Q&A visual with a synonym.** On Overview, **Insert → Q&A**. Type `total revenue by region in 2025`. Then in **Model view**, select the `Total Revenue` measure, open **Properties → Synonyms** and add `sales`. Return to the Q&A visual and type `sales by region in 2025`. — *Answer:* Both questions produce a bar chart with Online **$5,393,310.76**, East **$2,103,619.50**, West **$1,985,814.16**, Central **$1,329,703.38**, Mountain **$1,003,211.81** (SUM of `LineTotal` for 2025 by `Stores[Region]`, computed from the CSVs; Online matches the 2025 Online figure in REFERENCE_NUMBERS). Use the icon at the top-right of the Q&A box to turn the result into a standard visual if you want to keep it.
2. **A Spotlight bookmark.** On Overview, open the Category bar's **More options (…) → Spotlight**, add a bookmark named **Why Water Sports** with **Display** ticked, clear the spotlight, and attach the bookmark to a new Bookmark button labelled *Story*. — *Answer:* Applying the bookmark dims every visual except the Category bar; clicking an empty part of the page removes the spotlight.
3. **Drill-through from a button.** On Overview, add a **Blank** button, text *Open store page*, with **Action → Type = Drill through**, **Destination = Store detail**. — *Answer:* The button is disabled (greyed) until exactly one store is selected on the map; select Meridian Boston, Ctrl + click it, and the Store detail page reads **Meridian Boston** with Total Revenue **$802,016.83** (REFERENCE_NUMBERS, top 10 stores).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| No interaction icons appear after clicking Edit interactions | No source visual was selected first | Click the source visual (the one readers will click), then **Format → Edit interactions** |
| "Drill through → Store detail" is not in the right-click menu on the map | The map's fields do not include `Stores[StoreName]` | Put `StoreName` in the map's Location well (Part B1) or in its Legend; drill-through needs the field in the clicked data point |
| Denver shows about $22.7M instead of $781,737.50 | The online store (WEB) shares Denver's coordinates and the Module 8 visual-level filter was lost | Re-add the visual-level filter `Stores[Channel]` = Store to the map (Part B1 step 4) |
| The title card on Store detail reads "All stores" after drilling through | The `Selected Store` measure references the wrong column, or the drill-through filter did not apply | Check the measure uses `Stores[StoreName]`; check the Filters pane shows the drill-through filter |
| Hovering the Top 10 bar still shows the default tooltip | The visual's Tooltips type is still *Default*, or *Allow use as tooltip* is off | **Format visual → General → Tooltips → Type: Report page**, pick *Product tooltip*; check the page's **Allow use as tooltip** toggle |
| The Reset button jumps to Overview from the Products page | *Current page* is ticked on the Reset view bookmark | Three-dot menu on the bookmark → untick **Current page** |
| Reset leaves a slicer set | The bookmark was created while the slicer was set, or the slicer was added after the bookmark | Clear the slicer, then **Update** the bookmark from its three-dot menu |
| Buttons do nothing when clicked | Desktop requires Ctrl + click | Hold **Ctrl** while clicking; in the Service a plain click works |

## Answer key

All formulas used in this lab, in order:

```dax
-- Rejoining only (should already exist from Module 7)
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )

-- Part B
Selected Store = SELECTEDVALUE ( Stores[StoreName], "All stores" )
```

Settings summary:

| Item | Setting |
|---|---|
| Category bar → line chart | Interaction: Filter |
| Map → each of four cards | Interaction: None |
| Map | Location `Stores[StoreName]`, Latitude/Longitude from Stores, visual filter `Channel` = Store |
| Store detail page | Drill through: `Stores[StoreName]`, Keep all filters On, hidden |
| Product tooltip page | Canvas Type: Tooltip, Allow use as tooltip: On, hidden; assigned on Top 10 bar via General → Tooltips → Report page |
| Reset view bookmark | Data ✓, Display ✓, Current page ✗, All visuals |
| Water Sports focus bookmark | Data ✓, Current page ✓, captured with Water Sports bar selected |
| Reset button | Action: Bookmark → Reset view, on Overview and Products |
| Navigation | Page navigator (horizontal) or Page navigation buttons for Overview and Products |
| Year slicer | Sync ✓ Visible ✓ on Overview and Products |

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A | Water Sports selected: $19,838,886.94; map click leaves cards at $50,613,219.96 | REFERENCE_NUMBERS, category and grand total |
| B | Meridian Denver: $781,737.50, 1,650 orders; Water Sports $309,397.54; 2025 only: $182,726.87, 374 orders | SUM LineTotal / DISTINCTCOUNT OrderID where StoreID = S013 in sales_all.csv |
| C | Expedition Paddle 330: $803,626.14, 569 units, 50.87% margin | REFERENCE_NUMBERS top 10 products; SUM Quantity and margin from sales_all.csv for ProductID 1166 |
| D | Reset stays on Products; Water Sports focus lands on Overview at $19,838,886.94; two pages hidden | — |
| E | Year 2025 synced: $11,815,659.61; after Reset: $50,613,219.96 | REFERENCE_NUMBERS, revenue by year |
| Stretch 1 | 2025 by region: Online $5,393,310.76, East $2,103,619.50, West $1,985,814.16, Central $1,329,703.38, Mountain $1,003,211.81 | SUM LineTotal for 2025 by Stores[Region] from sales_all.csv |
| Stretch 3 | Meridian Boston $802,016.83 | REFERENCE_NUMBERS, top 10 stores |
