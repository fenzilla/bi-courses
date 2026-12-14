# Lab 01: A composite model with aggregations for Meridian

**Course:** Power BI · Level 3 · Module 01
**Time:** 90 minutes (Part A ≈ 25 min, Part B ≈ 35 min, Part C ≈ 20 min, Part D ≈ 10 min). Part C needs a workspace (Pro, PPU or Fabric trial) and has an offline alternative.
**Stakeholder request:** Priya Natarajan, Head of E-commerce, asks: "I want web sessions next to sales in the one Meridian model everybody trusts: 300,000 rows today, growing by about 12,000 a month, and I will not accept a two-hour refresh." Sam Kowalczyk (IT) adds: "It stays one governed, certified model. No second copy of Sales for the web team."
**You will build:** a composite model that keeps the Meridian star in Import, holds `WebSessions` in DirectQuery, answers the common questions from an Import aggregation table at Date × Device × Channel grain (verified in DAX Studio), a thin report on the published model, a DirectQuery-to-semantic-model composite with a local plan table, and a one-page architecture decision record.
**Start from:** `Meridian-L2-Capstone.pbip` (or see *Rejoining* below)
**Save as:** `Meridian-L3-M01.pbip` (a folder: `Meridian-L3-M01.pbip`, `Meridian-L3-M01.Report/`, `Meridian-L3-M01.SemanticModel/`), plus `Meridian-L3-M01-Thin.pbix` and `Meridian-L3-M01-Composite.pbix` from Part C

## Before you start

- Software: Power BI Desktop (a 2026 monthly release); **DAX Studio** (free, daxstudio.org) for Part B (a *Without DAX Studio* fallback is given); a text editor for Part D.
- A **DirectQuery-capable database** for Part A. Read *Choosing your Part A path* below before class so the database is ready; loading takes 5 minutes but installing a server can take longer.
- Files: `shared-data/data/L3-enterprise/web_sessions.csv`; this module's `snippets/` folder (`web_sessions_sqlserver.sql`, `web_sessions_directquery.m`, `web_sessions_fallback_import.m`, `web_sessions_agg.m`, `dim_device_channel.m`, `web_measures.dax`, `dax_studio_queries.dax`, `web_plans_2027.csv`, `adr_template.md`).
- Concepts from the lecture this lab exercises, in order: storage modes and the composite warning (the "Storage mode decision table" and "Demo: set storage modes and see the composite warning" slides), DirectQuery design rules ("DirectQuery design rules", "Settings that shape DirectQuery behaviour"), user-defined aggregations and hit/miss verification ("User-defined aggregations in five steps" through "Demo: hit and miss in Server Timings"), shared models, thin reports and chaining ("Composite models: three flavours", "Local vs remote tables in a chained composite", "Chaining: limits, security, who can build", "The golden dataset pattern", "Build permission and discoverability"), the decision itself ("Storage mode decision table" and "When NOT to use a composite model").

### Choosing your Part A path

Power BI Desktop can only put a table in DirectQuery mode when the connector supports DirectQuery. **The built-in ODBC connector supports Import only**, and so does Text/CSV. This means the course's `meridian.db` (SQLite over ODBC) cannot be a DirectQuery source as shipped: DirectQuery over ODBC needs either a connector that advertises it (Snowflake, Databricks, Amazon Redshift and others) or a custom connector built with the Power Query SDK, which is out of scope. Pick one:

| Path | What you need | Time to prepare |
|---|---|---|
| **1. SQL Server** (recommended) | SQL Server Express, LocalDB or Developer edition (free) or an Azure SQL Database; SSMS or Azure Data Studio. Run `snippets/web_sessions_sqlserver.sql`, which loads the CSV into `dbo.WebSessions` with `SessionDate` and `SessionHour` computed columns. | 5–10 min after install |
| **1b. Fabric Lakehouse** | A Fabric trial. Create a Lakehouse `MeridianWeb`, upload `web_sessions.csv` to Files, **Load to Tables** (new table `websessions`). Connect from Desktop through the Lakehouse's **SQL analytics endpoint** in DirectQuery. You will add `SessionDate` and `SessionHour` in Power Query (both fold). Module 2 covers Lakehouses properly; here you only need the table. | 5 min |
| **Fallback: Import** | Nothing. Import the CSV with `snippets/web_sessions_fallback_import.m`. You lose the real DirectQuery behaviour: **Manage aggregations requires a DirectQuery detail table**, so in Part B you simulate the aggregation with a measure switch instead. Every *Fallback* box tells you what to do. | 2 min |

