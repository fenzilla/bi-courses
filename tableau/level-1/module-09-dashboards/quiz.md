# Module 09 knowledge check: Dashboards

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain *Sharing insights*: creating dashboards, dashboard actions, device layouts).

1. **[TDS]** You edit the colour palette on the **Revenue by Category** worksheet. Which statement about the **Sales Overview** dashboard that contains that sheet is true?
   - A. The dashboard keeps the old colours until you re-add the sheet
   - B. The dashboard updates immediately because it displays the worksheet rather than a copy
   - C. Tableau prompts you to choose whether to update the dashboard
   - D. The dashboard shows the new colours only after you save the workbook

2. True or false: A dashboard can contain its own calculated fields that do not exist on any worksheet.

3. Which **Size** setting makes a published dashboard look identical on every viewer's screen and allows Tableau Cloud to cache the rendered view?
   - A. Automatic
   - B. Range
   - C. Fixed size
   - D. Device Preview

4. **[TDS]** You want four KPI tiles in a row to have exactly the same width. Which is the quickest correct approach?
   - A. Float each tile and type matching widths in the Layout tab
   - B. Place the four sheets in a horizontal layout container and choose *Distribute Contents Evenly* from the container's menu
   - C. Set each worksheet's fit to *Entire View*
   - D. Set the dashboard size to Automatic so Tableau sizes them equally

5. Where do you find the **Item hierarchy** that shows how sheets and containers are nested?
   - A. Dashboard pane → Objects
   - B. Dashboard pane → Layout tab (bottom)
   - C. Dashboard menu → Actions
   - D. Worksheet menu → Show Cards

6. True or false: A floating object can overlap a tiled sheet, but a tiled sheet can never overlap another tiled sheet.

7. A Region filter card on the dashboard changes the Store Map but none of the other sheets. The most likely cause is:
   - A. The dashboard is fixed size
   - B. The filter card's *Apply to Worksheets* setting is *Only This Worksheet*
   - C. The other sheets are KPI text tables, which cannot be filtered
   - D. The filter card is floating

8. **[TDS]** Which dashboard action type **fades** non-matching marks on the target sheets without removing any marks?
   - A. Filter
   - B. Highlight
   - C. Go to Sheet
   - D. Change Set Values

9. You add a *Go to URL* action from the Store Map so Marcus can open a store's page. Which *Run action on* setting puts a clickable link in the tooltip instead of opening the browser the moment he clicks a mark?
   - A. Hover
   - B. Select
   - C. Menu
   - D. Automatic

10. **[TDS]** In a filter action, *Clearing the selection will* is set to **Exclude all values**. What do the target sheets show after the user deselects the mark they clicked?
    - A. All data (unfiltered)
    - B. The data for the last selected mark
    - C. Nothing: the targets are empty until a new selection is made
    - D. The data for the first mark in the source sheet

11. **Scenario.** Marcus wants hovering over a store on the map to emphasise every other mark from that store's region, but the highlight does nothing on the Revenue Trend sheet while it works on the Store Map. Tomás suggests switching to a filter action. What is the actual cause and the fix? (2–3 sentences)

12. **Scenario.** Dana will look at the Sales Overview dashboard on her phone during a board trip, but the desktop version must stay exactly as designed at 1200 × 800. Which Tableau feature do you use, and what two things can you change in that layout that will not affect the desktop version? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | A dashboard shows the live worksheet; there is no copy, so every edit to the worksheet appears on every dashboard that contains it. |
| 2 | False | A dashboard holds no data and no fields. Every number on it, including a KPI tile, comes from a worksheet. |
| 3 | C | Fixed size renders the same pixels for everyone and lets Server/Cloud cache the view; Automatic and Range reflow per window; Device Preview is a preview tool, not a size. |
| 4 | B | Containers plus *Distribute Contents Evenly* give equal widths in one click and stay equal when the dashboard changes; floating widths are manual, and fit or Automatic size do not equalise widths. |
| 5 | B | The Layout tab of the Dashboard pane has position, size, padding, border, background and, at the bottom, the Item hierarchy tree. |
| 6 | True | Tiled items snap into a non-overlapping grid; only floating items can sit on top of other items. |
| 7 | B | A filter card's scope is set on the card (*Apply to Worksheets*). Only This Worksheet limits it to the Store Map; choose All Using This Data Source or Selected Worksheets. |
| 8 | B | Highlight dims non-matching marks and keeps everything visible; Filter removes marks; Go to Sheet navigates; Change Set Values edits set membership. |
| 9 | C | Menu adds the action as a link at the bottom of the tooltip, so the user chooses when to leave Tableau. Hover and Select fire immediately; Automatic is not an option. |
| 10 | C | Exclude all values empties the targets when nothing is selected, the pattern for a detail panel that starts blank. Show all values resets to unfiltered; Leave the filter keeps the last selection. |
| 11 | — | Model answer: Highlight matches on a field, so `Region` must exist in both the source and the target view; Revenue Trend has no Region. The fix is to add `Region` to the **Detail** shelf of Revenue Trend (and set the action's Target Highlighting to Selected Fields → Region), not to switch to a filter action, which would remove data rather than emphasise it. |
| 12 | — | Model answer: Use **Device Preview → Phone → Add Phone Layout**, which creates a separate phone layout while the Default layout stays fixed at 1200 × 800. In the phone layout (set to Custom) you can rearrange items into one column and remove items such as the Store Map; both changes are confined to the phone layout. You cannot add items that are not in the Default layout. |
