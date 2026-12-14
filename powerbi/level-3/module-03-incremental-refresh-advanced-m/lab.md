# Lab 03: Incremental refresh on Sales and a paging M function

**Course:** Power BI · Level 3 · Module 03
**Time:** 90 minutes (Parts A, B, D and E for everyone; Parts C and F need a capacity or are dry-runs)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "The nightly refresh reloads five years of Sales that have not changed, and we are about to get ten times the volume. Make refresh load only what moved, let me see and control the partitions, and give me a refresh script I can run from the pipeline. While you are in Power Query, build the store-events API load properly so it does not break in the service."
**You will build:** a `Sales` table sourced from `meridian.db` over ODBC with a folding `RangeStart`/`RangeEnd` filter and an incremental refresh policy (archive 5 years, refresh 1 month, detect data changes on `ShipDate`); a published model whose partitions you inspect and bootstrap over XMLA; `fnGetPages`, a `List.Generate` paging function with schema-drift handling, first over local JSON files and then in its `Web.Contents` form; a recursive M function; and a PowerShell enhanced-refresh script.
**Start from:** `Meridian-L3-M01.pbip`, the Module 1 composite model (Import star + `WebSessions`, `WebSessions_Agg`, `WebDevice`, `WebChannel`); Module 2's `Meridian-L3-M02.pbip` is a live connection with no Power Query and is **not** used here (or see *Rejoining* below)
**Save as:** `Meridian-L3-M03.pbip`

## Before you start

- Files needed (all under `shared-data/data/` unless stated):
  - `database/meridian.db` (SQLite; table `Sales`, 169,502 rows)
  - `powerbi/level-3/module-03-incremental-refresh-advanced-m/snippets/api_sim/page_1.json` … `page_5.json` (the simulated API)
  - `snippets/*.m`, `snippets/*.json`, `snippets/PartF_EnhancedRefresh.ps1` (copy from these rather than retyping long code)
- Software: Power BI Desktop (latest monthly release); the **64-bit SQLite3 ODBC driver** (same bitness as Desktop) for Part A; for Part B's service refresh an **on-premises data gateway** on your machine with the same driver installed; **Tabular Editor 2** (free) and optionally **SQL Server Management Studio** for Parts B–C; **PowerShell** with `MicrosoftPowerBIMgmt` for Part F.
- Workspace: a Fabric trial or Premium/PPU workspace gives you the XMLA endpoint (Parts B–C, F). A Pro workspace runs incremental refresh but hides the partitions; the lab says what to do at each point.
- Concepts from the lecture this lab exercises, in order: the six steps of incremental refresh and the policy dialog ("Incremental refresh in six steps", "The policy dialog, line by line"), partitions and the bootstrap problem ("How partitions are created and managed", "Folding, sources that qualify, and the bootstrap problem", "Partition management over XMLA with TMSL"), detect data changes ("Detect data changes: what the service actually runs"), the hybrid-table checkbox ("Import partitions vs the real-time DirectQuery partition"), recursion with `@`, typed generics, schema drift, `Web.Contents` options and `List.Generate` (the five `code` slides from "Recursion: the @ operator" to "Paging a JSON API with List.Generate"), enhanced refresh ("Enhanced refresh: one REST call, specific partitions").

### Rejoining if you don't have the previous file

You need an Import model with a `Sales` table (`OrderDate`, `ShipDate`), `Dates` marked as a date table and `Total Revenue` in `_Measures`. Module 1's web tables are not required for this lab. If you do not have `Meridian-L3-M01.pbip`:

1. Follow `powerbi/level-3/starter/README.md` (30 minutes) and save the result as `Meridian-L3-M01.pbip`; or open `Meridian-L2-Capstone.pbip` and **File → Save as** that name. (A Level 2 `Meridian-L2-M02.pbix` or later also works: it already holds `RangeStart`/`RangeEnd` and the `FilterRange` step on the CSV source.)
2. Confirm a card with `Total Revenue` reads **$50,613,219.96**. You can start Part A; step 1a creates the two parameters.

---

## Part A: Sales from meridian.db with a folding filter and the policy (≈25 min)

Incremental refresh runs your `Sales` query once per partition with `RangeStart`/`RangeEnd` set to that partition's boundaries. For that to help, the filter must **fold** into a `WHERE` clause at the source. The CSV folder cannot do that, so you repoint `Sales` to the SQLite database over ODBC and keep the query name, column names and types unchanged so that relationships and measures survive.

1. Open `Meridian-L3-M01.pbip`. **File → Save as**, type **Power BI project files (*.pbip)**, name `Meridian-L3-M03`, so Module 1's project stays untouched. **Home → Transform data**.
   - **1a. The two parameters.** In the Queries pane look for `RangeStart` and `RangeEnd` (parameter icon, type **Date/Time**). The Level 3 starter and Module 1 do not have them, so create them: **Home → Manage Parameters → New Parameter**: Name `RangeStart`, **Required** ticked, Type **Date/Time**, Current Value `1/1/2022 12:00:00 AM`; click **New** and add `RangeEnd`, Date/Time, `12/31/2026 12:00:00 AM`. **OK**. The names, the type and the capital letters must be exact: the Incremental refresh dialog looks for them.
