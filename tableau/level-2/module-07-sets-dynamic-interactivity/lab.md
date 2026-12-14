# Lab 07: The Drill-into-set dashboard

**Course:** Tableau · Level 2 · Module 07
**Time:** 85–90 minutes (Parts A–F; Part F is independent and can be done first if the dashboard parts run long)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "I want to click two regions and see how they stack up against the whole company in every category, switch the trend between revenue, orders and margin by clicking the number, flip the map to a table when I need the figures, and get back to the starting view without reloading."
**You will build:** a dashboard named **Drill-into-set** driven by one set action, four parameter actions, two dynamic-zone-visibility booleans, a show/hide filter panel, a reset pattern, a legend highlight and a cross-dashboard filter action; plus a combined set of top products and high-return products for Tomás.
**Start from:** `Meridian-L2-M06.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M07.twbx`

## Before you start

- Files needed only if rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `dates.csv`; `shared-data/data/L2-analyst/returns.csv`.
- Concepts from the lecture this lab exercises, in order: sets and sets in calculations (slides "Three ways to define who is in the set", "Using a set once it exists", "Sets inside calculations: a set is a boolean", "Group vs set: pick the right tool"), set actions and proportional brushing ("The Change Set Values dialog", "Pattern 1: proportional brushing", "Pattern 2: drill into set (asymmetric drill-down)", "Pattern 3: selected vs rest", demo "Brushing the Category bar from the Region bar"), parameter actions and the CASE swap ("Setting up a parameter action", "Swapping the measure with CASE", "The aggregation choice in the Change Parameter dialog"), dynamic zone visibility ("Dynamic zone visibility in five steps (2022.3+)", "Three requirements for a visibility field", "Dynamic zone visibility vs sheet swapping"), show/hide panel and reset patterns ("Collapsible panels and the show/hide button", "Reset patterns, honestly"), legend highlighting and navigation with context ("Legend highlighting and navigation with context"), filter cards vs actions and performance ("Dashboard filter cards vs actions", "Performance considerations for set and parameter actions"), combined sets ("Three ways to define who is in the set").
- **Level 1 pieces this lab reuses:** the **Store Map** sheet (Level 1 Module 5) in Part C and the **Products** dashboard (Level 1 Module 9) in Part E. If you started Level 2 from `tableau/level-2/starter/`, you do not have them: build both from *Rejoining* steps 3–4 below (about five minutes) before Part C.
- Tableau Desktop 2025.x or Tableau Public. Everything in this lab works on Tableau Public. Dynamic zone visibility (Part C) needs **2022.3 or newer**; *Remove values from set* (Part D) needs 2020.2 or newer. Older versions: use the sheet-swapping fallback described in Part C.
- Snippets: every formula is in `snippets/interactivity.txt`.
- Keyboard note: in Tableau Desktop, Navigation buttons and Show/Hide buttons respond to **Alt + click** outside presentation mode (**F7**). Set, parameter, filter and highlight actions respond to a plain click.

### Rejoining if you don't have the previous file

You need the Module 1 data model (Sales related to Products, Stores, Dates and Returns), the `Margin %` calc and the two Level 1 dashboards (**Sales Overview**, **Products**). Minimum rebuild, about 12 minutes:

1. **Connect → Text file** → `sales_all.csv`. In the logical layer drag in `products.csv` (relate `ProductID`), `stores.csv` (`StoreID`) and `dates.csv` (`OrderDate` = `Date`); then drop `returns.csv` onto **Products** (`ProductID`), and drag the Returns table onto Stores (`StoreID`) and Dates (`ReturnDate` = `Date`) so it is a second base table as in Module 1, not a child of Sales. Rename the fields with spaces (`Line Total`, `Line Cost`, `Order ID`, `Order Line ID`, `Return ID`, `Store Name`, `Product Name`). Create an extract.
2. Calculated field **Margin %**: `(SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])`.
3. Sheet **Store Map**: double-click `Latitude` and `Longitude` (from stores), `Store Name` on Detail, `SUM(Line Total)` on Size. Sheet **Trend by Year**: `YEAR(Order Date)` on Columns, `SUM(Line Total)` on Rows (you will replace the measure in Part B).
4. Dashboard **Products** (needed for Part E): a bar of `Product Name` by `SUM(Line Total)`, sorted descending, with `Region` on Detail, on a dashboard named exactly **Products**.
5. Sanity check: a text sheet of `SUM(Line Total)` reads **$50,613,219.96** and `COUNT(Return ID)` reads **12,937**.

