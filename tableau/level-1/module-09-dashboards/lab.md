# Lab 09: Dashboards

**Course:** Tableau · Level 1 · Module 09
**Time:** 80–90 minutes (Parts A–E; Part E is short and can be skipped if time is tight)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Give me one screen with the headline numbers, the trend, the categories and the store map, where I can click a category or a region and have everything else follow, and a second page for Tomás's product views."
**You will build:** two linked, fixed-size dashboards, **Sales Overview** and **Products**, driven by filter, highlight and URL actions, with a phone layout.
**Start from:** `Meridian-L1-M08.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M09.twbx`

## Before you start

- Files needed: `Meridian-L1-M08.twbx`. If you are rejoining, `shared-data/data/L1-core/sales_all.csv`, `products.csv` and `stores.csv`.
- Worksheets this lab uses (built in Modules 5, 6 and 8; exact names matter for the steps below): **Revenue Trend** (line, month), **Revenue by Category** (bar), **Store Map** (symbol map sized by revenue), **Subcategory Treemap**, **Category × Year** (highlight table), **Top N Products** (driven by the **Top N** parameter).
- Calculated fields: `Gross Margin` and `Margin %` (Module 5) and `Average Order Value` (Module 7). Field names are the Module 2 spaced names (`Line Total`, `Order ID`, `Store ID`).
- Concepts from the lecture this lab exercises: the KPI tile pattern (slides "KPI number formats: millions and whole dollars", "The KPI tile pattern"), fixed size and containers ("Dashboard size: fixed vs automatic (and range)", "Tiled vs floating", "Layout containers: the skeleton of every good dashboard", "The Layout tab: padding, borders, backgrounds", "Demo: the Sales Overview skeleton"), filter cards and legends ("Dashboard objects", "Filter cards and legends on a dashboard"), actions ("The six dashboard actions" through "Demo: three actions on Sales Overview"), titles, navigation, show/hide and device layouts ("Dashboard titles and dynamic sheet titles", "Device layouts: one dashboard, several screens", "Show/hide buttons and performance habits").
- **Tableau Public users:** everything in this lab works in Tableau Public except the Download object (Part F stretch) and the Performance Recording mention; save to your profile as "Meridian L1 M09" and hide it from the gallery.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `sales_all.csv`. On the Data Source page drag `products.csv` and `stores.csv` onto the canvas and relate them on **ProductID** and **StoreID**. Click **Sheet 1**.
2. Rename the data source **Meridian Sales** and rename fields in the Data pane as in the Module 2 rename table: `Order ID`, `Order Date`, `Line Total`, `Line Cost`, `Store ID`, `Store Name`, `Product Name`. (Right-click a field → **Rename**.)
3. Create two calculated fields (**Analysis → Create Calculated Field**):
   ```text
   Gross Margin = SUM([Line Total]) - SUM([Line Cost])
   Margin % = [Gross Margin] / SUM([Line Total])
   ```
4. Build these worksheets (each takes 1–2 minutes):
   - **Revenue Trend**: `Order Date` (continuous, **Month**) on Columns, `SUM(Line Total)` on Rows. Line.
   - **Revenue by Category**: `Category` on Rows, `SUM(Line Total)` on Columns, sorted descending. Bar.
   - **Store Map**: give `Latitude` and `Longitude` (Stores table) the Latitude and Longitude geographic roles, put `Longitude` on Columns and `Latitude` on Rows, `Store Name` and `Region` on **Detail**, `SUM(Line Total)` on **Size**, `Region` on **Color**, and `Channel` on **Filters** = Store. WEB carries Denver head-office placeholder coordinates, so the filter is what keeps the online store off the map (Module 5, Part B3).
   - **Subcategory Treemap**: `Subcategory` on **Label** and **Detail**, `SUM(Line Total)` on **Size** and **Color**; mark type **Square**.
   - **Category × Year**: `YEAR(Order Date)` on Columns, `Category` on Rows, `SUM(Line Total)` on **Color** and **Label**; mark type **Square**.
   - **Top N Products**: create parameter **Top N** (Integer, current value 10, range 5–25). `Product Name` on Rows, `SUM(Line Total)` on Columns; drag `Product Name` to Filters → **Top** tab → **By field**, Top **Top N** by `SUM(Line Total)`. Right-click the parameter → **Show Parameter**.
