# Module 04 knowledge check: DAX VII — advanced patterns

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (objective in brackets).

1. Tomás wants an *ABC Class* slicer on his Products page, and he also wants the classes to recompute when he filters to a single year. Which statement is correct?
   - A. One dynamic measure can do both
   - B. A slicer needs a column, which is computed at refresh and is therefore static; recomputing under filters needs a measure, which cannot be a slicer. Build both
   - C. A calculation group can make the calculated column dynamic
   - D. Setting the column's summarization to "Don't summarize" makes it recompute at query time

2. True or false: in the `Revenue by Band` measure, `SUMX ( 'Price Bands', CALCULATE ( [Total Revenue], FILTER ( VALUES ( Sales[UnitPrice] ), ... ) ) )`, a slicer on `Dates[Year]` has no effect because `Price Bands` is disconnected.

3. **[PL-300 · Model the data: create calculated columns]** You write a calculated column on `Products` that iterates `Products` again with an iterator and calls the measure `[Total Revenue]` inside it. The column returns the current product's own revenue for every iterated row. Why?
   - A. Measures cannot be referenced in calculated columns
   - B. Context transition converts both row contexts on `Products` into filters and their intersection is the current product; use a table built without context transition (for example `GROUPBY` with `CURRENTGROUP`) or `ALL`-based filters instead
   - C. `SUMX` always returns the first row's value in a calculated column
   - D. The column must be created in Power Query

4. In the cohort retention matrix, the "Months Since = 0" column should equal the cohort size. For the Jan 2024 cohort it shows 164 at month 0 but the row for month 3 shows 164 as well. What is the most likely error?
   - A. `EOMONTH` was given `CohortStart` instead of the shifted `PeriodStart`
   - B. The `Months Since` table is related to `Dates`
   - C. `DISTINCTCOUNT` should be `COUNTROWS`
   - D. `EDATE` should be `DATEADD`

5. **Scenario.** Priya reports that the yearly *Lost Customers* values (4,074 · 5,662 · 6,210 · 8,450) do not add up to the total row. She asks you to "fix the total". What do you tell her? (2–3 sentences)

6. True or false: `TREATAS ( OrdersWithChosen, Sales[OrderID] )` applies a table of order IDs as a filter on `Sales[OrderID]` even though no relationship exists between the variable table and `Sales`.

7. In the basket-affinity measure, why does the pattern need a second, disconnected copy of `Products` (`Products Filter`)?
   - A. Because the `Products` table is too large to slice
   - B. Because one table cannot carry two independent filters (the chosen product and the companion product) at the same time
   - C. Because `SELECTEDVALUE` only works on calculated tables
   - D. Because `TREATAS` requires its source table to be disconnected

8. **[PL-300 · Develop a data model: create calculated tables and measures]** A measure converts revenue to EUR with `SUMX ( VALUES ( Dates[Date] ), [Total Revenue] * LOOKUPVALUE ( ExchangeRates[Rate], ExchangeRates[RateDate], Dates[Date], ExchangeRates[ToCurrency], "EUR" ) )`. Three dates in the period have no rate row. What happens to the result?
   - A. LOOKUPVALUE raises an error and the visual shows an error icon
   - B. The three days contribute BLANK to the sum, so the converted total is silently lower than it should be
   - C. The engine uses the previous day's rate automatically
   - D. The measure returns BLANK for the whole period

9. Lena asks why "2025 revenue in EUR" differs between the daily-rate measure (€11,309,440.71) and the average-rate measure (€11,276,473.83). Which explanation is correct?
   - A. One of the two measures has a rounding bug
   - B. The daily method weights each day's rate by that day's revenue; the average method weights every day equally. Meridian's revenue is concentrated in July and December, so the two differ
   - C. The average-rate measure ignores the year filter
   - D. LOOKUPVALUE returns the rate of the first day of the year

10. **[PL-300 · Model the data: create hierarchies / parent-child]** `Employees[Path]` for Heidi Lee is `E0001|E0002|E0003|E0008`. Which expression returns `E0003`?
    - A. `PATHLENGTH ( Employees[Path] )`
    - B. `PATHITEM ( Employees[Path], 3 )`
    - C. `PATHCONTAINS ( Employees[Path], "E0003" )`
    - D. `PATHITEMREVERSE ( Employees[Path], 3 )`

