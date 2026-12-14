# Lab 10: Report design and storytelling

**Course:** Power BI · Level 1 · Module 10
**Time:** 80 minutes (Parts A–C ≈ 45 min, Parts D–E ≈ 35 min; split across two sessions if needed)
**Stakeholder request:** Dana Whitfield, CEO, asks: "The report does everything I asked, but I can't tell what I'm supposed to look at. Make the Overview tell me the story in five seconds, make it work on my phone, and please make it look like one company built it."
**You will build:** a themed, grid-aligned Overview page with insight titles, a mobile layout, alt text and tab order, and a rebuilt Executive page that fixes a deliberately bad one.
**Start from:** `Meridian-L1-M09.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M10.pbix`

## Before you start

- Files needed:
  - `Meridian-L1-M09.pbix` (your file from Lab 9)
  - `powerbi/level-1/module-10-report-design/snippets/meridian-theme.json`
  - `shared-data/data/L1-core/` (only if rejoining)
- Concepts from the lecture this lab exercises, in order:
  - Themes: gallery, Customize current theme, theme JSON keys (the "Three ways to apply a theme" and "A minimal Power BI theme JSON" slides)
  - The 12-column grid, gridlines, snap to grid, Align/Distribute (the "Set up a 12-column grid in Power BI Desktop", "Design numbers to remember" and "Demo: align and distribute the KPI row" slides)
  - Insight titles and measure-driven titles (the "Titles that label vs titles that state the insight" and "A title that updates with the slicer" slides)
  - Mobile layout (the "Create a mobile layout" slide)
  - Alt text and tab order (the "Accessibility checklist" slide)
  - The bad report gallery and before/after (the "The bad report gallery" and "Before and after: the Executive page" slides)

### Rejoining if you don't have the previous file

1. Open `Meridian-L1-M08.pbix` if you have it; it has the Overview and Products pages. Skip the Module 9 interactivity; nothing in this lab depends on it.
2. If you have neither file: create a new report, **Home → Get data → Text/CSV** and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` from `shared-data/data/L1-core/`. In **Model view** relate `Sales[ProductID] → Products[ProductID]`, `Sales[StoreID] → Stores[StoreID]`, `Sales[CustomerID] → Customers[CustomerID]`, `Sales[OrderDate] → Dates[Date]` (all many-to-one, single direction). Create these measures in a table called `_Measures` (**Home → Enter data**, one dummy column, name it `_Measures`, then **Measure tools → New measure**):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
```

3. Build an **Overview** page with: four cards (`Total Revenue`, `Gross Margin`, `Margin %`, `Order Count`, as Module 8 built them; the Gross Margin card becomes the Online Share card in Part B), a line chart of `Total Revenue` by `Dates[Date]` (month level), a bar chart of `Total Revenue` by `Products[Category]`, a bubble map of `Total Revenue` by `Stores[State]` with a visual-level filter `Stores[Channel]` = Store, and a slicer on `Dates[Year]`. Rough placement is fine; Part B fixes it.
4. Verify the `Total Revenue` card reads **$50,613,219.96**.

---

## Part A: Import the Meridian theme (≈10 min)

A **theme** is a set of colors, fonts and visual defaults applied to the whole report. Power BI stores it as a JSON text file.

1. Open `Meridian-L1-M09.pbix`. Go to the **Overview** page.
2. In the ribbon, click **View**. In the **Themes** group, click the drop-down arrow on the theme gallery to open it. Notice the built-in themes; hover over two or three to see their colors, but do not pick one.
3. In the same drop-down, click **Browse for themes**.
4. Browse to `powerbi/level-1/module-10-report-design/snippets/meridian-theme.json` and click **Open**. Power BI shows a "Theme imported successfully" message. Click **Close**.
5. Look at the Overview page. The data colors are now forest green, amber and slate; visual titles are 14 pt; card values are 28 pt green.
6. Open the theme file in a text editor (Notepad or VS Code) and read it alongside this table. Do not edit it yet.

