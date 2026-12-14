# Module 10 knowledge check: Formatting and visual best practices

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Sharing insights / Understanding Tableau concepts).

1. You set every font to Tableau Book 10 with **Format → Workbook**, but one sheet still shows 9-point text. Which level is most likely responsible?
   - A. The data source: fonts are stored in the extract
   - B. A worksheet-level override on that sheet (Format → Font)
   - C. The dashboard the sheet is placed on
   - D. The field's Default Properties

2. **[TDS]** Which custom number format displays 50,613,219.96 as **$50.6M**?
   - A. `$#,##0.0`
   - B. `$0.0,"M"`
   - C. `$0.0,,"M"`
   - D. `$0.0%`

3. True or false: In a custom number format, the text after the first semicolon is applied to negative values.

4. Lena wants a highlight table where cells above the company margin of 46.02% are blue, cells below are orange, and 46.02% itself is neutral. Which palette type and setting?
   - A. Categorical palette; sort the cells
   - B. Sequential palette; reverse it
   - C. Diverging palette with the center set to 0.4602 in Edit Colors → Advanced
   - D. Diverging palette with Automatic center

5. **[TDS]** Where must the file `Preferences.tps` be saved for a custom color palette to appear in Tableau Desktop?
   - A. In the same folder as the workbook
   - B. In the **My Tableau Repository** folder, then restart Tableau
   - C. In the Tableau installation's `bin` folder
   - D. Anywhere; Tableau asks for it the first time you open Edit Colors

6. In a Viz in Tooltip tag, what does `filter="<Store Name>"` do?
   - A. Hides the Store Name field from the tooltip
   - B. Filters the inserted sheet to the hovered mark's Store Name only, instead of all its dimensions
   - C. Sorts the inserted sheet by Store Name
   - D. Adds a Store Name filter card to the dashboard

7. True or false: A **mark** annotation stays visible even when a filter removes the mark it was attached to.

8. Marcus wants a target line on the monthly trend that he can move himself while viewing the dashboard. Which reference line value should you choose?
   - A. Constant
   - B. Average of SUM(Line Total)
   - C. A parameter, with the parameter control shown on the dashboard
   - D. Median of SUM(Line Total)

9. **[TDS]** Which statement about the **Edit Axis** dialog is correct?
   - A. "Independent axis ranges" gives every pane the same scale so they can be compared
   - B. "Fixed" sets explicit start and end values that do not change with the data
   - C. Turning off "Include zero" is recommended for bar charts to show small differences
   - D. Tick marks can only be set to Automatic

10. **Scenario.** Dana asks why the dashboard title cannot say "Sales Overview: West" when she picks West in the Region filter, since the title already shows the Select Measure parameter. Explain in 2–3 sentences why a dashboard title cannot read a filter and what you would build instead.

11. **Scenario.** A colleague's dashboard has a dual-axis chart with revenue bars on a $0–$12M axis and a Margin % line on a 45.9%–46.1% axis, not synchronized, and the two appear to rise together. In 2–3 sentences, name the problem and state what you would do.

12. Which change makes a red/green store-status map readable for a color-blind viewer while keeping it a map?
   - A. Switch to the Tableau 20 palette
   - B. Add a redundant cue such as a shape or label that carries the same status, and a legend
   - C. Increase the mark size
   - D. Export the map as an image with higher resolution

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The hierarchy is workbook → worksheet → field; a worksheet-level Font setting overrides the workbook default. Click **Clear** in that sheet's Format pane. |
| 2 | C | Each trailing comma divides by 1,000; two commas divide by a million, `0.0` keeps one decimal and `"M"` is printed literally. Option B divides by only 1,000 (giving $50613.2M). |
| 3 | True | The sections are positive;negative;zero, so `#,##0;(#,##0)` shows negatives in parentheses. |
| 4 | C | Deviation from a meaningful midpoint calls for a diverging palette, and the center must be set explicitly or Tableau centers on the data's midpoint. |
| 5 | B | Tableau reads `Preferences.tps` from My Tableau Repository (in Documents) at start-up; the palette then appears under Select Color Palette in Edit Colors. |
| 6 | B | The default `filter="<All Fields>"` filters the inserted sheet by every dimension of the hovered mark; naming one field restricts the filter to that field. |
| 7 | False | A mark annotation belongs to its mark and disappears with it; a point or area annotation is anchored to the axis space and stays. |
| 8 | C | Only a parameter gives the viewer a control; constant, average and median cannot be changed by a reader. |
| 9 | B | Fixed holds the range constant. Independent gives each pane its own range (uniform gives the same scale); bars should keep Include zero because length is the encoding; ticks can be Automatic, Fixed or None. |
| 10 | — | Model answer: A parameter is a single value, so the title can insert it, but a filter is a set of allowed values and the dashboard title has no way to show it. Build a worksheet whose title reads a calculation such as `IF MIN([Region]) = MAX([Region]) THEN MIN([Region]) ELSE "All Regions" END`, hide its axes and headers, place it at the top of the dashboard in place of the title, and make sure the Region filter applies to that sheet. |
| 11 | — | Model answer: This is the unsynchronized dual-axis anti-pattern: two measures on independently scaled axes, with the margin axis spanning only 0.2 points, so a tiny wobble is stretched to look like it tracks revenue. Because revenue and Margin % have different units they cannot be synchronized, so split them into two charts, and put Margin % on an honest fixed axis (for example 0–60%) with a reference line at the company figure of 46.02%. |
| 12 | B | Red and green are the most-confused pair; keeping the map but adding a shape or label (and a legend) carries the status without relying on color alone. Options A, C and D leave the encoding color-only. |