The lab is written for Path 1; Path 1b differs only where a box says so.

### Rejoining if you don't have the previous file

Follow `powerbi/level-3/starter/README.md` (30 minutes) to rebuild the Level 2 end state and save it as `Meridian-L2-Capstone.pbip`. The minimum this lab needs: the Import star (Sales, Products, Stores, Customers, Dates marked as a date table), `_Measures` with `Total Revenue` and `Net Revenue`, the three Level 2 RLS roles (**Region Manager**, **Store Manager**, **Executive**; Part C discusses them) and the PBIP format.

---

## Part A: Add WebSessions in DirectQuery (≈25 min)

1. Prepare the source. **Path 1:** open `snippets/web_sessions_sqlserver.sql` in SSMS, edit the CSV path on the `BULK INSERT` line, run it. The final `SELECT` must return **300000** sessions, **19146** conversions, **4042829.24** revenue and **669** days. **Path 1b:** upload and *Load to Tables* as described above, then copy the SQL analytics endpoint's server string from the Lakehouse **Settings**.
2. Open `Meridian-L2-Capstone.pbip` in Power BI Desktop. **File → Save as**, type **Power BI project files (*.pbip)**, folder `C:\Meridian\L3\`, name `Meridian-L3-M01`.
3. **Home → Get data → SQL Server**. Server: your instance (for Express typically `localhost\SQLEXPRESS`; for Path 1b paste the SQL analytics endpoint string). Database: `Meridian` (Path 1b: the Lakehouse name). **Data connectivity mode: DirectQuery.** Click **OK** and authenticate (Windows for a local instance; organisational account for Fabric).
4. In the Navigator tick `dbo.WebSessions` (Path 1b: `websessions`) and click **Transform data**, not Load. Compare your query with `snippets/web_sessions_directquery.m`: it should be just `Source` and `Navigation`.
5. **Path 1b only:** add the two columns the SQL Server script created for you. **Add Column → Custom Column** named `SessionDate` with `Date.From([SessionStart])`, set its type to Date; a second custom column `SessionHour` with `Time.Hour([SessionStart])`, type Whole Number. Confirm each step's folding indicator stays green (right-click the step → **View Native Query** must be enabled). If a step does not fold, Desktop refuses it in DirectQuery mode: delete it and use the alternative in the Troubleshooting table.
6. Rename the query **WebSessions** if needed, then **Home → Close & Apply**.
7. Read the dialog that appears: *Potential security risk*. It warns that you are adding a DirectQuery source to a model that already holds imported data, and that values from the Import tables may be sent to the DirectQuery source as part of queries (for example an `IN` list of customer IDs). This is the composite-model warning from the "Demo: set storage modes and see the composite warning" slide. Click **OK**.
8. Look at the bottom-right of the Desktop window: the status bar now reads **Storage Mode: Mixed**. Click it to see the dialog that lets you switch every table to Import; cancel it.
9. **Model view**. Select `WebSessions`; in the **Properties** pane expand **Advanced**: *Storage mode* = **DirectQuery**. Note the table header shows a DirectQuery indicator (a different colour bar from the Import tables).
10. Create the relationship `WebSessions[SessionDate]` → `Dates[Date]` (drag the many-side column onto the one side; **Many to one**, **Single**). Create `WebSessions[CustomerID]` → `Customers[CustomerID]` the same way. Both lines render as **limited relationships** (the one-side end is drawn open rather than with a "1") because the two tables live in different source groups.
11. Hide `WebSessions[CustomerID]` in report view (right-click → **Hide in report view**). Leave `SessionID`, `SessionStart` and `SessionHour` visible: Part B uses them to force an aggregation miss.
12. Select `_Measures`, **Table tools → New measure**:

```dax
Sessions = COUNTROWS ( WebSessions )
```

   Format: Whole number, thousands separator. Set *Display folder* to `Web` in the Properties pane.

13. **Report view**, new page `Web`. Add a card with `Sessions` and a clustered bar chart of `Sessions` by `WebSessions[Device]`. Open **Optimize → Performance Analyzer → Start recording → Refresh visuals**. Expand the bar chart's entry: it lists a **Direct query** line as well as the DAX query. Note the duration.

> 📷 _Screenshot: Model view with WebSessions in DirectQuery (distinct header bar), two limited relationships to Dates and Customers, and the status bar reading "Storage Mode: Mixed"._

> **Fallback (Import CSV):** in step 3 use **Get data → Text/CSV** → `web_sessions.csv` → **Transform data**, replace the query with `snippets/web_sessions_fallback_import.m`, Close & Apply. There is no security dialog and the status bar stays on Import. Do step 10 (the relationships are regular, not limited), 12 and 13; Performance Analyzer shows no Direct query line. Carry on with Part B.

> ✅ **Checkpoint A:** The `Sessions` card reads **300,000**. The bar chart shows **Mobile 174,078 · Desktop 105,078 · Tablet 20,844** (REFERENCE_NUMBERS, web sessions by device). Performance Analyzer lists a *Direct query* line for the chart (Path 1/1b). The status bar reads *Storage Mode: Mixed*.

## Part B: The aggregation table (≈35 min)

### B1. Build the aggregation table and the Dual dimensions

14. **Home → Transform data**. In the Queries pane right-click `WebSessions` → **Reference**. Rename the new query **WebSessions_Agg**. **Home → Advanced Editor**, replace the body with `snippets/web_sessions_agg.m`, click **Done**. The preview shows three group columns (`SessionDate`, `Device`, `Channel`) and three aggregates (`Sessions`, `Converted`, `Revenue`).
15. Right-click the `Grouped` step → **View Native Query**. The SQL is a single `SELECT ... GROUP BY`: the Group By folded, so at refresh time the database does the work and Power BI receives 11,858 rows, not 300,000. (Path 1b folds too. If View Native Query is greyed out, see Troubleshooting.)
16. Check the `Revenue` column's type matches `WebSessions[RevenueAttributed]` exactly (Path 1: both **Fixed decimal number**; Path 1b and fallback: both **Decimal number**). Change the ascribed type in the snippet's `Typed` step if they differ. Manage aggregations refuses mismatched types.
17. Reference `WebSessions` twice more and paste the two queries from `snippets/dim_device_channel.m`. Name them **WebDevice** (3 rows) and **WebChannel** (6 rows). Both fold to `SELECT DISTINCT`.
18. **Close & Apply**. The three new tables arrive in **DirectQuery** mode because their source query is DirectQuery.
19. **Model view**. Select `WebSessions_Agg` → **Properties → Advanced → Storage mode → Import**. Read the dialog: switching to Import is one-way (you cannot switch an Import table back to DirectQuery). Confirm. Desktop runs the folded query once and loads the rows.
20. Select `WebDevice` and `WebChannel` (Ctrl+click both) → **Storage mode → Dual**. Dual means Power BI keeps an in-memory copy *and* can push the table down to the source in the same query as `WebSessions`: hits use the cache, misses join at the database.
21. Why not `Dates` too? Select `Dates`: the Storage mode box is **Import** and cannot be changed, because `Dates` is a DAX calculated table and Dual is only available for tables that come from the DirectQuery source. The relationship `Dates` → `WebSessions` stays limited; aggregation hits through `Dates` still work because `Dates` and `WebSessions_Agg` are both Import (same source group). Stretch goal 3 shows the alternative.
22. Create these relationships (all **Many to one**, **Single**):

| From (many) | To (one) | Note |
|---|---|---|
| `WebSessions_Agg[SessionDate]` | `Dates[Date]` | regular (Import ↔ Import) |
| `WebSessions_Agg[Device]` | `WebDevice[Device]` | regular (Import ↔ Dual) |
| `WebSessions_Agg[Channel]` | `WebChannel[Channel]` | regular |
| `WebSessions[Device]` | `WebDevice[Device]` | regular (same source) |
| `WebSessions[Channel]` | `WebChannel[Channel]` | regular (same source) |

> ✅ **Checkpoint B1:** Table view row counts: `WebSessions_Agg` **11,858**, `WebDevice` **3**, `WebChannel` **6**. Method for 11,858: `SELECT COUNT(*) FROM (SELECT DISTINCT date(SessionStart), Device, Channel FROM WebSessions)` against meridian.db; 669 days × 3 devices × 6 channels would be 12,042, and 184 combinations have no sessions.

### B2. Manage aggregations

23. In **Model view** right-click `WebSessions_Agg` → **Manage aggregations**. The dialog lists every column of the aggregation table. For each, choose a *Summarization*, a *Detail table* and a *Detail column*:

| Aggregation column | Summarization | Detail table | Detail column |
|---|---|---|---|
| `SessionDate` | GroupBy | WebSessions | SessionDate |
| `Device` | GroupBy | WebSessions | Device |
| `Channel` | GroupBy | WebSessions | Channel |
| `Sessions` | **Count table rows** | WebSessions | (none) |
| `Converted` | Sum | WebSessions | Converted |
| `Revenue` | Sum | WebSessions | RevenueAttributed |

24. Leave **Precedence** at 0 (it matters only when several aggregation tables could answer the same query; the highest number wins). Click **Apply all**. Desktop hides `WebSessions_Agg` automatically; an aggregation table must stay hidden. If you get an error naming a column, it is almost always a data-type mismatch (step 16).
25. Add the remaining measures to `_Measures` (display folder `Web`), from `snippets/web_measures.dax`. Every one reads the **detail** table; none mentions `WebSessions_Agg`.

```dax
Conversions = SUM ( WebSessions[Converted] )
```

```dax
Conversion Rate = DIVIDE ( [Conversions], [Sessions] )
```

```dax
Web Revenue Attributed = SUM ( WebSessions[RevenueAttributed] )
```

```dax
Revenue per Session = DIVIDE ( [Web Revenue Attributed], [Sessions] )
```

   Formats: Conversions whole number; Conversion Rate percentage 2 dp; the two revenue measures currency 2 dp.

26. On the `Web` page build three visuals: (a) a clustered bar chart of `Sessions` by `WebDevice[Device]`; (b) a matrix with `Dates[Year]` on rows, `WebChannel[Channel]` on columns, `Sessions` as values; (c) a column chart of `Sessions` by `WebSessions[SessionHour]`. Visual (c) asks for a column that is not in the aggregation table, so it can only be answered by the detail table.
27. Add a card for `Conversion Rate` and one for `Web Revenue Attributed`.

> **Fallback (Import CSV):** right-click `WebSessions_Agg` → **Manage aggregations** is greyed out or reports that the detail table must be DirectQuery. Skip steps 23–24. Instead keep `WebSessions_Agg` visible and simulate what the engine does by hand: create `Sessions (Agg direct) = SUM ( WebSessions_Agg[Sessions] )` and `Sessions = COUNTROWS ( WebSessions )`, put both in the Device bar chart and the Year × Channel matrix and confirm they agree in every cell; then put `Sessions (Agg direct)` in the SessionHour chart and watch it fail (blank or a single total), which is exactly the "miss" case the engine detects automatically in a true composite model. Continue with B3 using Performance Analyzer timings instead of DAX Studio event classes.

> ✅ **Checkpoint B2:** Bar chart: **Mobile 174,078 · Desktop 105,078 · Tablet 20,844**. Matrix grand total **300,000**; 2025 row **167,749**, 2026 row **132,251**; Organic Search column total **90,043**. Cards: Conversion Rate **6.38%**, Web Revenue Attributed **$4,042,829.24** (REFERENCE_NUMBERS, Level 3 facts). Hour chart: 24 bars between **12,222** (hour 3) and **12,668** (hour 11). (Hour and year values computed with SQLite over `WebSessions`: `GROUP BY strftime('%H', SessionStart)` and `GROUP BY substr(SessionStart,1,4)`.)

### B3. Prove the hits and misses in DAX Studio

28. **External Tools → DAX Studio**. It connects to the open model. On the **Home** ribbon turn on **Server Timings** (Traces group). From the **Run** button's dropdown choose **Clear Cache then Run** so every test starts cold.
29. Paste the first query from `snippets/dax_studio_queries.dax` (Sessions, Conversions and Revenue by `WebDevice[Device]`) and run it.

```dax
EVALUATE
SUMMARIZECOLUMNS (
    WebDevice[Device],
    "Sessions", [Sessions],
    "Conversions", [Conversions],
    "Revenue", [Web Revenue Attributed]
)
ORDER BY WebDevice[Device]
```

30. Read the **Server Timings** tab. Two things prove the **hit**: (1) an event of class **RewriteAttempted** appears; click it and the detail JSON contains `"matchingResult": "matchFound"` and names `WebSessions_Agg` as the table used; (2) the storage-engine event is a VertiPaq **Scan** (the xmSQL text mentions `WebSessions_Agg`), not a SQL event, and the SE time is a few milliseconds. The results are the Checkpoint A numbers, computed without touching the database.
31. Paste and run the second query (Sessions by `WebSessions[SessionHour]`).

```dax
EVALUATE
SUMMARIZECOLUMNS (
    WebSessions[SessionHour],
    "Sessions", [Sessions]
)
ORDER BY WebSessions[SessionHour]
```

32. This time the RewriteAttempted event says `"matchingResult": "attemptFailed"` with a reason that the column is not in the aggregation table, and the storage-engine event has class **SQL** (DirectQuery) with a `SELECT ... GROUP BY ... SessionHour` statement sent to your database. Total time is visibly higher than the hit. Copy the SQL text into a note for your ADR.
33. Run the third query (Sessions and Conversion Rate by `Dates[Year]`). It is a hit even though `Dates` is Import and the relationship from `Dates` to `WebSessions` is limited, because the engine answers it from `WebSessions_Agg`, whose relationship to `Dates` is regular.
34. Back in Desktop, run **Performance Analyzer → Refresh visuals** on the `Web` page: the Device chart and the Year × Channel matrix show no *Direct query* line any more; the SessionHour chart still does. Record both durations for Part D.

*Without DAX Studio:* step 34 is your evidence. A visual that hits the aggregation has only a *DAX query* line in Performance Analyzer; a visual that misses also shows *Direct query*. Click *Copy query* on the miss to see the DAX that generated the SQL.

> 📷 _Screenshot: DAX Studio Server Timings for the Device query showing the RewriteAttempted event with matchFound and a single Scan event; a second capture for the SessionHour query showing attemptFailed and a SQL event._

> ✅ **Checkpoint B3:** Query 1: hit (`matchFound`, Scan event); results **105,078 / 6,659 / $1,404,549.59** for Desktop. Query 2: miss (`attemptFailed`, SQL event); 24 rows. Query 3: hit; **2025 = 167,749 (6.42%)**, **2026 = 132,251 (6.33%)** (conversions ÷ sessions per year: 10,778 ÷ 167,749 and 8,368 ÷ 132,251, computed with SQLite). Save (**Ctrl+S**) as `Meridian-L3-M01.pbip`.

## Part C: Publish, thin report, and a composite over the semantic model (≈20 min)

35. **Home → Publish** → choose **Meridian Analytics (Dev)** (the Level 2 workspace; create it if you do not have it, on your Fabric trial if possible). Every later module publishes here. Publishing works without a gateway; *refreshing* in the Service would need an on-premises data gateway for a local SQL Server and for the CSV folder. We do not refresh today. Both the report and the semantic model `Meridian-L3-M01` are published.
36. In the Service, open the semantic model's **Settings**. Under **Endorsement and discovery** select **Promoted** (or **Certified** if your tenant allows it) and tick **Make discoverable**. Note the **Build permission** concept: anyone who will create a thin report needs Build on this model (workspace Contributor and above have it; viewers need it granted on the model).
37. Thin report: in Desktop **File → New**, then **Home → Get data → Power BI semantic models**, select `Meridian-L3-M01`, **Connect**. The status bar shows *Live connection*; there is no Transform data button. Build one page: cards for `Total Revenue`, `Net Revenue`, `Sessions`, `Conversion Rate`; a bar chart of `Sessions` by `WebDevice[Device]`. **File → Save as** `Meridian-L3-M01-Thin.pbix`.
38. Now extend the model locally. In the status bar (or at the bottom of the Data pane) click **Make changes to this model**. Read the dialog: Desktop will create a **DirectQuery connection to the Power BI semantic model**. If the button is missing, the tenant setting *Allow DirectQuery connections to Power BI semantic models* is off, or you lack Build permission; see Troubleshooting. Click **Add a local model**.
39. **Home → Get data → Text/CSV** → `snippets/web_plans_2027.csv` → **Transform data**. Set `PlanYear` to Whole Number and `PlannedRevenue` to Fixed decimal number; name the query **WebPlans2027**; **Close & Apply**. This is a **local table** (Import) sitting beside the **remote tables** that still live in the published model.
40. **Model view**. Remote tables show a distinct header (a chain/link icon and the source model's name in Properties); `WebPlans2027` does not. Create `WebPlans2027[Region]` → `Stores[Region]`: Desktop proposes **One to many** from `WebPlans2027` (5 unique regions) to `Stores` (40 rows). Keep **Single** direction, from WebPlans2027 to Stores. It is a limited relationship: the plan table is local and `Stores` is remote.
41. Add two measures to the local model (they are stored in this file, not in the published model):

```dax
Plan Revenue 2027 = SUM ( WebPlans2027[PlannedRevenue] )
```

```dax
Plan vs 2026 Actual % =
    DIVIDE ( [Plan Revenue 2027] - [Total Revenue], [Total Revenue] )
