# Lab 09: Rebuild, translate, recommend

**Course:** Tableau · Level 3 · Module 09
**Time:** 90 minutes (Parts A, C, D). Part B is an extra 30 minutes for students who have also completed Power BI Level 1 or 2; everyone else reads it.
**Stakeholder request:** Dana Whitfield, CEO, asks: "The store managers have been shown a Power BI page by a consultant and the analytics team swears by Tableau. Show me the same executive page in both, tell me what translates, and give me a one-page recommendation I can take to the board."
**You will build:** the Power BI Level 1 capstone's **Executive summary** page as a Tableau dashboard (with a Store Detail drill-through equivalent); optionally the Tableau Level 2 **Drill-into-set** behaviour in Power BI; a 15-construct translation cheat sheet; a one-page platform memo for Meridian.
**Start from:** `Meridian-L3-M08.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L3-M09.twbx`, plus `translation-cheatsheet.md` and `platform-recommendation.md` in the same folder

## Before you start

- Files needed: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `dates.csv` (only if rejoining); `powerbi/level-1/module-12-capstone/solution-walkthrough.md` (Part 3, "Page 1: Executive summary") as the specification you rebuild; `shared-data/REFERENCE_NUMBERS.md`.
- Concepts from the lecture this lab exercises, in order: worksheet-first vs model-first (slides "The core philosophies", "How each tool answers 'Water Sports share of revenue'"), modeling and calculation translation ("Data modeling", "Calculations, construct by construct", "One pattern, both dialects: first order date per customer"), the KPI tile demo ("Demo: the same KPI tile, both ways"), actions vs cross-filter / drill-through / bookmarks ("Interactivity: actions versus report behaviours"), licensing shape and ecosystems ("Licensing shape, not prices", "Ecosystems: where each platform lives"), the six scenarios, coexistence and migration ("When to pick which: six scenarios", "Coexistence: one semantic layer, two front ends", "Migration realities: what translates and what does not", "A migration method that survives contact with reality").
- Tableau Desktop 2025.x or Tableau Public for Part A. Part B needs Power BI Desktop and `Meridian-L2-Capstone.pbix` or `Meridian-L1-Capstone.pbix`.
- Snippets: every Tableau calculation and DAX formula is in `snippets/lab-formulas.txt`. Model answers for Parts C and D are in `snippets/translation-cheatsheet.md` and `snippets/platform-recommendation.md`; write your own first.
- Tableau names fields with spaces: `Line Total`, `Line Cost`, `Order ID`, `Order Date`, `Store Name`, `Store ID`. Power BI names are `Sales[LineTotal]`, `Stores[StoreName]` and so on. Keep each dialect's spelling in the cheat sheet.

### Rejoining if you don't have the previous file

You need a Tableau data source with Sales related to Products, Stores and Dates, and the `Margin %` calc. Two routes, about 10 minutes either way:

1. **Certified source (preferred).** **Connect → Tableau Server / Tableau Cloud** → sign in → pick **Meridian Sales (Certified)** from Module 1. All fields, folders and `Margin %` arrive with it.
2. **From files.** **Connect → Text file** → `sales_all.csv`. In the logical layer drag in `products.csv` (relate `Product ID` = `Product ID`), `stores.csv` (`Store ID`), `dates.csv` (`Order Date` = `Date`). **Extract** the data source. Create **Margin %**:
   ```text
   (SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])
   ```
3. Sanity check: a text sheet with `SUM(Line Total)` reads **$50,613,219.96** and `COUNTD(Order ID)` reads **108,695**.

---

## Part A: The Executive summary page, in Tableau (≈40 min)

Specification: the Power BI capstone page has five cards (Total Revenue, Gross Margin, Margin %, Order Count, Online Share), a monthly revenue line, a sorted category bar with labels, a 100% stacked column of revenue by channel per year, a store map filtered to physical stores, a Year slicer, and a drill-through to the hidden **Store detail** page. Build each piece as a Tableau sheet, then compose.

### A1. The five KPI tiles