5. You can now start Part A. Your dashboards will look slightly different from a classmate's who kept the Module 5 formatting; the checkpoint numbers are identical.

---

## Part A: Four KPI sheets (≈15 min)

Tableau has no "card" visual. A KPI tile is a worksheet whose only mark is one text cell showing a grand total.

1. Click the **New Worksheet** icon at the bottom of the window. Double-click the tab and rename it **KPI Revenue**.
2. Drag `Line Total` from the Data pane onto **Text** on the Marks card. Leave Columns and Rows empty. The view shows a single number.
3. Right-click the `SUM(Line Total)` pill on the Marks card → **Format…**. In the Format pane, under **Default → Numbers**, choose **Custom** and type:
   ```text
   $#,##0,,"M"
   ```
   The number now reads **$50.6M**.
4. Click **Text** on the Marks card, then the **…** button next to the text to open the label editor. Select the `<SUM(Line Total)>` token, set font size **40**, **Bold**, alignment **Center**. Click **OK**.
5. On the toolbar, change the fit dropdown (it reads **Standard**) to **Entire View**.
6. **Worksheet → Show Title**: untick it so the sheet shows only the number. (You will label the tiles on the dashboard.)
7. Right-click the **KPI Revenue** tab → **Duplicate**. Rename the copy **KPI Margin %**. On the Marks card, drag `Margin %` onto the `SUM(Line Total)` pill on **Text** to replace it. Format it (right-click pill → **Format…** → Numbers → **Percentage**, 1 decimal place). It reads **46.0%**.
8. Duplicate again → **KPI Orders**. Replace the Text pill with `Order ID`; right-click the new pill → **Measure → Count (Distinct)**. Format → Numbers → **Number (Custom)**, 0 decimals, thousands separator on. It reads **108,695**.
9. Duplicate again → **KPI AOV**. Replace the Text pill with **Average Order Value**, the aggregate calculation from Module 7 (`SUM([Line Total]) / COUNTD([Order ID])`; if you rejoined and do not have it, create it now with **Analysis → Create Calculated Field** under that exact name). Format → Numbers → **Currency (Custom)**, 0 decimals. It reads **$466**.
10. Check that all four sheets have **Entire View** fit and hidden titles.

> 📷 _Screenshot: four worksheet tabs KPI Revenue, KPI Margin %, KPI Orders, KPI AOV; the active one shows a single large centred "$50.6M"._

> ✅ **Checkpoint A:** The four KPI sheets read **$50.6M**, **46.0%**, **108,695** and **$466**. Method: SUM(Line Total) = $50,613,219.96 formatted to millions; Margin % = 46.02% to one decimal; COUNTD(Order ID) = 108,695; Average Order Value = $465.64 to whole dollars. If Revenue shows $50,613,220 instead of $50.6M, the custom format was typed on the wrong pill or without both commas.

## Part B: The Sales Overview dashboard (≈25 min)

### B1. Size and skeleton

