# PL-300 practice exam: 30 questions

**Course:** Power BI · Level 2 · Module 12 (capstone)
**Time:** 60 minutes (the real exam gives about 100 minutes for 40–60 questions; this set is shorter but the same density)
**Format:** 30 questions. Single answer unless marked **Multi-select** (choose all that apply; no partial credit) or **Ordering** (put the steps in order; the real exam presents this as drag-and-drop). Questions 29 and 30 are **case-study** questions based on the Meridian model you built in this capstone. Each question is tagged with its PL-300 skill domain:

| Tag | Domain | Weight on the real exam |
|---|---|---|
| **[Prepare]** | Prepare the data | 25–30% |
| **[Model]** | Model the data | 25–30% |
| **[Visualize]** | Visualize and analyze the data | 25–30% |
| **[Manage]** | Manage and secure Power BI | 15–20% |

This set has 8 / 8 / 8 / 6. Passing is 700 of 1,000 on the real exam, which is roughly 70%; aim for 21 of 30 here, then read every explanation, including the ones you got right. Microsoft revises the skills outline a few times a year; check the current *study guide for Exam PL-300* on Microsoft Learn before you book.

---

## Questions

**1. [Prepare]** You connect Power Query to the SQLite database `meridian.db` through ODBC and apply these steps to the Sales table: filter rows to Year 2025, remove three columns, then add a custom column with `Text.Proper([PromoCode])`. Which statement is true?

A. All three steps fold to the source.
B. The filter and column removal fold; the custom column does not, so everything from that step on runs in the mashup engine.
C. Nothing folds because ODBC never supports query folding.
D. The custom column folds but the filter does not.

**2. [Prepare]** A folder of 58 monthly CSV files combines correctly except one file whose Amount column contains values like `$1,234.56`. After the combine, the Amount column shows errors for that file's rows. What is the most robust fix?

A. Delete the offending file from the folder.
B. In the *Transform Sample File* query, replace `$` and `,` with nothing before changing the type to Decimal Number.
C. Change the Amount column type to Text in the combined query.
D. Enable *Fast combine* in Options.

**3. [Prepare] Multi-select.** Which of the following are valid reasons to use a Power BI dataflow instead of a query inside a single semantic model? Choose all that apply.

A. Several semantic models need the same cleaned Products table.
B. You want the transformation logic reused by analysts who do not have access to the source credentials.
C. You need to write DAX measures in the transformation layer.
D. You want to apply row-level security to the transformed data.

**4. [Prepare]** In Power Query, a step uses `try Date.FromText([OrderDate]) otherwise null`. What does this achieve?

A. It converts every value and stops the refresh if one fails.
B. It converts values that parse as dates and returns null for those that do not, so the refresh succeeds.
C. It removes rows whose date cannot be parsed.
D. It converts text to the locale's default date format.

**5. [Prepare]** You are preparing `inventory_snapshots.csv` (147,320 rows) for import. Which action reduces the model size the most without losing any analytical capability needed for a closing-balance measure?

A. Remove the ReorderPoint column.
B. Change SnapshotDate from Date/Time to Date.
C. Split the table by year into separate queries.
D. Set the UnitsOnHand column to Text.

**6. [Prepare]** A query against a SQL source has these steps: Source → Navigation → Filtered Rows → Added Index → Removed Columns → Merged Queries. Where does folding break?

A. Filtered Rows
B. Added Index
C. Removed Columns
D. Merged Queries

**7. [Prepare]** You create parameters `RangeStart` and `RangeEnd` and filter Sales[OrderDate] between them. What must be true for this to enable incremental refresh after publishing?

A. The parameters must be of type Text.
B. The parameters must be of type Date/Time and the filter must be applied in Power Query, not DAX.
C. The source must be a CSV folder.
D. Incremental refresh is configured in the Service, not in Desktop.

**8. [Prepare]** Query Diagnostics shows that a merge of Customers (24,000 rows) with a 5,000-row extract takes 40 seconds and does not fold. Which change is most likely to speed it up?