1. Open `Meridian-L3-M08.twbx` and **File → Save As** `Meridian-L3-M09.twbx`.
2. New worksheet, rename **KPI Revenue**. Drag `Line Total` onto **Text** on the Marks card. Toolbar fit → **Entire View**. **Worksheet → Show Title** off. Right-click the `SUM(Line Total)` pill → **Format…** → Numbers → **Custom**: `$#,##0,,"M"`. The tile reads **$50.6M**.
3. Duplicate the sheet (right-click tab → **Duplicate**) four times and rename them **KPI Margin**, **KPI Margin %**, **KPI Orders**, **KPI Online Share**. Replace the Text field on each:
   - **KPI Margin**: create **Gross Margin** and drop it on Text:
     ```text
     SUM([Line Total]) - SUM([Line Cost])
     ```
   - **KPI Margin %**: `Margin %` on Text, format **Percentage**, 2 decimals.
   - **KPI Orders**: `Order ID` on Text → right-click the pill → **Measure → Count (Distinct)**.
   - **KPI Online Share**: create **Online Share** and drop it on Text, format Percentage, 1 decimal:
     ```text
     SUM(IF [Channel] = "Online" THEN [Line Total] END) / SUM([Line Total])
     ```
     This is the Tableau spelling of the Power BI `Online Share = DIVIDE ( CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ), [Total Revenue] )`. Both keep the denominator under the view's filters and force the numerator to Online. Note the difference in kind: the DAX lives in the model and every visual can use it; your Tableau calc lives in this workbook (or in the published source if you save it there later).
4. On each tile, double-click under the mark to add a caption, or simply give the dashboard a text label row in A6. The Power BI cards show the measure name as the card title; in Tableau the equivalent is the sheet title, which you hid, so use **Worksheet → Show Caption** or a Text object.

> 📷 _Screenshot: five small sheets each showing one large number: $50.6M, $23.3M, 46.02%, 108,695, 43.2%._

> ✅ **Checkpoint A1:** the tiles read **$50,613,219.96** (unformatted) / **$50.6M**, **$23,292,778.06**, **46.02%**, **108,695** and **43.2%** (43.24% at two decimals). Values from REFERENCE_NUMBERS grand totals and "Online share of revenue, all years". If Online Share shows 100% or null, `Channel` is on a filter or the IF compares against `"WEB"` (that is the Store ID, not the Channel).

### A2. Revenue trend with YoY

The Power BI page has a monthly line. The capstone brief forbade time intelligence in Level 1, so Power BI students read growth off the bars; you have table calcs, so add the YoY the Tableau way.

5. New worksheet **Revenue Trend**. Drag `Order Date` onto Columns; right-click the pill → choose the **continuous Month** (`May 2015` style, the lower group in the menu). Drag `Line Total` onto Rows. Mark type Line.
6. New worksheet **YoY by Year**. `Order Date` on Columns as discrete **Year**. `Line Total` on Rows, mark type Bar. Drag `Line Total` again onto **Label**; right-click the label pill → **Quick Table Calculation → Percent Difference**. It computes relative to the previous year across the table by default. Right-click the pill again → **Format…** → Percentage, 2 decimals.
7. Optional explicit version, so you can see what the quick table calc wrote (create **YoY %** and use it instead of the quick calc):
   ```text
   (ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
   / ABS(LOOKUP(ZN(SUM([Line Total])), -1))
   ```
   The Power BI equivalent (Level 2) is a measure `YoY % = DIVIDE ( [Total Revenue] - CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) ), CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) ) )`, or the visual calculation `PREVIOUS([Total Revenue])`. The DAX version is reusable on any visual; the table calc and the visual calc both depend on Year being on the axis.
8. Edit the title of YoY by Year to read `2026 is January–October only` on a second line in a smaller font: the −8.96% for 2026 is the partial-year trap the Power BI capstone memo warned about.

> ✅ **Checkpoint A2:** the YoY labels read **14.13%** (2023), **11.73%** (2024), **12.90%** (2025) and **−8.96%** (2026); hovering the 2025 bar shows **$11,815,659.61**. The Revenue Trend line peaks at **$1,667,118.48** in July 2026. Values from REFERENCE_NUMBERS "Revenue by year" and "Monthly series". If 2022 shows a value instead of blank, the table calc is computing Table (across) over something other than Year; set **Compute Using → Year of Order Date**.

### A3. Category bar and channel mix

