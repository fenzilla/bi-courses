# Module 04 knowledge check: Power Query intermediate

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: *Prepare the data*).

1. You have three queries with the same kind of rows (one customer per row) and want one tall table. Which operation do you use?
   - A. Merge Queries with Full Outer join
   - B. Append Queries
   - C. Group By
   - D. Create relationships in Model view

2. True or false: Append Queries matches columns by their position (first column to first column), so the column names do not need to agree.

3. **[PL-300]** You merge `Products` (343 rows) with a `CategoryManager` lookup (7 rows, one per category) on `Category` using a Left Outer join and expand `Manager`. The result has 343 rows but 49 `Manager` values are null. What is the most likely cause?
   - A. Left Outer drops unmatched rows, so the nulls are from the lookup side
   - B. One category value is spelled or spaced differently in the lookup than in Products
   - C. The lookup must be the first table in a Left Outer merge
   - D. Enter Data tables cannot be used in merges

4. Which join kind returns only the rows of the first table that have **no** match in the second table?
   - A. Inner
   - B. Full Outer
   - C. Left Anti
   - D. Right Anti

5. After a merge, each cell of the new column shows the word "Table". What do you do next?
   - A. Change the column type to Text
   - B. Click the expand (double-arrow) icon in the column header and choose the columns you need
   - C. Delete the column; the merge has already copied the data
   - D. Run Close & Apply; the tables are expanded on load

6. The East file has `loyalty_tier_code` as a whole number (0–3). You build a conditional column with the rule *if loyalty_tier_code equals "1" then Bronze* and so on, but every row falls to the Else value. Why?
   - A. Conditional columns cannot read number columns
   - B. You compared a number column to the text "1"; the rule never matches
   - C. The Else branch always wins when there are more than three rules
   - D. The column must be renamed `LoyaltyTier` first

7. **[PL-300]** Central's `Joined` column holds text such as `03/02/2012` meaning 2 March 2012. Which approach produces correct dates on any machine regardless of its Windows regional settings?
   - A. Change Type → Date
   - B. Change Type → Using Locale → Date, English (United States)
   - C. Change the operating system's region to United States and refresh
   - D. Set the type to Text and format it as a date in the visual

8. Which M expression returns `Andrew` from the text `Evans, Andrew` in column `customer_name`?
   - A. `Text.BeforeDelimiter([customer_name], ",")`
   - B. `Text.Trim(Text.AfterDelimiter([customer_name], ","))`
   - C. `Text.Proper([customer_name])`
   - D. `Text.Split([customer_name], " ")`

9. True or false: a query with **Enable load** unticked still runs whenever another query references it, but it does not create a table in the data model.

10. You created `SalesByStore` as a **Reference** of `Sales` and added a Group By. Later you add a filter to `Sales`. What happens to `SalesByStore`?
    - A. Nothing; a Reference is an independent copy
    - B. It picks up the filter, because its first step is the `Sales` query
    - C. It shows an error until you rebuild the Group By
    - D. Power Query converts it to a Duplicate automatically

11. **[PL-300]** Which statement about query folding is correct?
    - A. Steps on a CSV file fold as long as they come before any custom column
    - B. If **View Native Query** is greyed out for a step, that step is not being translated to the source's native query
    - C. Folding happens only in DirectQuery mode
    - D. Adding an index column is the best first step to enable folding

12. **Scenario.** Sam from IT copies `sales_2024-07_legacy_format.csv` into the `sales_monthly` folder "for safekeeping". Your Sales query refreshes with no errors, but the model now has 3,593 extra rows with null `OrderID` and null `LineTotal`. Explain in 2–3 sentences what happened and what you would do about it.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Same kind of rows stacked vertically is an append; merge adds columns, Group By summarises, relationships do not stack rows. |
| 2 | False | Append matches by column **name**; differently named columns end up side by side with nulls. |
| 3 | B | Left Outer keeps every product; a null Manager means that product's Category found no equal key, almost always a spelling, casing or trailing-space difference. |
| 4 | C | Left Anti = first-table rows with no partner; Right Anti is the reverse; Inner keeps only matches. |
| 5 | B | A merge produces a nested table column that must be expanded; untick the prefix option while you are there. |
| 6 | B | Comparisons must agree on type; compare the whole-number column to the number 1, not the text "1". |
| 7 | B | Using Locale writes the culture into the step (equivalent to `Date.FromText(..., "en-US")`), so the query is portable. |
| 8 | B | After the comma comes `" Andrew"` with a leading space; `Text.Trim` removes it. A returns the last name. |
| 9 | True | Disabled load only stops the query becoming a model table; dependants still evaluate it. |
| 10 | B | A Reference starts from the output of the original, so upstream changes flow through. A Duplicate would not. |
| 11 | B | View Native Query is enabled only while every step up to that point folds; files never fold; folding applies to Import refresh too; index columns break folding. |
| 12 | — | Model answer: Combine Files applies the sample file's structure to every file, so the legacy file's `Order No`, `Qty` and `Net Amount` columns were dropped and the expected `OrderID`, `Quantity`, `LineTotal` came back null for its 3,593 rows; no error is raised. Because the legacy file duplicates July 2024, which `sales_2024-07.csv` already covers, filter it out of the file list (e.g. remove rows where `Name` contains "legacy") before the Combine step, and confirm the row count returns to 169,502. If the odd file held unique data, conform it in a separate query and append it instead of editing Transform Sample File. |