11. **[PL-300 · Visualize and analyze: hierarchies in a matrix]** A matrix on the `Org Hierarchy` shows "Dana Whitfield" again as a child of Dana Whitfield, with the full company revenue. Which change in the measure fixes it?
    - A. Replace `PATHITEM` with `PATHLENGTH` in the Level columns
    - B. Compute the browse depth with `ISINSCOPE` on each level; when it exceeds the depth of the node in scope, return BLANK so the matrix hides the row
    - C. Set the Level columns' default summarization to None
    - D. Make the Employees–Stores relationship bidirectional

12. **Scenario.** Marcus wants a daily chart of "orders open at end of day" (placed but not shipped) for the WEB store, and he has a `Stores[StoreID]` slicer on the page. A colleague proposes `COUNTROWS ( FILTER ( ALL ( Sales ), Sales[OrderDate] <= MAX ( Dates[Date] ) && Sales[ShipDate] > MAX ( Dates[Date] ) ) )`. What is right and what is risky about it, and what would you write instead? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Slicers, axes and legends need columns, computed at refresh; query-time recomputation needs a measure, which cannot be a slicer. The standard answer is a static column plus a dynamic measure. |
| 2 | False | `VALUES ( Sales[UnitPrice] )` and `[Total Revenue]` are evaluated in the current filter context, so the Year slicer reduces both. Only the band table is disconnected. |
| 3 | B | Context transition turns every active row context into a filter; two row contexts on the same table intersect to the current row. Build the per-product table with `GROUPBY`/`CURRENTGROUP` (no transition) or clear the filters explicitly. |
| 4 | A | `EOMONTH ( CohortStart, 0 )` makes every column's range end in the cohort month itself, so month 3 counts the same customers as month 0. The range must be `PeriodStart` to `EOMONTH ( PeriodStart, 0 )`. |
| 5 | — | Model answer: the total row evaluates the measure once over the whole date range, not as a sum of the years; set-based measures (built from distinct customer IDs with EXCEPT/INTERSECT) are non-additive by design, because summing the years would count the same customer several times. The total is correct; if she wants a sum of yearly values, that is a different number and should be labelled as such. |
| 6 | True | `TREATAS` creates a virtual relationship: it applies the values of a table expression as a filter on the target column(s), with no physical relationship required. |
| 7 | B | The chosen product (from the slicer) and the companion product (on the rows) are two filters on the same fact. One `Products` table can only hold one filter per column, so the chosen product comes from a disconnected copy and is pushed onto `Sales[ProductID]` inside the measure. |
| 8 | B | A missing lookup returns BLANK, revenue × BLANK is BLANK, and `SUMX` skips it: the day disappears from the total without any error. Ship a `Days Without Rate` check and fill gaps upstream or with the last available rate. |
| 9 | B | Daily conversion is a revenue-weighted average of the rates; the simple average weights all 365 days equally. The 0.29 % gap on 2025 EUR comes from rates on the heavy July and December days. |
| 10 | B | `PATHITEM` returns the item at the given position counting from the root (left). `PATHLENGTH` returns 4, `PATHCONTAINS` returns TRUE, `PATHITEMREVERSE ( ..., 3 )` returns `E0002`. |
| 11 | B | The repeated name is the fill-down for a short path. Comparing the `ISINSCOPE`-based browse depth with the node's depth and returning BLANK hides the rows deeper than the node really is. |
| 12 | — | Model answer: the two-date filter is correct, because the active relationship only filters by OrderDate and open orders need both dates tested; `MAX ( Dates[Date] )` correctly gives the end of the day on the axis. The risk is `ALL ( Sales )`, which removes every filter on the fact's expanded table, including the WEB slicer and any Products or Customers filter; it only "works" here because store sales ship same-day and are never open. Prefer `CALCULATE ( COUNTROWS ( Sales ), REMOVEFILTERS ( Dates ), Sales[OrderDate] <= AsOf, Sales[ShipDate] > AsOf )` with `AsOf` in a variable, which removes only the date filter. |
