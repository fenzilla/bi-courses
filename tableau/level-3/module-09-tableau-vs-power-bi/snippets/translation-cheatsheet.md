# Tableau ↔ Power BI translation cheat sheet (model answer, Lab 09 Part C)

Meridian field names: Tableau `Line Total`, `Line Cost`, `Order ID`, `Order Date`, `Customer ID`, `Category`, `Region`, `Channel`; Power BI `Sales[LineTotal]`, `Sales[LineCost]`, `Sales[OrderID]`, `Sales[OrderDate]`, `Products[Category]`, `Stores[Region]`, `Stores[Channel]`, `Dates[Date]`. Measures assumed: `[Total Revenue] = SUM ( Sales[LineTotal] )`, `[Order Count] = DISTINCTCOUNT ( Sales[OrderID] )`.

| # | Construct | Tableau | Power BI | Notes / gotchas |
|---|---|---|---|---|
| 1 | Per-row value | Row-level calc: `[Quantity] * [Unit Price] * [Discount]` | Calculated column `Sales[DiscountAmt] = Sales[Quantity] * Sales[UnitPrice] * Sales[Discount]`, or better a measure `Discount Amount = SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )` | Columns cost VertiPaq memory; SUMX iterates without storing. Both give $3,982,066.65. |
| 2 | Aggregate | `SUM([Line Total]) / COUNTD([Order ID])` | `Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )` | Tableau forbids mixing aggregate and row-level in one calc; DAX has no such rule (context does the work). $465.64. |
| 3 | Safe division / null handling | `ZN()`, `IFNULL()`, `IIF([d] = 0, NULL, [n]/[d])` | `DIVIDE ( n, d )`, `COALESCE ( x, 0 )`, `IF ( ISBLANK ( x ), 0, x )` | DAX BLANK ≠ 0 in totals; Tableau NULL is skipped by SUM. |
| 4 | Fixed-grain value | `{ FIXED [Customer ID] : MIN([Order Date]) }` | Calculated column on Customers: `First Order Date = CALCULATE ( MIN ( Sales[OrderDate] ) )` | CALCULATE in a column = context transition. 1,892 customers first ordered in 2025. |
| 5 | Grain finer than the view (INCLUDE) | `AVG({ INCLUDE [Order ID] : SUM([Line Total]) })` | `AVERAGEX ( VALUES ( Sales[OrderID] ), CALCULATE ( [Total Revenue] ) )` | True AOV $465.64; line-weighted AVG of a FIXED gives $590.85 (wrong). |
| 6 | Drop a dimension (EXCLUDE) / % of total | `SUM([Line Total]) / SUM({ EXCLUDE [Category] : SUM([Line Total]) })` | `DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products[Category] ) ) )` | Water Sports 39.20%. `ALL` vs `ALLSELECTED` ≈ EXCLUDE vs `TOTAL()` table calc. |
| 7 | Over the visible result: rolling 12 | `WINDOW_SUM(SUM([Line Total]), -11, 0)` on a month axis | Measure `Rolling 12M = CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )`; or visual calc `MOVINGAVERAGE([Total Revenue], 12)` / `RUNNINGSUM([Total Revenue])` | $13,068,366.99 to Oct 2026. Table calc and visual calc both break if months leave the visual; the DAX measure does not. |
| 8 | Running total | `RUNNING_SUM(SUM([Line Total]))` | Visual calc `RUNNINGSUM([Total Revenue])`; or `CALCULATE ( [Total Revenue], FILTER ( ALL ( Dates ), Dates[Date] <= MAX ( Dates[Date] ) ) )` | $17,574,573.21 at Dec 2023. |
| 9 | Prior period / YoY | Quick table calc Percent Difference, or `LOOKUP(SUM([Line Total]), -1)` | `CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )`; visual calc `PREVIOUS([Total Revenue])` | 2025 YoY 12.90%. DAX needs a marked date table; Tableau needs the date on the axis. |
| 10 | Ranking | `RANK_DENSE(SUM([Line Total]))` (table calc) | `RANKX ( ALL ( Products[Category] ), [Total Revenue], , DESC, Dense )`; visual calc `RANK(DENSE, ORDERBY([Total Revenue], DESC))` | RANK / RANK_UNIQUE / RANK_MODIFIED ↔ Skip / tie-break variants. |
| 11 | Context filter | **Add to Context** so Top N and FIXED see the filter | Not needed: filter context applies uniformly; Top N visual filter respects slicers; use `KEEPFILTERS`/`ALLSELECTED` for the rare exception | Tableau's order of operations (context → FIXED → dimension → INCLUDE/EXCLUDE → table calc) has no DAX analogue. |
| 12 | Top N | Top N set or Top filter on `Product Name` by `SUM([Line Total])` | Visual-level filter **Top N** by `[Total Revenue]`; or `TOPN ( 10, ALL ( Products[ProductName] ), [Total Revenue] )` | Both: Expedition Paddle 330 $803,626.14 first. |
| 13 | User-chosen number | Parameter (Float) `Discount Scenario` used in a calc | **Modeling → New parameter → Numeric range** (what-if) creates a table + `SELECTEDVALUE` measure | Tableau parameter is a scalar; Power BI's is a one-column table. |
| 14 | Swap the measure | Parameter (String) + `CASE [Selected KPI] WHEN "Revenue" THEN SUM([Line Total]) … END` | **Field parameter** of measures; drop on the visual, slicer swaps it | No CASE needed; the field parameter can also swap dimensions. |
| 15 | Set a value by clicking a mark | Parameter action (Change Parameter) from a constant on Detail | No equivalent; the user clicks a slicer / field-parameter slicer | Interactivity gap #2 below. |
| 16 | Proportional brushing / selection set | Set action (Add values to set) + `SUM(IF [Selected Regions] THEN [Line Total] END)` | Disconnected table `Region Selector = VALUES ( Stores[Region] )` + slicer + `CALCULATE ( [Total Revenue], TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] ) )` | Online + West: Water Sports $12,044,536.64 (60.7%). Gap #1. |
| 17 | Row-level security | Data source filter `USERNAME() = [Email] AND ([Security Region] = [Region] OR [Security Region] = "All")`; or a virtual connection data policy | RLS role on the security table: `[Email] = USERPRINCIPALNAME()`, related to Stores on Region (or `LOOKUPVALUE`/`PATHCONTAINS` for hierarchy) | Same entitlement table (`security_region_access.csv`). Test: Filter as User ↔ View as. |
| 18 | Reusable preparation | Prep Builder flow (`.tfl`), scheduled by Prep Conductor | Power Query in Desktop; **Dataflow Gen2** in Fabric for reuse across models | No converter between `.tfl` and M. Push shared logic into warehouse views. |
| 19 | Shared model | Published data source (certified) ↔ workbooks connect to it | Shared semantic model (endorsed Certified) ↔ thin reports live-connect | Both halves of the coexistence pattern. |
| 20 | Incremental load | Extract → **Incremental refresh** on `Order Date` | Incremental refresh policy with `RangeStart` / `RangeEnd` parameters | Tableau on-prem reach: Bridge; Power BI: on-premises data gateway. |
| 21 | Presentation sequence | Story (story points with captions) | Bookmarks + **Bookmark navigator** (or page navigator) | Stories do not translate; rebuild as bookmarks. |
| 22 | Two measures, two axes | Dual axis (right-click axis → Dual Axis, Synchronize) | **Line and clustered column chart** (or line and stacked column) | Tableau can dual-axis any two mark types; Power BI combo is one chart type. |
| 23 | Jump to detail | Filter action run on **Menu** to another dashboard + Navigation object back | **Drill-through** page (right-click) with Keep all filters; Back button auto-added | Tableau cannot hide the target dashboard; Power BI hides the page. |
| 24 | Click to filter / highlight | Filter action / Highlight action (opt-in, per source and target) | Cross-filter / cross-highlight (on by default); **Edit interactions** to switch off | Tableau: nothing happens until you add an action. |
| 25 | Ignore a filter on one tile | `{ FIXED : SUM([Line Total]) }` (dimension filters bypassed) | Card with **Edit interactions → None** from the slicer; or `CALCULATE ( [Total Revenue], ALL ( Dates ) )` | Tableau: context filters still apply to FIXED. |
| 26 | Date table / fiscal year | `dates.csv` related on `Order Date`; or **Fiscal Year Start** property on the date field (October) | DAX `CALENDAR` table marked as date table; fiscal columns; `TOTALYTD ( …, "9/30" )` | FY2026 = $12,961,664.15 both ways. |
| 27 | Trust signal | **Certified** data source badge; data quality warning | **Endorsement → Certified**; sensitivity label | Certification criteria are a people process in both (Module 7). |