```

42. Build a table visual: `WebPlans2027[Region]`, `Total Revenue`, `Plan Revenue 2027`, `Plan vs 2026 Actual %`, with a slicer on `Dates[Year]` set to **2026**. The filter flows WebPlans2027 → Stores → Sales, so `Total Revenue` shows each region's 2026 revenue next to its 2027 plan. **Save as** `Meridian-L3-M01-Composite.pbix`.
43. Chaining limits to discuss with a neighbour and record in your ADR: (a) a composite over a semantic model may itself be used as a source, but the chain is limited to **three** levels and each hop adds latency and failure points; (b) RLS defined on `Meridian-L3-M01` still applies to the remote tables, but nothing protects `WebPlans2027` except this file's own roles; (c) if the model owner renames `Stores[Region]`, this file breaks; (d) the file needs Build permission on the source for every viewer, and the Service evaluates it with the viewer's identity; (e) the plan table is a copy nobody else sees: the governed answer is to add plans to the shared model, which is Sam's point.

> **Offline alternative (no workspace):** skip steps 35–38. In `Meridian-L3-M01.pbip` import `web_plans_2027.csv` as `WebPlans2027`, create the same relationship and measures (steps 39–42) on a page named `Plans (local draft)`, and write the five chaining points from step 43 into your ADR. Note in the ADR which steps you could not perform.

> ✅ **Checkpoint C:** The thin report's `Total Revenue` card reads **$50,613,219.96** and `Sessions` **300,000**. The composite table with Year = 2026 shows **Online $5,271,057.20 · East $1,845,212.57 · West $1,671,490.67 · Central $1,136,956.07 · Mountain $832,423.69** against plans of 6,500,000 / 2,300,000 / 2,100,000 / 1,400,000 / 1,050,000 (total **$13,350,000**). Online shows **23.3%** plan growth. (2026 revenue by region computed with SQLite: `SUM(LineTotal)` of Sales joined to Stores for `OrderDate` in 2026; it reconciles to the 2026 total of $10,757,140.20 in REFERENCE_NUMBERS.)

## Part D: The architecture decision record (≈10 min)

44. Copy `snippets/adr_template.md` to `ADR-001-storage-architecture.md` next to your project folder.
45. Fill it in, one page, choosing **Import for the star + DirectQuery WebSessions with an Import aggregation table** (option C in the template). Your *Context* must quote: 169,502 sales lines, 300,000 web sessions growing ~12,000/month, the freshness each stakeholder needs (Lena: daily; Priya: hourly for web; Dana: daily), your licence, and that the model relies on calculation groups and RLS.
46. The *Options considered* table needs every cell filled. Use your measurements: Part B step 30 vs 32 SE times, Performance Analyzer durations from step 34, the 25× row reduction (300,000 → 11,858), and the fact that a pure Import of web sessions would add a 300,000-row refresh to every cycle while a pure DirectQuery would send every click on the executive page to the database.
47. *Consequences* must list at least two negatives you accept (for example: SessionID-level questions run as SQL; the Service needs a gateway for two on-premises sources; the aggregation table and detail table could disagree between refreshes) and one trigger for revisiting the decision (for example: web sessions pass 5 million rows, or Meridian adopts Fabric, when Direct Lake, option D, becomes the natural home).
48. Hand the ADR to a neighbour: they must be able to find the decision and the two reasons in under a minute.

> ✅ **Checkpoint D:** The ADR has a status, a date, a one-sentence decision, five options with every cell filled, at least two accepted negatives and one revisit trigger, and fits on one page.

## Wrap-up

- Save `Meridian-L3-M01.pbip` (Ctrl+S). Deliverables: the project folder, `Meridian-L3-M01-Thin.pbix`, `Meridian-L3-M01-Composite.pbix`, `ADR-001-storage-architecture.md`.
- What you built: a composite model (Import star + DirectQuery WebSessions) whose common web questions are answered from an 11,858-row aggregation table without touching the database, proven with DAX Studio; Dual dimensions; a shared, endorsed model with a thin report; a DirectQuery-to-semantic-model composite with a local plan table; a written decision.
- What's next: Module 2 moves the Meridian sources into a Fabric Lakehouse and rebuilds the model on Direct Lake, the option D you rejected today for reasons you can now articulate. It starts from the CSV files, not from your project, and its `Meridian-L3-M02.pbip` is a live-connected report. **Keep `Meridian-L3-M01.pbip` safe: Module 3 opens it** to add incremental refresh to the Import star.

## Stretch goals

1. **Large semantic model storage format (needs Fabric/Premium/PPU capacity).** In the Service open the semantic model's **Settings → Large semantic model storage format** and switch it **On**; then refresh (or reopen) and connect DAX Studio or Tabular Editor to the workspace's XMLA endpoint. — *Answer:* nothing in the report changes and the model is not faster: the setting changes how the model is stored and removes the 10 GB per-model ceiling (the limit becomes the capacity's memory), enables incremental refresh partitions beyond the small-model limit and is required for some XMLA write operations. The setting is one-way for the workspace default and the model can no longer be downloaded as a pbix. On a Pro-only workspace the toggle is absent.
2. **Assume referential integrity.** In Model view open the `WebSessions` → `WebDevice` relationship, tick **Assume referential integrity** (available because both tables are from the same DirectQuery source), then re-run the last query in `snippets/dax_studio_queries.dax` with Server Timings on. — *Answer:* the SQL event changes from `LEFT OUTER JOIN` to `INNER JOIN`; results are identical because every session has a device. Had some rows had a `Device` absent from `WebDevice`, they would silently disappear from totals, which is why the setting is a promise you make about the source, not an optimisation you switch on blindly.
3. **A Dual Dates table.** Run the optional section 5 of `web_sessions_sqlserver.sql` to load `dates.csv` into `dbo.Dates`, add it as a DirectQuery table named `DatesDb`, set it to **Dual**, relate `WebSessions[SessionDate]` → `DatesDb[Date]` and `WebSessions_Agg[SessionDate]` → `DatesDb[Date]`, then query Sessions by `DatesDb[Year]`. — *Answer:* a hit for the aggregation and, for a miss (add `SessionHour`), a single SQL statement that joins `WebSessions` to `Dates` inside the database, instead of Power BI shipping a list of dates to the source. In an enterprise model the date table usually comes from the warehouse for exactly this reason; the Meridian star keeps its DAX `Dates` only because Levels 1–2 built it that way.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| **Get data → ODBC** has no DirectQuery option | The built-in ODBC connector is Import-only | Use Path 1 (SQL Server) or 1b (Lakehouse SQL endpoint); or accept the Import fallback |
| Power Query: *This step results in a query that is not supported in DirectQuery mode* | A transformation does not fold against the source | Delete the step. Path 1: the SQL script already provides `SessionDate`/`SessionHour`. Path 1b: use `Date.From` / `Time.Hour` only, or add the columns in a Lakehouse SQL view |
| **Manage aggregations** is greyed out / "detail table must be DirectQuery" | `WebSessions` is Import (fallback path) or you set it to Import by mistake (one-way) | Follow the *Fallback* boxes; or rebuild the WebSessions query from the database in DirectQuery |
| Manage aggregations error on `Revenue` or `Converted` | Data types differ between aggregation and detail column | Step 16: make both Fixed decimal (SQL) or both Decimal (Lakehouse/CSV); `Converted` must be Whole Number on both sides |
| DAX Studio shows `attemptFailed` for the Device query | A relationship is missing or the wrong way round, or the Device column used is `WebSessions[Device]` instead of `WebDevice[Device]` | Check the five relationships in step 22; use the dimension's column in the visual |
| `WebSessions_Agg` cannot be set to Dual | Dual is only offered for tables that can be queried at the source; after Import it is fixed | Correct: the aggregation table should be Import. Dual is for the dimensions |
| *Potential security risk* dialog appears again on every refresh | Expected the first time a new DirectQuery source is combined with Import data | Click OK; **File → Options → Security** controls the prompt |
| **Make changes to this model** missing in the thin report | Tenant setting *Allow DirectQuery connections to Power BI semantic models* off, no Build permission, or the model is in a workspace you cannot access | Ask the Fabric admin; confirm Build; use the Offline alternative |
| Composite table shows the same `Total Revenue` on every region | Relationship direction is Stores → WebPlans2027 or inactive | Step 40: WebPlans2027 (one) → Stores (many), single direction, active |

## Answer key

All formulas and settings used in this lab, in order:

```m
// WebSessions (DirectQuery) — Path 1
let
    Source = Sql.Database("localhost\SQLEXPRESS", "Meridian"),
    WebSessions = Source{[Schema = "dbo", Item = "WebSessions"]}[Data]