| Key | What it controls | Meridian value |
|---|---|---|
| `name` | Name shown in the Themes gallery | "Meridian Outfitters" |
| `dataColors` | Ordered list of colors every visual uses; the first is the accent | 8 colors: forest, amber, slate, … |
| `background` | Page background color | `#FFFFFF` |
| `foreground` | Default text color | `#333333` |
| `tableAccent` | Header/total color in tables and matrices | `#D9892B` (amber) |
| `textClasses` | Default font, size and color for title, label and callout text | Segoe UI, 14 / 10 / 28 pt |
| `visualStyles` | Per-visual defaults: `*` = every visual; `card` = card visuals | Title 14 pt left-aligned; card value 28 pt |

7. In the ribbon, **View → Themes drop-down → Customize current theme**. Click through the tabs (**Name and colors**, **Text**, **Visuals**, **Page**, **Filter pane**) to see the same settings in dialog form. Click **Cancel** so you do not change anything.
8. Click a card visual. In the **Format visual** pane (the paintbrush icon in the Visualizations pane), open **Callout value** (or **Values**, depending on your card version). Confirm the font size reads 28 and the color is forest green. This came from the theme, not from you.

> 📷 _Screenshot: the View ribbon with the Themes gallery open, "Meridian Outfitters" shown under "This report", and the Overview page recolored in green/amber/slate._

> ✅ **Checkpoint A:** **View → Themes drop-down** shows **Meridian Outfitters** as the current theme, and the bar chart's first (largest) bar is forest green (`#1F5F3F`). If the colors did not change, the import failed; see Troubleshooting.

## Part B: Rebuild the Overview page on a 12-column grid (≈30 min)

### B1. Canvas and grid

9. Click an empty area of the Overview canvas so no visual is selected. In the Visualizations pane the **Format page** pane appears (paintbrush icon).
10. Open **Canvas settings**. Set **Type** to **Custom**, **Width** `1280`, **Height** `720`. (This is the same as 16:9 but written out so your numbers match this lab.)
11. In the ribbon, **View → Page options** group: tick **Gridlines** and **Snap to grid**. Dots appear on the canvas. They are design-time only; readers never see them.

The grid we use: **24 px margins**, **12 columns of 88 px**, **16 px gutters**. 24 + 12 × 88 + 11 × 16 + 24 = 1280. A visual spanning *n* columns is `88n + 16(n − 1)` px wide. The left two columns (192 px) are the slicer rail; the remaining ten columns (1024 px, starting at x = 232) hold the content.

### B2. Place every visual by typing its position

Positions and sizes are typed, not dragged. For each visual: select it → **Format visual → General → Properties** → **Size** (Height, Width) and **Position** (Horizontal, Vertical). Type the number and press **Enter**.

12. **Title text box.** **Insert → Text box**. Type `Meridian Outfitters — Sales Overview`. Select the text, set the font size to **20** and **Bold** using the text box toolbar. Then set its properties:

| Property | Value |
|---|---|
| Horizontal | 232 |
| Vertical | 24 |
| Width | 1024 |
| Height | 48 |

13. **Slicer rail.** Select the **Year** slicer: Horizontal `24`, Vertical `24`, Width `192`, Height `160`. If you have a second slicer from Module 9 (for example Region), place it at Horizontal `24`, Vertical `200`, Width `192`, Height `200`. Any further slicers stack below at 16 px gaps. If a slicer is wider than 192, switch its **Format visual → Slicer settings → Style** to **Vertical list** or **Dropdown**.
14. **KPI row.** You need four cards: `Total Revenue`, `Margin %`, `Order Count`, and `Online Share`. Your Module 8 page has `Gross Margin` as its fourth card: keep that card, place it in the Online Share slot below, and change its field in step 16 (Dana wants the online share on the headline row; Gross Margin stays one hover away in the Total Revenue tooltip and on the Products matrix). If you have only three cards, click the empty canvas, click **Card** in the Visualizations pane, and drag `Total Revenue` onto it for now. Set the four cards:

| Card | Horizontal | Vertical | Width | Height |
|---|---|---|---|---|
| Total Revenue | 232 | 88 | 244 | 96 |
| Margin % | 492 | 88 | 244 | 96 |
| Order Count | 752 | 88 | 244 | 96 |
| Online Share | 1012 | 88 | 244 | 96 |

   (Each card is 244 wide; 232 + 244 + 16 = 492, and so on; the last card ends at 1256 = 1280 − 24.)

