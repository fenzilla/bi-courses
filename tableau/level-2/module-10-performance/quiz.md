# Module 10 knowledge check: Performance

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains *Connect to and transform data*: extracts and their options; *Create content* and *Publish and manage*: dashboard performance and the Workbook Optimizer).

1. **[TDA]** A dashboard is slow to open. In the Performance Recorder's summary, the longest event is **Computing Layout** on a single worksheet. Which change is most likely to help?
   - A. Convert the live connection to an extract
   - B. Reduce the number of marks on that worksheet (aggregate or bin)
   - C. Add an extract filter on Order Date
   - D. Turn off "Only relevant values" on the filter cards

2. True or false: In Tableau Desktop you start a performance recording from **Analysis → Performance Recording**.

3. Which Performance Recorder event tells you that Tableau is combining two separate data sources in memory, after both queries have returned?
   - A. Compiling Query
   - B. Geocoding
   - C. Blending Data
   - D. Server Rendering

4. **[TDA]** Marcus's regional summary dashboard shows revenue by store and month and nothing finer. You create an extract and tick **Aggregate data for visible dimensions** with dates rolled up to **Month**. For the Meridian data (40 stores, 58 months, four stores opened late), roughly how many rows does the extract hold, and what can the dashboard no longer do?
   - A. About 169,502 rows; nothing changes
   - B. About 2,320 rows; it cannot show order-level detail
   - C. About 2,214 rows; it cannot show order-level detail or COUNTD of orders
   - D. About 15,269 rows; it cannot filter by Region

5. Which extract **Data Storage** option disables extract filters and aggregation?
   - A. Logical Tables
   - B. Physical Tables
   - C. Single Table
   - D. Hyper Compressed

6. True or false: A quick filter card with **Only relevant values** re-queries the data source every time any other filter on the dashboard changes.

7. **[TDA]** Which filter should you make a **context filter** to speed up a dashboard on a large data source?
   - A. A Customer ID list filter with 22,726 values that viewers change constantly
   - B. A Region filter with 5 values that viewers set once and rarely change
   - C. A table-calculation filter such as `LAST() = 0`
   - D. A Top N filter on Product Name

8. Which pair correctly matches a calculation pattern to its cost?
   - A. `{FIXED [Customer ID] : MIN([Order Date])}` — recomputed at the view's grain on every view change
   - B. `{INCLUDE [Store ID] : SUM([Line Total])}` — a second query at a grain that depends on the view
   - C. `RUNNING_SUM(SUM([Line Total]))` — pushed into the database as a window function
   - D. `UPPER([Email])` on the Customers table — more expensive than the same expression inside a FIXED LOD over Sales

9. **Scenario.** Tomás's product dashboard has a calculated field `IF CONTAINS([Product Name], "Kayak") THEN "Kayak" ELSEIF CONTAINS([Product Name], "Paddle") THEN "Paddle" ELSEIF ... END` with twelve branches, evaluated on 169,502 order lines in every query. He also uses `DATEPARSE("MM/dd/yyyy", [Order Date Text])` because the source stores dates as text. Which two changes would you recommend, and where would the work move to? (2–3 sentences)

10. Which dashboard setting both speeds up layout in Desktop and lets Tableau Cloud reuse rendered output between viewers?
    - A. Size → Automatic
    - B. Size → Range
    - C. Size → Fixed size
    - D. Device Preview → Phone

11. **[TDA]** Where do you run the Workbook Optimizer in Tableau Desktop, and what does it do?
    - A. **Help → Settings and Performance**; it records how long each query takes
    - B. **Server → Run Optimizer** (also offered when publishing); it checks the workbook against a set of performance rules without running queries
    - C. **Data → Extract → Compute Calculations Now**; it materializes calculations
    - D. **Dashboard → Actions**; it removes unused actions

12. **Scenario.** Sam asks why the Fast Dashboard opened in 1.2 seconds for you but Marcus, viewing it on Tableau Cloud with a row-level security filter on Region, waits 5 seconds while his colleague on the same dashboard waits 1 second. Explain in 2–3 sentences, naming the caching concept and one thing you could still do.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Computing Layout time scales with marks; extracts, extract filters and relevant-values settings affect query events, not layout. |
| 2 | False | The recorder is under **Help → Settings and Performance → Start Performance Recording**; the Analysis menu has no recording option. |
| 3 | C | Blending Data is the in-Tableau combination of primary and secondary sources; Compiling Query is building SQL, Geocoding is place-name lookup, Server Rendering is drawing on Cloud/Server. |
| 4 | C | Store × active month = 36 × 58 + 52 + 29 + 28 + 17 = 2,214 rows (not 40 × 58 = 2,320, because four stores opened late). Order ID is no longer in the extract, so neither order detail nor COUNTD(Order ID) is possible; Region still works because it comes from Stores. |
| 5 | B | Physical Tables stores each table separately and does not support extract filters, aggregation or Top N; Logical Tables (the default) supports them. C and D are not Tableau options. |
| 6 | True | "Only relevant values" makes each card dependent on the other filters, so each change triggers a query per card. |
| 7 | B | A context filter builds a temporary table of the rows that pass; it pays off when the field has few values, removes many rows and changes rarely. A constantly changing high-cardinality filter would rebuild the temp table every click; table-calc and Top N filters cannot be context filters in a useful way. |
| 8 | B | INCLUDE/EXCLUDE depend on the view's dimensions and generate a second query per view change; FIXED is stable and pre-aggregated; RUNNING_SUM is a table calc computed in Tableau on the result set; a row-level string function on the 24,000-row Customers table is cheaper than an LOD over 169,502 sales lines. |
| 9 | — | Model answer: replace the nested IF/CONTAINS chain with a lookup column (a `ProductType` field created in Tableau Prep or added to the Products table, or at least a Tableau **group** on Product Name), so the work moves from every query on 169,502 lines to a one-time job on 343 product rows. Replace DATEPARSE with a real date column at the source (Prep **Change Data Type**, or a date column in the database); if neither is possible, keep the calcs but **Compute Calculations Now** in the extract so they are materialized once. |
| 10 | C | Fixed size gives a deterministic layout for every viewer, so Desktop lays out once and Tableau Cloud can serve a cached rendering; Automatic re-lays out per window size and defeats the cache. |
| 11 | B | The Workbook Optimizer is under **Server → Run Optimizer** (Desktop 2022.1+) and as an option in Publish Workbook; it is rule-based (dashboard size, Only relevant values, unused fields, non-materialized calcs, number of filters/views/LODs, live connections, blending) and does not measure time. Recording is A's menu; C materializes calcs. |
| 12 | — | Model answer: Tableau Cloud caches query results and rendered views, so the colleague is served from cache after the first viewer; Marcus's row-level security filter makes his request different from everyone else's (different filter, different result), so it misses the cache and runs the queries. You can still keep the dashboard fixed size, publish the Store × Month aggregate extract so even a cache miss is fast, schedule the extract refresh when nobody is viewing, and set a default filter state most viewers share. |

**Exam mapping.** Q1, Q4, Q7 and Q11 are **[TDA]**: Q4 and Q7 map to *Connect to and transform data* (extract options; filter types and order of operations); Q1 and Q11 map to *Create content* / *Publish and manage* (dashboard performance, Workbook Optimizer and performance recording).