---

## Part A: Selected Regions set, set action and proportional brushing (≈20 min)

### A1. The set and the brushing calc

1. Open `Meridian-L2-M06.twbx` and **File → Save As** `Meridian-L2-M07.twbx` straight away.
2. In the Data pane, right-click `Region` (from Stores) → **Create → Set…**. On the **General** tab, tick **West** only. Name the set **Selected Regions**. **OK**. The set appears under *Sets* at the bottom of the Data pane.
3. **Analysis → Create Calculated Field**. Name **Selected Revenue**:
   ```text
   SUM(IF [Selected Regions] THEN [Line Total] END)
   ```
   A set used inside a calculation is TRUE for rows whose region is in the set and FALSE otherwise; rows outside the set return NULL, which SUM ignores.
4. Create **Selected Share**:
   ```text
   SUM(IF [Selected Regions] THEN [Line Total] END) / SUM([Line Total])
   ```
   Right-click it → **Default Properties → Number Format → Percentage**, 1 decimal.

### A2. The Region bar (the source)

5. New worksheet, rename **Region Bar**. `Region` on Rows, `Line Total` on Columns. Sort descending (toolbar sort icon). Mark type Bar.
6. Drag `Selected Regions` onto **Color**. The legend shows **In** and **Out**. Right-click **In** in the legend → **Edit Alias…** → `Selected`; alias **Out** → `Other`. Pick a strong colour for Selected and light grey for Other.
7. **Worksheet → Show Title** on; double-click the title and type `Click a region to add it to the comparison` on a second line in a smaller font.

### A3. The brushing bar (the target)

8. New worksheet, rename **Category Brushing**. `Category` on Rows. Drag `Line Total` onto Columns; then drag **Selected Revenue** onto the same axis (drop it on the axis until you see the two-column green icon) so Tableau creates **Measure Values** on Columns and **Measure Names** on Color. Sort Category descending by `SUM(Line Total)` (right-click the Category pill → **Sort → Field: Line Total, Sum, Descending**).
9. On the Color legend set `SUM(Line Total)` to light grey and `Selected Revenue` to the same strong colour you used for *Selected*. The Marks card for Measure Values: mark type **Bar**; on the **Size** card, make the bars thin enough that both show (or leave them side by side; both are fine for reading the share).
10. Drag **Selected Share** onto **Label**. Format it as a percentage if it is not already. Hide the title (**Worksheet → Show Title** off) and rename the Measure Names header aliases: right-click the legend items → **Edit Alias…**: `Total` and `Selected regions`.

> 📷 _Screenshot: Category Brushing with seven grey bars and shorter coloured bars beside them, Water Sports at the top labelled 18.0%._

> ✅ **Checkpoint A1 (West only):** on Category Brushing, Water Sports shows `SUM(Line Total)` **$19,838,886.94** and Selected Revenue **$3,564,670.21** (18.0%); Camping **$7,476,682.82** and **$1,371,983.91**. Method: Python, `sales_all` joined to `stores`, SUM(LineTotal) by Category where Region = West.

### A4. The dashboard and the set action

