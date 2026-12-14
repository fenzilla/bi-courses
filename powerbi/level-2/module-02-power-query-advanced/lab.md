# Lab 02: Sam's reusable cleaning functions

**Course:** Power BI · Level 2 · Module 02
**Time:** 90 minutes (Parts A–E required; Part F and the stretch goals are extra)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Three analysts have written the same trim-and-proper-case logic nine different ways. I want one cleaning function and one date-parsing function that everybody calls, a sales folder load that does not fall over when someone drops a legacy-format file into it, and the two parameters incremental refresh will need, so that we are ready when we move Sales to the database."
**You will build:** two documented function queries (`fnCleanText`, `fnParseDate`) applied to Products and the regional Customers extracts; a schema-normalising function (`fnNormalizeSales`) that makes the `sales_monthly` folder combine survive `sales_2024-07_legacy_format.csv`; `RangeStart`/`RangeEnd` Date/Time parameters with a half-open filter on Sales; a Query Diagnostics recording of the Customers append; and, optionally, a live look at query folding against `meridian.db` over ODBC.
**Start from:** `Meridian-L2-M01.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M02.pbix`

## Before you start

- Files needed (all under `shared-data/data/`):
  - `L1-core/products.csv`, `L1-core/customers.csv` (already loaded in your model)
  - `L1-core/customers_regional/customers_west.csv`, `customers_central.csv`, `customers_east.csv`
  - `L1-core/sales_monthly/` (58 files, already the source of your `Sales` query) and `L1-core/messy/sales_2024-07_legacy_format.csv`
  - `database/meridian.db` (Part F only; needs the SQLite ODBC driver)
- Concepts from the lecture this lab exercises, in the same order (slide titles quoted): let/in, identifiers and `each` ("Anatomy of a query: the let expression", "The three structured values and their literals", "Shorthand and what it expands to"); defining, documenting and invoking functions ("Defining and documenting a function", "Invoking a function over a column"); `try ... otherwise` and cell vs step errors ("try ... otherwise: fnParseDate for three date formats", "Step errors vs cell errors", "The error-handling toolkit"); the schema-normalising function ("A schema-normalising function for the odd file"); folding indicators, View Native Query and folding breakers ("Seeing folding: indicators and View Native Query", "Common folding breakers"); Query Diagnostics ("Query Diagnostics"); incremental refresh prerequisites ("Incremental refresh: the prerequisites you set up today"); Table.Buffer and the Formula.Firewall ("Privacy levels and the Formula.Firewall error", "Table.Buffer and List.Buffer"; stretch goals).
- Power BI Desktop runs on Windows, so paths use backslashes. Replace `C:\Users\<you>\Documents\bi-courses` with wherever your copy of the repository lives. If your file has the `DataFolder` parameter from Level 1, write paths as `DataFolder & "\customers_regional\customers_central.csv"`; otherwise type the full path.
- All M in this lab is also in `snippets/` so you can copy rather than retype. Copy exactly: M is case-sensitive (`Text.Proper`, not `text.proper`).
- Row counts in the Power Query editor: the status bar at the bottom left shows the count. If it says "Column profiling based on top 1000 rows", click that text and choose **Column profiling based on entire data set**. Turn on **View → Column quality**, **Column distribution** and **Column profile**; you will use all three.

### Rejoining if you don't have the previous file

Open a new Power BI Desktop file. **Home → Get data → Text/CSV**, then **Load**, for `L1-core/products.csv` (343 rows), `stores.csv` (40), `customers.csv` (24,000) and `dates.csv` (1,826). Then **Home → Get data → More… → Folder**, browse to `L1-core/sales_monthly`, **OK → Combine → Combine & Transform Data**, accept the sample file and defaults, rename the query `Sales`, **Close & Apply** (169,502 rows). In **Model view** relate `Sales[ProductID] → Products[ProductID]`, `Sales[StoreID] → Stores[StoreID]`, `Sales[CustomerID] → Customers[CustomerID]`, `Sales[OrderDate] → Dates[Date]`. Create a measure `Total Revenue = SUM ( Sales[LineTotal] )`. Save as `Meridian-L2-M01.pbix`. The Returns, Targets, Inventory and Employees tables from Module 1 are not used in this lab; Module 4 onwards needs them, so if you can, finish Lab 1 first.

Two things vary between students' files and the lab allows for both:

- Your `Customers` table may come from `customers.csv` (capstone rebuild) or from the three regional extracts appended in Level 1 Module 4. Either way it has a `City` column and 24,000 rows, which is all Part A needs. Part B builds a fresh, load-disabled set of regional staging queries so it does not matter which you have.
- Your `Sales` query must combine the `sales_monthly` **folder** for Part C. If it loads `sales_all.csv` instead, build a second folder query for Part C: **Home → New Source → More… → Folder** on `sales_monthly`, **Combine & Transform Data**, rename it `SalesFolderTest`, untick **Enable load**, and use it wherever Part C says `Sales`. Do Part D on your real `Sales` query.

---

## Part A: fnCleanText (≈20 min)

A **custom function** is a query whose result is a function instead of a table. Once it exists, any other query can call it, so the cleaning rule lives in exactly one place.

1. Open `Meridian-L2-M01.pbix`. **Home → Transform data** to open the Power Query editor.
2. **Home → New Source → Blank Query**. A query named `Query1` appears with an empty preview.
3. **Home → Advanced Editor**. Delete everything in the window and paste the short form of the function (`snippets/fnCleanText.m`):

   ```m
   (t as nullable text) as nullable text =>
       if t = null then null else Text.Proper(Text.Trim(Text.Clean(t)))
   ```

   Read it before you click **Done**: one parameter `t`, which may be text or null; a promise to return text or null; the arrow `=>`; and the body. `Text.Clean` removes control characters such as tabs and line breaks, `Text.Trim` removes leading and trailing spaces, `Text.Proper` capitalises the first letter of each word. Click **Done**.
4. The preview changes to a small form with a text box labelled `t` and an **Invoke** button. That is how Power Query shows a query whose value is a function. In the Query Settings pane rename the query `fnCleanText`. The icon in the Queries pane changes to *fx*.
5. Test it. In the `t` box type `  pro pfd ` (two spaces before, one after) and click **Invoke**. Power Query creates a query `Invoked Function` whose single value is `Pro Pfd`. Note two things: the spaces are gone, and the acronym `PFD` has been proper-cased to `Pfd`. Right-click **Invoked Function → Delete**.
6. Apply it to products. Select **Products** in the Queries pane and click its last step in Applied Steps. **Add Column → Invoke Custom Function**. Set **New column name** = `ProductName_Clean`, **Function query** = `fnCleanText`. For the parameter `t`, leave the drop-down on **Column Name** and choose `ProductName`. **OK**.
7. Look at the formula bar (if hidden: **View → Formula Bar**). The generated step is:

   ```m
   = Table.AddColumn(#"Changed Type", "ProductName_Clean", each fnCleanText([ProductName]))
   ```

   Your previous step name may differ from `#"Changed Type"`. The `each ... [ProductName]` is the shorthand from the lecture: a function of the current row that passes the row's `ProductName` to `fnCleanText`.
8. Compare the two columns. Open **Column distribution** for `ProductName` and `ProductName_Clean`: both show **341** distinct values (two product names are legitimately duplicated in the source, so 343 rows give 341 names). `Text.Proper` therefore changed no name's identity, but it did change some spellings. Find them: click the filter arrow on `ProductName_Clean` → **Text Filters → Contains…** → `Pfd` → **OK**. You see **9** rows: `Pro Pfd 850`, `Alpine Pfd 240`, `Summit Pfd 410` and six more. PFD stands for *personal flotation device*; proper-casing it is wrong. In Applied Steps, delete the `Filtered Rows` step you just created (click the × next to it) so all 343 rows return.
9. Fix the acronym on the clean column only. Select `ProductName_Clean`. **Transform → Replace Values**: **Value To Find** = `Pfd`, **Replace With** = `PFD`, **OK**. Replace Values on text is case-sensitive, so `Pfd` is matched and nothing else is touched.
10. Swap the columns. Select `ProductName` → **Home → Remove Columns**. Right-click `ProductName_Clean` → **Rename** → `ProductName`. With it still selected, **Home → Data Type → Text** (Invoke Custom Function produces type *Any*, shown as ABC123, and the model wants a declared type). Visuals bind to the column by name, so your Module 1 report keeps working.
11. Now customers. Select **Customers**, click its last step, **Add Column → Invoke Custom Function**: name `City_Clean`, function `fnCleanText`, `t` = column `City`, **OK**. Compare distributions: `City` and `City_Clean` both show **15,185** distinct values, and the Column quality bars show 0% error. Every Meridian city is already proper-cased, which is exactly what Sam wants to *prove* rather than assume. Remove `City`, rename `City_Clean` to `City`, set type **Text**.
12. Document the function so the next analyst gets a help card. Select **fnCleanText → Home → Advanced Editor**, replace everything with `snippets/fnCleanText_documented.m`:

    ```m
    let
        fn = (t as nullable text) as nullable text =>
            if t = null then null
            else Text.Proper(Text.Trim(Text.Clean(t))),
        doc = type function (t as nullable text) as nullable text
            meta [
                Documentation.Name = "fnCleanText",
                Documentation.Description = "Removes control characters, trims leading/trailing spaces and proper-cases each word. Returns null for null. Note: acronyms such as PFD become Pfd; fix them with a Replace Values step.",
                Documentation.Examples = {
                    [ Description = "Basic clean", Code = "fnCleanText(""  pro pfd "")", Result = "Pro Pfd" ],
                    [ Description = "Null passes through", Code = "fnCleanText(null)", Result = "null" ]
                }
            ]
    in
        Value.ReplaceType(fn, doc)
    ```

    Click **Done**. The invoke form now shows the description and the examples under the text box. Open **Products**, click the step that calls the function and confirm the preview is unchanged: the function body is identical, only its documented type changed. (Two quote marks in a row inside a string is how M writes one literal quote.)