15. **Trend line (full width).** Select the revenue-by-month line chart: Horizontal `232`, Vertical `200`, Width `1024`, Height `232`.
16. **Online Share measure.** Select the `_Measures` table in the Data pane, **Measure tools → New measure**, and enter each of the following (one at a time). CALCULATE with one simple filter is the one Level 2 function we borrow; copy it exactly; Level 2 Module 4 explains it. Here it simply means "Total Revenue, but only for the Online channel".

```dax
Online Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )
```

```dax
Online Share =
DIVIDE ( [Online Revenue], [Total Revenue] )
```

   With `Online Share` selected, **Measure tools → Format → Percentage**, **Decimal places** `1`. Drag `Online Share` onto the fourth card, replacing whatever field was there.
17. **Bottom row.** Select the revenue-by-category bar chart: Horizontal `232`, Vertical `448`, Width `504`, Height `248`. Select the store map (the bubble map; Module 9 re-pointed it to `Stores[StoreName]` with latitude and longitude, and it still carries the `Channel` = Store filter): Horizontal `752`, Vertical `448`, Width `504`, Height `248`. (504 = 88 × 5 + 16 × 4; the bottom edge is 696 = 720 − 24.)
18. Anything else on the page (a brand donut, an extra table) does not answer Dana's question. Cut it (**Ctrl+X**), go to the **Products** page and paste it (**Ctrl+V**), or delete it. Target: title + 4 cards + line + bar + map + slicers.

### B3. Align, distribute and tidy

19. Hold **Ctrl** and click all four cards. The **Format** tab appears on the ribbon. Click **Align → Align top**, then **Align → Distribute horizontally**. Nothing should move, because you typed exact values; if something jumps, a value was mistyped. Fix it in Properties.
20. **Ctrl**-click the bar chart and the map → **Format → Align → Align bottom**.
21. For each visual, in **Format visual → General**: turn **Effects → Visual border** and **Shadow** off (they should already be off). Turn **Effects → Background** on with white, 0% transparency (the theme sets this; just confirm).
22. **Number formats.** Leave the measure formats as Module 7 set them (Currency 2 dp, Percentage 2 dp, Whole number) so the capstone checks still read $50,613,219.96 and 46.02%; change how the *cards* display them instead. Select the `Total Revenue` card → **Format visual → Callout value → Display units → Millions**, **Value decimal places** `1`. The card reads **$50.6M**. The `Order Count` card reads **108,695** and the `Margin %` card **46.02%** with no change. `Online Share` is Percentage, 1 decimal from step 16: **43.2%**.
23. On the line chart, **Format visual → Y-axis → Values → Display units → Millions**. On the bar chart, do the same for the **X-axis** (the value axis of a horizontal bar chart).

### B4. Insight titles

24. **Typed titles.** Select the bar chart → **Format visual → General → Title → Text** and type `Water Sports is 39.2% of all-time revenue`. Select the map → Title text `Grand Rapids leads 39 stores at $823K`. These two statements are true for all years combined, so a typed title is acceptable here. (Water Sports: $19,838,886.94 / $50,613,219.96 = 39.20%; Grand Rapids, S025: $823,480.17, the largest physical store. The online store is excluded from the map by its `Channel` filter, so a title about Online would describe something the map does not show; Online gets its own card and title in steps 26–28.)
25. **Accent color.** Select the bar chart → **Format visual → Visual → Bars → Colors**. Turn **Show all** on. Set **Water Sports** to forest green `#1F5F3F` and every other category to slate `#8899AA`. Now the title and the one green bar say the same thing.
26. **Measure-driven title.** Create two more measures in `_Measures`:

```dax
Overview Title =
"Meridian revenue " & FORMAT ( [Total Revenue], "$#,0.0,,M" )
```

```dax
Channel Title =
"Online is " & FORMAT ( [Online Share], "0.0%" )
    & " of revenue in "
    & SELECTEDVALUE ( Dates[Year], "all years" )
```

   In `FORMAT`, each comma after `0.0` divides by 1,000, so two commas give millions; the trailing `M` is literal text. `SELECTEDVALUE` returns the single selected year or the fallback `"all years"`.
