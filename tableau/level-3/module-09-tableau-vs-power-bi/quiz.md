# Module 09 knowledge check: Tableau and Power BI, an honest comparison

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains *Connect to and transform data*, *Explore and analyze data*, *Create content*); questions marked **[PL-300]** are in the style of the Microsoft Power BI Data Analyst exam (*Model the data*, *Visualize and analyze the data*, *Deploy and maintain assets*). Power BI students: the same questions work in reverse.

1. Which statement best captures the difference in philosophy between the two tools?
   - A. Tableau is for dashboards, Power BI is for reports
   - B. Tableau is worksheet-first (a drag generates a query and a mark via VizQL); Power BI is model-first (measures defined once in a semantic model are evaluated by every visual)
   - C. Tableau has no data model; Power BI has no visual grammar
   - D. Tableau runs only on extracts; Power BI runs only on imported data

2. True or false: In Tableau's logical layer, you declare the filter direction of each relationship, just as you set single or both direction in Power BI's Model view.

3. **[TDA]** A Tableau analyst needs the first order date for each customer available on every row of the Sales table, regardless of which fields are on the worksheet. Which expression is correct?
   - A. `MIN([Order Date])`
   - B. `WINDOW_MIN(MIN([Order Date]))`
   - C. `{ FIXED [Customer ID] : MIN([Order Date]) }`
   - D. `{ INCLUDE [Customer ID] : MIN([Order Date]) }`

4. **[PL-300]** The Power BI equivalent of question 3 is a calculated column on Customers. Which formula returns each customer's first order date?
   - A. `First Order Date = MIN ( Sales[OrderDate] )`
   - B. `First Order Date = CALCULATE ( MIN ( Sales[OrderDate] ) )`
   - C. `First Order Date = MINX ( Sales, Sales[OrderDate] )`
   - D. `First Order Date = RELATED ( Sales[OrderDate] )`

5. Which pair is the closest match in *kind* (both compute over the result the visual already has, and both depend on which fields are on the visual)?
   - A. Tableau LOD expression ↔ Power BI calculated column
   - B. Tableau table calculation ↔ Power BI visual calculation
   - C. Tableau parameter ↔ Power BI measure
   - D. Tableau data source filter ↔ Power BI bookmark

6. True or false: Tableau's `{ EXCLUDE [Category] : SUM([Line Total]) }` is closest to `CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products[Category] ) )` in DAX.

7. **[PL-300]** Store managers should see only their region's rows, and the entitlement table `security_region_access.csv` maps emails to regions. In Power BI you create an RLS role whose filter on the security table is `[Email] = USERPRINCIPALNAME()`. What is the Tableau equivalent built in Level 2 and Level 3 of this course?
   - A. A workbook filter on Region, set manually per store manager
   - B. A data source filter (or a virtual connection data policy) using `USERNAME()` against the same entitlement table
   - C. A separate extract per region, each published to its own project
   - D. A parameter the viewer sets to their region

8. Which interactive behaviour is available natively in Power BI but **not** in Tableau Desktop?
   - A. A filter action that opens another dashboard carrying the clicked value
   - B. Showing or hiding a dashboard zone when a data value changes
   - C. A single button that restores the whole page's slicer and filter state (a bookmark)
   - D. Clicking a bar to add its member to a persistent set used in calculations

9. **[TDA]** Marcus wants a zone of a dashboard to appear only when the boolean calculation `[Show Table]` (defined as `[View Mode] = "Table"`, where View Mode is a parameter) is true. Which Tableau feature does this, and what is its Power BI equivalent?
   - A. A show/hide button; Power BI: a page navigator
   - B. Dynamic zone visibility (Layout → Control visibility using value); Power BI: bookmarks with the Selection pane, one bookmark per state
   - C. A filter action; Power BI: drill-through
   - D. Sheet swapping; Power BI: a field parameter