> 📷 _Screenshot: the fnCleanText query selected, the invoke form showing the description and two examples, and the fx icon in the Queries pane._

> ✅ **Checkpoint A:** `Products` has **343** rows; `ProductName` shows **341** distinct values; a text filter for `Pfd` returns **0** rows and a filter for `PFD` returns **9** (delete the filter steps afterwards). `Customers` has **24,000** rows and `City` has **15,185** distinct values. Both queries' last step types the renamed column as Text.

## Part B: fnParseDate and the regional dates (≈20 min)

Meridian's regional customer extracts write dates three ways: ISO (`2026-03-10`) in West, `MM/DD/YYYY` in Central and `dd-MMM-yyyy` (`08-Oct-1985`) in East. One function should read all three.

13. **Home → New Source → Blank Query → Home → Advanced Editor**. Paste `snippets/fnParseDate.m`:

    ```m
    (t as nullable text) as nullable date =>
    let
        s = if t = null then null else Text.Trim(t),
        result =
            if s = null or s = "" then null
            else try Date.FromText(s, [Format = "yyyy-MM-dd", Culture = "en-US"])
            otherwise try Date.FromText(s, [Format = "MM/dd/yyyy", Culture = "en-US"])
            otherwise Date.FromText(s, [Format = "dd-MMM-yyyy", Culture = "en-US"])
    in
        result
    ```

    `try X otherwise Y` evaluates `X`; only if `X` raises an error does it evaluate `Y`. Two of them chained give three attempts in order. Each `Date.FromText` receives an options record with a `Format` pattern and an explicit `Culture`, so the result is the same on any machine. The last attempt is deliberately *not* wrapped in `try`: a value in none of the three formats becomes a visible error cell rather than a silent null. Click **Done** and rename the query `fnParseDate`.
14. Test it with a list. **Home → New Source → Blank Query → Advanced Editor**, paste `snippets/Test_fnParseDate.m`:

    ```m
    let
        tests = {"2024-07-01", "07/01/2024", "01-Jul-2024", " 08-Oct-1985 ", null, "31/12/2025"},
        result = List.Transform(tests, fnParseDate)
    in
        result
    ```

    **Done**, rename `Test_fnParseDate`. The preview is a list: three rows of `7/1/2024` (shown in your regional format), `10/8/1985`, `null`, and **Error** on the last row. Click the word **Error**: the message says the input could not be parsed as a Date. `31/12/2025` matches none of the three patterns (`MM` cannot be 31). That is a **cell error**: the list still evaluates, one item is bad.