27. Select the line chart → **Format visual → General → Title**. Next to **Text**, click the **fx** button (conditional formatting). In the dialog set **Format style** to **Field value**, **What field should we base this on?** to `_Measures → Overview Title`, click **OK**. The title now reads **Meridian revenue $50.6M**.
28. Select the `Online Share` card → **General → Title → turn Title on** → **Text → fx → Field value → Channel Title**. The card title reads **Online is 43.2% of revenue in all years**.
29. Click **2025** in the Year slicer. The line chart title changes to **Meridian revenue $11.8M** and the card title to **Online is 45.6% of revenue in 2025**. Click **2026**: **$10.8M** and **49.0%**. Clear the slicer.
30. Select the title text box and make sure it sits above everything: **Format → Bring forward → Bring to front**.

> 📷 _Screenshot: the Overview page at 1280×720 with gridlines on: title top-left, four cards in a row, full-width line chart, category bar and map side by side, slicers in the left rail, Water Sports the only green bar._

> ✅ **Checkpoint B:** With no slicer selection, the line chart title reads **Meridian revenue $50.6M** (from $50,613,219.96), the `Online Share` card reads **43.2%** (= $21,886,208.83 / $50,613,219.96), and `Order Count` reads **108,695**. With **2026** selected, `Online Share` reads **49.0%** and the title **$10.8M**. The four cards share Vertical = 88 and Height = 96.

## Part C: Mobile layout (≈10 min)

A **mobile layout** is a second arrangement of the same visuals for a portrait phone. It does not change the desktop page.

31. On the Overview page, **View → Mobile layout**. The canvas becomes a phone shape and a **Page visuals** pane lists every visual on the page.
32. Drag the title text box to the top of the phone canvas and stretch it to full width.
33. Drag the four cards below it, two per row (`Total Revenue` and `Online Share` first, then `Margin %` and `Order Count`). Resize each to half the phone width.
34. Drag the line chart below the cards, full width, about a third of the screen tall.
35. Drag the category bar chart below the line chart, full width. Leave the **map** and the slicers out; a map is unreadable at phone size and the mobile app provides a filter pane.
36. Select the line chart in the mobile canvas → **Format visual → Legend → Off** (mobile-only formatting; the desktop page keeps its legend).
37. Scroll the phone canvas to confirm the order: title, cards, trend, categories. **View → Mobile layout** again to return to the desktop view and confirm nothing moved there.

> 📷 _Screenshot: the mobile layout view with the title, a 2×2 block of cards, the trend line and the category bar stacked vertically; the Page visuals pane shows the map still unplaced._

> ✅ **Checkpoint C:** In mobile layout view the **Page visuals** pane shows the map and slicers as unplaced (still listed with a thumbnail), and the desktop Overview page is unchanged when you exit mobile layout.

## Part D: Accessibility (≈10 min)

38. **Alt text.** Select the line chart → **Format visual → General → Alt text**. Type: `Line chart of monthly revenue 2022 to 2026 showing about 12 percent annual growth with a peak each summer.` Repeat for each visual, describing the insight, not the chart type:
    - Category bar: `Bar chart of revenue by category. Water Sports leads with 39.2 percent of all-time revenue.`
    - Map: `Map of revenue by store, physical stores only. Grand Rapids leads at 823 thousand dollars; the three newest stores are smallest.`
    - Each card: `Card showing <measure name>.` (e.g. `Card showing total revenue in millions of dollars.`)
    - Slicers: `Year slicer. Filters every visual on the page.`
39. **Dynamic alt text (optional).** For the line chart, click **fx** next to Alt text → **Field value → Overview Title**. A screen reader now hears the current revenue figure.
40. **Tab order.** **View → Selection**. In the Selection pane click the **Tab order** tab. Drag items into reading order: title text box, Total Revenue, Margin %, Order Count, Online Share, line chart, category bar, map, then the slicers. Readers press **Tab** to move between visuals in this order.
41. **Keyboard test.** Click the canvas, press **Tab** repeatedly and watch the focus outline follow your order. Press **Enter** on the bar chart, then arrow keys to move between bars, **Esc** to leave.
42. **Contrast check.** The theme's text color `#333333` on white has a contrast ratio of about 12.6:1, above the 4.5:1 WCAG AA minimum. Confirm no visual overrides the text color with a light grey.

> ✅ **Checkpoint D:** Every visual on Overview has non-empty alt text (select each and look at **General → Alt text**), and the **Tab order** list starts with the title text box and ends with the slicers.

## Part E: Critique and fix the bad Executive page (≈20 min)