10. Which statement about licensing *shape* is correct (no prices needed)?
    - A. Both vendors charge every viewer per seat with no capacity option
    - B. Tableau sells Creator, Explorer and Viewer seats; Power BI sells Pro and PPU seats and, separately, Fabric capacity on which viewers (from F64 or Premium upward) need no licence
    - C. Power BI Desktop requires a Pro licence to author; Tableau Desktop is free
    - D. Tableau Viewer seats include Prep Builder

11. **Scenario.** Dana asks why Meridian's Tableau workbooks show Margin % at 46.02% while the consultant's Power BI prototype shows 46.0% in one place and 40.4% in another. The analytics team says "the Power BI model is wrong"; the consultant says "Tableau has no semantic layer". What is the most likely cause of the 40.4%, and which practice from this module stops it recurring in either tool? (2–4 sentences)

12. **Scenario.** Meridian runs Microsoft 365 E5 for all 255 employees, has no Salesforce CRM, has about 60 regular report viewers today and a six-person analytics team that is fluent in Tableau and has just built the Level 3 platform (certified source, Prep flows, Pulse metrics, embedded page). Make a one-paragraph platform call and name the single assumption that, if changed, would flip it.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | VizQL turns a drag into a query and a picture; the semantic model evaluates reusable measures in filter context. Everything else in the module follows from this split. |
| 2 | False | Tableau's logical layer has no filter direction; joins are chosen per viz. Performance Options set cardinality and referential integrity only. Power BI declares cardinality and direction explicitly. |
| 3 | C | FIXED pins the grain to Customer ID independent of the view and returns a row-level result. INCLUDE depends on the view's dimensions; WINDOW_MIN is a table calc over the visible result. |
| 4 | B | Inside a calculated column there is a row context; CALCULATE performs context transition so MIN sees only that customer's sales. A and C return the global minimum; RELATED goes one-to-many in the wrong direction. |
| 5 | B | Both operate over the visual's result set and both are addressing/partitioning problems; neither is reusable outside its visual, which is why complex ones become LODs or measures. |
| 6 | True | EXCLUDE drops one dimension from the level of detail while keeping other filters; REMOVEFILTERS (or ALL) on that column removes exactly that filter from the filter context. |
| 7 | B | A `USERNAME()` data source filter (Level 2) or a virtual connection data policy (Level 3 Module 1) against the same entitlement table; one definition enforced centrally, like an RLS role. |
| 8 | C | Bookmarks restore slicer and filter state. A is Tableau's Menu filter action, B is dynamic zone visibility, D is a set action: all Tableau-only or Tableau-native. |
| 9 | B | Dynamic zone visibility takes a boolean, single-valued, view-independent field. Power BI's nearest is a bookmark per state wired to buttons; it is not data-driven. |
| 10 | B | Authors cost per seat on both sides; viewer economics differ because Power BI offers capacity with free viewers at F64+/Premium while Tableau bills Viewer seats. Power BI Desktop is free to author (C wrong). |
| 11 | — | Model answer: 40.4% is almost certainly **Net** Margin % ((Revenue − Cost − Refunds) ÷ Revenue = 40.43% in REFERENCE_NUMBERS), a different definition, not a wrong engine; 46.0% is the same gross figure rounded. Neither tool is "wrong"; the definitions were never written down. The fix is the coexistence pattern: metric definitions in a shared catalogue and conformed views beneath both tools, with a reconciliation test (46.02% gross, 40.43% net, $50,613,219.96) run after every change. |
| 12 | — | Model answer (one defensible call; the opposite is acceptable if argued): with Pro included in E5, Teams and Excel as the daily surface, no Salesforce footprint and only 60 viewers, **standardise on Power BI for enterprise distribution over 24 months while keeping Tableau Creator seats for the analytics team until the migration backlog clears**, governed by a shared semantic layer so the choice stays reversible. The flipping assumption is the Microsoft estate: without E5 (or with Salesforce as the CRM and Data Cloud planned), the sunk Tableau investment and per-seat simplicity at 60 viewers make Tableau the standard. The other acceptable answer, "stay on Tableau; 60 viewers do not justify a migration", must still state the E5 assumption and the viewer count. |