11. **New Dashboard**, rename **Drill-into-set**. Size **Fixed size**, **1400 × 900**. (Level 2 dashboards are 1400 × 900, larger than Level 1's 1200 × 800: they carry more objects and are read on a laptop or large monitor rather than projected. Modules 10 and 12 use the same size.)
12. Drag a **Vertical** container onto the canvas. Inside it: a **Text** object titled `Meridian: Drill-into-set` (bold, 20). Below it a **Horizontal** container; drop **Region Bar** on its left and **Category Brushing** on its right.
13. **Dashboard → Actions… → Add Action → Change Set Values…**. Name it `Add region to set`. Source Sheets: tick **Region Bar** only. Run action on: **Select**. Target Set: your data source, **Selected Regions**. *Running the action will:* **Add values to set**. *Clearing the selection will:* **Keep set values**. **OK** twice.
14. Test: click the **Online** bar. Both Online and West turn to the Selected colour, and the Category Brushing bars grow. Click an empty area of Region Bar: nothing changes (that is *Keep set values*).
15. Right-click `Selected Regions` in the Data pane → **Show Set**. A set control appears on the Region Bar worksheet; on the dashboard, use Region Bar's arrow → **Sets → Selected Regions** to add it as a floating card. Untick **West** in the card and watch the brushing bars shrink; tick it again. The control and the action edit the same set.

> 📷 _Screenshot: the dashboard with Online and West highlighted on the left bar and the brushing bar showing Water Sports at 60.7%._

> ✅ **Checkpoint A2 (set = {Online, West}):** Selected Revenue by Category reads **Water Sports $12,044,536.64 (60.7%)**, **Camping $4,635,498.10 (62.0%)**, **Climbing $3,459,674.82**, **Apparel $3,190,507.37**, **Footwear $3,031,561.18**, **Hiking $2,999,209.66**, **Accessories $1,748,986.32**. Total selected = **$31,109,974.09**; the rest of Meridian = **$19,503,245.87** (the two sum to $50,613,219.96). Method: Python, SUM(LineTotal) by Category where Region IN (Online, West). If your overlay replaced West with Online instead of adding, the action says *Assign values to set*: edit it to *Add values to set*.

## Part B: Parameter action, KPI tiles swap the trend measure (≈15 min)

16. Right-click in the Data pane → **Create Parameter…**. Name **Selected KPI**, Data type **String**, Allowable values **List**: `Revenue`, `Orders`, `Margin %`. Current value **Revenue**. **OK**.
17. Create three constant calculated fields (one per tile): **KPI Name (Revenue)** = `"Revenue"`, **KPI Name (Orders)** = `"Orders"`, **KPI Name (Margin)** = `"Margin %"`.
18. Build three KPI tiles (the Level 1 pattern: no Rows or Columns, a measure on **Text**, fit **Entire View**, title hidden):
    - **KPI Revenue**: `Line Total` on Text (format `$#,##0,,"M"` → **$50.6M**); drag **KPI Name (Revenue)** onto **Detail**.
    - **KPI Orders**: `Order ID` on Text, **Measure → Count (Distinct)** (→ **108,695**); **KPI Name (Orders)** on Detail.
    - **KPI Margin**: `Margin %` on Text (percentage, 1 decimal → **46.0%**); **KPI Name (Margin)** on Detail.
    If you have the Module 6 KPI tiles with ▲▼ indicators, duplicate those instead and just add the Detail field.
19. Create **Trend Measure**:
    ```text
    CASE [Selected KPI]
      WHEN "Revenue" THEN SUM([Line Total])
      WHEN "Orders"  THEN COUNTD([Order ID])
      ELSE [Margin %]
    END
    ```
20. New worksheet **Trend by KPI**: `Order Date` on Columns as **Year** (discrete), **Trend Measure** on Rows, mark type Line. Double-click the title and replace the text with `Trend: ` then **Insert → Parameters.Selected KPI**. The title reads **Trend: Revenue**.
21. On the dashboard, add a **Horizontal** container between the title and the bar row; drop the three KPI tiles into it, **Distribute Contents Evenly**. Drop **Trend by KPI** below the bar row.
22. **Dashboard → Actions… → Add Action → Change Parameter…**. Name `Pick KPI: Revenue`. Source: **KPI Revenue**, run on **Select**. Target Parameter: **Selected KPI**. Source Field: **KPI Name (Revenue)**, Aggregation **None**. Clearing the selection will: **Keep current value**. **OK**. Repeat for the other two tiles with their own KPI Name field (three actions in total; each dialog can only send one field).
23. Test: click **KPI Orders**. The line redraws and the title reads **Trend: Orders**. Click **KPI Margin**: **Trend: Margin %**.

> ✅ **Checkpoint B:** with *Orders* selected, the 2025 point is **25,485** and 2026 is **21,946**; with *Revenue*, 2025 is **$11,815,659.61**; with *Margin %*, 2025 is **46.09%** and 2022 **45.92%** (hover the points). Values from REFERENCE_NUMBERS. If the Source Field dropdown only offers `Line Total`, the KPI Name field is not on that tile's Detail.

## Part C: Dynamic zone visibility, map or table (≈15 min)

24. **Create Parameter** **View Mode**: String, List `Map`, `Table`, current value **Map**.
25. Two constant calcs: **Tab Label Map** = `"Map"` and **Tab Label Table** = `"Table"`. Two booleans:
    ```text
    Show Map   = [View Mode] = "Map"
    Show Table = [View Mode] = "Table"
    ```
26. Two tiny "tab" sheets: **Tab Map**: drag **Tab Label Map** onto **Text**, fit Entire View, title hidden, mark type Text, font 12 bold; give the worksheet a light background via **Format → Shading**. **Tab Table**: the same with **Tab Label Table**.
27. The two views to swap: you already have **Store Map** from Level 1 (if not, rebuild it per *Rejoining*). New worksheet **Region Table**: `Region` on Rows, `Category` on Columns, `Line Total` on Text, add row and column grand totals (**Analysis → Totals**).
28. On the dashboard, add a **Vertical** container to the right of **Trend by KPI** (or below it; the page is tall, so let the dashboard scroll if needed). Inside it, top: a **Horizontal** container with **Tab Map** and **Tab Table** (fixed height about 36 px). Below that: a **Vertical** container holding **Store Map**, and another **Vertical** container holding **Region Table**.
29. Select the container that holds **Store Map** (click the sheet, then its arrow → **Select Container: Vertical**). In the **Layout** tab tick **Control visibility using value** and choose **Show Map**. Select the container holding **Region Table** and choose **Show Table**. The table vanishes (View Mode is Map).
30. **Add Action → Change Parameter**: name `Tab: Map`, source **Tab Map**, run on **Select**, target **View Mode**, source field **Tab Label Map**, aggregation None, clearing **Keep current value**. Repeat as `Tab: Table` from **Tab Table** with **Tab Label Table**.
31. Test: click **Table**. The map disappears and the table takes its place; click **Map** to swap back.

*Fallback for Tableau Server older than 2022.3 (sheet swapping):* put Store Map and Region Table in one vertical container with titles hidden and fit Entire View; on each sheet add a filter on a calc `[View Mode]` keeping only `Map` (map sheet) or `Table` (table sheet). The sheet with no rows collapses. The deck's compare slide lists why this is fragile.

> ✅ **Checkpoint C:** Region Table's row totals read **Online $21,886,208.83**, **West $9,223,765.26**, **East $8,720,854.58**, **Central $6,130,369.16**, **Mountain $4,652,022.13**; grand total **$50,613,219.96**. If **Show Map** is missing from the visibility dropdown, it is not boolean or depends on the view: it must be exactly `[View Mode] = "Map"`.

## Part D: Collapsible filter panel and the reset pattern (≈12 min)

32. At the bottom of the Dashboard pane select **Floating**, drag a **Vertical** container onto the dashboard at about x = 1100, y = 60, w = 280, h = 320 (Layout tab). Give it a white background and a grey border.
33. From the **Trend by KPI** arrow → **Filters → Year of Order Date**; drag the resulting card into the floating container. Also add the **Selected Regions** set control (from Part A) and the **Selected KPI** parameter control (Region Bar arrow → **Parameters → Selected KPI**) into the container.
34. Select the floating container → arrow → **Add Show/Hide Button**. Arrow on the new button → **Edit Button…**: Button style **Text Button**, text `Filters` for both states; **OK**. Alt + click the button: the panel collapses. Leave it hidden.
35. **Reset sheet:** new worksheet **Reset**. Calc **Reset Value** = `"Revenue"`. Drag **Reset Value** onto **Text**; type the mark's text as `↺ Reset` (edit the Text label and keep the field inside, or set the font colour of the field white and add the word Reset). Fit Entire View, title hidden. Place it on the dashboard next to the Filters button (floating, about 90 × 36 px).
36. **Add Action → Change Parameter**: name `Reset KPI`, source **Reset**, run on **Select**, target **Selected KPI**, source field **Reset Value**, aggregation None. Test: click KPI Orders, then click Reset: the title returns to **Trend: Revenue**.
37. **Set reset:** edit the action `Add region to set` (Dashboard → Actions, select it, **Edit…**) and change *Clearing the selection will* to **Remove all values from set**. Test: click Online, then click a blank area of Region Bar (or press **Esc** while the bar is selected). Every region returns to *Other* and the brushing bars go to zero. Decide with the group which behaviour Marcus wants; *Keep set values* with a second action on **Menu** that uses *Remove values from set* is the alternative (add it as `Remove region (menu)` if you prefer that behaviour).
38. **Document the limitation.** Add a small **Text** object under the Reset button: `Reset returns the KPI to Revenue. Deselect the regions to clear the comparison. The Year filter is reset only by the Revert button on Tableau Cloud/Public.` This is true: Tableau has no bookmark-style reset, a parameter action resets only its parameter, a set action's clearing behaviour resets only its set, and no action can change a manual filter card. In Tableau Desktop there is no Revert at all.

> ✅ **Checkpoint D:** after clicking KPI Margin then Reset, Trend by KPI's title reads **Trend: Revenue** and the 2025 point is **$11,815,659.61**. After deselecting the regions, Category Brushing's Selected Revenue bars are empty and the Selected Share labels disappear (NULL ÷ total).

## Part E: Legend highlighting and navigation with context (≈10 min)

39. New worksheet **Legend Category**: `Category` on Rows and on **Color**, mark type Square, `SUM(Line Total)` on Detail, title hidden, fit Entire View, headers shown. Place it in the floating filter container or beside the brushing bar.
40. Put `Category` on **Detail** of **Trend by KPI** and **Store Map** (highlighting only reaches sheets that have the field). The trend now has one line per category; if you prefer a single line, skip the trend and use the map only.
41. **Add Action → Highlight**. Name `Highlight category`. Source **Legend Category**, run on **Select**. Target sheets: **Category Brushing**, **Store Map**. Target Highlighting: **Selected Fields → Category**. **OK**. Click **Water Sports** in the legend sheet: its bar and the stores carrying it stay bright, everything else fades. Compare with the built-in highlighter icon on the Measure Names colour legend, which only affects sheets using that legend.
42. **Navigation with context.** **Add Action → Filter**. Name `Open Products for region`. Source **Region Bar**, run on **Menu**. Target Sheets: choose the **Products** dashboard from the dropdown and tick its sheets. Target Filters: **Selected Fields**, add **Region → Region**. Clearing the selection will: **Show all values**. **OK**.
43. Click **West** on Region Bar; the tooltip shows a link **Open Products for region**. Click it: Tableau switches to the **Products** dashboard filtered to West. Add a **Navigation** object on Products back to **Drill-into-set** (`← Drill-into-set`, Text Button).

> ✅ **Checkpoint E:** on the Products dashboard after the menu action from **West**, the top product bar reads **Expedition Paddle 330** and the total revenue on that dashboard (if it has a KPI) is **$9,223,765.26**. Method: West revenue from REFERENCE_NUMBERS. If the action does not switch dashboards, the target sheets you ticked are on the current dashboard, not on Products.

## Part F: Combined set, Top 10 products and high-return products (≈12 min)

44. Right-click `Product Name` → **Create → Set…**. **Top** tab → **By field**: **Top 10** by `Line Total`, **Sum**. Name **Top 10 Products**.
45. Right-click `Product Name` → **Create → Set…**. **Condition** tab → **By formula**:
    ```text
    COUNT([Return ID]) / COUNT([Order Line ID]) > 0.05
    ```
    Name **High-Return Products**. (`Return ID` comes from the Returns table, which Module 1 related to Products as a second base table; `Order Line ID` counts sales lines per product. Both aggregate at Product Name through the shared Products table.)
46. Right-click **Top 10 Products** → **Create Combined Set…**. Second set **High-Return Products**; choose **Shared members in both sets**. Name **Top 10 & High Return**.
47. New worksheet **Set Check**: `Product Name` on Rows, `Line Total` on Text, and create **Product Return Rate** = `COUNT([Return ID]) / COUNT([Order Line ID])` (percentage, 2 decimals) on Text too. Drag **Top 10 Products** onto Filters: ten rows, every one Water Sports gear, return rates between **2.86%** (Expedition Paddle 330) and **4.71%** (Storm Kayak 710).
48. Replace the filter with **High-Return Products**: **189** products. Replace it with **Top 10 & High Return**: **no rows**. The intersection is empty.
49. Tell Tomás what that means: Meridian's ten best sellers are all Water Sports, the category with the lowest return rate after Climbing (3.83% of lines, REFERENCE_NUMBERS), so none crosses the 5% line. The high-return list is dominated by Apparel (53 products) and Footwear (48). Add **Set Check** as a hidden sheet or a second dashboard tab named **Returns watchlist** with the High-Return filter.

> ✅ **Checkpoint F:** Top 10 Products = **10** members with total revenue **$6,881,731.20**; High-Return Products = **189** of 343; Top 10 & High Return = **0** members. Method: Python, revenue = SUM(LineTotal) by ProductID from `sales_all.csv`, return rate = count of `returns.csv` rows ÷ count of sales lines per product. If your High-Return count differs, check that Returns is *related* to Products as a second base table, as in Module 1 (a physical join into Sales would drop unreturned lines or risk duplicates).

## Wrap-up

- Save as `Meridian-L2-M07.twbx`. Tableau Public: **Server → Tableau Public → Save to Tableau Public As…**; set actions, parameter actions, dynamic zone visibility and show/hide buttons all work on Public, and the Public toolbar has the **Revert** button that Desktop lacks.
- What you built: the `Selected Regions` set with an Add-to-set action and a proportional-brushing bar; three parameter actions that swap the trend measure via `Trend Measure`; a Map/Table toggle with `Show Map` and `Show Table` on dynamic zone visibility; a collapsible filter panel, a Reset sheet and a documented reset limitation; a legend highlight action and a Menu filter action that opens Products for the clicked region; the `Top 10 & High Return` combined set (empty, and that is the finding).
- What's next: Module 8 opens this file and builds a new layered map, **Store Catchment**, from the stores GeoJSON with BUFFER and DISTANCE; your **Store Map** and its Map/Table toggle stay as they are.

## Stretch goals

1. **Asymmetric drill-down.** Create a set `Selected Categories` on `Category` (General tab, nothing ticked), a calc `Drill Subcategory = IF [Selected Categories] THEN [Subcategory] ELSE "" END`, and a sheet with `Category` then `Drill Subcategory` on Rows. Set action: Assign values to set, clearing Remove all values from set. — *Answer:* clicking Camping shows its 5 subcategories (35 total exist, 5 per category) while the other six categories show one blank row; deselecting collapses everything. Hide the blank header by right-clicking it → Hide.
2. **Selected vs rest trend.** Put `Selected Regions` on Color of a copy of **Trend by KPI** (parameter on Revenue) with aliases Selected / Rest of Meridian. — *Answer:* with {Online, West} in the set, the Selected line for 2025 is **$7,379,124.92** (Python: SUM(LineTotal) for 2025 where Region IN (Online, West)); the two lines sum to $11,815,659.61 in 2025.
3. **Widen the watchlist.** Change Top 10 Products to Top 50 and rebuild the combined set. — *Answer:* **5** products are in both: Granite Paddleboard 470 (5.32%), Lite Kayak 360 (5.29%), Ridge Sleeping Pad 870 (5.97%), Storm Lanterns & Lighting 110 (5.13%), Granite Lanterns & Lighting 970 (5.24%). With the threshold at 4% instead, the original Top 10 ∩ >4% has **5** members.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Second region click replaces the first instead of adding | Set action uses *Assign values to set* | Edit the action → *Add values to set* |
| `Selected Regions` is greyed out in the Change Set Values dialog | `Region` is not on the source sheet | Put `Region` on Rows, Color or Detail of Region Bar |
| Source Field list in Change Parameter shows only `Line Total` | The constant KPI Name calc is not on the tile | Drag `KPI Name (…)` onto **Detail** of that tile |
| `Show Map` does not appear under Control visibility using value | Calc is not boolean, or depends on the view (e.g. uses SUM) | Use exactly `[View Mode] = "Map"`; parameters and FIXED LODs qualify |
| Trend Measure shows error "Cannot mix aggregate and non-aggregate" | A CASE branch is not aggregated | Every branch must be SUM, COUNTD or an aggregate calc such as `Margin %` |
| Show/Hide or Navigation button does nothing | Desktop needs Alt + click outside presentation mode | Hold **Alt**, or press **F7** |
| High-Return Products has far more or fewer than 189 members | Returns joined into Sales in the physical layer (dropping or duplicating lines), or Returns not related to Products | Relate Returns to Products, Stores, Customers and Dates as a second base table, as in Module 1 |

## Answer key

All formulas used in this lab, in order (also in `snippets/interactivity.txt`):

```text
Selected Revenue      = SUM(IF [Selected Regions] THEN [Line Total] END)
Selected Share        = SUM(IF [Selected Regions] THEN [Line Total] END) / SUM([Line Total])
KPI Name (Revenue)    = "Revenue"
KPI Name (Orders)     = "Orders"
KPI Name (Margin)     = "Margin %"
Margin %              = (SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])
Trend Measure         = CASE [Selected KPI]
                          WHEN "Revenue" THEN SUM([Line Total])
                          WHEN "Orders"  THEN COUNTD([Order ID])
                          ELSE [Margin %]
                        END
Title (Trend by KPI)  = Trend: <Parameters.Selected KPI>
Tab Label Map         = "Map"
Tab Label Table       = "Table"
Show Map              = [View Mode] = "Map"
Show Table            = [View Mode] = "Table"
Reset Value           = "Revenue"
High-Return Products  (Condition, by formula) = COUNT([Return ID]) / COUNT([Order Line ID]) > 0.05
Product Return Rate   = COUNT([Return ID]) / COUNT([Order Line ID])
Drill Subcategory     = IF [Selected Categories] THEN [Subcategory] ELSE "" END   (stretch)
```

Actions created: `Add region to set` (Change Set Values, Select, Add values, clearing Keep → changed to Remove all in Part D); `Pick KPI: Revenue / Orders / Margin %` (Change Parameter, Select, None); `Tab: Map`, `Tab: Table` (Change Parameter); `Reset KPI` (Change Parameter); `Highlight category` (Highlight, Selected Fields Category); `Open Products for region` (Filter, Menu, Region → Region, targets on the Products dashboard).

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 (West) | Water Sports total $19,838,886.94, selected $3,564,670.21; Camping $7,476,682.82 / $1,371,983.91 |
| A2 (Online + West) | Water Sports $12,044,536.64; Camping $4,635,498.10; Climbing $3,459,674.82; Apparel $3,190,507.37; Footwear $3,031,561.18; Hiking $2,999,209.66; Accessories $1,748,986.32; selected total $31,109,974.09; rest $19,503,245.87 |
| B | Orders 2025 = 25,485; Revenue 2025 = $11,815,659.61; Margin % 2025 = 46.09% |
| C | Online $21,886,208.83; West $9,223,765.26; East $8,720,854.58; Central $6,130,369.16; Mountain $4,652,022.13 |
| D | Title back to *Trend: Revenue*; brushing bars empty after deselect |
| E | Products dashboard filtered to West: $9,223,765.26 |
| F | Top 10 = 10 ($6,881,731.20); High-Return = 189; intersection = 0 |