15. See how cell errors are handled. With the list selected, **List Tools → Transform → To Table** → **OK**. Now **Home → Keep Rows → Keep Errors**: one row remains. Then delete the `Kept Errors` step and instead **Transform → Replace Errors** → `null` → **OK**: the last row becomes null. Delete that step too. Right-click **Test_fnParseDate** → untick **Enable load**. You can delete this query at the end of the lab or keep it as documentation.
16. Build the Central staging query. **Home → New Source → Text/CSV**, browse to `customers_regional\customers_central.csv`, **Open → OK**. Rename it `Stg_Customers_Central`. In Applied Steps **delete the automatic `Changed Type` step**: depending on your Windows locale it may have guessed `Joined` and `DOB` as dates or left them as text, and the function expects text. Check that `Joined` and `DOB` now show the ABC (Text) icon.
17. **Add Column → Invoke Custom Function**: name `JoinDate`, function `fnParseDate`, `t` = column `Joined`. **OK**. Repeat: name `BirthDate`, `t` = column `DOB`. Select both new columns → **Home → Data Type → Date**.
18. Check with the profile. Select `JoinDate`; **Column quality** shows **0%** Error and **0%** Empty; **Column profile** (bottom pane) shows **Min** 1/2/2012 and **Max** 10/30/2026. `BirthDate` ranges from 1/1/1950 to 12/15/2006.
19. Reduce to what the append needs. Right-click `Cust ID` → **Rename** → `CustomerID`. Select `CustomerID`, `JoinDate`, `BirthDate` → **Home → Remove Columns → Remove Other Columns**. Right-click **Stg_Customers_Central** → untick **Enable load**.
20. Build East the same way: **New Source → Text/CSV** → `customers_east.csv`, rename `Stg_Customers_East`, delete `Changed Type`, invoke `fnParseDate` on `join_date` as `JoinDate` and on `birth_date` as `BirthDate`, set both to **Date**, rename `customer_id` → `CustomerID`, keep only the three columns, untick **Enable load**. `JoinDate` min 1/1/2012, max 10/30/2026, 0% error.
21. Build West: **New Source → Text/CSV** → `customers_west.csv`, rename `Stg_Customers_West`. Its dates are ISO and the automatic `Changed Type` already made them Date; leave it. (If you want proof that the same function reads ISO too, delete `Changed Type`, invoke `fnParseDate` on `JoinDate` and `BirthDate` as `JoinDate2`/`BirthDate2`, compare, then undo.) Keep only `CustomerID`, `JoinDate`, `BirthDate`; untick **Enable load**.
22. Append them. Select **Stg_Customers_West → Home → Append Queries → Append Queries as New** (the arrow under the button) → **Three or more tables**, add `Stg_Customers_Central` and `Stg_Customers_East`, **OK**. Rename the result `CustomersRegional`. It must have exactly **3** columns; a fourth means a name mismatch in one staging query. Untick **Enable load**: the model's `Customers` table stays as it is, and Module 3 sees exactly what it expects.
23. Select the four queries (Ctrl-click) → right-click → **Move To Group → New Group…** → `Lab2 Staging` → **OK**. Put `fnCleanText`, `fnParseDate`, `Test_fnParseDate` in a group `Functions` the same way.

> 📷 _Screenshot: CustomersRegional with 24,000 rows, three columns, and the Column profile for JoinDate showing Min 1/1/2012 and Max 10/30/2026._

> ✅ **Checkpoint B:** `Stg_Customers_Central` **5,483** rows, `Stg_Customers_East` **8,052**, `Stg_Customers_West` **10,465**; `CustomersRegional` **24,000** rows and 3 columns, `JoinDate` and `BirthDate` typed Date with **0%** Error; `JoinDate` Min **1/1/2012**, Max **10/30/2026**. Optional deeper check: filter `JoinDate` to the year 2026 and read **1,345** rows, then delete the filter step.

## Part C: The odd file in the folder (≈20 min)

In Level 1 you saw that dropping `sales_2024-07_legacy_format.csv` into `sales_monthly` makes Combine Files produce thousands of null rows, and you fixed it by filtering the file out. Now you make the per-file transform tolerant instead, so the folder load survives the file.

24. In **File Explorer**, copy `L1-core\messy\sales_2024-07_legacy_format.csv` into `L1-core\sales_monthly`. The folder now has **59** files. (You will remove it again in step 30.)
25. In Power Query select **Sales** → **Home → Refresh Preview**. The status bar now reads **173,095** rows (169,502 + 3,593). Select `OrderID`: Column quality shows about **2%** Empty. Scroll to `Quantity` and `LineTotal`: the same. Combine Files expanded only the columns of the sample file, and the legacy file calls them `Order No`, `Qty` and `Net Amount`. No error anywhere, which is what makes this dangerous.
26. Create the normaliser. **Home → New Source → Blank Query → Advanced Editor**, paste `snippets/fnNormalizeSales.m`:

    ```m
    (t as table) as table =>
    let
        names = Table.ColumnNames(t),
        map = {{"Order No", "OrderID"}, {"Qty", "Quantity"}, {"Net Amount", "LineTotal"}},
        present = List.Select(map, each List.Contains(names, _{0})),
        renamed = Table.RenameColumns(t, present),
        amount = Table.TransformColumns(renamed,
            {{"LineTotal", each Number.FromText(Text.Remove(_, {"$", ","}), "en-US")}}),
        dates = Table.TransformColumns(amount,
            {{"OrderDate", fnParseDate}, {"ShipDate", fnParseDate}})
    in
        dates
    ```

    Read the `present` step: `_{0}` is the first item of each rename pair (the old name), and `List.Select` keeps only the pairs whose old name exists in this file. `Table.RenameColumns` would raise a **step error** if asked to rename a column that is not there, so clean files pass through untouched. `amount` strips `$` and `,` before converting, and works for clean files too because at this point every column is still text. `dates` reuses `fnParseDate` for both date columns. **Done**, rename `fnNormalizeSales`, move it to the `Functions` group.