## Interactivity gaps (from Lab 09 Part B)

Power BI cannot reproduce from Tableau:
1. **Set action, click-a-bar-to-add.** Cross-filtering is per page, needs Ctrl for multi-select, and does not feed a measure. The disconnected slicer + `TREATAS` gives the numbers, not the gesture.
2. **Parameter action from a mark.** A visual cannot set a slicer or field parameter; users click the slicer.
3. **Data-driven zone visibility.** Bookmarks are author-captured states, one per state; nothing appears because a value changed.
4. **Highlight restricted to selected fields.** Cross-highlight applies to shared fields across all visuals; Edit interactions only turns pairs off.

Tableau Desktop cannot reproduce from Power BI:
5. **One-button reset of filter cards.** Parameter actions reset parameters, set actions clear sets, nothing changes a manual filter card; Revert exists only on Cloud/Server/Public.
6. **Theme JSON.** Workbook formatting is per sheet; a design-system workbook (Module 3) is the workaround.
7. **Hidden drill-through page.** A dashboard tab is always visible to viewers; only sheets can be hidden.

## Vocabulary collisions

| Word | In Tableau | In Power BI |
|---|---|---|
| Dashboard | A composed canvas of sheets and objects (≈ a Power BI report page) | A Service-only wall of pinned tiles from many reports |
| Report | Rarely used; "workbook" or "view" | The .pbix file's pages and visuals |
| Filter | Filter shelf, filter card, filter action, data source filter, context filter | Filters pane (visual/page/report), slicer, cross-filter, RLS filter |
| Parameter | A scalar the user sets (string, number, date) | What-if parameter (numeric table) or field parameter (table of field refs); also Power Query parameters |
| Extract / Import | Extract (.hyper), refreshed on a schedule | Import mode, refreshed on a schedule |
| Live / DirectQuery | Live connection | DirectQuery (or Direct Lake in Fabric) |
| Measure | Any numeric field you aggregate (a role) | A named DAX formula in the model (an object) |
| Data source | Connection + model + calcs, embedded or published | Semantic model (dataset), shared or embedded in a pbix |
| Certified | Published data source badge | Endorsement level on models, reports, dataflows |
