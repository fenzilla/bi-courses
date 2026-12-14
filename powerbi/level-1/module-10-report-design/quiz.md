# Module 10 knowledge check: Report design and storytelling

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (Visualize and analyze the data: create reports, enhance reports for usability and storytelling).

1. Before placing any visual on a new page, what should you write down first?
   - A. The list of measures the page will use
   - B. The reader and the one question the page answers
   - C. The color palette
   - D. The number of visuals that will fit

2. True or false: In the Z reading pattern, the bottom-right corner of the page receives the most attention, so the headline KPI belongs there.

3. On a 1280 px wide canvas with 24 px margins, 88 px columns and 16 px gutters, how wide is a visual that spans 4 of the 12 columns?
   - A. 352 px
   - B. 400 px
   - C. 416 px
   - D. 432 px

4. Where in Power BI Desktop do you turn on gridlines and snap to grid?
   - A. **File → Options and settings → Options → Report settings**
   - B. **View → Page options**
   - C. **Format page → Canvas settings**
   - D. **Modeling → Layout**

5. Which statement about color is correct?
   - A. Every bar in a bar chart should have a different color so categories are easy to tell apart
   - B. Red for bad and green for good is the clearest encoding because it is universal
   - C. One accent color for the thing that matters and muted greys for context focuses attention
   - D. Category colors should vary between pages to keep the report visually interesting

6. True or false: WCAG level AA requires a contrast ratio of at least 4.5:1 between normal-size text and its background.

7. **[PL-300]** You need every report your team builds to use the same eight data colors, white background, dark grey text, a 14 pt visual title and a 28 pt card value, and you need to share this with colleagues and keep it under source control. What should you do?
   - A. Use **View → Themes → Customize current theme** in each report
   - B. Create a theme JSON file with `dataColors`, `background`, `foreground` and `visualStyles` and import it with **View → Themes → Browse for themes**
   - C. Set the colors on each visual and copy visuals between reports with Ctrl+C / Ctrl+V
   - D. Apply a built-in theme from the gallery in each report

8. In a Power BI theme JSON file, what does the `tableAccent` key control?
   - A. The first color in `dataColors`
   - B. The header and total row color in table and matrix visuals
   - C. The page background
   - D. The default font for all visuals

9. **[PL-300]** A line chart's title must always state the current revenue, such as "Meridian revenue $11.8M" when 2025 is selected in a slicer and "Meridian revenue $50.6M" when nothing is selected. Which approach achieves this?
   - A. Type the title and update it manually each month
   - B. Create a measure `"Meridian revenue " & FORMAT ( [Total Revenue], "$#,0.0,,M" )` and apply it with the **fx** button on **General → Title → Text** using **Field value**
   - C. Add a text box above the chart containing the number
   - D. Turn on data labels and hide the title

10. True or false: A mobile layout created in **View → Mobile layout** changes the arrangement of visuals on the desktop version of the page as well.

11. **Scenario.** Lena sends you a page with a bar chart of the top 10 stores whose value axis starts at $750,000, so Grand Rapids ($823,480) appears almost twice as long as Los Angeles ($782,302). She says it "makes the differences easier to see." What do you tell her and what do you change? (2–3 sentences)

12. **Scenario.** Dana's "Executive" page has 11 visuals: a 3D-style pie of 35 subcategories, five cards with raw unformatted numbers, two charts of revenue by year, two red/green cards, a truncated store bar chart and two slicers crammed bottom-right. Name four distinct problems from the anti-pattern list and the fix for each. (4 short lines)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Design starts with the audience and the one question; measures, colors and visual count follow from that. |
| 2 | False | In both the Z and F patterns the top-left is read first and most; bottom-right is read least, so the headline goes top-left. |
| 3 | B | 88 × 4 + 16 × 3 = 352 + 48 = 400 px; a span includes the gutters *between* its columns, not at its edges. |
| 4 | B | Gridlines and Snap to grid are tick boxes in the **Page options** group of the **View** ribbon; Canvas settings only sets the size. |
| 5 | C | Color is a budget: one accent plus muted context; red/green alone excludes color-blind readers; category colors must stay consistent across pages. |
| 6 | True | WCAG 1.4.3 (AA) sets 4.5:1 for normal text and 3:1 for large text; `#333333` on white is about 12.6:1. |
| 7 | B | Only a theme JSON file is shareable and versionable; Customize current theme and per-visual formatting live inside one report, and built-in themes cannot carry your settings. **[PL-300: configure report themes]** |
| 8 | B | `tableAccent` colors table/matrix headers and totals; data colors are `dataColors`, page color is `background`, fonts are `textClasses` / `visualStyles`. |
| 9 | B | A text-returning measure bound to the title through conditional formatting (fx → Field value) recalculates under the slicer's filter context. **[PL-300: configure conditional formatting / dynamic titles]** |
| 10 | False | The mobile layout is a separate arrangement shown only by the mobile app in portrait; the desktop layout is untouched. |
| 11 | — | Model answer: Bars encode value by length from zero, so an axis starting at $750K turns a 5% gap into a visual 2:1 and misleads the reader even though the numbers are correct. Set **X-axis → Range → Minimum** to 0 and use display units in thousands; if the point is the small differences, state them in the title ("Top stores within 5% of each other") or show the % difference in a data label instead. |
| 12 | — | Model answer (any four): (1) 3D pie of 35 slices → sorted bar of 7 categories; (2) raw numbers / no units → format measures as $50.6M, 46.02%, 108,695; (3) 11 visuals, no hierarchy → 6 visuals on the grid, title top-left, slicers in a left rail; (4) truncated store axis → minimum 0; (5) red/green only → green/slate plus a +/− sign; (6) default titles (`Chart 2`, `Sum of LineTotal by …`) → insight titles; (7) duplicate year charts → keep one; (8) rainbow colors → theme palette with one accent. |