A colleague left Meridian in a hurry. Their last work was an **Executive** page for Dana, built from the same model. Here is a faithful description of it. Read it, then answer the two questions below before you build.

> **The "Executive" page, as delivered**
>
> - Canvas 16:9, no page title, no text boxes.
> - **11 visuals**, each with a drop shadow and a grey border, placed by hand so none of the edges line up.
> - Top-left: a **pie chart** with the **3D-style** "rotation and shadow" look turned on, showing `Sum of LineTotal` by **Subcategory**: 35 slices with a 35-item legend. Title: `Sum of LineTotal by Subcategory`.
> - Top-right: five **cards** showing `Sum of LineTotal` (50613219.96), `Sum of LineCost` (27320441.90), `Sum of Quantity`, `Count of OrderLineID`, and `Average of Discount` (0.0729), with no display units and the default titles.
> - Middle: a **column chart** of revenue by **Year** titled `Chart 2`, and next to it a **line chart** of the same measure by Year titled `Sum of LineTotal by Year`.
> - Middle-right: two cards, `Revenue vs last year` and `Margin vs last year`, where the value text is **green when up and red when down** and nothing else indicates direction.
> - Bottom: a **bar chart** of the top 10 stores by revenue whose value axis **starts at $750,000**, so Grand Rapids ($823K) looks nearly twice as long as Los Angeles ($782K). Default title `Sum of LineTotal by StoreName`.
> - Bottom-right corner: a **Year slicer** and a **Region slicer**, squeezed into the last 200 pixels.
> - Each visual uses its own colors: the pie uses all 35 default theme colors, the column chart is purple, the line is orange, the store bars are teal.

43. **Critique.** In a text box on a new blank page (**Insert → New page**, rename it `Executive critique`), list **at least six** problems with the page, one line each, and the fix for each. Use the bad report gallery from the lecture as your checklist: 3D pie, rainbow colors, too many visuals, truncated axis, unlabeled units, default titles, plus anything about layout, color-blind safety and audience you noticed. (A model critique is in the answer key. Write yours first.)
44. **Rebuild.** **Insert → New page**, rename it **Executive**. Set the canvas to 1280 × 720 and turn on gridlines and snap. Build the fixed page using the same grid as Overview:

| Element | Visual | Horizontal | Vertical | Width | Height | Notes |
|---|---|---|---|---|---|---|
| Title | Text box | 232 | 24 | 1024 | 48 | `Meridian Outfitters — Executive summary`, 20 pt bold |
| Year slicer | Slicer | 24 | 24 | 192 | 160 | Vertical list |
| Revenue | Card | 232 | 88 | 244 | 96 | `Total Revenue`, Millions, 1 decimal |
| Margin % | Card | 492 | 88 | 244 | 96 | 2 decimals (Module 7 format) |
| Orders | Card | 752 | 88 | 244 | 96 | `Order Count`, whole number |
| Online share | Card | 1012 | 88 | 244 | 96 | Title via `Channel Title` |
| Categories | Bar chart (horizontal) | 232 | 200 | 504 | 496 | `Total Revenue` by `Category`, sorted descending; Water Sports green, others slate; title `Water Sports is 39.2% of revenue` |
| Top 10 stores | Bar chart (horizontal) | 752 | 200 | 504 | 496 | `Total Revenue` by `StoreName`, **Filters → Top N 10 by Total Revenue**; value axis **Range → Minimum 0**; display units Thousands; title `Grand Rapids leads physical stores at $823K` |

45. For the store chart: **Format visual → Visual → X-axis → Range → Minimum** `0`. If the box is blank it already auto-starts at zero; type `0` anyway so nobody can change it by accident. Exclude the WEB store so physical stores are comparable: **Filters on this visual → StoreName → Basic filtering**, untick `meridianoutfitters.com` (or filter `Stores[Channel]` = Store).
46. Delete nothing else from the model. The 3D pie, the five raw cards, the duplicate year charts and the red/green cards simply do not get rebuilt; their information lives in the Overview, Products and Store detail pages.
47. Add alt text to each visual on the Executive page and set tab order (title, cards, categories, stores, slicer), exactly as in Part D.
48. Copy the navigation buttons from Module 9 onto the new page if you want it reachable from the nav bar (optional).

