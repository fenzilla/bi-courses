# Module 02 knowledge check: Power Query advanced

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: *Prepare the data*, with one from *Model the data* on incremental refresh prerequisites).

1. In the Advanced Editor, a query reads `let A = ..., B = ..., C = ... in C`. Which statement is true?
   - A. `C` must be the last step and the only one that can refer to `B`
   - B. Each step is separated by a comma, the last step has no comma, and `in` names the value the query returns
   - C. `in` introduces the data source the query reads from
   - D. Steps are evaluated top to bottom whether or not the final result depends on them

2. True or false: in `Table.TransformColumns(t, {{"Price", each _ * 1.1}})` the underscore refers to the whole current row.

3. Which M literal is a **record**?
   - A. `{"Camping", "Hiking"}`
   - B. `[Category = "Camping", Rows = 49]`
   - C. `#table({"A"}, {{1}})`
   - D. `type text`

4. **[PL-300]** You create a query that returns `(t as nullable text) as nullable text => Text.Proper(Text.Trim(t))` and want to apply it to the `ProductName` column of the Products query with no hand-written M. What do you use?
   - A. Transform → Format → Capitalize Each Word
   - B. Add Column → Invoke Custom Function, choosing the function and mapping `t` to `ProductName`
   - C. Home → Merge Queries with the function query
   - D. Transform → Run Python script

5. `fnParseDate` tries `yyyy-MM-dd`, then `MM/dd/yyyy`, then `dd-MMM-yyyy`, with the last attempt not wrapped in `try`. A row contains `31/12/2025`. What is the result in that cell?
   - A. 31 December 2025
   - B. 12 July 2025
   - C. null
   - D. An error value; the table still previews and the other rows are unaffected

6. **[PL-300]** After applying a custom function to a column, 40 rows show *Error*. You need the table to load with those 40 values replaced by null and no rows lost. Which is the most direct approach?
   - A. Home → Remove Rows → Remove Errors on the column
   - B. Transform → Replace Errors on the column, entering `null`
   - C. Home → Keep Rows → Keep Errors
   - D. Close & Apply; Power BI loads error cells as blanks automatically

7. True or false: a **step error** (yellow banner, warning triangle on the step) and a **cell error** (Error shown in one cell) are both handled by Transform → Replace Errors.

8. **[PL-300]** Against an Azure SQL table you apply, in order: filter `Region = "West"`, Add Index Column, Remove Columns, Group By `Category`. Refresh is slow. Which change restores the most folding?
   - A. Move the Group By step before the filter
   - B. Replace Remove Columns with Choose Columns
   - C. Move the Add Index Column step to the end, or remove it
   - D. Add Table.Buffer after the filter

9. Which of these sources can fold query steps?
   - A. A CSV file in a folder
   - B. An Excel workbook
   - C. A SQL Server or Azure SQL database
   - D. A JSON file from Web.Contents

10. **Scenario.** Sam reports that a dataflow-fed query is slow and asks you to prove where the time goes and whether any step is sent to the source. Which tool do you use and what do you look at? (2–3 sentences)

11. **[PL-300]** You are preparing a Sales table for incremental refresh. `OrderDate` is a Date column. Which filter step is correct?
    - A. Two Date parameters `Start` and `End`, and `[OrderDate] >= Start and [OrderDate] <= End`
    - B. Two Date/Time parameters `RangeStart` and `RangeEnd`, and `[OrderDate] >= Date.From(RangeStart) and [OrderDate] < Date.From(RangeEnd)`
    - C. Two Date/Time parameters `RangeStart` and `RangeEnd`, and `[OrderDate] >= RangeStart and [OrderDate] <= RangeEnd`
    - D. A single Date/Time parameter `RefreshFrom` and `[OrderDate] >= RefreshFrom`

12. **Scenario.** Lena's finance model filters a database table by a list of cost-centre codes that comes from an Excel file. The refresh fails with *Formula.Firewall: Query 'Costs' (step 'Filtered Rows') references other queries or steps, so it may not directly access a data source. Please rebuild this data combination.* Explain what happened and give two acceptable fixes. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | A `let` expression is a comma-separated list of named steps (no trailing comma) followed by `in` and the returned expression. Steps may reference any earlier step, and unused steps are not evaluated (M is lazy). |
| 2 | False | `Table.TransformColumns` calls the function once per **cell**, so `_` is the cell value. It is the whole row in `Table.AddColumn` and `Table.SelectRows`. |
| 3 | B | Square brackets with named fields make a record. A is a list, C a table, D a type literal. |
| 4 | B | Invoke Custom Function on the Add Column tab lists function queries and maps each parameter to a column or a value; it generates `Table.AddColumn(..., each fn([ProductName]))`. Option A changes case but does not use your function. |
| 5 | D | `MM/dd/yyyy` cannot read 31 as a month, so all three attempts fail; because the last `Date.FromText` is not wrapped in `try`, the cell holds an error. That is a cell error, not a step error, so the rest of the table is fine. |
| 6 | B | Replace Errors (`Table.ReplaceErrorValues`) swaps error values for the value you supply and keeps every row. A and C change the row set; D is wrong: rows with errors in loaded columns are **removed** on load and reported. |
| 7 | False | Replace Errors only handles cell errors. A step error means the step expression itself failed (missing file, renamed column, firewall) and must be fixed at the step or the source. |
| 8 | C | Folding stops at the first untranslatable step and never resumes. Add Index Column cannot be expressed in SQL, so Remove Columns and Group By run locally. Moving or removing it lets everything fold. Table.Buffer would stop folding itself. |
| 9 | C | Only sources with a query language fold. Files (CSV, Excel, JSON) are read in full and every step runs in the mashup engine. |
| 10 | — | Model answer: use Query Diagnostics (Tools → Start Diagnostics, refresh the preview, Stop Diagnostics, or Diagnose Step on one step). In the Aggregated table sort by Exclusive Duration to see which operations cost the most, and read the Data Source Query column: a native query there means the step folded, an empty column means it ran locally. The step folding indicators in Applied Steps and View Native Query give the same folding answer without timings. |
| 11 | B | Parameters must be named exactly RangeStart and RangeEnd and be Date/Time. The filter must be half-open (`>=` and `<`) so no row falls in two partitions, and a Date column must be compared with `Date.From(parameter)` because M will not compare Date with DateTime (option C also uses `<=`). |
| 12 | — | Model answer: the filter would fold the Excel-sourced codes into the SQL sent to the database, which sends data from one source to another; the two sources have no compatible privacy levels, so the data privacy firewall blocks the combination. Fixes: set both sources to Organizational under Data source settings → Edit Permissions → Privacy Level; or restructure so each source is read in its own staging query and the filter happens in a third query that references both. Do not use "Always ignore Privacy Level settings": it affects only the local machine and the error returns in the Service. |