9. New worksheet **Category Bar**. `Category` on Rows, `Line Total` on Columns, sorted descending (toolbar sort). Drag `Line Total` onto **Label** → right-click → **Quick Table Calculation → Percent of Total**. Format Percentage, 2 decimals. Title: `Water Sports is 39% of revenue, more than the next three categories combined` (the Power BI insight title, which you can now verify: 14.77 + 11.01 + 10.22 = 36.00%).
10. New worksheet **Channel Mix**. `Order Date` on Columns as discrete **Year**. `Line Total` on Rows. Drag `Channel` onto **Color**. Right-click the `SUM(Line Total)` pill on Rows → **Quick Table Calculation → Percent of Total**, then right-click again → **Compute Using → Channel** so each year sums to 100%. Mark type Bar. This is the 100% stacked column; Tableau has no chart type for it, you build it from the percent-of-total table calc.
11. Drag `Line Total` onto Label on Channel Mix, apply the same Percent of Total / Compute Using Channel, format Percentage 1 decimal.

> ✅ **Checkpoint A3:** Category Bar labels: **Water Sports 39.20%**, Camping 14.77%, Climbing 11.01%, Apparel 10.22%, Hiking 9.63%, Footwear 9.63%, Accessories 5.54%. Channel Mix Online segment: **36.0%** (2022) rising to **49.0%** (2026); 2025 reads **45.7%**. From REFERENCE_NUMBERS "Revenue by category" and "Revenue by channel and year". If every Channel Mix bar reads 100%, Compute Using is still Table (down): set it to Channel.

### A4. The store map

12. New worksheet **Store Map**. Double-click `Longitude` then `Latitude` from the Stores table (the fields in `stores.csv`, not Tableau's generated ones, so WEB's placeholder Denver coordinates are under your control). Drag `Store ID` and `Store Name` onto **Detail**, `Line Total` onto **Size**, `Region` onto **Color**.
13. Drag `Channel` onto **Filters** and keep **Store** only. This is the Power BI visual-level filter `Channel = Store`. The status bar reads **39 marks**.
14. Edit the tooltip (Marks card → **Tooltip**) to show `Store Name`, `Region` and `SUM(Line Total)`.

> ✅ **Checkpoint A4:** 39 marks. Hovering Meridian Grand Rapids shows **$823,480.17**; Meridian Portland (ME, S038) shows **$242,526.19**. The colour legend has four regions (Online is filtered out). If you see 40 marks or a bubble in Denver far larger than the rest, the Channel filter is missing and WEB is plotting at head office.

### A5. Store Detail: the drill-through equivalent

The Power BI page lets a user right-click a store → **Drill through → Store detail**, a hidden page with cards and charts for that store and a Back button. The Tableau equivalent is a **Filter action run on Menu** targeting a second dashboard, plus a Navigation object back.

15. New worksheet **Store KPI**: `Line Total` on Text (currency, 2 decimals); drag `Store Name` onto **Detail**. **Worksheet → Show Title**; double-click the title and replace the text with **Insert → Store Name** so it reads the clicked store's name. Fit Entire View.
16. New worksheet **Store Orders**: `Order ID` on Text as **Count (Distinct)**. Fit Entire View, title `Orders`.
17. New worksheet **Store Monthly**: `Order Date` continuous Month on Columns, `Line Total` on Rows, line. New worksheet **Store Categories**: `Category` on Rows, `Line Total` on Columns, bar, sorted.
18. **New Dashboard**, rename **Store Detail**, size Fixed 1400 × 900. Vertical container: a Horizontal container with **Store KPI** and **Store Orders**; below it **Store Monthly** and **Store Categories** side by side. Add a **Navigation** object (Objects pane), **Edit Button…**: Navigate to **Executive Summary** (you will create it in A6; come back and set it then), Button style Text Button, text `← Executive Summary`.
19. Right-click the **Store Detail** dashboard tab → **Hide All Sheets** keeps the four sheets out of the tab strip. (A Tableau dashboard tab itself cannot be hidden from viewers the way a Power BI drill-through page is; name it clearly instead.)

### A6. Compose the Executive Summary and wire it up