A. Wrap the smaller table in `Table.Buffer` before the merge.
B. Convert the join kind to Full Outer.
C. Add an index column to both tables first.
D. Disable load on the Customers query.

**9. [Model]** Targets exist at store × category × month; Products is at product grain. You need a Category slicer to filter both Sales (through Products) and Targets. Which design follows star-schema guidance?

A. A many-to-many relationship between Targets[Category] and Products[Category].
B. A Category dimension table related one-to-many to both Products and Targets, single direction.
C. A bidirectional relationship between Products and Targets.
D. Merge Targets into Sales in Power Query.

**10. [Model]** A measure `Revenue by Ship Date` must use the inactive relationship Sales[ShipDate] → Dates[Date]. Which DAX is correct?

A. `CALCULATE ( [Total Revenue], CROSSFILTER ( Sales[ShipDate], Dates[Date], BOTH ) )`
B. `CALCULATE ( [Total Revenue], USERELATIONSHIP ( Sales[ShipDate], Dates[Date] ) )`
C. `CALCULATE ( [Total Revenue], TREATAS ( VALUES ( Sales[ShipDate] ), Dates[Date] ) )`
D. `SUMX ( Sales, RELATED ( Dates[Date] ) )`

**11. [Model]** The measure `SUM ( Inventory[UnitsOnHand] )` returns 9,892,629 for the whole period, which is wrong. Which measure returns the closing balance for whatever period is selected?

A. `AVERAGE ( Inventory[UnitsOnHand] )`
B. `CALCULATE ( SUM ( Inventory[UnitsOnHand] ), LASTDATE ( Dates[Date] ) )`
C. `LASTNONBLANKVALUE ( Dates[Date], SUM ( Inventory[UnitsOnHand] ) )`
D. `MAX ( Inventory[UnitsOnHand] )`

**12. [Model]** A category bar chart has the measure `DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Products ) ) )`. A Region slicer is set to West. What does the measure show for Water Sports?

A. Water Sports' share of all-region revenue.
B. Water Sports' share of West revenue.
C. 100%.
D. An error, because ALL removes the Region filter too.

**13. [Model] Ordering.** Put these steps in the order Power BI evaluates them when a card shows `Revenue YTD = TOTALYTD ( [Total Revenue], Dates[Date] )` with a slicer on Dates[Year] = 2025 and a page filter on Products[Category] = "Camping".

1. Apply the year slicer and the page filter to the filter context.
2. Replace the date filter with all dates from 1 January 2025 to the last date in the current filter context.
3. Sum Sales[LineTotal] over the rows that survive the filters.
4. Propagate the Dates and Products filters to Sales through the relationships.

A. 1, 2, 4, 3
B. 2, 1, 4, 3
C. 1, 4, 2, 3
D. 4, 1, 2, 3

**14. [Model]** You replace fifteen time-intelligence measures with a calculation group. A matrix shows Total Revenue with the items Current, PY and YoY %. YoY % displays as currency. What fixes it?

A. Change the Total Revenue measure's format to Percent.
B. Add a format string expression `"0.0%"` to the YoY % calculation item.
C. Set the matrix's value format to Percent.
D. Calculation groups cannot change formats; create a separate measure.

**15. [Model]** Which measure returns the average order value, where an order has several lines?

A. `AVERAGE ( Sales[LineTotal] )`
B. `DIVIDE ( SUM ( Sales[LineTotal] ), COUNTROWS ( Sales ) )`
C. `AVERAGEX ( VALUES ( Sales[OrderID] ), CALCULATE ( SUM ( Sales[LineTotal] ) ) )`
D. `AVERAGEX ( Sales, Sales[LineTotal] )`

**16. [Model] Multi-select.** DAX Studio's VertiPaq Analyzer shows Sales[OrderLineID] (text, 169,502 distinct) as the largest column. The `Was Returned` column uses LOOKUPVALUE on it to match Returns[OrderLineID]. Which actions reduce model size without breaking that flag? Choose all that apply.

