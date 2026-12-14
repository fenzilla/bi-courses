# Module 09 knowledge check: Performance tuning

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (*Model the data: optimize model performance*).

1. Performance Analyzer shows a visual with DAX query 40 ms, Visual display 2,900 ms, Other 300 ms. What should you change first?
   - A. The measure's DAX
   - B. The visual itself (type, row count, formatting)
   - C. The relationships in the model
   - D. The Power Query steps

2. True or false: hiding a column in Report view reduces the size of the model in memory.

3. **[PL-300]** You have a 10-million-row fact table with a `TransactionTimestamp` column (date and time to the second). The model is too large. Which change reduces the model size the most while preserving the ability to analyse by date and by hour?
   - A. Change the column's data type to Text
   - B. Split the column into a Date column and a Time column, then remove the original
   - C. Create a calculated column that extracts the hour
   - D. Enable Auto date/time

4. Which Meridian column is the most expensive to store in VertiPaq, and why?
   - A. `Sales[LineTotal]`, because decimals cannot be compressed
   - B. `Sales[OrderLineID]`, because every row has a distinct text value
   - C. `Sales[Discount]`, because it is a fraction
   - D. `Stores[StoreName]`, because text is always expensive

5. In DAX Studio, Server Timings shows Total 2,400 ms, FE 2,100 ms, SE 300 ms, SE queries 345. What does this profile indicate?
   - A. The storage engine is the bottleneck; add more columns to the model
   - B. The formula engine is doing most of the work, probably in a loop; rewrite the measure
   - C. The cache was warm; results are unreliable
   - D. The model has too few relationships

6. True or false: `CALCULATE ( [Total Revenue], Sales[Discount] > 0 )` and `SUMX ( Sales, IF ( Sales[Discount] > 0, Sales[LineTotal], 0 ) )` return the same value, but only the second one produces a CallbackDataID in the storage engine query.

7. **[PL-300]** A report page has 24 visuals and users report that every slicer change takes several seconds. Without changing the model, which two actions most directly reduce the number of queries per interaction? (Choose the best pair.)
   - A. Add an Apply all slicers button and reduce the number of visuals
   - B. Enable bidirectional cross-filtering and add bookmarks
   - C. Convert all measures to calculated columns and add a tooltip page
   - D. Switch the model to DirectQuery and enable Auto date/time

8. Why does `MAXX ( VALUES ( Products[ProductID] ), [Total Revenue] )` outperform `MAXX ( Products, SUMX ( FILTER ( Sales, Sales[ProductID] = Products[ProductID] ), Sales[LineTotal] ) )`?
   - A. VALUES returns fewer products
   - B. The measure reference triggers context transition, so the storage engine answers all products in one grouped scan instead of scanning Sales once per product
   - C. MAXX is faster than SUMX
   - D. It does not; they perform identically

9. **Scenario.** Lena asks for `Average Order Value`. A colleague wrote `AVERAGEX ( Sales, CALCULATE ( SUM ( Sales[LineTotal] ), ALLEXCEPT ( Sales, Sales[OrderID] ) ) )`, which runs slowly and returns $590.85. The reference value is $465.64. What is wrong, and what should the measure be? (2–3 sentences)

10. **[PL-300]** Which setting creates hidden date tables for every date column in the model and should normally be disabled when a dedicated date table exists?
    - A. Mark as date table
    - B. Auto date/time
    - C. Time intelligence
    - D. Query reduction

11. What does VertiPaq Analyzer's **Dictionary** size for a column tell you?
    - A. The number of rows in the table
    - B. The memory used by the list of distinct values for a dictionary-encoded column; large dictionaries mean high cardinality
    - C. The time taken to refresh the column
    - D. The number of relationships using the column

12. **[PL-300]** **Scenario.** Sam reports that the nightly refresh of the Meridian model has grown from 4 to 25 minutes, while report pages still respond quickly. Which of the following should you investigate first, and which Level 3 feature ultimately addresses it? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Visual display dominates; the query is fast. This is the render clock: fix the visual, not the DAX or the model. |
| 2 | False | Hidden columns are still loaded and compressed. Only removing the column in Power Query shrinks the model. |
| 3 | B | A timestamp to the second is near-unique; a Date column has a few thousand values and a Time column at most 86,400 (1,440 at minute grain). Both compress well. Text makes it worse; a calculated column adds size; Auto date/time adds hidden tables. |
| 4 | B | OrderLineID has 169,502 distinct text values, one per row: a huge dictionary and no runs. LineTotal has only 1,997 distinct values and Discount 7. |
| 5 | B | High FE share and hundreds of SE queries mean the formula engine is driving per-item work. Restructure the measure so the SE can filter and aggregate in one scan. |
| 6 | True | Both return $25,574,280.16. The IF inside SUMX cannot be evaluated by the SE, so it calls back to the FE per row (CallbackDataID), and the result is not cached. The boolean filter becomes a WHERE clause. |
| 7 | A | Each visual is one query per interaction; fewer visuals means fewer queries, and an Apply button turns several slicer changes into one round of queries. The other pairs add work or change the model. |
| 8 | B | `[Total Revenue]` contains an implicit CALCULATE; context transition filters Sales to the current product and the SE returns all 343 sums from one GROUP BY scan. The nested FILTER version scans Sales once per product and materialises rows for the FE. |
| 9 | — | Model answer: the measure iterates `Sales` (169,502 lines) and averages each line's order total, so multi-line orders are over-weighted; the correct denominator is orders, not lines. Use `AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )` (Module 05's `Average Order Value (X)`), which iterates the 108,695 distinct orders, uses context transition and returns $465.64; Level 1's `DIVIDE ( [Total Revenue], [Order Count] )` is equally correct. It is also faster because the SE answers it with one grouped scan. |
| 10 | B | Auto date/time builds a hidden `LocalDateTable_` for every date column. With a marked Dates table it only adds size. Turn it off under Options → Current file → Data Load. |
| 11 | B | Dictionary-encoded columns store distinct values once; the dictionary size grows with cardinality. It is the first number to read when hunting for the biggest columns. |
| 12 | — | Model answer: this is the refresh clock, not query or render. Investigate Power Query first: query folding (does the source do the work?), unnecessary columns, and whether the whole 169,502-row (or growing) fact is reloaded every night. Incremental refresh, built on the RangeStart/RangeEnd parameters from Module 2 and taught in Level 3, refreshes only recent partitions and addresses it. Large semantic model format helps capacity limits but not refresh time by itself. |