20. **New Dashboard**, rename **Executive Summary**, Fixed 1400 × 900. Drop a Vertical container. Inside: a **Text** object `Meridian Sales Performance: Executive Summary` (bold, 20); a Horizontal container with the five KPI tiles (**Distribute Contents Evenly**); a Horizontal container with **Revenue Trend** (left, two thirds) and **YoY by Year** (right); a Horizontal container with **Category Bar**, **Channel Mix** and **Store Map**.
21. Add five small Text objects (or captions) under the tiles: `Total Revenue`, `Gross Margin`, `Margin %`, `Orders`, `Online Share`.
22. **The slicer.** Use the **Revenue Trend** sheet's arrow → **Filters → Year of Order Date**. The filter card appears. Its arrow → **Multiple Values (list)**; arrow again → **Apply to Worksheets → All Using This Data Source**. Place the card top right. This is the Power BI Year slicer synced across every visual; Tableau syncs by scoping the filter to the data source.
23. **Drill-through.** **Dashboard → Actions… → Add Action → Filter**. Name `Open Store Detail`. Source Sheets: **Store Map** only. Run action on: **Menu**. Target Sheets: choose the **Store Detail** dashboard in the dropdown and tick all four sheets. Target Filters: **Selected Fields** → Add Filter: `Store Name` → `Store Name`. Clearing the selection will: **Show all values**. **OK**.
24. Go back to the Store Detail dashboard's Navigation button and set its destination to **Executive Summary** now that it exists.
25. Test: click Grand Rapids on the map; the tooltip shows the link **Open Store Detail**; click it. Store Detail opens filtered, Store KPI's title reads **Meridian Grand Rapids**. Click the Navigation button (Alt + click in Desktop) to return.
26. **Edit interactions equivalent.** The Power BI reference keeps one "All-years revenue" card that ignores the slicer. Add a sixth tile **KPI All Years**: create **Revenue (All Years)** and drop it on Text:
    ```text
    { FIXED : SUM([Line Total]) }
    ```
    A FIXED LOD with no dimensions ignores ordinary dimension filters (including the Year filter card, which is a dimension filter), exactly as a Power BI card with the slicer interaction set to None. Place it under the filter card with the caption `All years`.

> 📷 _Screenshot: the Executive Summary dashboard with five tiles across the top, the trend and YoY bars in the middle, the category bar, channel mix and map along the bottom, and the Year filter card top right._

> ✅ **Checkpoint A5 (Year filter = 2025):** tiles read **$11,815,659.61**, **$5,445,304.14**, **46.09%**, **25,485**, **45.7%**; KPI All Years still reads **$50,613,219.96**; Category Bar shows Water Sports **$4,634,831.55**; Store Detail for Grand Rapids with the filter cleared shows **$823,480.17** and **1,758** orders. From REFERENCE_NUMBERS ("Revenue by year", "Gross Margin by year", "2025 revenue by category", "Meridian Grand Rapids (S025): orders"). If the FIXED tile also changes with the year, the Year filter was added to **Context** (right-click the pill → remove Add to Context); context filters are evaluated before FIXED LODs.

**What did not translate.** Write these three sentences on a Text object at the foot of the dashboard or in your notes; they feed Part C:
- The Power BI page's **mobile layout** maps to **Dashboard → Device Layouts → Add Layout → Phone**; the Power BI **theme JSON** has no workbook-level equivalent, so colours were set per sheet (or copied from the Module 3 design-system workbook).
- The hidden **drill-through page** became a visible dashboard tab reached by a **Menu** action; Tableau cannot hide a dashboard from viewers, only sheets.
- The **Edit interactions → None** card became a **FIXED LOD**, a calculation rather than a switch.

## Part B: The Drill-into-set behaviour, in Power BI (≈30 min, dual-course students; others read)

Marcus's Level 2 Module 7 dashboard: click regions to add them to a set and see proportional brushing by category; click a KPI tile to swap the trend measure; toggle Map/Table; a Reset that could not reset the Year filter. Rebuild it with Power BI's idiom (a slicer over a disconnected table, a field parameter, bookmarks) and record what you could not reproduce.

27. Open `Meridian-L2-Capstone.pbix` (or `Meridian-L1-Capstone.pbix`) and **File → Save as** `Meridian-L3-M09-PartB.pbix`.
28. **The set.** **Modeling → New table**:
    ```dax
    Region Selector = VALUES ( Stores[Region] )
    ```
    Leave it **unrelated** in Model view (a disconnected table is the Power BI shape of a Tableau set that does not filter the view).
29. Measures, in `_Measures`:
    ```dax
    Selected Revenue =
    CALCULATE (
        [Total Revenue],
        TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] )
    )

    Selected Share = DIVIDE ( [Selected Revenue], [Total Revenue] )
    ```
    `TREATAS` applies the slicer's selection to `Stores[Region]` inside this measure only; `Total Revenue` is untouched because the table is disconnected. That is `SUM(IF [Selected Regions] THEN [Line Total] END)` next to `SUM([Line Total])`.