> 📷 _Screenshot: the rebuilt Executive page: title top-left, four cards, two tall bar charts side by side with Water Sports in green and the store axis starting at $0, Year slicer in the left rail._

> ✅ **Checkpoint E:** The Executive page has **6 visuals plus one slicer** (a text box is not a visual). The top store bar reads **$823K** (Grand Rapids, $823,480.17) and Los Angeles reads **$782K**, and the bars look nearly equal in length (ratio 1.05). Your critique lists at least six problems.

## Wrap-up

- Save as `Meridian-L1-M10.pbix`.
- What you built: the Meridian theme applied from JSON; a grid-aligned Overview with KPI row, full-width trend, bar and map, a left slicer rail, and two measure-driven titles; a mobile layout; alt text and tab order; a critiqued and rebuilt Executive page.
- What's next: Module 11 publishes this file to the Power BI Service, pins the four Overview cards (Total Revenue, Margin %, Order Count, Online Share) and the trend line to a dashboard, and shows your mobile layout on a phone. It expects the Overview, Products, Executive and Executive critique pages, the hidden Store detail and Product tooltip pages, and the `DataFolder` parameter from Module 4.

## Stretch goals

1. **Accent color by measure.** Replace the manual bar colors in step 25 with a color measure so the accent follows the data. — *Answer:*

```dax
Category Color =
IF ( SELECTEDVALUE ( Products[Category] ) = "Water Sports", "#1F5F3F", "#8899AA" )
```

   Apply via **Bars → Colors → fx → Format style: Field value → Category Color**. Turn **Show all** off first.

2. **Edit the theme.** Copy `meridian-theme.json` to `meridian-theme-dark.json`, change `background` to `#1B1F23` and `foreground` to `#F2F2F2`, and change the `"*"` visual `background` color to `#242A30`. Import it with **Browse for themes**. — *Answer:* the page turns dark; the data colors stay the same. Check contrast: `#F2F2F2` on `#1B1F23` is about 15:1, which passes. Switch back by re-importing the original file.

3. **Dynamic year in the page title.** Make the title text box respond to the slicer. — *Answer:* text boxes cannot bind to measures, so use a **Card** instead: a card showing a measure `Page Title = "Meridian Outfitters — Sales Overview, " & SELECTEDVALUE ( Dates[Year], "all years" )`, with **Callout value** font 20 bold and category label off. Place it at 232, 24, 1024, 48 in place of the text box.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "Browse for themes" says the file is invalid or nothing changes | The JSON was edited and broke (missing comma, trailing comma) or the file was saved as `.txt` | Validate the JSON (paste into a JSON validator or run `python3 -c "import json;json.load(open('meridian-theme.json'))"`); make sure the extension is `.json` |
| The fx button next to the title is greyed out | The visual's **Title** toggle is off, or you are in the Format *page* pane, not Format *visual* | Select the visual, turn **General → Title** on, then click fx |
| Title shows `Meridian revenue $50613219.96M` or `$50,613,220M` | Format string typed wrongly: the commas after `0.0` are what divide by a million | Use exactly `"$#,0.0,,M"` (two commas) |
| Title shows "Online is 43.2% of revenue in all years" even when 2025 is selected | The Year slicer is from a different table than `Dates[Year]`, or interactions were edited in Module 9 so the slicer does not filter that visual | Use `Dates[Year]` in both the slicer and `SELECTEDVALUE`; check **Format → Edit interactions** |
| `Online Share` shows 100% or blank | `Stores[Channel]` values are not exactly `Online`, or Sales is not related to Stores | Check the value in the Data pane; check the Sales → Stores relationship in Model view |
| Align / Distribute commands are missing | Fewer than two (Align) or three (Distribute) visuals selected, or no visual selected so the Format tab is hidden | Ctrl-click the visuals first; the Format tab is contextual |
| Mobile layout shows the desktop page shrunk on a phone | The page has no mobile layout, or the phone is in landscape | Create the layout in **View → Mobile layout**; rotate the phone to portrait |
| Cards show `50.61M` without `$` | The measure format is Decimal, not Currency | **Measure tools → Format → Currency** on `Total Revenue` |

## Answer key

All formulas used in this lab, in order:

