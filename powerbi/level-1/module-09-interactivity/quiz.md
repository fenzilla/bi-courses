# Module 09 knowledge check: Interactivity

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of that certification exam (Visualize and analyze the data: configure report interactivity, navigation and drill-through).

1. A reader clicks the **Water Sports** bar in a revenue-by-category bar chart. A revenue-by-brand column chart on the same page keeps all its columns but shades a brighter portion of each. Which interaction is this?
   - A. Cross-filter
   - B. Cross-highlight
   - C. Drill-through
   - D. Spotlight

2. True or false: The interaction between two visuals is configured by selecting the **target** visual (the one that should react) and choosing Format → Edit interactions.

3. Which visuals can only **cross-filter** (never cross-highlight) when another visual is clicked?
   - A. Bar and column charts
   - B. Pie and donut charts
   - C. Cards, tables, matrices, line charts and maps
   - D. Treemaps

4. **[PL-300]** A line chart's X-axis holds the Dates hierarchy Year → Quarter → Month and currently shows years. Marcus wants to see every quarter for every year, labelled like "2025 Q1". Which header action should he use?
   - A. Drill down
   - B. Go to the next level in the hierarchy
   - C. Expand all down one level in the hierarchy
   - D. Drill up

5. True or false: A drill-through page keyed on `Stores[StoreName]` is offered in the right-click menu of any visual in the report, even if that visual does not contain `StoreName`.

6. **[PL-300]** You create a drill-through page with **Keep all filters** turned on. A reader sets the Year slicer to 2025 on Overview and drills through on Meridian Denver. What does the drill-through page show?
   - A. Meridian Denver, all years
   - B. Meridian Denver, 2025 only
   - C. All stores, 2025 only
   - D. All stores, all years

7. Which three settings are needed for a report page tooltip to appear when hovering over a bar chart?
   - A. Page type Tooltip; Allow use as tooltip On; the bar chart's Tooltips type set to Report page
   - B. Page hidden; a back button; Keep all filters On
   - C. Page type Tooltip; the field in the Drill through well; Sync slicers
   - D. Allow use as tooltip On; a bookmark on the page; the bar chart in Focus mode

8. Which of these does a bookmark **not** capture?
   - A. Slicer selections and filters
   - B. Which visuals are visible (Selection pane)
   - C. The current drill level and sort order
   - D. Changes made to a measure's DAX formula

9. **Scenario.** You created a "Reset view" bookmark on Overview, then added a Region slicer to the page the next day. Pressing Reset clears Year but leaves Region set. Why, and what is the fix? (2–3 sentences)

10. True or false: A page that is hidden from the page tabs can still be opened by a drill-through action, a bookmark or a Page navigation button.

11. **Scenario.** Marcus wants a single row of navigation buttons at the top of Overview and Products that lists only those two pages, and he does not want to update it by hand when pages are renamed. Which approach should you take and why? (2–3 sentences)

12. **Scenario.** Dana types "sales by region" into a Q&A visual and gets no result, though "revenue by region" works. Without changing the names of any measures, how do you make Dana's question work? (1–2 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Cross-highlight keeps the whole bar and brightens the selected portion; cross-filter would remove everything except Water Sports. |
| 2 | False | You select the **source** visual (the one the reader clicks); the filter / highlight / none icons then appear on the targets. |
| 3 | C | Visuals that cannot show a partial shape (cards, tables, matrices, line charts, maps) always cross-filter; bars, columns, pies, donuts and treemaps highlight by default. |
| 4 | C | Expand keeps the parent (Year) and adds the child (Quarter), so labels read "2025 Q1". Go to next level drops the year; Drill down needs one selected year. |
| 5 | False | Drill-through is offered only when the clicked data point contains the drill-through field; a map plotting City would not offer a page keyed on StoreName. |
| 6 | B | Keep all filters carries the source page's slicers and filters along with the drill-through value, so the page shows Denver filtered to 2025. |
| 7 | A | Canvas Type: Tooltip (size), Page information → Allow use as tooltip (permission), and the visual's General → Tooltips → Type: Report page (assignment). |
| 8 | D | Bookmarks capture report state (Data, Display, Current page), not model objects; a measure's formula is part of the model. |
| 9 | — | Model answer: bookmarks are snapshots taken when you click Add and do not update themselves; the Region slicer did not exist when Reset view was created, so its state was never captured. Clear both slicers, then choose **Update** from the bookmark's three-dot menu. |
| 10 | True | Hiding removes a page from the reader's page list but it remains a valid target for drill-through, bookmarks and buttons; this is the standard treatment for drill-through and tooltip pages. |
| 11 | — | Model answer: insert a **Page navigator** (Insert → Buttons → Navigator → Page navigator). It creates one button per visible page, updates automatically when pages are added, renamed or reordered, and excludes hidden pages, so Store detail and Product tooltip never appear once they are hidden. Copy it to both pages. |
| 12 | — | Model answer: in Model view select the Total Revenue measure and add "sales" under Properties → Synonyms. Q&A then maps Dana's word to the existing measure with no change to the model's names. |