30. **Visuals.** A slicer on `'Region Selector'[Region]` (multi-select, Ctrl-click or turn off single select). A clustered bar: Y-axis `Products[Category]`, X-axis `Total Revenue` and `Selected Revenue`; data labels on `Selected Share` via a tooltip or a third bar. Sort by Total Revenue.
31. **The KPI swap.** **Modeling → New parameter → Fields**: add `Total Revenue`, `Order Count`, `Margin %`; name it **Trend Measure**; tick **Add slicer to this page**. A line chart: X-axis `Dates[Year]`, Y-axis the **Trend Measure** field parameter. No CASE statement, no constant on Detail: the parameter is a table of field references.
32. **Map/Table toggle.** Place a map and a matrix in the same spot. **View → Selection** pane and **View → Bookmarks**. Hide the matrix, **Add** bookmark `Show Map` (Data unticked, Display ticked, Current page ticked); hide the map, show the matrix, add `Show Table`. Two **Buttons → Blank**, each **Action → Bookmark**.
33. **Reset.** Clear every slicer, show the map, **Add** bookmark `Reset view` (Data ticked, Current page unticked). A button with Action → Bookmark → Reset view. Change the Region slicer, the Trend Measure slicer and the Year slicer, then press Reset: everything returns, including the Year slicer, which Tableau Desktop could not do.

> ✅ **Checkpoint B:** with **Online** and **West** selected in the Region slicer, the Water Sports bar shows Total Revenue **$19,838,886.94** and Selected Revenue **$12,044,536.64** (Selected Share **60.7%**); Camping **$4,635,498.10** (62.0%). With Trend Measure = Order Count, the 2025 point reads **25,485**. From Tableau Level 2 Module 7 Checkpoint A2 and REFERENCE_NUMBERS. If Total Revenue shrinks when you pick a region, `Region Selector` is related to Stores: delete the relationship.

**Document what could not be reproduced** (write it in `translation-cheatsheet.md` under a heading "Interactivity gaps"; the model answer lists these):
1. **Click-a-bar-to-add-to-set.** Tableau's set action lets a plain click on the Region Bar add to a persistent set used in calculations. Power BI cross-filtering is per-page, needs Ctrl for multi-select, and does not feed a measure; the disconnected slicer is the equivalent, but the gesture is a slicer click, not a bar click.
2. **Parameter action from a mark.** Clicking a KPI tile to change the trend measure has no Power BI equivalent; a visual cannot set a slicer or field parameter. Users click the field-parameter slicer instead.
3. **Data-driven zone visibility.** Tableau shows or hides a zone when a boolean field or parameter changes. Power BI visibility is a bookmark state the author captured; one bookmark per state, no data-driven condition (the Power BI roadmap has discussed conditional visibility; treat it as unavailable until you see it in your tenant).
4. **Highlight limited to selected fields.** Tableau's highlight action can target only `Category`; Power BI cross-highlight applies to whatever the visuals share and can only be switched off per visual pair with Edit interactions.
5. In the other direction: Power BI's **Reset view** bookmark resets the Year slicer, which Tableau's dashboard could not.

## Part C: The translation cheat sheet (≈25 min)

34. Create `translation-cheatsheet.md` next to your workbook. Use a four-column table: **Construct**, **Tableau**, **Power BI**, **Notes / gotchas**. At least **15 rows**. Every Tableau entry is a formula or an exact UI path; every Power BI entry is DAX, M, or an exact UI path. Start from the eleven below (from the deck and Parts A–B) and add at least four of your own from Levels 1–3.
35. Required rows (at minimum): row-level calc ↔ calculated column / SUMX; aggregate calc ↔ measure; `{FIXED [Customer ID]: MIN([Order Date])}` ↔ calculated column `CALCULATE ( MIN ( Sales[OrderDate] ) )`; `WINDOW_SUM(SUM([Line Total]), -11, 0)` ↔ `DATESINPERIOD` measure or `MOVINGAVERAGE` / `RUNNINGSUM` visual calc; context filter ↔ not needed; parameter action ↔ field parameter / slicer; `USERNAME()` data source filter ↔ RLS role with `USERPRINCIPALNAME()`; Prep flow ↔ dataflow Gen2; published data source ↔ shared semantic model; story ↔ bookmarks + navigator; dual axis ↔ line-and-clustered-column; LOD INCLUDE ↔ `AVERAGEX` over `VALUES`; `RANK_DENSE` ↔ `RANKX` (Dense).
36. Add a short section **Interactivity gaps** (from Part B, or from reading it) and a section **Vocabulary collisions** (dashboard, filter, parameter, extract/import, workbook/report).
37. Check every formula compiles in your head against the Level 2 labs: Tableau aggregate rules (no mixing aggregate and row-level) and DAX context rules (a measure in a calculated column needs CALCULATE).