27. Wire it in. In the Queries pane expand **Helper Queries** (created by Combine Files) and select **Transform Sample File**. Its Applied Steps are `Source`, `Promoted Headers`, `Changed Type`. Click **Promoted Headers**. Click the **fx** button to the left of the formula bar; Power Query asks whether to insert a step — click **Insert**. The formula bar shows `= #"Promoted Headers"`. Change it to:

    ```m
    = fnNormalizeSales(#"Promoted Headers")
    ```

    Press **Enter**. Right-click the new step → **Rename** → `Normalized`. Click `Changed Type`: it now reads `Table.TransformColumnTypes(Normalized, ...)` and the preview is still the January 2022 sample, unchanged, because that file had nothing to rename.
28. Select **Sales → Home → Refresh Preview**. Still **173,095** rows, but `OrderID`, `Quantity` and `LineTotal` show **0%** Empty. The legacy rows are now real rows. Check the dates: filter `OrderDate` → **Date Filters → Between…** 7/1/2024 and 7/31/2024 → **OK** → **7,186** rows (3,593 × 2, because the legacy file is a copy of July 2024 in the old format). Delete the `Filtered Rows` step.
29. Optional model check: **Home → Close & Apply**, add a Card with `Total Revenue`: **$51,926,732.55** (the normal $50,613,219.96 plus a second July 2024 of $1,313,512.59). Return with **Home → Transform data**.
30. Restore the folder so every later checkpoint matches. In **File Explorer** delete `sales_2024-07_legacy_format.csv` from `sales_monthly` (the original in `messy\` is untouched). In Power Query select **Sales → Home → Refresh Preview** → **169,502** rows. Leave the `Normalized` step in Transform Sample File: it costs nothing on clean files and protects the load. If you would rather keep the legacy file in the folder, the alternative is to click the `Filtered Hidden Files1` step, filter the `Name` column with **Text Filters → Does Not Contain…** → `legacy`, and accept **Insert step**; the count also returns to 169,502. Do one or the other, not both.

> 📷 _Screenshot: Transform Sample File with the Normalized step selected and the formula bar showing `= fnNormalizeSales(#"Promoted Headers")`._

> ✅ **Checkpoint C:** before the fix: **173,095** rows with ~2% Empty in `OrderID`. After the fix: **173,095** rows, **0%** Empty, July 2024 = **7,186** lines. After removing (or filtering out) the file: **169,502** rows and July 2024 = **3,593** lines. Total Revenue back to **$50,613,219.96**.

## Part D: RangeStart and RangeEnd (≈10 min)

Incremental refresh (configured in Level 3) requires two **Date/Time** parameters with exactly these names, and a filter on the fact table that uses them. You create both now so the model is ready.

31. **Home → Manage Parameters → New Parameter**. **Name** = `RangeStart`, tick **Required**, **Type** = `Date/Time`, **Suggested Values** = `Any value`, **Current Value** = 1 January 2022 at midnight, typed in your regional format (for example `1/1/2022 12:00:00 AM`). Click **New** in the same dialog to add a second parameter: **Name** = `RangeEnd`, **Type** = `Date/Time`, **Current Value** = 31 December 2026 at midnight (`12/31/2026 12:00:00 AM`). **OK**. Move both to the `Parameters` group (create it if you do not have one).
32. Select **Sales** and click its **last** step. Click **fx** to add a step; the formula bar shows `= #"<your last step>"`. Replace the line with the following, keeping your own last step's name inside `Table.SelectRows(` (`snippets/RangeFilter.m`):

    ```m
    = Table.SelectRows(#"Changed Type", each [OrderDate] >= Date.From(RangeStart) and [OrderDate] < Date.From(RangeEnd))
    ```

    Press **Enter** and rename the step `FilterRange`. Two things to notice. First, the interval is **half-open**: `>=` at the start, `<` at the end. If both ends were inclusive, a row stamped exactly on a boundary would belong to two refresh partitions and be counted twice; half-open intervals tile the timeline with no gaps and no overlaps. Second, `Date.From(...)`: `OrderDate` is a Date column and the parameters are Date/Time. M does not compare a Date with a DateTime (you would get *We cannot apply operator >= to types Date and DateTime*), so the parameters are converted in the filter while staying Date/Time, which the incremental refresh dialog insists on.
33. The status bar still reads **169,502**: every order date (2022-01-01 to 2026-10-31) lies inside the window. Prove the filter works: select **RangeStart**, set **Current Value** to `1/1/2025 12:00:00 AM`, select **RangeEnd**, set `1/1/2026 12:00:00 AM`, select **Sales**: **39,694** rows (the 2025 line count from REFERENCE_NUMBERS). Restore both values (2022-01-01 and 2026-12-31) and confirm **169,502**.

> ✅ **Checkpoint D:** the Queries pane shows `RangeStart` and `RangeEnd` with the parameter icon and type Date/Time; `Sales` ends with a `FilterRange` step and **169,502** rows; with the 2025 window the count is **39,694**.

## Part E: Query Diagnostics on the Customers append (≈10 min)

34. **File → Options and settings → Options → Global → Diagnostics**. Under *Query Diagnostics* make sure diagnostics are enabled in the Query Editor, and under *Diagnostics level* tick both **Aggregated** and **Detailed**; tick **Performance counters** under *Additional diagnostics*. **OK**. (Exact labels vary slightly between monthly releases; the section is always *Diagnostics* under *Global*.)
35. Select **CustomersRegional**. **Tools → Start Diagnostics**. Then **Home → Refresh Preview**. Wait for the preview to finish. **Tools → Stop Diagnostics**.
36. A new group **Diagnostics** appears with queries named like `Diagnostics_Aggregated_2026-11-19_10:15`, `Diagnostics_Detailed_...` and `Diagnostics_Performance Counters_...`. Open the **Aggregated** one. Each row is one operation the engine performed. Click the header of **Exclusive Duration** and sort **descending**: the top rows are the reads of the three CSV files and the append. Look at these columns:
    - **Data Source Kind** — `File` for the CSV reads.
    - **Data Source Query** — **empty on every row**. A CSV has no query language, so nothing folded; this column is where a SQL statement would appear for a database source.
    - **Row Count** and **Exclusive Duration** — how many rows each operation produced and how long it took on its own. Write down the duration of the longest row; you will compare it in Stretch goal 1.
37. Open the **Detailed** query: the same work as individual events with start and end times. This is for deep investigations; today just notice that the three file reads happen one after another.
38. Try the targeted form: select **CustomersRegional**, right-click its `Appended Query` step → **Diagnose Step**. A second set of diagnostics queries appears covering only that step.
39. Diagnostics queries are ordinary queries and would load into your model. Select all of them → right-click → **Delete** (or untick **Enable load** if you want to keep them for reference). Delete the empty `Diagnostics` group.

> 📷 _Screenshot: the Diagnostics_Aggregated query sorted by Exclusive Duration descending, with the Data Source Kind and Data Source Query columns visible._

> ✅ **Checkpoint E:** the Aggregated table contains rows with **Data Source Kind = File** for each of the three regional CSVs and an **empty Data Source Query** throughout. The Diagnostics group has been deleted or load-disabled before you save.

## Part F (optional): Folding against meridian.db over ODBC (≈15 min)

This part needs the **SQLite ODBC driver** (64-bit, matching your Power BI Desktop) installed on your machine; the course does not include it. If you cannot install software, read the steps and the answer key and move on.

40. **Home → New Source → More… → ODBC → Connect**. Leave **Data source name (DSN)** as *(None)*. Expand **Advanced options** and in **Connection string** paste (`snippets/PartF_ODBC.m`), with your own path:

    ```
    Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db
    ```

    **OK**. On the credentials page choose **Default or Custom** with both boxes empty, **Connect**.
41. In the Navigator tick **Sales** → **Transform Data** (if the editor is already open the table is added as a new query). Rename it `Db_Sales` and untick **Enable load**; this is a laboratory query, not a model table.
42. Look at the Applied Steps pane: each step carries a small **folding indicator** icon. Hover `Navigation`: it should say the step folds.
43. Click the filter arrow on `StoreID` → **Text Filters → Equals…** → `WEB` → **OK**. **73,590** rows. The indicator on `Filtered Rows` stays green. Right-click the step → **View Native Query**: a SQL statement with `where "StoreID" = 'WEB'`. The database did the filtering.
44. **Transform → Group By**: group by `ProductID`, new column `Lines`, operation **Count Rows**, **OK**. **343** rows. **View Native Query** now shows `group by`. Still folding.
45. **Add Column → Index Column → From 1**. The indicator on `Added Index` turns red (does not fold), and **View Native Query** is greyed out. From this step on, every row would be pulled to your machine and processed locally.
46. Delete the `Added Index` step; the indicator and View Native Query come back. Note that `OrderDate` arrives as **text** (SQLite stores dates as text), so a Changed Type to Date here would also need checking against the indicator.

> ✅ **Checkpoint F:** **73,590** rows after the WEB filter and **343** groups after Group By, both with a green indicator and a readable native query; the index column shows the red indicator and View Native Query is unavailable. If your driver shows the grey "unknown" indicator on every step, see Troubleshooting.

## Wrap-up

- **File → Save As** `Meridian-L2-M02.pbix`. Before saving, confirm in the Queries pane: `fnCleanText`, `fnParseDate`, `fnNormalizeSales` (fx icons), `RangeStart` and `RangeEnd` (parameter icons), the `Lab2 Staging` group load-disabled, and no Diagnostics queries. **Home → Close & Apply** and check `Total Revenue` = **$50,613,219.96** on a card.
- What you built: two documented, reusable functions applied through Invoke Custom Function; a folder combine that survives a legacy-format file; the incremental-refresh parameters and half-open filter; a diagnostics recording you can read; and, optionally, first-hand evidence of query folding.
- What's next: Module 3 opens `Meridian-L2-M02.pbix` and leaves Power Query for DAX evaluation context. It expects `RangeStart`, `RangeEnd`, `fnCleanText` and `fnParseDate` to be present.

## Stretch goals

1. **Measure Table.Buffer / List.Buffer.** Build a load-disabled query `WebCustomers` that returns the distinct `CustomerID` values of WEB sales, then two Reference copies of `Sales`: `Stretch_NoBuffer` adds a column `List.Contains(WebCustomers, [CustomerID])`; `Stretch_Buffer` first sets `Buffered = List.Buffer(WebCustomers)` and uses that. Run **Tools → Start Diagnostics**, refresh each preview, stop, and compare the Aggregated durations. M is in `snippets/Stretch.m`. — *Answer:* the buffered version evaluates the list once and is usually several times faster; the unbuffered version may re-evaluate `WebCustomers` repeatedly. If your two timings are similar, the engine cached the list on its own; the lesson stands: buffer only after measuring, and never before a step that would otherwise fold.
2. **Provoke and fix a Formula.Firewall error** (needs Part F). Create a query `TopStoreID` that reads `stores.csv` and returns `Headers{0}[StoreID]` (a single text value, `S001`), then add a step to `Db_Sales`: `Table.SelectRows(#"Navigation", each [StoreID] = TopStoreID)`. — *Answer:* the step fails with *Formula.Firewall: Query 'Db_Sales' (step 'Filtered Rows') references other queries or steps, so it may not directly access a data source. Please rebuild this data combination.* The filter would fold a value read from a file into a query sent to the database, and the two sources have no compatible privacy level. Fix: **File → Options and settings → Data source settings**, select the folder source and the ODBC source in turn, **Edit Permissions → Privacy Level → Organizational**, then **Refresh Preview**. The alternative structural fix is to keep each source in its own staging query and combine in a third. Do not use *Always ignore Privacy Level settings*; it only silences your laptop.
3. **An acronym-aware fnCleanText.** Rewrite the function so that a list of acronyms (`PFD`, `GPS`, `UV`) is restored after `Text.Proper`, removing the need for the Replace Values step. — *Answer:* see `snippets/Stretch.m`: `List.Accumulate(acronyms, base, (state, a) => Text.Replace(state, Text.Proper(a), a))` walks the list and replaces the proper-cased form of each acronym with the original. Applied to Products it gives the same 343 rows and 341 distinct names as Part A with no `Pfd`.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| *Token Comma expected* or *Token Eof expected* in the Advanced Editor | A missing comma between steps, or a comma after the last step before `in` | Every step except the last ends with a comma; the last has none |
| Invoke Custom Function dialog does not list your function | The query is not a function (it still has a `let` returning a table) or has not been renamed | Open Advanced Editor; the whole query must evaluate to `(…) => …` or to `Value.ReplaceType(fn, doc)` |
| `JoinDate` is all errors: *We cannot convert the value #date(...) to type Text* | The automatic Changed Type step already turned `Joined`/`DOB` into dates, so `fnParseDate` received a date, not text | Delete the `Changed Type` step in the staging query (Part B step 16) |
| US dates in the legacy file come out as the wrong month or as errors | Pattern uses lowercase `mm` (minutes) or `dd-MMM` instead of `MM/dd` | Copy `fnParseDate` from `snippets/`; `MM` = month, `mm` = minutes, `MMM` = Jul |
| *The column 'Order No' of the table wasn't found* in Transform Sample File | The normaliser renames unconditionally instead of through `List.Select(... List.Contains ...)` | Use `fnNormalizeSales` exactly as in the snippet; renames apply only when present |
| *We cannot apply operator >= to types Date and DateTime* on the `FilterRange` step | Comparing a Date column with Date/Time parameters directly | Wrap the parameters: `Date.From(RangeStart)` and `Date.From(RangeEnd)` |
| `Sales` still shows 173,095 after deleting the legacy file | The folder listing is cached in the preview | **Home → Refresh Preview All**, or click the `Source` step and refresh |
| Part F: every step shows the grey "unknown" indicator and View Native Query is greyed even on `Navigation` | The ODBC driver does not report its SQL capabilities to the connector, so the indicator cannot decide | This is driver-dependent; try a DSN configured in the ODBC Data Source Administrator, or accept that the evidence is unavailable and read the answer key |
| New tables named `Diagnostics_...` appear in the Data pane after Close & Apply | Diagnostics queries loaded into the model | Delete them in Power Query or untick Enable load (Part E step 39) |

## Answer key

All M used in this lab, in order:

```m
// Part A — fnCleanText (short form)
(t as nullable text) as nullable text =>
    if t = null then null else Text.Proper(Text.Trim(Text.Clean(t)))

// Part A — generated invoke step on Products (your previous step name may differ)
= Table.AddColumn(#"Changed Type", "ProductName_Clean", each fnCleanText([ProductName]))

// Part A — fnCleanText (documented form)
let
    fn = (t as nullable text) as nullable text =>
        if t = null then null
        else Text.Proper(Text.Trim(Text.Clean(t))),
    doc = type function (t as nullable text) as nullable text
        meta [
            Documentation.Name = "fnCleanText",
            Documentation.Description = "Removes control characters, trims leading/trailing spaces and proper-cases each word. Returns null for null. Note: acronyms such as PFD become Pfd; fix them with a Replace Values step.",
            Documentation.Examples = {
                [ Description = "Basic clean", Code = "fnCleanText(""  pro pfd "")", Result = "Pro Pfd" ],
                [ Description = "Null passes through", Code = "fnCleanText(null)", Result = "null" ]
            }
        ]
in
    Value.ReplaceType(fn, doc)

// Part B — fnParseDate
(t as nullable text) as nullable date =>
let
    s = if t = null then null else Text.Trim(t),
    result =
        if s = null or s = "" then null
        else try Date.FromText(s, [Format = "yyyy-MM-dd", Culture = "en-US"])
        otherwise try Date.FromText(s, [Format = "MM/dd/yyyy", Culture = "en-US"])
        otherwise Date.FromText(s, [Format = "dd-MMM-yyyy", Culture = "en-US"])
in
    result

// Part B — Test_fnParseDate
let
    tests = {"2024-07-01", "07/01/2024", "01-Jul-2024", " 08-Oct-1985 ", null, "31/12/2025"},
    result = List.Transform(tests, fnParseDate)
in
    result

// Part C — fnNormalizeSales
(t as table) as table =>
let
    names = Table.ColumnNames(t),
    map = {{"Order No", "OrderID"}, {"Qty", "Quantity"}, {"Net Amount", "LineTotal"}},
    present = List.Select(map, each List.Contains(names, _{0})),
    renamed = Table.RenameColumns(t, present),
    amount = Table.TransformColumns(renamed,
        {{"LineTotal", each Number.FromText(Text.Remove(_, {"$", ","}), "en-US")}}),
    dates = Table.TransformColumns(amount,
        {{"OrderDate", fnParseDate}, {"ShipDate", fnParseDate}})
in
    dates

// Part C — inserted step in Transform Sample File (renamed Normalized)
= fnNormalizeSales(#"Promoted Headers")

// Part D — FilterRange step on Sales (previous step name may differ)
= Table.SelectRows(#"Changed Type", each [OrderDate] >= Date.From(RangeStart) and [OrderDate] < Date.From(RangeEnd))

// Part F — ODBC connection string (Advanced options → Connection string)
Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db
```

Checkpoint values (computed with Python from the CSVs and `meridian.db`; revenue = SUM of LineTotal):

| Checkpoint | Expected |
|---|---|
| A | Products 343 rows, ProductName 341 distinct, 0 rows containing `Pfd`, 9 containing `PFD`; Customers 24,000 rows, City 15,185 distinct |
| B | Central 5,483 · East 8,052 · West 10,465; CustomersRegional 24,000 rows × 3 columns, 0% errors; JoinDate 2012-01-01 to 2026-10-30; 1,345 joined in 2026 |
| C | 173,095 rows (≈2% Empty OrderID) → 173,095 rows (0% Empty, July 2024 = 7,186 lines, revenue $51,926,732.55) → 169,502 rows (July 2024 = 3,593, revenue $50,613,219.96) |
| D | 169,502 rows unchanged; 39,694 with the 2025-only window |
| E | Data Source Kind = File for three CSV reads; Data Source Query empty everywhere |
| F | 73,590 rows after StoreID = WEB; 343 groups; index column breaks folding |