A. Remove Sales[OrderLineID] and match Returns to Sales on OrderID instead.
B. Keep the column but hide it.
C. Split Sales[OrderDate] (Date/Time) into a Date column only.
D. Remove any column not used in a relationship, measure or visual, such as Sales[UnitPrice] if Discount Amount is not needed.

**17. [Visualize]** Marcus wants a single visual that lets him break Total Refunds down by Category, then Subcategory, then Reason, choosing the path himself. Which visual?

A. Decomposition tree
B. Key influencers
C. Matrix with drill-down
D. Treemap

**18. [Visualize]** A line chart of monthly revenue should show a running total within each year without a new DAX measure. What do you use?

A. A quick measure
B. A visual calculation `RUNNINGSUM ( [Total Revenue] )`
C. The Analytics pane trend line
D. A calculated column on Dates

**19. [Visualize]** You need one slicer that lets the viewer switch a bar chart between Revenue, Net Revenue, Gross Margin and Units Sold. Which feature?

A. Bookmarks for each measure
B. A field parameter
C. A what-if parameter
D. Sync slicers

**20. [Visualize]** Which Analytics-pane feature is available only on a line chart with a date or numeric axis and shows a shaded expected range with points flagged outside it?

A. Forecast
B. Anomaly detection
C. Error bars
D. Average line

**21. [Visualize]** A report page is slow. Performance Analyzer shows one table visual with *DAX query* 3,800 ms and *Visual display* 200 ms. What should you do first?

A. Reduce the number of rows the table shows.
B. Open the DAX query and optimise the measure, for example by replacing `FILTER ( Sales, ... )` with a boolean filter.
C. Change the table to a matrix.
D. Turn off the visual's shadow and border.

**22. [Visualize] Multi-select.** Which changes improve the accessibility of a report? Choose all that apply.

A. Add alt text that states the insight to every visual.
B. Rely on red and green alone to show above and below target.
C. Set a logical tab order in the Selection pane.
D. Ensure text contrast of at least 4.5:1.

**23. [Visualize]** A user asks "what influences a sales line to be returned?" and your Sales table has a true/false column Was Returned. Which visual answers this directly?

A. Key influencers
B. Scatter chart with clustering
C. Smart narrative
D. Q&A

**24. [Visualize]** Which statement about visual calculations is correct?

A. They are stored in the semantic model and can be reused across reports.
B. They operate on the data already in the visual, so they cannot see rows the visual does not display.
C. They require a marked date table.
D. They can be referenced from DAX measures.

**25. [Manage]** Row-level security filters Stores to the viewer's region through `USERPRINCIPALNAME ()`. A regional manager who is a **Member** of the workspace reports seeing every region's data. Why?

A. The RLS expression is wrong.
B. Workspace Admins, Members and Contributors are not subject to RLS; the manager must be a Viewer (or access through an app).
C. RLS only works on DirectQuery models.
D. `USERPRINCIPALNAME ()` returns the display name, not the email.

**26. [Manage]** You test a dynamic role in Desktop with **View as** and type a regional manager's email in *Other user*. All visuals go blank. What is the most likely cause?

A. The email is not in the Security table, or the Security table was loaded with a different letter case.
B. View as does not support dynamic roles.
C. The report must be published first.
D. The Dates table is not marked.

**27. [Manage]** A deployment pipeline has Development, Test and Production. The semantic model uses a parameter `DataFolder`. How do you make Test read from the Test data path without editing the model?

A. Edit the parameter in Desktop and republish to Test.
B. Create a deployment rule on the Test stage for the `DataFolder` parameter.
C. Use a different gateway for Test.
D. Deployment pipelines cannot change parameters.

**28. [Manage]** Which endorsement tells report builders that a semantic model has been reviewed and approved by a designated authority, and who can apply it?

A. Promoted; any workspace Member.
B. Certified; only users the tenant admin has authorised.
C. Featured; the model owner.
D. Sensitivity label; the data owner.