> ✅ **Checkpoint C:** ≥15 rows; both the FIXED and the WINDOW_SUM rows carry a verifiable number: first-order-year cohort 2025 = **1,892 customers**; rolling 12 months to Oct 2026 = **$13,068,366.99**. Compare with `snippets/translation-cheatsheet.md` only after writing your own.

## Part D: The platform recommendation memo (≈20 min)

38. Create `platform-recommendation.md`: one page, five headings: **Context**, **Options**, **Criteria and scoring**, **Recommendation**, **Risks and reversibility**.
39. **State your assumptions** explicitly in Context: Meridian's size (39 stores + WEB, 255 employees, an analytics team of about 6 Creators, roughly 60 regular viewers today: 39 store managers, 5 regional managers, executives and HQ), its Microsoft 365 estate (assume E3 or E5; say which), its Salesforce footprint (assume none for CRM unless you argue otherwise), and the existing Tableau investment (the Level 3 platform you have built: certified source, Prep flows, Pulse metrics, embedded page).
40. **Options:** (1) Tableau as the standard; (2) Power BI as the standard; (3) coexistence with a governed semantic layer (deck slide "Coexistence: one semantic layer, two front ends").
41. **Criteria matrix:** 6–8 criteria with weights summing to 100 (suggested: 3-year licence cost shape, fit with the existing estate, analyst productivity, viewer adoption, governance and lifecycle, AI roadmap fit, migration cost and risk, skills available). Score each option 1–5, multiply, total. No list prices: write "per vendor pricing page, checked <date>" and reason about shape.
42. **Make a call.** One option, one paragraph, with the two assumptions that drive it. Then one paragraph on when the opposite call would be right.
43. **Risks:** three, each with a mitigation. Finish with the reversibility clause from the deck's big idea.

> ✅ **Checkpoint D:** the memo fits on one page (≈450–600 words), names a single recommended option, states its assumptions, and the matrix totals are arithmetically consistent. Read `snippets/platform-recommendation.md` afterwards: it makes a specific call under stated assumptions and shows the opposite case.

## Wrap-up

- Save `Meridian-L3-M09.twbx` (File → Save; **File → Export Packaged Workbook** if your data source is file-based and not yet embedded). Keep `translation-cheatsheet.md` and `platform-recommendation.md` beside it; the capstone's architecture document cites both.
- What you built: the Power BI Executive summary page as a Tableau dashboard with a Menu-action drill-through and a FIXED-LOD "ignore the slicer" tile; (optionally) the Drill-into-set behaviour in Power BI with a disconnected slicer, TREATAS, a field parameter and bookmarks; a 15-construct cheat sheet with the interactivity gaps written down; a one-page recommendation with a weighted matrix.
- What's next: Module 10, the Level 3 capstone, opens `Meridian-L3-M09.twbx` and asks for a platform-strategy section in the architecture document; your memo is its first draft.

## Stretch goals