```dax
-- Rejoining only (Module 7 measures)
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )

-- Part B
Online Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )

Online Share =
DIVIDE ( [Online Revenue], [Total Revenue] )

Overview Title =
"Meridian revenue " & FORMAT ( [Total Revenue], "$#,0.0,,M" )

Channel Title =
"Online is " & FORMAT ( [Online Share], "0.0%" )
    & " of revenue in "
    & SELECTEDVALUE ( Dates[Year], "all years" )

-- Stretch 1
Category Color =
IF ( SELECTEDVALUE ( Products[Category] ) = "Water Sports", "#1F5F3F", "#8899AA" )

-- Stretch 3
Page Title =
"Meridian Outfitters — Sales Overview, " & SELECTEDVALUE ( Dates[Year], "all years" )
```

Grid positions (Overview), all in pixels on a 1280 × 720 canvas:

| Visual | H | V | W | Ht |
|---|---|---|---|---|
| Title text box | 232 | 24 | 1024 | 48 |
| Year slicer | 24 | 24 | 192 | 160 |
| Cards ×4 | 232 / 492 / 752 / 1012 | 88 | 244 | 96 |
| Line chart | 232 | 200 | 1024 | 232 |
| Category bar | 232 | 448 | 504 | 248 |
| Store map | 752 | 448 | 504 | 248 |

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A | Current theme "Meridian Outfitters"; largest bar `#1F5F3F` | Theme import |
| B | Title `Meridian revenue $50.6M`; Online Share 43.2%; Order Count 108,695; 2026: 49.0% and `$10.8M`; 2025: `$11.8M` and 45.6% | $50,613,219.96 total; $21,886,208.83 / $50,613,219.96 = 43.24%; 2026 online $5,271,057.20 / $10,757,140.20 = 49.00%; 2025 $5,393,310.76 / $11,815,659.61 = 45.65% |
| C | Map and slicers unplaced in mobile layout; desktop page unchanged | Visual check |
| D | Alt text on every visual; tab order title → cards → charts → slicers | Selection pane → Tab order |
| E | 6 visuals + 1 slicer; Grand Rapids $823K vs Los Angeles $782K, ratio 1.05 | $823,480.17 / $782,301.61 |

### Model critique for Part E (any six of these earn full marks)

| # | Problem | Why it matters | Fix |
|---|---|---|---|
| 1 | 3D-style pie of 35 subcategories | Angles are hard to compare, 3D distorts them, 35 slices and a legend cannot be read | Sorted horizontal bar of the 7 categories; subcategories move to the Products page or a drill-through |
| 2 | Every visual in a different color; pie uses 35 hues | No accent, nothing stands out, legend has to be relearned per visual | Theme data colors; one accent (Water Sports green), slate for the rest |
| 3 | 11 visuals, hand-placed, borders and shadows | No hierarchy, slow (11 queries per slicer click), looks unfinished | 6 visuals on the 12-column grid, borders and shadows off |
| 4 | Store bar axis starts at $750K | A 5% difference looks like 2:1; the chart lies | Value axis minimum 0; display units Thousands |
| 5 | Raw numbers (50613219.96, 0.0729), no units | Reader must guess millions vs thousands vs percent | Measures formatted: $50.6M, 46.02%, 108,695, 7.29% |
| 6 | Default titles (`Sum of LineTotal by Subcategory`, `Chart 2`) | Field names, not insights | Insight titles: `Water Sports is 39.2% of revenue`; measure-driven `Overview Title` |
| 7 | Up/down shown by red vs green text only | Invisible to about 8% of men and in black-and-white print | Green vs slate plus a +/− sign and the % change in the label |
| 8 | Duplicate column and line charts of the same measure by Year | Two visuals, one message | Keep one; or drop both because the Overview already has the trend |
| 9 | Five cards include cost, quantity, line count and average discount | Not Dana's question; Lena's and Tomás's numbers | Four KPIs that answer "how is revenue doing": revenue, margin %, orders, online share |
| 10 | Slicers squeezed into the bottom-right corner | Least-read position; readers miss that the page is filtered | Left rail, top |
| 11 | No page title or context | Reader does not know what page this is or whose question it answers | Title text box top-left: `Meridian Outfitters — Executive summary` |
| 12 | No alt text or tab order | Screen-reader and keyboard users cannot use the page | Alt text per visual; tab order title → cards → charts → slicer |