**29. [Model] Case study: Meridian.** Lena's Sales vs target page shows 2026 attainment as 81.17% because Targets contains November and December 2026 and Sales ends on 31 October 2026. She wants attainment against targets to date only, and the 2022–2025 figures must not change. Which measure meets both requirements?

A. `DIVIDE ( [Total Revenue], CALCULATE ( [Target Revenue], Dates[Date] <= TODAY () ) )`
B. `DIVIDE ( [Total Revenue], CALCULATE ( [Target Revenue], KEEPFILTERS ( Dates[Date] <= CALCULATE ( MAX ( Sales[OrderDate] ), REMOVEFILTERS () ) ) ) )`
C. `DIVIDE ( [Total Revenue], CALCULATE ( [Target Revenue], REMOVEFILTERS ( Dates ) ) )`
D. `DIVIDE ( [Total Revenue], [Target Revenue] ) * 12 / 10`

**30. [Manage] Case study: Meridian.** The `Security Region Access` table has seven rows: five regional managers with a region, and Marcus and Dana with the value `All`. You create one dynamic role with the Stores filter `Stores[Region] IN CALCULATETABLE ( VALUES ( 'Security Region Access'[Region] ), 'Security Region Access'[Email] = USERPRINCIPALNAME () )`. In **View as** with Dana's email, every visual is blank. Which two changes would each fix this? **Multi-select.**

A. Add `|| "All" IN CALCULATETABLE ( VALUES ( 'Security Region Access'[Region] ), 'Security Region Access'[Email] = USERPRINCIPALNAME () )` to the filter.
B. Create a second role *Executive* whose filter is `CALCULATE ( COUNTROWS ( 'Security Region Access' ), 'Security Region Access'[Email] = USERPRINCIPALNAME (), 'Security Region Access'[Region] = "All" ) > 0`, and assign Dana to it.
C. Change Dana's Security row to list all five regions on separate rows.
D. Make the Security → Stores relationship bidirectional.

---

## Answer key

| # | Domain | Answer | # | Domain | Answer | # | Domain | Answer |
|---|---|---|---|---|---|---|---|---|
| 1 | Prepare | B | 11 | Model | C | 21 | Visualize | B |
| 2 | Prepare | B | 12 | Model | B | 22 | Visualize | A, C, D |
| 3 | Prepare | A, B | 13 | Model | A | 23 | Visualize | A |
| 4 | Prepare | B | 14 | Model | B | 24 | Visualize | B |
| 5 | Prepare | B | 15 | Model | C | 25 | Manage | B |
| 6 | Prepare | B | 16 | Model | C, D | 26 | Manage | A |
| 7 | Prepare | B | 17 | Visualize | A | 27 | Manage | B |
| 8 | Prepare | A | 18 | Visualize | B | 28 | Manage | B |
| 9 | Model | B | 19 | Visualize | B | 29 | Model | B |
| 10 | Model | B | 20 | Visualize | B | 30 | Manage | A, B, C |

## Explanations

**1 (B).** Filters and column removals translate to SQL `WHERE` and a shorter `SELECT`, so they fold. `Text.Proper` has no SQL equivalent through the generic ODBC connector, so folding stops there and the mashup engine processes that step and every later one locally. The folding indicators in the Applied Steps pane show exactly where this happens. ODBC does support folding for the steps the driver can translate, so C is wrong.

**2 (B).** The combine pattern runs a *Transform Sample File* function against every file. Cleaning the text (remove `$` and `,`) before the type change inside that function fixes the odd file and is harmless for the clean ones, and the combined query never sees errors. Deleting the file loses data; changing the type to Text breaks every measure; *Fast combine* is about privacy levels, not parsing.

**3 (A, B).** Dataflows exist to prepare data once in the Service and reuse it across semantic models, and they let the credential sit with the dataflow owner. They hold tables, not DAX measures, and they do not carry RLS; security is applied in the semantic model.

**4 (B).** `try ... otherwise` is M's error handling: the expression is attempted and, if it errors, the `otherwise` value is returned instead. The refresh continues with nulls where parsing failed, which you can then audit with a filter on null. It does not remove rows or stop the refresh.