11. Click the **New Dashboard** icon at the bottom of the window (grid with a plus). Double-click the tab and rename it **Sales Overview** (exact spelling; Module 10 depends on it).
12. In the Dashboard pane on the left, under **Size**, open the dropdown and choose **Fixed size**. Set Width **1200** and Height **800**.
13. Under **Objects**, drag **Vertical** onto the empty canvas. It becomes the outer container.
14. Drag a **Text** object into the vertical container. In the editor type **Meridian Sales Overview**, size 20, bold, then **OK**. Hover the text object, open its **Layout** tab and set **Height** (under Position and Size, or by dragging the bottom edge) to about 60 px. (If the Layout tab shows the item is not inside the vertical container, drag it into the container in the **Item hierarchy**.)
15. Drag a **Horizontal** container into the vertical container, below the title. A grey shadow shows the drop position; release when the shadow spans the full width under the title.
16. From **Sheets**, drag **KPI Revenue** into the horizontal container. Drag **KPI Margin %** to its right (release when the shadow is the right half of the container), then **KPI Orders**, then **KPI AOV**.
17. Select the horizontal container: click any KPI, then click the small down arrow on its border → **Select Container: Horizontal**. On the container's own down arrow choose **Distribute Contents Evenly**. The four tiles become equal widths.
18. With the container still selected, open the **Layout** tab: set **Outer Padding** to 8 and **Border** to a thin light grey line. Drag the container's bottom edge so the KPI row is about 130 px tall.
19. Drag **Revenue Trend** into the vertical container beneath the KPI row, full width.
20. Drag another **Horizontal** container beneath Revenue Trend. Drop **Revenue by Category** into it, then **Store Map** to its right.
21. Open the **Layout** tab and inspect the **Item hierarchy**. It should read: Tiled → Vertical → [Text, Horizontal (4 KPIs), Revenue Trend, Horizontal (Revenue by Category, Store Map)]. Fix any stray item by dragging it in the hierarchy.

### B2. Legends and the Region filter card

22. The Store Map brought its **Region** colour legend and a **SUM(Line Total)** size legend, docked in a column on the right. Click the size legend's border and press the **X** to remove it (size is self-explanatory).
23. Click the Region colour legend, open its down arrow and tick **Floating**. Drag it onto an empty part of the map (the Pacific, bottom-left). Resize it small.
24. If Revenue by Category or the treemap added any other legend, remove or float it the same way.
25. Add the Region filter card: hover **Store Map**, click its down arrow → **Filters → Region**. A filter card appears on the right.
26. On the filter card's down arrow choose **Single Value (Dropdown)**. On the same arrow choose **Apply to Worksheets → All Using This Data Source** (this is what makes the KPIs respond; if it was already set in Module 6, Tableau shows it ticked).
27. On the card's down arrow tick **Floating**. Drag it to the top-right corner, over the right end of the title row. In the **Layout** tab set **x = 980, y = 8, w = 200, h = 50** (adjust so it does not cover the KPI row).
28. Set the dropdown to **(All)**. Rename the card if you like: down arrow → **Edit Title** → "Region".

> 📷 _Screenshot: Sales Overview at 1200×800: title row with Region dropdown top-right, four equal KPI tiles, full-width trend line, bar chart bottom-left, map bottom-right with a small floating colour legend over the ocean._

> ✅ **Checkpoint B:** With the Region dropdown set to **(All)**, KPI Revenue reads **$50.6M**. Change it to **Online**: KPI Revenue reads **$21.9M** (Online = $21,886,208.83) and the map goes empty because the Store Map's Channel = Store filter (Module 5) already excludes WEB, the only Online store. Set it back to **(All)**. If the KPIs did not change, step 26 was not applied to all worksheets.

## Part C: Actions (≈20 min)

### C1. Use as Filter

29. Hover **Revenue by Category** on the dashboard and click the small **funnel** icon on its border (tooltip: *Use as Filter*). It turns white/highlighted.
30. Click the **Water Sports** bar. Revenue Trend, Store Map and all four KPIs now show only Water Sports. Click the bar again to clear.

> ✅ **Checkpoint C1:** With **Water Sports** selected, KPI Revenue reads **$19.8M** (Water Sports all years = $19,838,886.94) and KPI Margin % stays around 46%. Click the bar again: KPI Revenue returns to $50.6M.

### C2. Highlight action on Region