2. Select **Sales** and open **Home → Advanced Editor**. Note the current structure (a single CSV, a folder combine, or, if you rejoined from a Level 2 file, a `FilterRange` step already). Select all the text and replace it with the following (`snippets/PartA_Sales_ODBC.m`), changing the path to your own copy of `meridian.db`:

    ```m
    let
        Source = Odbc.DataSource(
            "Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db",
            [HierarchicalNavigation = true]),
        Navigation = Source{[Name = "Sales", Kind = "Table"]}[Data],
        FilterRange = Table.SelectRows(Navigation,
            each [OrderDate] >= DateTime.ToText(RangeStart, "yyyy-MM-dd")
             and [OrderDate] <  DateTime.ToText(RangeEnd,   "yyyy-MM-dd")),
        ChangedType = Table.TransformColumnTypes(FilterRange, {
            {"OrderDate", type date}, {"ShipDate", type datetime},
            {"ProductID", Int64.Type}, {"Quantity", Int64.Type},
            {"UnitPrice", type number}, {"Discount", type number},
            {"LineTotal", Currency.Type}, {"LineCost", Currency.Type}})
    in
        ChangedType
    ```

    **Done**. If a credentials prompt appears, choose **Default or Custom** with both boxes empty and **Connect**. If the `Navigation` step errors, delete it, click the table icon in the `Source` preview next to **Sales** and let the Navigator generate its own step; rename it `Navigation`.
3. Read the filter before moving on. SQLite stores dates as ISO text (`2026-10-31`), so the query compares text with text: `DateTime.ToText(RangeStart, "yyyy-MM-dd")` turns the Date/Time parameter into `"2022-01-01"`, and ISO text sorts in date order. The interval is **half-open**: `>=` at the start, `<` at the end, so no row can fall into two partitions. If your source had a real date/datetime column you would write `[OrderDate] >= RangeStart and [OrderDate] < RangeEnd` (datetime column) or wrap the parameters in `DateTime.Date(...)` (date column); the parameters themselves must stay Date/Time because the policy dialog insists on it.
4. Click the **FilterRange** step. Hover its **folding indicator** (the small icon left of the step name): it should report that the step folds. Right-click **FilterRange → View Native Query**. You should read a SQL statement ending in something like `where "OrderDate" >= '2022-01-01' and "OrderDate" < '2026-12-31'`. This is the proof Sam needs: the database does the filtering.

    > 📷 _Screenshot: the Native Query dialog showing a SELECT from "Sales" with the WHERE clause on "OrderDate" containing both parameter values as literals._

5. Click **ChangedType**. View Native Query is probably greyed out here: the SQLite driver does not translate type casts. That is acceptable. Folding only has to reach the filter; from this step on the engine processes **only the rows the partition's WHERE clause returned**, not the whole table. Had you placed the type change *before* the filter, the filter would not fold and every partition would download all 169,502 rows.
6. Prove the filter works: select **RangeStart**, set **Current Value** to `1/1/2025 12:00:00 AM`; select **RangeEnd**, set `1/1/2026 12:00:00 AM`; select **Sales**. The status bar reads **39,694** rows (2025 lines). Restore `1/1/2022` and `12/31/2026` and confirm **169,502**.
7. If your model still has the folder-combine helper queries (`Sample File`, `Parameter1`, `Transform Sample File`, `Transform File`), they are no longer referenced; delete them. Keep any Level 2 functions (`fnCleanText`, `fnParseDate`, `fnNormalizeSales`) if present, and leave Module 1's `WebSessions`, `WebSessions_Agg`, `WebDevice` and `WebChannel` queries alone.
8. **Home → Close & Apply**. The model reloads Sales from the database. Check `Total Revenue` on a card: **$50,613,219.96**. The inactive `ShipDate → Dates[Date]` relationship from Level 2 still works; Date and Date/Time share one underlying type.
9. In **Report view**, in the **Data** pane, right-click **Sales → Incremental refresh**. The dialog *Incremental refresh and real-time data* opens. Switch **Incrementally refresh this table** on.
10. Set **Archive data starting** `5` **Years** before refresh date, and **Incrementally refresh data starting** `1` **Months** before refresh date. Read the explanation text the dialog generates under the settings: it describes the windows relative to the date of each refresh. On 19 November 2026 the archive window starts 1 November 2021 and the refresh window is November 2026.
11. Under optional settings: leave **Get the latest data in real time with DirectQuery** unticked (it needs Premium, PPU or Fabric capacity and would add a DirectQuery partition after the refresh window; if your workspace is on a capacity you may try it in a stretch goal). Leave **Only refresh complete month** unticked: Meridian wants today's sales tonight.
12. Tick **Detect data changes** and choose **ShipDate**. The list offers only Date/Time columns, which is why step 2 typed `ShipDate` as `datetime`. Before reloading a partition the service will ask the database for `MAX(ShipDate)` inside that partition's OrderDate range and skip the partition if the value has not moved. The ideal column is a `LastModified` timestamp that you never otherwise analyse; Sales has none, so `ShipDate` is the stand-in: a late shipment of an October order moves October's maximum and triggers a reload. It is a compromise and you should say so in the model's documentation.
13. **Apply**. Nothing visible changes in Desktop: the policy is metadata that only the service acts on; Desktop keeps the full table. Hover **Sales** in the Data pane: the table now carries the incremental refresh icon. **File → Save** (`Meridian-L3-M03.pbip`).

