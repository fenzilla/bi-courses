# Practice exam: Tableau Certified Data Analyst style (30 items)

**Course:** Tableau · Level 2 · Module 12 (capstone)
**Time yourself:** 55 minutes for the 26 knowledge items (about 2 minutes each, the real exam's pace), then up to 40 minutes for the four lab tasks in your own Tableau Desktop with the Meridian capstone workbook open.
**Domains** (weights from the current Certified Data Analyst exam guide; confirm before you book): **D1** Connect to and transform data 24% · **D2** Explore and analyze data 41% · **D3** Create content 23% · **D4** Publish and manage content 12%. This set has 6 · 12 · 8 · 4 items counting each lab task by its primary domain, close to those weights.

The real exam mixes multiple-choice and multiple-response knowledge items with hands-on items performed in a virtual Tableau environment. Lab tasks here (items 27–30) are described the same way: a scenario, what to build, and what to read off; the key gives the expected result on the Meridian data. Unless an item says otherwise, assume the *Meridian Sales* data source from the capstone: Sales related to Products, Stores, Customers and Dates; Returns a second base table related to Products, Stores, Customers and Dates (not to Sales); Targets related to Stores, Dates and a Category bridge.

Where an item asks for more than one answer it says how many.

---

## Knowledge items

**1. [D1]** You add `returns.csv` to the Meridian data source. Which choice keeps `SUM([Line Total])` at $50,613,219.96 and `COUNT([Return ID])` at 12,937 in the same view?

A. Inner join Returns to Sales on Order Line ID in the physical layer
B. Left join Sales to Returns on Order Line ID in the physical layer
C. Relate Returns to the shared dimension tables (Products, Stores, Customers, Dates) as a second base table in the logical layer
D. Blend Returns as a secondary data source linked on Order Line ID

**2. [D1]** Targets are at store × category × month grain. `SUM([Target Revenue])` shows $57,267,737 alone but becomes much larger once Product Name is on Rows. What is the most likely cause?

A. Targets was joined to Sales on Store ID, so each target row repeats per sales line
B. Target Revenue is a string field being concatenated
C. The Dates relationship uses Order Date instead of Target Date
D. The extract has not been refreshed since Targets was added

**3. [D1]** In a relationship between Sales and Stores, the Performance Options are set to **Many to One** with referential integrity **All records match**. What is the risk if a new monthly file contains sales for a store not yet in `stores.csv`?

A. Tableau refuses to refresh the extract
B. The new store's sales disappear from any view that uses a Stores field
C. The new store's sales appear under a Null store
D. Nothing; referential integrity only changes the query text

**4. [D1]** Which two statements about a **data source filter** are true? *(choose two)*

A. It is applied before dimension filters and before FIXED LOD expressions
B. It can be removed by a Viewer who opens the workbook in a browser
C. On a published data source it applies to every workbook that connects
D. It is the same as adding the filter to context on each sheet

**5. [D1]** A Tableau Prep flow cleans `products_export_raw.csv`: two junk header rows, mixed-case categories with trailing spaces and 18 exact duplicate rows. Which ordered set of steps is correct?

A. Clean step (Data Interpreter) → Group values (Clean + Trim) → Aggregate to remove duplicates → Output
B. Union → Pivot → Join → Output
C. Aggregate → Clean → Input → Output
D. Join to products.csv → Filter nulls → Output

**6. [D1]** `inventory_snapshots.csv` holds month-end stock per store and product. Which statement is true?

A. `SUM([Units On Hand])` across all snapshots is total stock
B. The measure is semi-additive: sum across stores and products within one snapshot, but take the latest snapshot across time
C. `AVG([Units On Hand])` across snapshots is the current stock
D. The table should be joined to Sales so stock can be subtracted from units sold

**7. [D2]** `{FIXED [Customer ID] : MIN([Order Date])}` is on a sheet with a Region filter set to West. Which rows does the MIN consider for each customer?

A. Only that customer's West orders
B. All of that customer's orders, because FIXED is computed before dimension filters
C. Only orders in the current year
D. All orders in the data source, ignoring Customer ID

**8. [D2]** `AVG({FIXED [Order ID] : SUM([Line Total])})` returns $590.85 but `SUM([Line Total]) / COUNTD([Order ID])` returns $465.64. Why?

A. The LOD ignores discounts
B. AVG of a FIXED result averages over order lines, so a 3-line order counts three times
C. COUNTD excludes null Order IDs
D. The two formulas are equivalent; the difference is rounding

**9. [D2]** Marcus wants each store's revenue as a percent of its region, recalculated when the user filters to a single year. Which denominator is simplest and correct?

A. `{FIXED [Region] : SUM([Line Total])}`
B. `{EXCLUDE [Store Name] : SUM([Line Total])}`
C. `{INCLUDE [Store Name] : SUM([Line Total])}`
D. `TOTAL(SUM([Line Total]))` computed Table (across)

**10. [D2]** Which formula gives the twelve-month rolling revenue ending at the current month, including it?

A. `WINDOW_SUM(SUM([Line Total]), -12, 0)`
B. `WINDOW_SUM(SUM([Line Total]), -11, 0)`
C. `RUNNING_SUM(SUM([Line Total]))`
D. `LOOKUP(SUM([Line Total]), -12)`

**11. [D2]** A YoY line built with `LOOKUP(SUM([Line Total]), -12)` is correct for most stores but shifts by a month for Portland ME after a month with no sales. What is the fix?

A. Change -12 to -11
B. Turn on **Show Missing Values** on the month pill so the empty month is a mark
C. Compute Using Table (down)
D. Replace LOOKUP with PREVIOUS_VALUE

**12. [D2]** For a Pareto curve you write `RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))` and set Compute Using to Product Name. The curve ends at 100% alone but at 14% once Category is added to Rows. Why?

A. RUNNING_SUM cannot be nested
B. Only the outer calculation was addressed; the inner TOTAL stayed on the layout default, so set both in **Nested Calculations**
C. Product Name must be on Columns
D. TOTAL ignores sort order

**13. [D2]** Which two statements about RANK_DENSE are true? *(choose two)*

A. After a tie it never skips a position
B. It returns a value between 0 and 1
C. It accepts `'asc'` or `'desc'` as a second argument
D. It breaks ties arbitrarily

**14. [D2]** In the Analytics pane you add a forecast to monthly revenue with a strong summer and December pattern. Describe Forecast reports "Additive Trend, No Season". What should you do?

A. Accept it; Tableau has detected no seasonality
B. Open Forecast Options and set Seasonality to a 12-month season, then check the quality metrics and prediction intervals
C. Switch the axis to Year
D. Remove the trend line

**15. [D2]** You cluster 39 physical stores on SUM(Line Total), AOV and SUM(Quantity) with k = 3 and the WEB store accidentally included. What happens?

A. Nothing; k-means ignores outliers
B. WEB becomes a cluster of one and compresses the remaining stores into two clusters
C. Tableau returns an error because clusters need four variables
D. The clusters cannot be saved as a group

**16. [D2]** Lena says attainment must be "a ratio of sums, never an average of percentages." Which formula follows her rule?

A. `AVG([Line Total] / [Target Revenue])`
B. `SUM([Line Total]) / SUM([Target Revenue])`
C. `AVG({FIXED [Store ID] : SUM([Line Total])} / {FIXED [Store ID] : SUM([Target Revenue])})`
D. `SUM([Line Total] / [Target Revenue])`

**17. [D2]** Which statement about a **set action** configured with *Add values to set* and *Keep set values* on clearing is correct?

A. Clicking a second region replaces the first in the set
B. Clicking a second region adds it, and clearing the selection leaves the set as it was
C. Clearing the selection empties the set
D. The set can only be used as a filter

**18. [D3]** A calculated field returns `UNICHAR(9650)` when a change is positive and `UNICHAR(9660)` when negative. What is it for, and what accessibility rule applies?

A. KPI arrows ▲▼; back the colour with the symbol and the number so colour is not the only encoding
B. Sorting; UNICHAR sorts before letters
C. Map symbols; they need a geographic role
D. Parameters; UNICHAR is only valid in parameter lists

**19. [D3]** On a dashboard you want a single zone to show a bar chart or a detail table depending on a parameter. Which feature and which setting?

A. Sheet swapping with two filters; **Fit entire view**
B. **Dynamic zone visibility**: select the container, Layout pane, **Control visibility using value**, a Boolean field such as `[Products View] = "Chart"`
C. A show/hide button on a floating container
D. A story with two story points

**20. [D3]** Which two layers are typical for a layered map of Meridian's stores? *(choose two)*

A. A filled map of States coloured by revenue
B. A pie chart per Region
C. Circles at Latitude/Longitude sized by revenue
D. A text table of store names

**21. [D3]** A waterfall chart in Tableau is built with which mark type and which fields?

A. Bar; SUM(Line Total) on Rows, Month on Columns
B. **Gantt Bar**; `RUNNING_SUM(SUM([Line Total]))` on Rows, Size set to the negative of the period's change
C. Area; Running Total on Rows
D. Line; Difference quick table calc

**22. [D3]** Dana opens a dashboard on a 1366 × 768 laptop. It was built at Automatic size on a 2560 × 1440 monitor and looks cramped. Best fix?

A. Set the dashboard to **Fixed** size suited to the audience (e.g. 1400 × 900) and build with layout containers; add a device layout only if phones matter
B. Tell Dana to zoom out
C. Convert every sheet to a text table
D. Publish with "Show sheets as tabs" off

**23. [D3]** A **parameter action** should change the trend sheet's measure when a KPI tile is clicked. Which three settings matter? *(choose three)*

A. Source sheets = the KPI tiles; run on Select
B. Target parameter = *Trend Measure*; source field = a string field carrying the tile's name
C. Aggregation = Sum
D. The parameter's data type must match the field's

**24. [D4]** Which Workbook Optimizer finding would you most expect to justify (Needs review) rather than fix?

A. "Dashboard has 8 sheets" where one sheet is a 1-mark text tile
B. "Unused fields not hidden"
C. "Calculations not materialised in the extract"
D. "Dashboard size is Automatic"

**25. [D4]** You publish *Meridian Sales* with an entitlement-table RLS filter to Tableau Cloud. Which two checks prove it works? *(choose two)*

A. **Filter as User** in Desktop shows Kari Anderson $4,652,022.13 and Dana Whitfield $50,613,219.96
B. The workbook thumbnail shows all regions
C. A user absent from the entitlement table sees no rows
D. The data source is marked Certified

**26. [D4]** A data-driven alert can be created on which kind of view?

A. Any text table
B. A view with a continuous numeric axis, when the value crosses a threshold
C. Only a map
D. Only a published data source, not a workbook

---

## Lab tasks (hands-on items; perform in Tableau Desktop with `Meridian-L2-Capstone.twbx` or `Meridian-L2-M11.twbx`)

**27. [D4 / D1] RLS verification.** Sign in to your Tableau Cloud site. On the *00 Totals* sheet (SUM(Line Total), COUNT(Return ID), SUM(Target Revenue) as text), use the status-bar **Filter as User** to view as `stacie.ross@meridianoutfitters.example`. Record the three values. Then view as a user who is not in `security_region_access.csv`. Record what you see. Finally remove the user filter and confirm the unfiltered totals.

**28. [D2] Cohort LOD.** Create `First Order Date = {FIXED [Customer ID] : MIN([Order Date])}` and `Cohort Year = YEAR([First Order Date])`. Build a bar chart of `COUNTD([Customer ID])` by Cohort Year. Add a Region filter set to Online. Record the 2025 bar before and after the filter and explain the difference in one sentence.

**29. [D3 / D2] Rolling 12 and record months.** On a continuous monthly axis of SUM(Line Total), add `WINDOW_SUM(SUM([Line Total]), -11, 0)` as a second axis (Compute Using Month of Order Date), filter the first eleven months away with `INDEX() > 11`, and add `RUNNING_MAX(SUM([Line Total]))` with a record flag `IF SUM([Line Total]) > ZN(LOOKUP(RUNNING_MAX(SUM([Line Total])), -1)) THEN "Record" END` on Color. Record the rolling value at October 2026, the number of record months and the latest record month.

**30. [D3 / D2] Bullet graph and set action.** Build a bullet graph of 2025 revenue by Store Name against SUM(Target Revenue) (**Analytics → Bullet Graph**, 60%/80% distribution bands). Record the store with the shortest bar relative to its target and its attainment. Then on the *Sales vs target* dashboard, create a set action from the map's store layer to a set *Selected Regions* on Region (*Add values to set*, *Keep set values*). Click West, then Mountain, and record the coloured (in-set) total of the proportional-brushing bar.

---

## Answer key

| # | Domain | Answer | Explanation |
|---|---|---|---|
| 1 | D1 | C | A second base table on the shared dimensions lets Tableau aggregate each fact at its own grain and match at the view's level; an inner join drops the 156,565 unreturned lines and a left join risks duplicates; a blend brings only aggregates and ATTR dimensions. |
| 2 | D1 | A | Joining a store × category × month fact onto order lines repeats each target per matching line (the Module 1 deck showed 98× inflation). Relate Targets through Stores, Dates and a Category bridge instead. |
| 3 | D1 | B | "All records match" lets Tableau use inner joins, so unmatched sales rows vanish from views that join to Stores. "Some records match" would show them under Null. |
| 4 | D1 | A, C | Data source filters sit at the top of the order of operations and travel with a published data source. Viewers cannot remove them (B is false); context filters are per sheet (D is false). |
| 5 | D1 | A | Data Interpreter handles the junk header rows; Group values with Clean and Trim fixes case and spaces; an Aggregate step (or Prep's duplicate removal) collapses the 18 duplicates to 343 rows. |
| 6 | D1 | B | Inventory is a snapshot fact. Within one snapshot you may sum across stores and products; across time take the latest (134,219 at 2026-10-31), not the sum (9,892,629). |
| 7 | D2 | B | FIXED ignores dimension filters unless they are in context, so each customer's first order is their true first order anywhere. Add the Region filter to context to change that. |
| 8 | D2 | B | The FIXED result is repeated on every line of the order; AVG over 169,502 lines weights multi-line orders. Divide by COUNTD of the key. |
| 9 | D2 | B | EXCLUDE removes Store Name from the view's level, giving the region total, and it is computed after dimension filters so the Year filter is respected. FIXED Region would ignore the Year filter. |
| 10 | D2 | B | Offsets are inclusive and 0 is the current mark: −11 to 0 is twelve marks. −12 to 0 is thirteen; RUNNING_SUM never drops old months; LOOKUP returns a single mark. |
| 11 | D2 | B | LOOKUP counts marks, not months. Domain padding via Show Missing Values puts an empty mark in the gap so −12 lands on the right month again. |
| 12 | D2 | B | Nested table functions are addressed separately in the Nested Calculations drop-down; the inner TOTAL kept Table (across) and summed the wrong cells. |
| 13 | D2 | A, C | RANK_DENSE gives 1, 2, 2, 3 on a tie and, like every RANK function, takes 'asc' or 'desc'. RANK_PERCENTILE returns 0–1; RANK_UNIQUE breaks ties arbitrarily. |
| 14 | D2 | B | Automatic model selection can miss seasonality on a short series or when the Analytics pane's defaults are left alone; force a 12-month season, read Describe Forecast's quality and show the prediction interval. |
| 15 | D2 | B | WEB earns $21.9M against under $0.85M per store; standardised k-means isolates it and leaves two clusters for 39 stores. Filter Channel = Store first. |
| 16 | D2 | B | Attainment is total actual over total target at the view's grain. Row-level ratios are undefined at order-line grain, and averaging per-store percentages weights every store equally regardless of size. |
| 17 | D2 | B | Add values to set accumulates; Keep set values means clearing the selection does not empty the set. Assign values would replace (A); Remove all values would empty (C). |
| 18 | D3 | A | UNICHAR(9650)/(9660) are ▲/▼ for KPI tiles. Colour-blind safe design means the symbol and the signed number carry the meaning, with colour as reinforcement. |
| 19 | D3 | B | Dynamic zone visibility (2022.3+) shows or hides a dashboard zone from a Boolean field or parameter; it replaces the old sheet-swapping trick. |
| 20 | D3 | A, C | Marks layers let one map carry a filled State polygon layer and a point layer for stores. Pies per region and text tables are not map layers. |
| 21 | D3 | B | A waterfall is a Gantt bar whose position is the running total and whose size is the period's change (negated so the bar hangs down from the running sum). |
| 22 | D3 | A | Fixed size with containers renders identically on every screen; device layouts handle phones and tablets separately. Automatic size reflows and breaks layouts. |
| 23 | D3 | A, B, D | A parameter action needs source sheets, a trigger, a target parameter, a source field of matching data type and, for measures, an aggregation; here the source field is a string, so aggregation (C) is not the point. |
| 24 | D4 | A | Sheet count is a guideline; a text tile costs almost nothing. Unused fields, non-materialised calculations and Automatic size are real costs with one-click fixes. |
| 25 | D4 | A, C | Filter as User shows the filter working for an entitled user and the all-rows user; a user not in the table seeing nothing is the secure default. Thumbnails and certification prove nothing about RLS. |
| 26 | D4 | B | Data-driven alerts are set from a continuous numeric axis on a published view and fire when a mark crosses the threshold at the chosen frequency. |
| 27 | D4 / D1 | Lab | As Stacie Ross (Central): SUM(Line Total) **$6,130,369.16**; COUNT(Return ID) is the Central subset (fewer than 12,937); SUM(Target Revenue) is Central's targets only (2025 Central = $1,428,293). A user not in the entitlement table sees **blank** values. With the user filter off: $50,613,219.96 · 12,937 · $57,267,737. |
| 28 | D2 | Lab | Unfiltered 2025 bar = **1,892** customers. With Region = Online as an ordinary filter the bar shows customers *who bought online* whose first order anywhere was in 2025, a smaller number; the first-order date itself does not change because FIXED is computed before dimension filters. Adding the filter to context would make it "first online order in 2025". |
| 29 | D3 / D2 | Lab | Rolling 12 at October 2026 = **$13,068,366.99**; **13** record months; latest record **July 2026, $1,667,118.48**. If the rolling value is lower, the INDEX filter removed data instead of marks (set Compute Using to Month of Order Date on the filter too). |
| 30 | D3 / D2 | Lab | Shortest bar relative to target: **Meridian Portland (ME), S038, 54.17%** ($100,981.11 vs $186,416). No store reached 100%; Salt Lake City is highest at 97.53%. West + Mountain in the set: coloured total **$13,875,787.39**, with Water Sports 39.0% of it. |

**Scoring yourself.** Count knowledge items 1–26 (1 point each, both or all parts needed on multiple-response) and the four labs (2 points each): 34 points. A scaled pass on the real exam is 750/1000, which is not a fixed percentage, but under 24/34 here means another pass over Modules 3–5 and 7 before you book. The practice exam is 10% of the Level 2 grade: submit your score (out of 34) with your capstone self-check.