31. **Dashboard → Actions…** → **Add Action → Highlight…**.
32. Name: **Highlight Region from map**. Source Sheets: tick only **Store Map**. Run action on: **Hover**. Target Sheets: tick all other sheets. Target Highlighting: **Selected Fields → Region**. **OK**, **OK**.
33. Hover a store in Colorado. Every mark that belongs to the Mountain region (other Mountain stores) lights up and the rest fade. If nothing happens on the bar chart, that is expected: Region is not in that view. If nothing happens anywhere, go to the **Store Map** worksheet and make sure `Region` is on **Detail** or **Color**.

### C3. URL action to the store page

34. **Dashboard → Actions… → Add Action → Go to URL…**.
35. Name: **Open store page**. Source Sheets: **Store Map** only. Run action on: **Menu**. URL Target: **New Browser Tab**. In the URL box type:
    ```text
    https://www.example.com/stores/<Store ID>
    ```
    Use the small **▸** arrow to the right of the URL box to insert `Store ID` rather than typing it, so the field name matches exactly. Click **Test Link** (it opens example.com with the first store's ID), then **OK**, **OK**.
36. Click a store on the map. At the bottom of the tooltip a link **Open store page** appears; click it to open `https://www.example.com/stores/S016` (or whichever store).

### C4. Tidy the generated filter action

37. **Dashboard → Actions…**. You will see an action named something like **Filter 1 (generated)**: this is what *Use as Filter* created. Select it → **Edit…**.
38. Rename it **Category filters all**. Confirm Run action on: **Select**. Under **Clearing the selection will**, choose **Show all values**. **OK**, **OK**.
39. Click **Camping**, then click it again. All sheets return to their unfiltered state.

> 📷 _Screenshot: the Actions dialog listing three actions: Category filters all (Filter), Highlight Region from map (Highlight), Open store page (URL)._

> ✅ **Checkpoint C:** Set the Region dropdown to **Mountain**. KPI Revenue reads **$4.7M**. To see the exact value, right-click the KPI Revenue tile → **View Data…**: the Summary tab shows Line Total **4,652,022.13** (Mountain all years = $4,652,022.13; View Data may omit the separators). Set the dropdown back to **(All)**.

## Part D: The Products dashboard, navigation and a show/hide filter panel (≈15 min)

40. **New Dashboard**; rename it **Products** (exact spelling). Size: **Fixed size**, 1200 × 800.
41. Drag a **Vertical** container onto the canvas, then a **Text** object into it reading **Meridian Products** (size 20, bold).
42. Drag a **Horizontal** container below the title. Drop **Top N Products** into it, then **Subcategory Treemap** to its right.
43. Drag **Category × Year** below the horizontal container, full width.
44. The **Top N** parameter control should appear on the right (it was shown in Module 6). If not: hover **Top N Products** → down arrow → **Parameters → Top N**. Leave it tiled on the right for now.
45. Double-click the **Top N Products** sheet title on the dashboard. In the editor delete the text, type **Top**, press space, click **Insert → Parameters.Top N**, press space and type **Products by Revenue**. **OK**. Change the parameter: the title follows.
46. **Navigation from Products to Sales Overview:** drag a **Navigation** object from Objects into the title row (drop it to the right of the title text; it becomes a button). Click its down arrow → **Edit Button…**. Navigate to: **Sales Overview**. Button style: **Text Button**, title **← Sales Overview**. **OK**.
47. Go to the **Sales Overview** dashboard and add a Navigation object the same way: Navigate to **Products**, title **Products →**. Place it in the title row to the left of the Region dropdown (use **Floating** and position x ≈ 780, y ≈ 8 if the tiled drop misbehaves).
48. **Test the buttons:** in Tableau Desktop a Navigation button only responds to **Alt + click** (or in **Presentation mode**, F7). Alt-click **Products →**, then Alt-click **← Sales Overview**.
49. **Show/hide filter panel on Products:** at the bottom of the Dashboard pane select **Floating**, then drag a **Vertical** container onto the Products dashboard. Place it at x = 900, y = 70, w = 280, h = 300 (Layout tab). In the Layout tab give it a white **Background** and a grey **Border**.
50. Drag the **Top N** parameter control into this floating container. Add a Category filter card: hover **Top N Products** → down arrow → **Filters → Category**, then drag that card into the floating container too. Set it to **Multiple Values (List)** and **Apply to Worksheets → Selected Worksheets** → tick the three Products sheets.
51. Select the floating container (down arrow → **Select Container**), then on the container's down arrow choose **Add Show/Hide Button**. A small button appears. Click the button's down arrow → **Edit Button…** and set Button Style **Text Button**, text **Filters** for both the shown and hidden states. **OK**.
52. Alt-click the Filters button: the panel disappears; Alt-click again: it returns.

> 📷 _Screenshot: Products dashboard with the title, a "← Sales Overview" button, Top N Products and treemap side by side, highlight table below, and a floating filter panel with a Filters toggle button._

> ✅ **Checkpoint D:** Set **Top N** to 10 and Category to **(All)**. The first bar in Top N Products is **Expedition Paddle 330** ($803,626.14) and the title reads **Top 10 Products by Revenue**. Both dashboards exist as tabs named exactly **Sales Overview** and **Products**.

## Part E: Phone layout (≈8 min)

53. On **Sales Overview**, click **Device Preview** at the top of the Dashboard pane. A device frame appears above the canvas.
54. In the Device type dropdown choose **Phone**, then click **Add Phone Layout**. Tableau generates a one-column layout.
55. In the Dashboard pane, the layout now has **Default** and **Phone**. With **Phone** selected, switch its mode from **Default** to **Custom**.
56. Rearrange so the order is: title, four KPIs, Revenue Trend, Revenue by Category. Select **Store Map** and remove it from the phone layout (it is unreadable at phone width; this does not affect the Default layout).
57. Click **Device Preview** again to return to the Default layout and confirm nothing moved.

> ✅ **Checkpoint E:** The Dashboard pane lists **Default** and **Phone** layouts for Sales Overview; the phone preview shows one column with the KPIs under the title and no map.

## Wrap-up

- **File → Save As** → `Meridian-L1-M09.twbx` (Tableau Packaged Workbook). Tableau Public: **File → Save to Tableau Public As…** → "Meridian L1 M09", then hide it from your profile.
- What you built: four KPI text sheets; a fixed 1200×800 **Sales Overview** with nested containers, a floating Region dropdown and legend, a filter action, a highlight action and a URL action; a **Products** dashboard with a dynamic title, two-way Navigation buttons and a show/hide filter panel; a phone layout.
- What's next: Module 10 opens `Meridian-L1-M09.twbx` and formats both dashboards (fonts, palette, tooltips, reference lines) and asks you to critique a bad dashboard.

## Stretch goals

1. **Download button.** On Sales Overview, drag a **Download** object into the title row; **Edit Button…** → Export to **PDF**, title **Export PDF**. — *Answer:* In Desktop, Alt-click the button to open the export dialog; on Tableau Cloud a viewer gets a one-click PDF of the dashboard. Not available in Tableau Public. Then drag a **Blank** object between the Download button and the Region dropdown to add spacing; set its width to about 20 px in the Layout tab.
2. **Dashboard-level Year filter.** Add a Year filter card: hover **Revenue Trend** → down arrow → **Filters → YEAR(Order Date)** (if Year is not offered, first add `YEAR(Order Date)` to the trend's Filters shelf on the worksheet). Set it to **Single Value (Dropdown)**, **Apply to Worksheets → All Using This Data Source**, float it next to Region. — *Answer:* With Year = 2025 and Region = (All), KPI Revenue reads **$11.8M** (2025 = $11,815,659.61) and KPI Orders reads **25,485**.
3. **Second clearing behaviour.** Duplicate the Sales Overview dashboard, change the **Category filters all** action to **Exclude all values** on clearing. — *Answer:* Every target sheet goes blank until a category is clicked; this is the "drill-through detail panel" pattern. Delete the duplicate afterwards so Module 10 finds exactly two dashboards.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| KPI shows `$50,613,220` or `50613219.96` instead of `$50.6M` | Custom format typed with one comma, or applied to the Data pane field instead of the pill | Right-click the pill on Text → Format… → Numbers → Custom → `$#,##0,,"M"` with two commas |
| KPI number is tiny or shows `Abc` | Fit is Standard, or the field landed on Detail instead of Text | Toolbar fit → Entire View; drag the pill onto the **Text** button |
| Region dropdown changes the map but not the KPIs or trend | Filter card scope is Only This Worksheet | Card down arrow → Apply to Worksheets → All Using This Data Source |
| Distribute Contents Evenly is greyed out | You selected a sheet, not the container; or the KPIs are not all inside the same container | Use Select Container from the sheet's down arrow, or drag items into the container in the Item hierarchy |
| Highlight action does nothing | `Region` is not in the Store Map view | Open the Store Map worksheet and drag `Region` to **Detail** |
| URL action opens `…/stores/%3CStore%20ID%3E` or an empty page | Field name typed by hand and misspelled | In the action's URL box delete the token and insert `Store ID` from the ▸ arrow menu |
| Navigation or Show/Hide button does nothing when clicked | Desktop requires Alt+click outside presentation mode | Hold **Alt** while clicking, or press **F7** for Presentation mode |
| Legend sits in a column and squashes the map | Legend is tiled | Legend down arrow → Floating, then drag it over the map |

## Answer key

All formulas and formats used in this lab, in order:

```text
-- Part A: KPI formats (right-click pill on Text → Format… → Numbers → Custom)
KPI Revenue   SUM([Line Total])            format  $#,##0,,"M"    → $50.6M
KPI Margin %  [Margin %]                   format  0.0%            → 46.0%
KPI Orders    COUNTD([Order ID])           format  #,##0           → 108,695
KPI AOV       Average Order Value          format  $#,##0          → $466

-- Calculated fields (Analysis → Create Calculated Field)
Gross Margin        = SUM([Line Total]) - SUM([Line Cost])     -- Module 5, reused
Margin %            = [Gross Margin] / SUM([Line Total])       -- Module 5, reused
Average Order Value = SUM([Line Total]) / COUNTD([Order ID])   -- Module 7, reused (create if missing)

-- Part C3: URL action (Run on Menu, New Browser Tab)
https://www.example.com/stores/<Store ID>

-- Part D: dynamic sheet title (Insert → Parameters.Top N)
Top <Parameters.Top N> Products by Revenue
```

Actions on Sales Overview:

| Name | Type | Source | Run on | Target / detail |
|---|---|---|---|---|
| Category filters all | Filter | Revenue by Category | Select | All other sheets; clearing → Show all values |
| Highlight Region from map | Highlight | Store Map | Hover | All other sheets; Selected Fields → Region |
| Open store page | URL | Store Map | Menu | `https://www.example.com/stores/<Store ID>`, New Browser Tab |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | $50.6M · 46.0% · 108,695 · $466 (from $50,613,219.96; 46.02%; 108,695; $465.64) |
| B | Region = Online → KPI Revenue $21.9M ($21,886,208.83); map empty |
| C1 | Water Sports selected → KPI Revenue $19.8M ($19,838,886.94) |
| C | Region = Mountain → KPI Revenue $4.7M; View Data shows 4,652,022.13 |
| D | Top 10 first bar Expedition Paddle 330 = $803,626.14; title "Top 10 Products by Revenue" |
| E | Default and Phone layouts exist; phone is one column, no map |
| Stretch 2 | Year = 2025 → $11.8M ($11,815,659.61) and 25,485 orders |