1. **Phone layout.** On Executive Summary, **Dashboard → Device Layouts → Add Layout → Phone**; keep the five tiles, Revenue Trend and Category Bar; remove the map (the Power BI reference omitted it on phone too). — *Answer:* the phone layout shows the same tile values; the Year filter card must be re-added to the phone layout explicitly because device layouts start from the default layout's objects and you can remove objects per device.
2. **Rolling 12 months both ways.** Tableau: on a monthly line, `WINDOW_SUM(SUM([Line Total]), -11, 0)`; Power BI: `Rolling 12M = CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )`. — *Answer:* October 2026 reads **$13,068,366.99** in both; October 2025 reads **$11,543,712.01**. The Tableau version breaks if you filter the months off the view (keep them and hide, or use a FIXED-on-month scaffold); the DAX version does not.
3. **Rank with ties.** Tableau: `RANK_DENSE(SUM([Line Total]))` on a category table; Power BI: `Category Rank = RANKX ( ALL ( Products[Category] ), [Total Revenue], , DESC, Dense )`. — *Answer:* Water Sports 1 … Accessories 7 in both; Hiking (4,873,910.96) and Footwear (4,873,053.34) are ranks 5 and 6, not tied, so Dense and Skip agree here.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Online Share tile reads 100% or blank | `Channel` is on Filters, or the IF compares to `"WEB"` | Remove the filter from the tile; compare `[Channel] = "Online"` |
| YoY label shows a value for 2022 or wrong years | Table calc computing across the wrong field | Right-click the pill → **Compute Using → Year of Order Date** |
| Every Channel Mix bar is 100% | Percent of Total computing Table (down) | **Compute Using → Channel** |
| Map shows 40 marks with a huge Denver bubble | Channel filter missing; WEB plotted at head office | Add `Channel` to Filters, keep Store |
| Open Store Detail link missing from tooltip | Action runs on Select or targets the current dashboard | Set **Run action on: Menu**; target the **Store Detail** sheets |
| KPI All Years changes with the Year filter | Year filter is a context filter | Remove **Add to Context**; FIXED LODs are evaluated after context filters |
| (Part B) Total Revenue shrinks with the region slicer | `Region Selector` is related to Stores | Delete the relationship; TREATAS does the linking |
| (Part B) Reset bookmark does not clear the Year slicer | Bookmark saved with **Data** unticked | Update the bookmark with Data ticked |

## Answer key

All formulas used in this lab, in order (also in `snippets/lab-formulas.txt`):

```text
Margin %              = (SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])
Gross Margin          = SUM([Line Total]) - SUM([Line Cost])
Online Share          = SUM(IF [Channel] = "Online" THEN [Line Total] END) / SUM([Line Total])
YoY %                 = (ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1))
                        / ABS(LOOKUP(ZN(SUM([Line Total])), -1))        -- compute using Year
Percent of Total      = SUM([Line Total]) / TOTAL(SUM([Line Total]))     -- quick table calc; Channel Mix computes using Channel
Revenue (All Years)   = { FIXED : SUM([Line Total]) }
Rolling 12M (stretch) = WINDOW_SUM(SUM([Line Total]), -11, 0)
Category Rank (stretch) = RANK_DENSE(SUM([Line Total]))
```

```dax
Region Selector = VALUES ( Stores[Region] )

Selected Revenue =
CALCULATE ( [Total Revenue], TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] ) )

Selected Share = DIVIDE ( [Selected Revenue], [Total Revenue] )

Online Share = DIVIDE ( CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ), [Total Revenue] )

YoY % =
VAR PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
RETURN DIVIDE ( [Total Revenue] - PY, PY )

Rolling 12M = CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )

Category Rank = RANKX ( ALL ( Products[Category] ), [Total Revenue], , DESC, Dense )
```

Actions and objects: `Open Store Detail` (Filter, Menu, Store Map → Store Detail sheets, Selected Fields Store Name → Store Name); Navigation `← Executive Summary`; Year filter card applied to All Using This Data Source. Part B: field parameter `Trend Measure` (Total Revenue, Order Count, Margin %); bookmarks `Show Map`, `Show Table` (Display only), `Reset view` (Data, all pages).

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | $50,613,219.96 · $23,292,778.06 · 46.02% · 108,695 · 43.2% |
| A2 | YoY 14.13% · 11.73% · 12.90% · −8.96%; 2025 = $11,815,659.61; peak Jul 2026 $1,667,118.48 |
| A3 | Water Sports 39.20%; Online 36.0% (2022) → 49.0% (2026), 45.7% in 2025 |
| A4 | 39 marks; Grand Rapids $823,480.17; Portland ME $242,526.19 |
| A5 (2025) | $11,815,659.61 · $5,445,304.14 · 46.09% · 25,485 · 45.7%; All Years $50,613,219.96; Grand Rapids detail $823,480.17 / 1,758 |
| B | Water Sports selected $12,044,536.64 (60.7%); Camping $4,635,498.10 (62.0%); Orders 2025 = 25,485 |
| C | ≥15 rows; 1,892 customers (2025 cohort); $13,068,366.99 (rolling 12M, Oct 2026) |
| D | One page, one recommendation, assumptions stated, matrix totals consistent |