in
    WebSessions
```

```m
// WebSessions_Agg — reference of WebSessions, then set to Import
let
    Source = WebSessions,
    Grouped = Table.Group(
        Source,
        {"SessionDate", "Device", "Channel"},
        {
            {"Sessions",  each Table.RowCount(_), Int64.Type},
            {"Converted", each List.Sum([Converted]), Int64.Type},
            {"Revenue",   each List.Sum([RevenueAttributed]), Currency.Type}
        }
    ),
    Typed = Table.TransformColumnTypes(Grouped, {{"SessionDate", type date}})
in
    Typed
```

```m
// WebDevice (Dual); WebChannel is identical with "Channel"
let
    Source = WebSessions,
    Column = Table.SelectColumns(Source, {"Device"}),
    Distinct = Table.Distinct(Column)
in
    Distinct
```

Storage modes: `WebSessions` DirectQuery · `WebSessions_Agg` Import (hidden) · `WebDevice`, `WebChannel` Dual · everything else Import.

Manage aggregations: SessionDate/Device/Channel → GroupBy on the same WebSessions columns; Sessions → Count table rows (WebSessions); Converted → Sum (WebSessions[Converted]); Revenue → Sum (WebSessions[RevenueAttributed]); precedence 0.

```dax
Sessions = COUNTROWS ( WebSessions )
Conversions = SUM ( WebSessions[Converted] )
Conversion Rate = DIVIDE ( [Conversions], [Sessions] )
Web Revenue Attributed = SUM ( WebSessions[RevenueAttributed] )
Revenue per Session = DIVIDE ( [Web Revenue Attributed], [Sessions] )
Plan Revenue 2027 = SUM ( WebPlans2027[PlannedRevenue] )
Plan vs 2026 Actual % =
    DIVIDE ( [Plan Revenue 2027] - [Total Revenue], [Total Revenue] )
