# Lab 04: One customer list for Priya

**Course:** Power BI · Level 1 · Module 04
**Time:** 75–90 minutes (Parts A–D; the stretch goals are extra)
**Stakeholder request:** Priya Natarajan, Head of E-commerce, asks: "Marketing has three regional customer extracts in three different layouts. I need one clean list of every customer, with a proper join date and loyalty tier, before the holiday e-mail campaign."
**You will build:** a `DataFolder` parameter, three staging queries that conform the regional files to one schema, a 24,000-row `Customers` table made by appending them, a `Manager` column on `Products` via a merge, and a Group By summary that reveals Meridian's three newest stores.
**Start from:** `Meridian-L1-M03.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M04.pbix`

## Before you start

- Files needed (all under `shared-data/data/L1-core/`):
  - `customers_regional/customers_west.csv`, `customers_central.csv`, `customers_east.csv`
  - `messy/products_export_raw.csv` (the source of your Products query since Module 3), `stores.csv`, `sales_monthly/` (already loaded)
  - `messy/sales_2024-07_legacy_format.csv` (stretch goal only)
- Concepts from the lecture this lab exercises, in the same order: parameters (the "Parameters: one place to change the folder path" and "Before and after: the Source step with a parameter" slides), Append vs Merge and conforming a schema (the "Append vs Merge" and "The Meridian append" slides), conditional and custom columns, `Date.FromText`, splitting names (the "Conditional columns", "Custom columns", "Parsing text dates" and "Splitting \"Last, First\"" slides), Enable load and groups (the "Reference vs Duplicate", "Three housekeeping tools" and "A tidy query architecture for Meridian" slides), merge and expand with join kinds (the "The six join kinds", "Join kinds on Meridian data" and "Merge, then expand" slides), Reference and Group By (the "Group By" and "Sales lines by store" slides), Combine Files and the odd file (the "How Combine Files works, and where it breaks" and "The odd file" slides, stretch).
- Power BI Desktop runs on Windows, so paths in this lab use backslashes. Replace `C:\Users\<you>\Documents\bi-courses` with wherever your copy of the repository lives.

### Rejoining if you don't have the previous file

Open a new Power BI Desktop file and load, with **Home → Get data → Text/CSV**, then **Load**: `products.csv` (343 rows), `stores.csv` (40 rows), `customers.csv` (24,000 rows), `dates.csv` (1,826 rows). Then **Home → Get data → More… → Folder**, browse to `sales_monthly`, **Combine → Combine & Transform Data**, accept the defaults, rename the query `Sales` (169,502 rows) and **Close & Apply**. You will not have the cleaned Products or StoreBudget2026 from Module 3; that does not affect this lab, except that your Products Source step names `\products.csv` instead of `\messy\products_export_raw.csv` in Part A. Save as `Meridian-L1-M03.pbix` and continue.

---

## Part A: The DataFolder parameter (≈10 min)

A parameter is a named value that queries can refer to. You will store the path to your `L1-core` folder once and point queries at it, so the file survives being moved or handed to a colleague.

1. Open `Meridian-L1-M03.pbix`. **Home → Transform data** to open the Power Query editor.
2. **Home → Manage Parameters → New Parameter**.
3. In the dialog set **Name** = `DataFolder`, tick **Required**, **Type** = `Text`, **Suggested Values** = `Any value`.
4. **Current Value** = the full path to your `L1-core` folder with **no trailing backslash**, for example `C:\Users\<you>\Documents\bi-courses\shared-data\data\L1-core`. Click **OK**. The parameter appears in the Queries pane with a small parameter icon.
5. In the Queries pane select **Products**. In **Applied Steps** click **Source**.
6. Look at the formula bar (if hidden: **View → Formula Bar**). You see something like:

   ```m
   = Csv.Document(File.Contents("C:\Users\<you>\Documents\bi-courses\shared-data\data\L1-core\messy\products_export_raw.csv"),[Delimiter=",", Columns=13, Encoding=65001, QuoteStyle=QuoteStyle.None])
   ```

   The file is `messy\products_export_raw.csv`, because Module 3 made the cleaned ERP export the model's `Products` query. (The Module 2 query from `products.csv` is still in the Queries pane as the load-disabled, italic `Products_Original`; leave it alone.) Change only the folder part of the path.
