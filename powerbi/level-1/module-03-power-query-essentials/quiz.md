# Module 03 knowledge check: Power Query essentials

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: Prepare the data → Clean, transform and load the data).

1. In the Power Query editor, where do you find the list of transformations recorded for the selected query?
   - A. The Queries pane on the left
   - B. The Applied Steps list in the Query Settings pane on the right
   - C. The View tab of the ribbon
   - D. The data preview's column headers

2. True or false: Power Query edits the source CSV file on disk, so the cleaned values are saved back into `products_export_raw.csv`.

3. The **Transform** and **Add Column** tabs both offer *Split Column* and *Merge Columns*. What is the difference?
   - A. Transform works on text, Add Column works on numbers
   - B. Transform changes the selected column in place; Add Column keeps it and creates a new column
   - C. Add Column requires writing M; Transform does not
   - D. There is no difference; the buttons are duplicated for convenience

4. **[PL-300]** A column named *List Price* contains values such as `$34.99` and `79.99`. You change its data type to Fixed Decimal Number and several cells show *Error*. What should you do?
   - A. Change the type to Text and format the column as currency in the report
   - B. Replace `$` with nothing on the text column, then change the type
   - C. Use Remove Errors on the column
   - D. Change the locale of the column to English (United States)

5. Which data type should Lena's money columns (UnitCost, ListPrice, LineTotal) have, and why?
   - A. Decimal Number, because it holds the most digits
   - B. Whole Number, because it is the fastest
   - C. Fixed Decimal Number, because it stores exactly four decimal places with no floating point drift
   - D. Percentage, because prices are shown with two decimals

6. True or false: when you type `null` (without quotes) into the *Replace With* box of the Replace Values dialog, Power Query inserts the empty value rather than the four-letter text "null".

7. The Category column contains `water sports`, `Water Sports` and `WATER SPORTS`. Which single Format transform makes all three read `Water Sports`?
   - A. UPPERCASE
   - B. lowercase
   - C. Capitalize Each Word
   - D. Trim

8. **[PL-300]** A budget file has one row per store and columns *Budget Jan* through *Budget Dec*. You need one row per store per month with columns StoreID, Month and Budget, and the file may gain a column for a new year. Which approach is most robust?
   - A. Select the twelve month columns and choose Unpivot Columns
   - B. Select StoreID and choose Unpivot Other Columns
   - C. Select StoreID and choose Pivot Column
   - D. Transpose the table and promote headers

9. Column distribution under *Category* in the raw export shows 24 distinct values. After Trim and Capitalize Each Word it shows 7. Which statement is correct?
   - A. 17 rows were deleted
   - B. The 24 spellings were variants of 7 real values; no rows were removed
   - C. Remove Duplicates ran automatically
   - D. The profiling sample grew from 1,000 rows to the entire data set

10. True or false: by default the Column quality, distribution and profile tools compute their statistics on the first 1,000 rows of the query, and you can switch to the entire data set from the status bar at the bottom of the editor.

11. **Scenario.** Tomás's ERP team changes the export so that there are now **three** header lines instead of two. On refresh, the Products query shows an error on the *Trimmed Text* step saying the column *Category* was not found. Explain what happened and how you fix it without redoing the whole query. (2–3 sentences)

12. **Scenario.** Marcus wants a report page that shows each store's 2026 budget with the twelve months across the top. A colleague suggests using **Pivot Column** in Power Query on the StoreBudget2026 query so the table "looks right". What do you recommend and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Applied Steps lives in Query Settings on the right; click a step to see the data at that point. |
| 2 | False | Power Query records a recipe and produces a new table in the model; the source file is never modified. |
| 3 | B | Transform replaces the selected column; Add Column leaves it and adds the result as a new column. |
| 4 | B | The `$` makes the value non-numeric. Strip it with Replace Values while the column is still text, then set the type. Remove Errors would silently drop rows; Text cannot be summed; locale does not handle currency symbols. |
| 5 | C | Fixed Decimal Number (Currency.Type in M) is exact to four decimal places, the recommended type for money. Decimal Number is floating point and can drift. |
| 6 | True | The bare word `null` in the dialog is interpreted as the null value; that is how `N/A` becomes a real empty that converts cleanly to a number. |
| 7 | C | Capitalize Each Word (Text.Proper) upper-cases the first letter of every word and lower-cases the rest, so both words are fixed. UPPER and lower give the wrong case; Trim only removes spaces. |
| 8 | B | Unpivot Other Columns keeps the selected StoreID and unpivots everything else, so a new column next year is included automatically. A fixed selection of twelve columns would ignore it. |
| 9 | B | Distinct counts values, not rows; Trim and Capitalize Each Word change text, they never remove rows. |
| 10 | True | The status bar reads "Column profiling based on top 1000 rows"; click it to choose "based on entire data set". |
| 11 | — | Model answer: *Removed Top Rows* still skips 2 rows, so *Promoted Headers* now promotes the third junk line instead of the real header, and the column *Category* no longer exists for the next step. Click the gear icon next to *Removed Top Rows* (or edit `Table.Skip(Source, 2)` to `3` in the formula bar) and every later step works again, because steps replay on the corrected table. |
| 12 | — | Model answer: keep StoreBudget2026 tall (StoreID, Month, Budget) and build a **matrix** visual with StoreID on rows, Month on columns and Budget as the value; the matrix pivots for display with no transformation. Pivoting in Power Query would hide Month inside column names, so you could no longer slice or filter by month or relate the table to a date table in later modules. |