> ✅ **Checkpoint A:** `FilterRange` folds (View Native Query shows a `WHERE` on `"OrderDate"` with both literals); the 2025 window gives **39,694** rows and the full window **169,502**; `Total Revenue` = **$50,613,219.96**; the Incremental refresh dialog shows 5 Years / 1 Months with Detect data changes on `ShipDate`.

**If you cannot install the ODBC driver:** keep `Sales` on the CSV source, add the policy anyway (steps 9–13) and read the yellow warning the dialog shows: *Unable to confirm if the M query can be folded*. The service will still create partitions, but every partition will read the whole folder and filter locally, so refresh gets slower, not faster. Continue with Part B to see the UI; your partition row counts will still match.

## Part B: Publish, first refresh, inspect the partitions (≈15 min)

14. **Home → Publish**. Choose **Meridian Analytics (Dev)**. When the dialog finishes, open the workspace in the browser. (If your Module 1 `WebSessions` table is DirectQuery on a local SQL Server, the service will also want a gateway connection for it; map it in step 15 or, for this lab only, switch that table to the Import fallback.)
15. The service must reach `meridian.db` on your machine, so it needs a gateway. Install the **on-premises data gateway** on your laptop (standard mode; personal mode also refreshes ODBC sources if you prefer the lighter install) and install the same 64-bit SQLite ODBC driver on it. In the service, open the semantic model's **Settings → Gateway and cloud connections**, map the ODBC data source to your gateway (create the connection with **Authentication method = Anonymous** or **Basic** with blank values, matching what Desktop used), and **Apply**. If the gateway is impossible in your classroom, skip to step 18 and use the Pro route in step 19; your Desktop checkpoints still hold.
16. On the semantic model, click **Refresh now**. This is the **first refresh**: the service applies the policy, creates the partitions, and loads every one of them, so it takes about as long as a full load. Open **Settings → Refresh → Refresh history** when it finishes and note the duration.
17. Click **Refresh now** a second time and compare durations in the refresh history. The second refresh touches only the November 2026 partition and, because detect data changes compares `MAX(ShipDate)`, may do almost nothing. This is the number Sam cares about.
18. **Capacity route (Fabric / Premium / PPU):** in the workspace, **Workspace settings → License info** (or **Premium**) shows the **Workspace connection** string `powerbi://api.powerbi.com/v1.0/myorg/<workspace>`; copy it. Make sure the capacity's **XMLA endpoint** is **Read Write** (capacity settings; a Fabric trial allows it). Open **Tabular Editor 2 → File → Open → From DB**, paste the connection string as **Server**, choose the Azure AD / Microsoft Entra sign-in, and pick the database **Meridian-L3-M03**. In the TOM Explorer expand **Tables → Sales → Partitions**. You should see the partitions the policy created, named after their periods in Power BI's **Year / YearQn / YearQnMM** scheme: year partitions for the complete archived years (`2022`), quarter partitions for the complete quarters of the current year (`2026Q1`), and month partitions named quarter-plus-month for the rest (`2026Q410` is October 2026). With a first refresh in November 2026 expect: an empty `2021` year partition (the archive window starts in November 2021), **`2022`, `2023`, `2024`, `2025`**, **`2026Q1`, `2026Q2`, `2026Q3`**, **`2026Q410`** (October) and **`2026Q411`** (November, the refresh partition). **The exact set depends on the day you refresh**: a refresh in January 2027 would show `2026` as one year partition and `2027Q101` as the refresh partition. Write the exact partition names down; Part C, Part F, Module 7's refresh script and the capstone all need them.

    > 📷 _Screenshot: Tabular Editor 2 TOM Explorer with Sales → Partitions expanded, showing one partition per period and the policy icon on the table._

19. **Pro route:** the XMLA endpoint is not available, so the partitions cannot be listed. You can still prove the data landed in full: in the published report (or in Desktop) build a matrix with `Dates[Year]` on rows and a measure `Sales Lines = COUNTROWS ( Sales )`. Read it against Checkpoint B. The refresh history confirms incremental refresh is active by the drop in duration between the first and second refresh.
20. Whichever route you took, verify the row counts per period from the published model. On a capacity you can run this DAX query in **DAX Studio** connected to the same XMLA endpoint, or in Desktop's **DAX query view**:

    ```dax
    EVALUATE
    SUMMARIZECOLUMNS (
        Dates[Year],
        "Lines", COUNTROWS ( Sales ),
        "Revenue", [Total Revenue]
    )
    ORDER BY Dates[Year]
    ```