7. Replace the quoted path inside `File.Contents(...)` so the step reads (keep your own options record after the comma exactly as it was):

   ```m
   = Csv.Document(File.Contents(DataFolder & "\messy\products_export_raw.csv"),[Delimiter=",", Columns=13, Encoding=65001, QuoteStyle=QuoteStyle.None])
   ```

   The `&` joins two pieces of text. Press **Enter**. The preview should look exactly as before.

   Now do the same for the folder query. Select **Sales**, click its **Source** step, and replace the literal folder path so it reads:

   ```m
   = Folder.Files(DataFolder & "\sales_monthly")
   ```

   The helper queries (`Sample File`, `Transform Sample File`, `Transform File`) need no change; they take the file content from the main query. Module 11 relies on this step when it re-points the model to SharePoint.
8. Prove the parameter works: select **DataFolder**, change **Current Value** to a path that does not exist (add `_x` to the end), then select **Products**. The preview shows a *DataSource.Error: could not find file* message. Change the value back; the preview recovers.
9. Right-click **DataFolder → Move To Group → New Group…**, name it `Parameters`, **OK**.

> 📷 _Screenshot: the Products query selected, Source step highlighted, and the formula bar showing `DataFolder & "\messy\products_export_raw.csv"`._

> ✅ **Checkpoint A:** Products still shows **343** rows and Sales still **169,502** (the status bar at the bottom left; if it says "Column profiling based on top 1000 rows", click that text and choose **Column profiling based on entire data set**). Breaking and restoring the parameter path in step 8 proves every reference follows the parameter.

## Part B: Conform and append the three regional files (≈40 min)

Append matches columns **by name**, so each file must end up with exactly these 12 columns, with these names and types:

| Column | Type |
|---|---|
| CustomerID, FirstName, LastName, Email, Gender, City, State, LoyaltyTier, Segment | Text |
| BirthDate, JoinDate | Date |
| MarketingOptIn | True/False |

The West file already has this layout and becomes the reference. Central and East must be made to match. Each of the three becomes a *staging query* with load disabled.

### B1. West (the reference layout)

10. **Home → New Source → Text/CSV**. Browse to `customers_regional\customers_west.csv`, **Open**, then **OK** in the preview dialog.
11. In the Query Settings pane (right), rename the query to `Customers_West`.
12. Power Query added a **Changed Type** step automatically. Check the types in the column headers: `BirthDate` and `JoinDate` should show the calendar icon (Date) and `MarketingOptIn` the True/False icon. If `MarketingOptIn` shows **ABC** (Text), select it and **Home → Data Type → True/False**.
13. Click the **Source** step and, as in Part A, replace the path:

    ```m
    = Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_west.csv"),[Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None])
    ```

14. Right-click **Customers_West** in the Queries pane and **untick Enable load**. The name turns italic. This query exists only to feed the append.

> ✅ **Checkpoint B1:** `Customers_West` has **10,465** rows and **12** columns. (Switch profiling to the entire data set as in Checkpoint A to see the true row count.)

### B2. Central (combined name, US dates, renamed headers, lowercase tier, Y/N)

15. **Home → New Source → Text/CSV** → `customers_regional\customers_central.csv` → **Open** → **OK**. Rename the query `Customers_Central`. The headers are: `Cust ID, Full Name, E-mail, Joined, DOB, City, ST, Tier, Segment, Gender, Opt In`.
16. In **Applied Steps**, right-click the automatic **Changed Type** step → **Delete**. You will set every type deliberately, so that the query behaves the same on any machine. (Yes to the confirmation.)
17. Select the **Full Name** column. **Transform → Split Column → By Delimiter**. Choose **Space**, **Left-most delimiter**, **OK**. You get `Full Name.1` and `Full Name.2`. (M equivalent for reference: `Text.BeforeDelimiter([Full Name], " ")` and `Text.AfterDelimiter([Full Name], " ")`. Every name in this file has exactly two words, which was verified against the data; in real data check for middle names before trusting a split.)
18. Rename columns by double-clicking each header: `Cust ID` → `CustomerID`, `Full Name.1` → `FirstName`, `Full Name.2` → `LastName`, `E-mail` → `Email`, `Joined` → `JoinDate`, `DOB` → `BirthDate`, `ST` → `State`, `Tier` → `LoyaltyTier`. Leave `Opt In` as it is for now.
19. Select `JoinDate`, hold **Ctrl** and select `BirthDate`. Right-click a header → **Change Type → Using Locale…**. **Data Type** = `Date`, **Locale** = `English (United States)`, **OK**. Row 1 should now show JoinDate **2013-12-21** and BirthDate **1955-01-06** (displayed in your own date format). The step the dialog writes is:

    ```m
    = Table.TransformColumnTypes(#"Renamed Columns", {{"JoinDate", type date}, {"BirthDate", type date}}, "en-US")
    ```