**5 (B).** VertiPaq compresses by dictionary and run length; a Date/Time column has far more distinct values than a Date column, and month-end snapshots carry no time component anyway. ReorderPoint is needed for the reorder measure; splitting the table or converting numbers to text does not reduce size and breaks aggregation.

**6 (B).** Adding an index column requires a row order that SQL does not guarantee, so Power Query cannot translate it and folding breaks there. Filtering, removing columns and (usually) merging two queries from the same source all fold, but once the index step is in place, every later step runs locally.

**7 (B).** Incremental refresh needs `RangeStart` and `RangeEnd` as Date/Time parameters applied as a filter in Power Query, so the Service can partition the data. The policy itself is configured in Desktop (right-click the table → Incremental refresh) and takes effect after publishing. CSV folders are a poor fit because the whole folder is re-read, but the question asks what must be true.

**8 (A).** When a merge cannot fold, the engine may re-evaluate the smaller table for every row of the larger one. `Table.Buffer` loads it into memory once. Join kind and index columns do not help; disabling load changes what reaches the model, not how the merge runs.

**9 (B).** A conformed Category dimension above both Products and Targets keeps every relationship one-to-many and single direction. Native many-to-many and bidirectional filtering both create ambiguity and performance risk; merging Targets into Sales mixes grains and double-counts.

**10 (B).** `USERELATIONSHIP` activates an inactive relationship for the duration of the CALCULATE. `CROSSFILTER` changes direction, not activity; `TREATAS` creates a virtual relationship that ignores the physical one; `RELATED` follows only active relationships.

**11 (C).** `LASTNONBLANKVALUE` evaluates the expression on the last date in the current filter context that has a value, so a Year = 2026 selection returns the 31 October snapshot even though Dates runs to December. `LASTDATE ( Dates[Date] )` picks 31 December 2026, where there is no snapshot, and returns blank. AVERAGE and MAX are not closing balances.

**12 (B).** `ALL ( Products )` removes only the Products filters, so the denominator keeps the Region = West filter. Water Sports' West revenue divided by all West revenue is West's category share. To get the all-region share you would also remove filters on Stores.

**13 (A).** The slicer and page filter define the initial filter context. `TOTALYTD` then replaces the Dates filter with the year-to-date range ending at the last date in that context. Both filters propagate to Sales through the relationships, and the aggregation runs over the surviving rows. Filter modification happens before propagation and aggregation.

**14 (B).** Calculation items carry an optional format string expression. Setting `"0.0%"` on YoY % formats that item as a percentage while Current and PY inherit the measure's currency format. Changing the measure or the visual would mis-format the other items.

**15 (C).** An order is identified by OrderID; `VALUES ( Sales[OrderID] )` lists orders, `CALCULATE ( SUM ... )` totals each order through context transition, and `AVERAGEX` averages those totals. A and D average lines; B divides by lines, not orders. Meridian's figure is $465.64 per order versus $298.60 per line.