> ✅ **Checkpoint B:** lines per year (one year partition each for 2022–2025, and the 2026 quarters and months together): **2022 = 27,933**, **2023 = 31,924**, **2024 = 35,749**, **2025 = 39,694**, **2026 = 34,202**; total **169,502**. Within 2026 (November 2026 refresh): `2026Q1` = **7,078**, `2026Q2` = **11,385**, `2026Q3` = **12,538**, `2026Q410` = **3,201**, `2026Q411` = **0** (the data ends 31 October 2026). The second service refresh is markedly shorter than the first.

## Part C: The bootstrap technique over XMLA (≈10 min; capacity required, otherwise read and predict)

A five-year first load of a large table can exceed the refresh timeout. The remedy: create the partitions **without data** by applying the refresh policy over XMLA, then load partitions one at a time. You practise it on a second copy so your Part B model stays intact.

21. In Desktop, **File → Save as** `Meridian-L3-M03-Bootstrap.pbip` and **Home → Publish** it to the same workspace. **Do not** click Refresh now in the service. The published model holds whatever Desktop had loaded, as a single partition.
22. In **Tabular Editor 2**, **File → Open → From DB**, same server, database **Meridian-L3-M03-Bootstrap**. Right-click **Sales → Apply Refresh Policy**. (Equivalent C# in the **Advanced Scripting** tab, `snippets/PartC_ApplyRefreshPolicy.cs.txt`: `Model.Tables["Sales"].ApplyRefreshPolicy();`.) Press **Ctrl+S** to save the change to the service. Expand **Partitions**: the single partition has been replaced by the policy's period partitions, all **empty**. Note the exact name of the 2022 partition (expect `2022`).
23. Load only 2022. **Option 1, SSMS:** connect Object Explorer to the workspace connection string (Analysis Services, Microsoft Entra authentication), right-click the database → **New Query → XMLA**, paste the TMSL (`snippets/PartC_RefreshPartition2022.json`), replace the partition name if yours differs, **Execute**:

    ```json
    {
      "refresh": {
        "type": "full",
        "applyRefreshPolicy": false,
        "objects": [
          { "database": "Meridian-L3-M03-Bootstrap", "table": "Sales", "partition": "2022" }
        ]
      }
    }
    ```

    **Option 2, Tabular Editor 2:** in the Advanced Scripting tab run `Model.Tables["Sales"].Partitions["2022"].RequestRefresh(RefreshType.Full);` and **Ctrl+S**; the refresh executes on save.
24. `applyRefreshPolicy: false` matters: with `true`, the service would re-apply the policy first and start loading the refresh window as well. The companion snippet `PartC_RefreshWithEffectiveDate.json` shows the other use of the flag: `"applyRefreshPolicy": true` with `"effectiveDate": "2026-11-19"` makes the service compute the windows as if today were that date, which is how you build or rebuild history in a controlled way.
25. Verify with the DAX query from step 20 against the bootstrap model: only **2022** has rows. Then, if time allows, refresh `2023` the same way, and finally run a normal **Refresh now** in the service: the policy loads the remaining partitions. Delete the bootstrap model from the workspace when you are done.

> ✅ **Checkpoint C:** after Apply Refresh Policy every partition is empty and `COUNTROWS ( Sales )` = **0**; after the 2022-only refresh it reads **27,933**, and the 2022 row of the step-20 query shows **$8,207,620.96**; every other year is blank. Students without a capacity: predict these three numbers from REFERENCE_NUMBERS and check them against the answer key.

## Part D: fnGetPages — paging a JSON API with List.Generate (≈20 min)

Priya's team exposes store events (clinics, demo days, trail cleanups) through a paged JSON API: `GET /events?page=n` returns a record with `page`, `total_pages`, `next` and a `data` array of about 20 events. Many classrooms block external APIs, so you build and test the function against five local files that have exactly that shape, then write the `Web.Contents` version side by side. The files contain deliberate **schema drift**: `page_4.json` has no `Attendees` field and `page_5.json` adds a `Sponsor` field.

26. Open `snippets/api_sim/page_1.json` in a text editor and read the shape: `{"page": 1, "page_size": 20, "total_pages": 5, "next": "events?page=2", "data": [ { "EventID": "EV-1001", "StoreID": "S0xx", ... } ] }`. Open `page_4.json` and `page_5.json` and find the drift.
27. **Home → Transform data → Home → New Source → Blank Query**. Rename it `fnGetPages`. **Home → Advanced Editor**, paste (`snippets/PartD_fnGetPages_local.m`):

    ```m
    let
        fnGetPages = (folder as text) as table =>
            let
                fnGetPage = (n as number) as nullable record =>
                    try Json.Document(File.Contents(folder & "page_" & Text.From(n) & ".json"))
                    otherwise null,
                schema = {"EventID", "StoreID", "StoreName", "EventDate", "EventType", "Attendees", "Cost"},
                pages = List.Generate(
                    () => [n = 1, body = fnGetPage(1)],
                    each [body] <> null and List.Count([body][data]) > 0,
                    each [n = [n] + 1, body = fnGetPage([n] + 1)],
                    each Table.SelectColumns(Table.FromRecords([body][data]), schema, MissingField.UseNull)),
                combined = Table.Combine(pages),
                typed = Table.TransformColumnTypes(combined, {
                    {"EventID", type text}, {"StoreID", type text}, {"StoreName", type text},
                    {"EventDate", type date}, {"EventType", type text},
                    {"Attendees", Int64.Type}, {"Cost", Currency.Type}})
            in
                typed
    in
        fnGetPages
    ```

    **Done**. The query shows the function's parameter form.
28. Read it with the lecture's four-part description of `List.Generate`. **Initial state:** a record with the page number and page 1's parsed body. **Continue while:** the body exists and its `data` array is not empty. **Next state:** page number plus one and the next body; `fnGetPage` wraps the read in `try ... otherwise null`, so the missing `page_6.json` ends the loop instead of raising an error. **Selector:** turn the page's records into a table and immediately select the fixed `schema` with `MissingField.UseNull`, so page 4 gains a null `Attendees` column and page 5 loses `Sponsor` before anything is combined. `Table.Combine` unions the five tables and the types are set once, at the end, because combining tables of different column types yields type `any`. Note the type annotations: `folder as text`, `n as number`, `as nullable record`, `as table`.
29. Create the table. **New Source → Blank Query**, rename `StoreEvents`, Advanced Editor (`snippets/PartD_StoreEvents.m`), with your own path and a trailing backslash:

    ```m
    let
        Source = fnGetPages("C:\Users\<you>\Documents\bi-courses\powerbi\level-3\module-03-incremental-refresh-advanced-m\snippets\api_sim\")
    in
        Source
    ```

    If a privacy prompt appears, choose **Ignore Privacy Levels checks for this file** for the lab only, or set the folder's privacy level to **Organizational** under **Data source settings**. The preview shows **100** rows and **7** columns. Scroll to rows from page 4: `Attendees` is `null`. There is no `Sponsor` column.
30. Now the real-API version, for reading. **New Source → Blank Query**, rename `fnGetPagesWeb`, untick **Enable load** on the StoreEvents query's right-click menu first and keep it unticked for this one too, paste (`snippets/PartD_fnGetPages_web.m`):

    ```m
    let
        fnGetPagesWeb = () as table =>
            let
                fnGetPage = (n as number) as nullable record =>
                    try Json.Document(Web.Contents(
                            "https://api.example.com",
                            [ RelativePath = "events",
                              Query = [ page = Text.From(n), page_size = "20" ],
                              Headers = [ Accept = "application/json" ] ]))
                    otherwise null,
                schema = {"EventID", "StoreID", "StoreName", "EventDate", "EventType", "Attendees", "Cost"},
                pages = List.Generate(
                    () => [n = 1, body = fnGetPage(1)],
                    each [body] <> null and List.Count([body][data]) > 0,
                    each [n = [n] + 1, body = fnGetPage([n] + 1)],
                    each Table.SelectColumns(Table.FromRecords([body][data]), schema, MissingField.UseNull)),
                combined = Table.Combine(pages),
                typed = Table.TransformColumnTypes(combined, {
                    {"EventID", type text}, {"StoreID", type text}, {"StoreName", type text},
                    {"EventDate", type date}, {"EventType", type text},
                    {"Attendees", Int64.Type}, {"Cost", Currency.Type}})
            in
                typed
    in
        fnGetPagesWeb
    ```

    Do not invoke it: `api.example.com` is a reserved example domain and returns nothing useful. Compare it with `fnGetPages`: **only `fnGetPage` differs**. `File.Contents(folder & ...)` became `Web.Contents(baseUrl, [RelativePath, Query, Headers])`.
31. The version that **breaks scheduled refresh** is the one most people write first (`snippets/PartD_StoreEvents.m`, bottom):

    ```m
    Json.Document(Web.Contents("https://api.example.com/events?page=" & Text.From(n)))
    ```

    The request the API receives is identical, but the service resolves data sources **statically** before refresh. A first argument that depends on `n` cannot be resolved, so the published model reports a dynamic data source and refresh is disabled. With `RelativePath` and `Query`, the service registers one static source, `https://api.example.com`, and refresh works. Re-enable **Enable load** on `StoreEvents` (leave both functions as function queries; they never load).
32. **Home → Close & Apply**. In Report view, drop a table visual with `StoreEvents[EventType]` and a count of `EventID`, then a card with the sum of `Attendees` and a card with the sum of `Cost`.

> ✅ **Checkpoint D:** `StoreEvents` has **100** rows and 7 columns; **20** rows have a null `Attendees` (all from page 4); SUM of `Attendees` = **5,431**; SUM of `Cost` = **$147,455.11**; the most frequent `EventType` is **Trail Cleanup** with **20** events. (Computed with Python over the five JSON files; method: sum of the fields, count by `EventType`.)

## Part E: A recursive function, to read `@` (≈5 min)

33. **Transform data → New Source → Blank Query**, rename `Recursion_Demo`, untick **Enable load**, paste (`snippets/PartE_Recursion.m`):

    ```m
    let
        fnFactorial = (n as number) as number =>
            if n <= 1 then 1 else n * @fnFactorial(n - 1),

        fnMonthStarts = (start as date, finish as date) as list =>
            if start > finish then {}
            else {start} & @fnMonthStarts(Date.AddMonths(start, 1), finish),

        Result = [
            Fact5       = fnFactorial(5),
            Months2026  = fnMonthStarts(#date(2026, 1, 1), #date(2026, 10, 1)),
            MonthCount  = List.Count(Months2026),
            Months_Gen  = List.Generate(() => #date(2026, 1, 1), each _ <= #date(2026, 10, 1),
                                        each Date.AddMonths(_, 1))
        ]
    in
        Result
    ```

34. Click the record's values in the preview. `Fact5` = `120`. `Months2026` is a list of ten month-start dates and `MonthCount` = `10`. `Months_Gen` is the same list built with `List.Generate`. Now delete one `@` and press Done: the error *The name 'fnFactorial' wasn't recognized* appears, because inside a `let`, a name is not in scope within its own definition; `@` reaches into the enclosing scope. Put the `@` back. Rule for production code: recursion for small, naturally recursive problems and for reading generated code; `List.Generate` for anything that might run hundreds of times.

> ✅ **Checkpoint E:** `Fact5` = **120**, `MonthCount` = **10**, and `Months_Gen` lists the same ten dates from 2026-01-01 to 2026-10-01.

## Part F: Enhanced refresh from PowerShell (≈10 min; dry run without an app registration)

35. Open `snippets/PartF_EnhancedRefresh.ps1` in VS Code or the PowerShell ISE. Read the body first:

    ```powershell
    $body = @{
        type           = "full"            # full | dataOnly | calculate | clearValues | automatic
        commitMode     = "transactional"   # transactional (all or nothing) | partialBatch
        maxParallelism = 2
        retryCount     = 2
        objects        = @($Partitions | ForEach-Object { @{ table = "Sales"; partition = $_ } })
    } | ConvertTo-Json -Depth 5
    $url = "groups/$WorkspaceId/datasets/$DatasetId/refreshes"
    Invoke-PowerBIRestMethod -Url $url -Method Post -Body $body
    ```

    A `POST` to `refreshes` **with a JSON body** is the enhanced refresh API: it lets you name tables and partitions, set parallelism, choose transactional or batch commits, and ask the service to retry. Without a body the same call is a plain "Refresh now". Microsoft documents enhanced refresh as a capacity (Premium/PPU/Fabric) feature; in a Pro workspace use the plain call.
36. Replace `$Partitions` with two real partition names you copied in step 18 (for a November 2026 refresh, for example `"2026Q3", "2026Q410"`; the sample names in the script follow the same scheme), and fill `$WorkspaceId` and `$DatasetId` from the browser URL (`/groups/<workspace>/datasets/<model>/`). Leave `$DryRun = $true` and run the script: it prints the full request URL and JSON body without signing in. Check the body: two `objects`, each with `table` and `partition`.
37. **If you have a capacity and permission to sign in:** install the module once (`Install-Module MicrosoftPowerBIMgmt -Scope CurrentUser`), set `$DryRun = $false`, run. `Connect-PowerBIServiceAccount` opens a browser sign-in; the script posts the refresh, reads the newest refresh's `requestId`, polls `GET .../refreshes/<requestId>` every 15 seconds while the status is `Unknown` or `InProgress`, then prints a per-partition table. Compare with **Refresh history** in the service: the entry's type is *Via Enhanced API*. For an unattended pipeline you would use `-ServicePrincipal` with an Entra app registration, which Module 7 covers.
38. Read the polling loop once more and relate it to the orchestration slide: a `202 Accepted` only means the request was queued; `Completed` or `Failed` comes from polling. In a Fabric data pipeline the **Semantic model refresh** activity does the same thing for you after the warehouse load, and the model's **Settings → Refresh → failure notifications** nominate Sam as a contact.

> ✅ **Checkpoint F:** the dry run prints `POST https://api.powerbi.com/v1.0/myorg/groups/<ws>/datasets/<ds>/refreshes` and a JSON body with `"commitMode": "transactional"`, `"retryCount": 2` and two `objects` entries for table `Sales`. If you ran it live, the status ends at `Completed` and each listed partition shows `Completed`.

## Wrap-up

- **File → Save** `Meridian-L3-M03.pbip`. Confirm in the Queries pane: `Sales` sourced from `Odbc.DataSource` with the `FilterRange` step and the incremental refresh icon in the Data pane; `fnGetPages` and `fnGetPagesWeb` as function queries; `StoreEvents` loaded with 100 rows; `Recursion_Demo` load-disabled; `RangeStart`/`RangeEnd` present. `Total Revenue` = **$50,613,219.96**.
- What you built: a Sales table whose date filter folds to the database, an incremental refresh policy of 5 years archive / 1 month refresh with detect data changes on `ShipDate`, a published model whose partitions you listed and bootstrapped over XMLA, a `List.Generate` paging function that tolerates schema drift and is written so the service can refresh it, a recursive function you can read, and a dry-run enhanced refresh script.
- What's next: Module 4 opens `Meridian-L3-M03.pbip` and builds Lena's and Tomás's advanced DAX pack (cohorts, ABC, basket analysis, currency conversion, parent-child) on this model. It expects `Sales`, `Dates` (marked as a date table), `Customers`, `Products`, `Stores` and `Employees` to be present and loads `exchange_rates.csv` itself.

## Stretch goals

1. **Hybrid table (capacity only).** In the policy dialog tick **Get the latest data in real time with DirectQuery**, publish to a capacity workspace and refresh. Inspect the partitions in Tabular Editor 2 and run the step-20 query. — *Answer:* one additional partition appears after the November 2026 one, with **Mode = DirectQuery**; it covers dates from the end of the refresh window onward and queries `meridian.db` live through the gateway. The row counts are unchanged (no Sales rows after 31 October 2026), but every visual now sends a query for the DirectQuery period, which you can watch in **Performance analyzer**. Switch it off again before saving `Meridian-L3-M03.pbip` unless your whole class is on a capacity.
2. **Make the detect-data-changes column honest.** Add a load-disabled query `Sales_MaxShip` that computes the maximum `ShipDate` per `OrderDate` month from the database, and find the month whose maximum ShipDate falls outside the month. — *Answer:* `Table.Group(Navigation, {"Month"}, {{"MaxShip", each List.Max([ShipDate])}})` after adding `Month = Text.Start([OrderDate], 7)`; October 2026 shows `2026-11-07`, because **143** October orders shipped in November (REFERENCE_NUMBERS: $34,992.01 of October revenue by ShipDate lands in November). This is exactly the case where `MAX(ShipDate)` moves after the month closes and detect data changes correctly reloads the October partition.
3. **Stop at `total_pages` instead of an empty page.** Rewrite the `List.Generate` condition in `fnGetPages` to use the `total_pages` field from the first body so that the function never requests a page that does not exist. — *Answer:* keep `total = fnGetPage(1)[total_pages]` as a step before `pages` and change the condition to `each [n] <= total`; the next-state function then needs no `try`. Result is still **100** rows. Prefer this form whenever the API reports its page count: one fewer request and no dependence on a 404 to end the loop.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| *ODBC: ERROR [IM002] Data source name not found* or no SQLite driver in the ODBC list | Driver not installed, or 32-bit driver with 64-bit Desktop | Install the 64-bit SQLite3 ODBC driver; restart Desktop; check `Driver={SQLite3 ODBC Driver}` spelling |
| View Native Query greyed out on `FilterRange` | A step that does not fold (type change, index) sits before the filter, or the filter compares text with Date/Time | Move `FilterRange` directly after `Navigation`; use `DateTime.ToText(RangeStart, "yyyy-MM-dd")` on the parameters |
| *We cannot apply operator >= to types Text and DateTime* | Comparing the text `OrderDate` with the raw parameter | Convert the parameters to ISO text as in step 2, or change the column type first (loses folding on this driver) |
| `ShipDate` missing from the Detect data changes list | Column is Date or Text, not Date/Time | Type it `type datetime` in `ChangedType` and Close & Apply again |
| Service refresh fails: *Unable to connect to the data source* / gateway not found | ODBC to a local file needs a gateway with the same driver | Install the gateway on your machine, add the driver, map the data source in the model's **Gateway and cloud connections** |
| Tabular Editor cannot connect: *XMLA endpoint is read-only* or workspace not listed | Pro workspace, or capacity XMLA setting is Read | Use a Fabric/Premium/PPU workspace with XMLA endpoint = **Read Write**; on Pro follow the step-19 route |
| `StoreEvents` shows an error: *The field 'Attendees' of the record wasn't found* | `Table.FromRecords` called on records of mixed shape, or `MissingField.UseNull` omitted | Use the function exactly as in step 27; the schema selection with `MissingField.UseNull` happens inside the selector |
| Published model says *This dataset includes a dynamic data source* and refresh is disabled | A `Web.Contents` whose first argument is concatenated | Move the varying parts to `RelativePath` and `Query` (step 30) |

## Answer key

All M, TMSL, DAX and PowerShell used in this lab, in order:

```m
// Part A — Sales (Advanced Editor); path is yours
let
    Source = Odbc.DataSource(
        "Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db",
        [HierarchicalNavigation = true]),
    Navigation = Source{[Name = "Sales", Kind = "Table"]}[Data],
    FilterRange = Table.SelectRows(Navigation,
        each [OrderDate] >= DateTime.ToText(RangeStart, "yyyy-MM-dd")
         and [OrderDate] <  DateTime.ToText(RangeEnd,   "yyyy-MM-dd")),
    ChangedType = Table.TransformColumnTypes(FilterRange, {
        {"OrderDate", type date}, {"ShipDate", type datetime},
        {"ProductID", Int64.Type}, {"Quantity", Int64.Type},
        {"UnitPrice", type number}, {"Discount", type number},
        {"LineTotal", Currency.Type}, {"LineCost", Currency.Type}})
in
    ChangedType

// Part A — policy (dialog, not code): archive 5 Years, refresh 1 Months, Detect data changes = ShipDate,
// real-time DirectQuery off, only complete month off.
```

```dax
// Part B — per-year verification (DAX query view / DAX Studio)
EVALUATE
SUMMARIZECOLUMNS (
    Dates[Year],
    "Lines", COUNTROWS ( Sales ),
    "Revenue", [Total Revenue]
)
ORDER BY Dates[Year]

// Part B — Pro route measure
Sales Lines = COUNTROWS ( Sales )
```

```json
// Part C — TMSL: load the 2022 partition only (SSMS → New Query → XMLA)
{ "refresh": { "type": "full", "applyRefreshPolicy": false,
  "objects": [ { "database": "Meridian-L3-M03-Bootstrap", "table": "Sales", "partition": "2022" } ] } }

// Part C — TMSL: re-apply the policy as of a given date, whole table
{ "refresh": { "type": "full", "applyRefreshPolicy": true, "effectiveDate": "2026-11-19",
  "objects": [ { "database": "Meridian-L3-M03-Bootstrap", "table": "Sales" } ] } }
```

```csharp
// Part C — Tabular Editor 2 Advanced Scripting equivalents (Ctrl+S to execute)
Model.Tables["Sales"].ApplyRefreshPolicy();
Model.Tables["Sales"].Partitions["2022"].RequestRefresh(RefreshType.Full);
```

```m
// Part D — fnGetPages (local simulation): see snippets/PartD_fnGetPages_local.m, reproduced in step 27
// Part D — StoreEvents
let
    Source = fnGetPages("C:\Users\<you>\Documents\bi-courses\powerbi\level-3\module-03-incremental-refresh-advanced-m\snippets\api_sim\")
in
    Source
// Part D — fnGetPagesWeb: identical except
fnGetPage = (n as number) as nullable record =>
    try Json.Document(Web.Contents("https://api.example.com",
        [ RelativePath = "events", Query = [ page = Text.From(n), page_size = "20" ],
          Headers = [ Accept = "application/json" ] ]))
    otherwise null
// Part D — the refresh-breaking form, for contrast only
Json.Document(Web.Contents("https://api.example.com/events?page=" & Text.From(n)))

// Part E — Recursion_Demo: see snippets/PartE_Recursion.m, reproduced in step 33
```

```powershell
# Part F — see snippets/PartF_EnhancedRefresh.ps1; the request
$url = "groups/$WorkspaceId/datasets/$DatasetId/refreshes"
Invoke-PowerBIRestMethod -Url $url -Method Post -Body $body
# poll
$status = Invoke-PowerBIRestMethod -Url "$url/$requestId" -Method Get | ConvertFrom-Json
```

Checkpoint values (per-year and per-month line counts from `REFERENCE_NUMBERS.md` and `meridian.db`; Part D values computed with Python over `snippets/api_sim/*.json`):

| Checkpoint | Expected |
|---|---|
| A | `FilterRange` folds; 2025 window = 39,694 rows; full window = 169,502; Total Revenue $50,613,219.96; policy 5 Years / 1 Months, Detect data changes = ShipDate |
| B | Lines: 2022 = 27,933 · 2023 = 31,924 · 2024 = 35,749 · 2025 = 39,694 · 2026 = 34,202 (2026Q1 7,078 · 2026Q2 11,385 · 2026Q3 12,538 · 2026Q410 3,201 · 2026Q411 0, names for a November 2026 refresh); total 169,502; second refresh shorter than first |
| C | After Apply Refresh Policy: 0 rows; after 2022-only refresh: 27,933 lines, $8,207,620.96, other years blank |
| D | 100 rows; 20 null Attendees; SUM Attendees 5,431; SUM Cost $147,455.11; Trail Cleanup = 20 events |
| E | Fact5 = 120; MonthCount = 10 |
| F | Dry run prints POST .../refreshes with transactional, retryCount 2, two Sales partitions; live run ends Completed |