20. Select `LoyaltyTier`. **Transform → Format → Capitalize Each Word**. `silver` becomes `Silver`, `none` becomes `None`. (M equivalent: `Text.Proper([LoyaltyTier])`.)
21. **Add Column → Custom Column**. **New column name** = `MarketingOptIn`. Formula:

    ```m
    = [Opt In] = "Y"
    ```

    Click **OK**. The new column holds `TRUE`/`FALSE`. (The dialog's bottom-left corner says *No syntax errors have been detected* when the formula is valid.)
22. Select `MarketingOptIn` → **Home → Data Type → True/False** (a custom column starts as type *Any*). Then select `Opt In` → **Home → Remove Columns**.
23. Set the remaining text types in one go: select `CustomerID`, `FirstName`, `LastName`, `Email`, `City`, `State`, `LoyaltyTier`, `Segment`, `Gender` (Ctrl-click) → **Home → Data Type → Text**.
24. Click the **Source** step and parameterize the path:

    ```m
    = Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_central.csv"),[Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None])
    ```

25. Right-click **Customers_Central → untick Enable load**.

The columns are in a different order from West. That does not matter: Append matches by name, and the result takes the column order of the first table.

> 📷 _Screenshot: Customers_Central with 12 columns, row 1 reading C000003 · Deborah · Palmer · … · 2013-12-21 · 1955-01-06 · … · Silver · Weekend Warrior · F · TRUE._

> ✅ **Checkpoint B2:** **5,483** rows, **12** columns. Turn on **View → Column distribution**: `LoyaltyTier` shows **4** distinct values. **View → Column quality** on `JoinDate` shows **0%** Error and **0%** Empty.

### B3. East ("Last, First" names, dd-Mon-yyyy dates, tier codes, 1/0)

26. **Home → New Source → Text/CSV** → `customers_regional\customers_east.csv` → **Open** → **OK**. Rename the query `Customers_East`. Headers: `customer_id, customer_name, email, gender, birth_date, city, state, join_date, loyalty_tier_code, segment, marketing_opt_in`.
27. Delete the automatic **Changed Type** step as in step 16. All columns are now Text, which is what the date functions below expect.
28. Split the name with two custom columns. **Add Column → Custom Column**, name `LastName`:

    ```m
    = Text.BeforeDelimiter([customer_name], ",")
    ```

    **OK**. Again **Add Column → Custom Column**, name `FirstName`:

    ```m
    = Text.Trim(Text.AfterDelimiter([customer_name], ","))
    ```

    `Text.Trim` removes the space that follows the comma. (UI alternative: **Split Column → By Delimiter → Comma**, then **Transform → Format → Trim** on the second part, then rename.)
29. Parse the two dates with custom columns that state the pattern and culture. **Add Column → Custom Column**, name `BirthDate`:

    ```m
    = Date.FromText([birth_date], [Format = "dd-MMM-yyyy", Culture = "en-US"])
    ```

    And again, name `JoinDate`:

    ```m
    = Date.FromText([join_date], [Format = "dd-MMM-yyyy", Culture = "en-US"])
    ```

    Row 1 should read BirthDate **1985-10-08** and JoinDate **2015-08-09**. Select both new columns → **Home → Data Type → Date**.
30. Select `loyalty_tier_code` → **Home → Data Type → Whole Number**. Then **Add Column → Conditional Column**. **New column name** = `LoyaltyTier`. Build four clauses (use **Add Clause**), each with Column Name `loyalty_tier_code`, Operator `equals`:

    | If value | Output |
    |---|---|
    | 0 | None |
    | 1 | Bronze |
    | 2 | Silver |
    | 3 | Gold |

    **Else** = `null`. Click **OK**. The step M reads:

    ```m
    = Table.AddColumn(#"Changed Type1", "LoyaltyTier", each if [loyalty_tier_code] = 0 then "None" else if [loyalty_tier_code] = 1 then "Bronze" else if [loyalty_tier_code] = 2 then "Silver" else if [loyalty_tier_code] = 3 then "Gold" else null)
    ```

    Set `LoyaltyTier` → **Data Type → Text**. (Alternative taught in the lecture: a 4-row `TierLookup` table from Enter Data and a Left Outer merge; see Stretch goal 2.)
31. Select `marketing_opt_in` → **Home → Data Type → True/False**. Power Query converts `1` to `TRUE` and `0` to `FALSE` directly. Rename it `MarketingOptIn`.
32. Remove the columns you have replaced: select `customer_name`, `birth_date`, `join_date`, `loyalty_tier_code` → **Home → Remove Columns**.
33. Rename the rest: `customer_id` → `CustomerID`, `email` → `Email`, `gender` → `Gender`, `city` → `City`, `state` → `State`, `segment` → `Segment`. Select `CustomerID`, `FirstName`, `LastName`, `Email`, `Gender`, `City`, `State`, `Segment` → **Home → Data Type → Text**.
34. Click **Source** and parameterize:

    ```m
    = Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_east.csv"),[Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None])
    ```

35. Right-click **Customers_East → untick Enable load**.

> ✅ **Checkpoint B3:** **8,052** rows, **12** columns. Row 1: C000001 · Andrew · Evans · 1985-10-08 · 2015-08-09 · Bronze · TRUE. `LoyaltyTier` distribution shows **4** distinct values and no nulls (if everything is null, see Troubleshooting).

### B4. Append into CustomersAll

36. Select **Customers_West**. **Home → Append Queries → Append Queries as New** (the small arrow under the button opens the choice).
37. Choose **Three or more tables**. In the left list select `Customers_Central` and click **Add**, then `Customers_East` and **Add**. The right list reads West, Central, East. **OK**.
38. Rename the new query `CustomersAll`. Scroll right: there must be exactly **12** columns. A 13th or 14th column means a name in one staging query does not match; go back and fix the spelling (the extra column's header tells you which one).
39. Check the type icons. If any column shows **ABC123** (Any), the inputs had different types; set it now (`BirthDate`, `JoinDate` → Date, `MarketingOptIn` → True/False, the rest Text).

> 📷 _Screenshot: the Append dialog with Three or more tables selected and the three staging queries listed._

> ✅ **Checkpoint B4:** `CustomersAll` has **24,000** rows (10,465 + 5,483 + 8,052) and 12 columns. **Column distribution** on `LoyaltyTier` = **4** distinct (ignore the "unique" figure, which counts values occurring only once). **Column quality** on `JoinDate` = **0%** Empty, **0%** Error. Optional deeper check: hover the distribution bars or, after Close & Apply, build a table visual of Count of CustomerID by LoyaltyTier: None **10,737**, Bronze **7,318**, Silver **4,073**, Gold **1,872**.

### B5. Replace the original Customers query

40. In the Queries pane right-click the old **Customers** query (from `customers.csv`) → **Delete**. Power BI warns that the table and anything built on it will be removed; nothing in Labs 1–3 used it, so click **Delete**.
41. Rename **CustomersAll** to `Customers`. Make sure **Enable load** is ticked for it.
42. Select `Customers_West`, Ctrl-click `Customers_Central` and `Customers_East` → right-click → **Move To Group → New Group…** → `Staging` → **OK**.
43. **View → Query Dependencies**. Trace the three staging queries into `Customers` and `DataFolder` into every file query. Close the window.
44. **Home → Close & Apply**. Wait for the load. In **Table view** (left icon bar) select `Customers`; the status bar reads **24,000 rows**. Note that the `Data` pane does not list the three staging queries.
45. **File → Save As** `Meridian-L1-M04.pbix`. Keep saving as you go.

A note for later modules: the original `customers.csv` had a `Region` column that the regional extracts do not carry, so your `Customers` table has 12 columns and no `Region`. Nothing in Level 1 needs it: every region visual from Module 5 to the capstone uses `Stores[Region]`, which reaches Sales through the Sales → Stores relationship. (If you ever need a customer region, derive it from `State` with a small Enter Data lookup and a merge, exactly as you did for `CategoryManager` in Part C; the State → Region mapping is in `shared-data/data/L1-core/stores.csv`.)

> ✅ **Checkpoint B5:** Table view shows `Customers` with **24,000** rows and 12 columns; the Data pane shows `Customers`, `Dates`, `Products`, `Sales`, `StoreBudget2026`, `Stores` but no `Customers_West`/`Central`/`East`.

## Part C: Merge Products with a CategoryManager lookup (≈12 min)

Tomás wants each product to carry the name of its category manager. That table does not exist, so you type it.

46. **Home → Transform data**. **Home → Enter Data**. In the grid, rename the first column `Category` and the second `Manager` (double-click the header). Type these 7 rows:

    | Category | Manager |
    |---|---|
    | Camping | Harper Lindqvist |
    | Hiking | Devon Achebe |
    | Climbing | Rosa Kaminski |
    | Water Sports | Theo Marchetti |
    | Apparel | Imani Castellanos |
    | Footwear | Noor Haddad |
    | Accessories | Felix Brandt |

    **Name** = `CategoryManager`. **OK**. Set both columns to **Text** if they are not already.
47. Select **Products**. **Home → Merge Queries** (the top half of the button, which modifies Products rather than creating a new query).
48. In the dialog, click the **Category** column header in the Products preview. In the dropdown choose `CategoryManager`, then click its **Category** column. **Join Kind** = `Left Outer (all from first, matching from second)`. Leave fuzzy matching unticked. Read the message at the bottom: *The selection matches 343 of 343 rows from the first table*. **OK**.
49. A new column `CategoryManager` appears with the word *Table* in every cell. Click the **expand icon** (double arrow) in its header. **Untick (Select All Columns)**, tick **Manager** only, **untick Use original column name as prefix**. **OK**.
50. Diagnostic: in Applied Steps click the **gear icon** next to **Merged Queries**. Change **Join Kind** to `Left Anti (rows only in first)` → **OK**. The preview shows **0** rows: every product found a manager. Open the gear again and set it back to **Left Outer**.
51. Optional: right-click **CategoryManager → untick Enable load** and move it to the `Staging` group. The manager now lives on Products, so the lookup does not need to be a model table.

> 📷 _Screenshot: the Merge dialog with Category selected in both tables, Left Outer chosen, and the "343 of 343 rows" message._

> ✅ **Checkpoint C:** `Products` still has **343** rows; **Column quality** on `Manager` shows **0%** Empty. Switching the step to Left Anti shows **0** rows. (Products has 343 rows across 7 categories, 48–53 products each; e.g. Camping = 49, counted from `products.csv`.)

## Part D: Group By Sales and compare with Stores (≈12 min)

Marcus has a hunch that some stores barely register in the sales data. Count order lines per store and find out why.

52. Right-click **Sales** → **Reference**. Rename the new query `SalesByStore`. Its only step is `Source`, which is the `Sales` query itself; if Sales changes later, this summary follows. (The preview may take a few seconds: it evaluates all 58 monthly files.)
53. **Home → Group By**. Keep **Basic**. **Group by** = `StoreID`. **New column name** = `LineCount`, **Operation** = `Count Rows`. **OK**. The M reads:

    ```m
    = Table.Group(Source, {"StoreID"}, {{"LineCount", each Table.RowCount(_), Int64.Type}})
    ```

54. **Home → Merge Queries**. Click `StoreID` in SalesByStore, choose `Stores`, click its `StoreID`. Join Kind **Left Outer**. The message reads *40 of 40 rows*. **OK**.
55. Expand the `Stores` column: tick `StoreName`, `OpenDate`, `Region` only; untick the prefix option. **OK**.
56. Click the sort arrow on `LineCount` → **Sort Ascending**.
57. Read the top of the list. The three smallest counts belong to **S038 Meridian Portland (814, opened 2025-06-19)**, **S039 Meridian Tampa (1,345, opened 2024-07-19)** and **S037 Meridian Burlington (1,394, opened 2024-06-02)**. The next store, S024 Madison, has 2,252. The three newest stores simply have had less time to sell. At the other end, `WEB` has **73,590** lines.
58. Right-click **SalesByStore → untick Enable load**, move it to `Staging`. It is a check, not a model table.
59. **Home → Close & Apply**, then **Save**.

> 📷 _Screenshot: SalesByStore sorted ascending by LineCount with S038, S039, S037 at the top and their OpenDate values visible._

> ✅ **Checkpoint D:** `SalesByStore` has **40** rows. Bottom three by LineCount: S038 = **814**, S039 = **1,345**, S037 = **1,394**. WEB = **73,590**. All three low stores have an `OpenDate` in 2024 or 2025. (Method: group `sales_all.csv` by `StoreID` and count rows; the 58 monthly files hold the same 169,502 lines.)

## Wrap-up

- Save as `Meridian-L1-M04.pbix`.
- What you built: a `DataFolder` parameter used by the Products, Sales and Customers staging sources; three staging queries (load disabled) conformed to one 12-column schema and appended into a 24,000-row `Customers` table; `Products` with a `Manager` column from a Left Outer merge; a `SalesByStore` Group By check that explains the three low-volume stores.
- What's next: Module 5 opens this file and relates `Sales` to `Products`, `Stores`, `Customers` and `Dates` in a star schema. It expects `Customers` to be the appended table, `Products` to carry the `Manager` column, and the `DataFolder` parameter to exist. The load-disabled queries (`Products_Original`, the three `Customers_*` staging queries, `SalesByStore` and, if you disabled it, `CategoryManager`) do not appear as tables and need no attention.

## Stretch goals

1. **The odd file in the folder.** In File Explorer, copy the whole `sales_monthly` folder to a new folder `sales_monthly_test` next to it, then copy `messy\sales_2024-07_legacy_format.csv` into `sales_monthly_test`. In Power Query, **Home → New Source → More… → Folder**, browse to `sales_monthly_test`, **OK → Combine → Combine & Transform Data**, accept the sample file and **OK**. Check the row count and the Column quality of `OrderID`. Then fix it. — *Answer:* the combined query has **173,095** rows (169,502 + 3,593) and `OrderID`, `Quantity` and `LineTotal` are null for 3,593 rows (about 2% Empty), because Combine Files expands only the columns of the sample file and the legacy file calls them `Order No`, `Qty` and `Net Amount`. No error is raised. Fix: in Applied Steps click **Filtered Hidden Files1**, then on the `Name` column use the filter → **Text Filters → Does Not Contain…** → `legacy` → **OK** (accept *Insert step*). The row count returns to **169,502**. Excluding is correct here because the legacy file is a duplicate of July 2024, which `sales_2024-07.csv` already supplies. If it were the only copy of that month, you would conform it in its own query (rename the three columns, parse `Net Amount` with **Change Type → Using Locale → Decimal Number, English (United States)** to strip the `$` and thousands separator, parse the dates the same way) and append it. Delete the test query and its helper group when done, and do not point your real `Sales` query at the test folder.
2. **Tier mapping by merge instead of conditional column.** In `Customers_East`, replace step 30 with a lookup: **Enter Data** with columns `Code` (Whole Number) and `Tier` (Text), rows 0/None, 1/Bronze, 2/Silver, 3/Gold, named `TierLookup` (load disabled). Merge `Customers_East` with `TierLookup` on `loyalty_tier_code` = `Code`, Left Outer, expand `Tier`, rename to `LoyaltyTier`. — *Answer:* the match message reads *8,052 of 8,052 rows*; switching the merge to Left Anti gives 0 rows; `Customers` still appends to 24,000 rows with 4 distinct tiers. The merge approach scales to dozens of codes; the conditional column is quicker for four.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `CustomersAll` has 13 or more columns | A column name in one staging query does not match the others exactly (case, hyphen, space) | Read the extra column's header, go to that staging query and rename; Append matches by name only |
| *DataSource.Error: could not find file* after editing Source | Missing `&`, a trailing backslash in the parameter value, or a typo in the file part | Compare with the Answer key; the parameter value ends in `L1-core`, the file part starts with `\` |
| Central dates show *Error* after Change Type | Plain **Change Type → Date** used a non-US locale | Delete that step; use **Change Type → Using Locale → English (United States)** |
| `Date.FromText` gives *We couldn't parse the input* or *cannot convert type Date to Text* | The automatic Changed Type step already converted the column to Date, or the Format pattern is wrong (`mm` is minutes) | Delete the auto Changed Type step (step 27); use `dd-MMM-yyyy` with capital `MMM` |
| Every `LoyaltyTier` in East is null | Conditional column compared a number column to the text `"0"`, or `loyalty_tier_code` was still Text | Set `loyalty_tier_code` to Whole Number first, then compare to the number 0 |
| Some `Manager` values are null after the merge | A Category in `CategoryManager` is spelled differently or has a trailing space | Flip the merge to Left Anti to see which products failed; fix the lookup text (Trim/Clean) |
| Status bar says "1000 rows" or profiling based on top 1000 | Preview default | Click the status bar text → **Column profiling based on entire data set** |
| Deleting `Customers` warns about dependent items | Expected: the table was loaded in Module 2 | Click Delete; nothing in Labs 1–3 used it |

## Answer key

All formulas used in this lab, in order:

```m
// Part A: Products Source step (keep your own options record; the file is \products.csv only if you rejoined)
= Csv.Document(File.Contents(DataFolder & "\messy\products_export_raw.csv"),[Delimiter=",", Columns=13, Encoding=65001, QuoteStyle=QuoteStyle.None])
// Part A: Sales Source step
= Folder.Files(DataFolder & "\sales_monthly")

// Part B1: Customers_West Source
= Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_west.csv"),[Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None])

// Part B2: Customers_Central
// name split (UI: Split Column by Space, left-most) equals
= Text.BeforeDelimiter([Full Name], " ")
= Text.AfterDelimiter([Full Name], " ")
// dates with locale (written by Change Type → Using Locale)
= Table.TransformColumnTypes(#"Renamed Columns", {{"JoinDate", type date}, {"BirthDate", type date}}, "en-US")
// equivalent custom column form
= Date.FromText([JoinDate], [Format = "MM/dd/yyyy", Culture = "en-US"])
// tier casing (UI: Format → Capitalize Each Word)
= Text.Proper([LoyaltyTier])
// opt-in
= [Opt In] = "Y"
// Source
= Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_central.csv"),[Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None])

// Part B3: Customers_East
= Text.BeforeDelimiter([customer_name], ",")                 // LastName
= Text.Trim(Text.AfterDelimiter([customer_name], ","))       // FirstName
= Date.FromText([birth_date], [Format = "dd-MMM-yyyy", Culture = "en-US"])
= Date.FromText([join_date], [Format = "dd-MMM-yyyy", Culture = "en-US"])
= Table.AddColumn(#"Changed Type1", "LoyaltyTier", each if [loyalty_tier_code] = 0 then "None" else if [loyalty_tier_code] = 1 then "Bronze" else if [loyalty_tier_code] = 2 then "Silver" else if [loyalty_tier_code] = 3 then "Gold" else null)
= Csv.Document(File.Contents(DataFolder & "\customers_regional\customers_east.csv"),[Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None])

// Part B4: Append (written by Append Queries as New)
= Table.Combine({Customers_West, Customers_Central, Customers_East})

// Part C: merge and expand (written by the dialogs)
= Table.NestedJoin(#"Previous Step", {"Category"}, CategoryManager, {"Category"}, "CategoryManager", JoinKind.LeftOuter)
= Table.ExpandTableColumn(#"Merged Queries", "CategoryManager", {"Manager"}, {"Manager"})

// Part D: SalesByStore
= Sales                                                      // Source of the Reference
= Table.Group(Source, {"StoreID"}, {{"LineCount", each Table.RowCount(_), Int64.Type}})
= Table.NestedJoin(#"Grouped Rows", {"StoreID"}, Stores, {"StoreID"}, "Stores", JoinKind.LeftOuter)
= Table.ExpandTableColumn(#"Merged Queries", "Stores", {"StoreName", "OpenDate", "Region"}, {"StoreName", "OpenDate", "Region"})
```

Checkpoint values (method: counted with Python's `csv` module over the files in `shared-data/data/L1-core/`; the three regional files together reproduce `customers.csv` exactly, and sales lines per store come from grouping `sales_all.csv` by `StoreID`, which equals the 58 monthly files combined):

| Checkpoint | Expected |
|---|---|
| A | Products 343 rows; Sales 169,502 rows; parameter break/restore works |
| B1 | Customers_West 10,465 rows, 12 columns |
| B2 | Customers_Central 5,483 rows, 12 columns, 4 distinct tiers, 0 null JoinDate |
| B3 | Customers_East 8,052 rows, 12 columns, 4 distinct tiers, 0 null tiers |
| B4 | CustomersAll 24,000 rows; LoyaltyTier 4 distinct (None 10,737 / Bronze 7,318 / Silver 4,073 / Gold 1,872); JoinDate 0% empty |
| B5 | Table view: Customers 24,000 rows; no staging tables in the Data pane |
| C | Products 343 rows; Manager 0% empty; Left Anti = 0 rows |
| D | SalesByStore 40 rows; S038 814, S039 1,345, S037 1,394; WEB 73,590; total 169,502 |
| Stretch 1 | 173,095 rows before the filter, 169,502 after |