**16 (C, D).** Splitting a Date/Time into Date and removing unused columns both shrink the model and leave the key intact. Matching on OrderID would be ambiguous (orders have several lines) and would flag the wrong lines as returned. Hiding a column changes nothing about storage. (Module 9's other option, computing the flag in Power Query and then dropping Sales[OrderLineID], is also valid but is not among the choices.)

**17 (A).** The decomposition tree lets the viewer pick the next field at each level and shows the contribution of each member, which is exactly "break it down my way". Key influencers explains a target variable; a matrix drills along a fixed hierarchy; a treemap has no interactive path.

**18 (B).** Visual calculations are DAX expressions defined on the visual's own result (Home → New visual calculation). `RUNNINGSUM` accumulates along the axis, and by default resets with the outer grouping (year). A quick measure would add a model measure; a trend line is a regression, not a running total.

**19 (B).** A field parameter (Modeling → New parameter → Fields) creates a table of measure references; a slicer on it swaps which measure the visual shows. Bookmarks are clumsy for this, a what-if parameter produces numbers, and sync slicers coordinates slicers across pages.

**20 (B).** Anomaly detection (Analytics pane on a line chart with a continuous axis) draws an expected range and marks anomalies, with explanations in a side pane. Forecast projects forward; error bars and average lines do not flag points.

**21 (B).** Performance Analyzer separates the DAX query from rendering. With 3,800 ms in the query and 200 ms in display, the measure or model is the bottleneck. Copy the query to DAX Studio, look at the server timings, and fix the DAX pattern. Cosmetic changes and swapping visual types do not touch the query.

**22 (A, C, D).** Alt text, tab order and sufficient contrast are the standard accessibility checks in Power BI. Using colour alone to carry meaning excludes colour-blind viewers; add labels, icons or data labels.

**23 (A).** Key influencers takes a categorical or binary target (Was Returned = True) and ranks the factors that increase its likelihood, with the strength of each. Clustering groups points, smart narrative summarises, Q&A answers typed questions.

**24 (B).** Visual calculations run on the visual's query result (its "visual matrix"), so they see only the rows and columns present in the visual, which is what makes them simple and fast. They live in the report, not the model, cannot be referenced by measures, and do not require a date table.

**25 (B).** RLS applies to users with Viewer permission or app access. Admins, Members and Contributors have edit rights on the workspace and bypass RLS. The fix is a role change in the workspace, not in DAX.

**26 (A).** A dynamic role resolves `USERPRINCIPALNAME ()` to the typed email and looks it up in the `Security Region Access` table; no matching row means no regions, hence blank visuals. Case differences from a case-sensitive source or a stray space produce the same effect. View as supports dynamic roles and does not need publishing.

**27 (B).** Deployment rules (set on the Test or Production stage under Deployment settings) override parameter values and data source connections per stage, so the same model artefact reads the right data in each environment without manual edits.

**28 (B).** Certification is the stronger endorsement and is restricted to users or groups the Power BI admin has authorised in the tenant settings; Promoted can be applied by anyone with write permission. Featured applies to dashboards and reports in the home page, and sensitivity labels are about data protection, not quality.

**29 (B).** `REMOVEFILTERS ()` inside the inner CALCULATE finds the last sales date across the whole model (2026-10-31) regardless of the visual's year, and `KEEPFILTERS` intersects "target months on or before that date" with the period already in context. For 2022–2025 every target month qualifies, so nothing changes; for 2026 only January–October targets remain, giving 94.03%. `TODAY ()` depends on when the report is viewed; removing the Dates filter breaks every year; multiplying by 12/10 is arithmetic, not analysis, and ignores seasonality.

**30 (A, B, C).** The original filter only matches Stores rows whose region equals a `Security Region Access` value, and no store has region "All". Adding an `||` clause that returns TRUE when the user's Security rows include "All" (A), a separate Executive role that is TRUE for "All" users (B, roles are unioned in the Service), or expanding Dana's row into one row per region (C) each make every store pass. `Security Region Access` is deliberately unrelated to Stores and the filter reads it with `CALCULATETABLE`; making a relationship bidirectional would not help and is against the capstone's model rules.

---

## Scoring and what to do next

| Score | Reading |
|---|---|
| 26–30 | Book the exam. Re-read the explanations for anything you guessed. |
| 21–25 | Passing range. Find the domain with the most misses and redo that module's lab and quiz before booking. |
| 15–20 | Two to three weeks of study. Use the study plan in the deck: one domain per week with the Microsoft Learn PL-300 learning path and the corresponding Level 1–2 modules. |
| Below 15 | Rebuild the Level 2 model from the starter without the lab steps, then retake this set. |

Count your misses by tag. Prepare questions map to Level 1 Modules 2–4 and Level 2 Module 2; Model to Level 1 Modules 5–7 and Level 2 Modules 1, 3–7, 9; Visualize to Level 1 Modules 8–10 and Level 2 Module 8; Manage to Level 1 Module 11 and Level 2 Modules 10–11.