```

```dax
-- DAX Studio: hit
EVALUATE
SUMMARIZECOLUMNS ( WebDevice[Device], "Sessions", [Sessions],
    "Conversions", [Conversions], "Revenue", [Web Revenue Attributed] )
-- DAX Studio: miss
EVALUATE
SUMMARIZECOLUMNS ( WebSessions[SessionHour], "Sessions", [Sessions] )
-- DAX Studio: hit through Dates
EVALUATE
SUMMARIZECOLUMNS ( Dates[Year], "Sessions", [Sessions],
    "Conversion Rate", [Conversion Rate] )
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Sessions 300,000; Mobile 174,078 · Desktop 105,078 · Tablet 20,844; Direct query line present; Storage Mode: Mixed |
| B1 | WebSessions_Agg 11,858 rows; WebDevice 3; WebChannel 6 |
| B2 | Matrix total 300,000 (2025: 167,749; 2026: 132,251; Organic Search 90,043); Conversion Rate 6.38%; Web Revenue Attributed $4,042,829.24; hours 12,222–12,668 |
| B3 | Device query = hit (matchFound, Scan), Desktop 105,078 / 6,659 / $1,404,549.59; Hour query = miss (attemptFailed, SQL); Year query = hit, 2025 6.42%, 2026 6.33% |
| C | Thin: Total Revenue $50,613,219.96, Sessions 300,000; composite 2026: Online $5,271,057.20 · East $1,845,212.57 · West $1,671,490.67 · Central $1,136,956.07 · Mountain $832,423.69; plan total $13,350,000 |
| D | One-page ADR: decision, 5 options filled, ≥2 negatives, 1 revisit trigger |
