# Module 05 knowledge check: DAX IV — iterators and variables

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of that certification exam (objective: *Model the data → Create model calculations by using DAX*; *Optimize model performance*).

1. Which statement correctly describes how `SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] )` is evaluated?
   - A. It multiplies the sum of Quantity by the sum of UnitPrice
   - B. It evaluates the expression once per visible row of Sales in a row context, then sums the results
   - C. It creates a hidden calculated column at refresh time and sums it
   - D. It evaluates the expression once in the filter context and returns that value

2. True or false: `SUM ( Sales[LineTotal] )` and `SUMX ( Sales, Sales[LineTotal] )` return the same value in every filter context.

3. In `AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )`, what makes `[Total Revenue]` return the revenue of just the current order?
   - A. AVERAGEX filters the Sales table before each row
   - B. VALUES creates a relationship between OrderID and LineTotal
   - C. The measure's implicit CALCULATE performs context transition, turning the current OrderID into a filter
   - D. AVERAGEX always evaluates its expression at the order grain

4. **[PL-300]** You need a measure that returns the number of orders whose total revenue exceeds $1,000, respecting all slicers on the page. Which formula should you use?
   - A. `COUNTROWS ( FILTER ( Sales, Sales[LineTotal] > 1000 ) )`
   - B. `CALCULATE ( [Order Count], Sales[LineTotal] > 1000 )`
   - C. `COUNTROWS ( FILTER ( VALUES ( Sales[OrderID] ), [Total Revenue] > 1000 ) )`
   - D. `COUNTX ( Sales, IF ( Sales[LineTotal] > 1000, Sales[OrderID] ) )`

5. True or false: A variable declared with VAR at the top of a measure is re-evaluated every time it is referenced, so its value can change inside a later CALCULATE.

6. A measure is written as follows and placed on a card with no filters. What does it display?

   ```dax
   Revenue 2025 (test) =
   VAR Rev = [Total Revenue]
   RETURN
       CALCULATE ( Rev, Dates[Year] = 2025 )
   ```
   - A. $11,815,659.61, the 2025 revenue
   - B. $50,613,219.96, the grand total
   - C. BLANK, because Rev is out of scope inside CALCULATE
   - D. An error, because CALCULATE cannot take a variable as its first argument

7. **[PL-300]** A report shows `Weighted Avg Discount` by Store. For the Online store it displays 7.32% while `AVERAGE ( Sales[Discount] )` displays 7.31%; by Year the two differ by up to 0.1 points. Lena asks what the weighted version means. Which explanation is correct?
   - A. It is the same as the simple average but rounded differently
   - B. It weights each line's discount by the gross dollars of that line, so large lines count more than small ones
   - C. It averages the discount per order instead of per line
   - D. It excludes lines with a zero discount

8. Which function returns the first non-blank value from its arguments, making it the cleanest way to substitute a default?
   - A. IFERROR
   - B. ISBLANK
   - C. COALESCE
   - D. DIVIDE

9. True or false: `AVERAGEX ( VALUES ( Products[ProductID] ), [Total Revenue] )` filtered to a store that sold 308 of 343 products divides by 343.

10. **[PL-300]** A measure `SUMX ( Sales, IF ( Sales[Discount] > 0, Sales[LineTotal], 0 ) )` is slow on a 60-million-row Sales table. You must return the same result faster. What should you do?
    - A. Replace it with `CALCULATE ( SUM ( Sales[LineTotal] ), Sales[Discount] > 0 )`
    - B. Wrap the SUMX in IFERROR
    - C. Store the result in a VAR before the SUMX
    - D. Replace SUMX with SUM and keep the IF

11. **[PL-300]** You need a text value for a card that lists the three categories with the highest revenue in the current filter context, highest first, separated by commas. Which function must the formula use?
    - A. CONCATENATE
    - B. CONCATENATEX with TOPN and an ORDER BY argument
    - C. RANKX with a text format string
    - D. COMBINEVALUES

12. **Scenario.** Tomás asks for "average revenue per product in each category". A colleague proposes a calculated column on Products, `Product Revenue = CALCULATE ( [Total Revenue] )`, and a measure `AVERAGE ( Products[Product Revenue] )`. You propose `AVERAGEX ( VALUES ( Products[ProductID] ), [Total Revenue] )`. Explain which to choose and why, in 2–3 sentences, including how each behaves when a Year slicer is applied.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | An iterator evaluates its expression for each row of the (already filtered) table in a row context, then aggregates; nothing is stored. |
| 2 | True | SUM ( column ) is internally rewritten as SUMX over the column's table; the two are identical. |
| 3 | C | Measures carry an implicit CALCULATE; in a row context that triggers context transition, so the current row's values become filters. |
| 4 | C | The question is at order grain, so iterate VALUES ( OrderID ) and let the measure transition into each order; A, B and D test individual lines. |
| 5 | False | A VAR is evaluated once, in the context where it is declared, and is then a constant for the rest of the block. |
| 6 | B | Rev was snapshotted in the unfiltered context before CALCULATE ran, so CALCULATE receives a constant; the Year filter changes nothing. |
| 7 | B | Weighted Avg Discount = SUMX ( Discount × Qty × Price ) ÷ SUM ( Qty × Price ); each line's discount is weighted by its gross value. |
| 8 | C | COALESCE walks its arguments and returns the first that is not blank; IFERROR handles errors, ISBLANK only tests, DIVIDE handles zero/blank denominators. |
| 9 | False | AVERAGEX ignores rows whose expression returns BLANK, so it divides by the 308 products with revenue (Meridian Portland: $787.42, not $707.07). |
| 10 | A | A boolean filter in CALCULATE is applied by the storage engine in one scan; the IF forces per-row formula-engine work. D is invalid (SUM takes a column, not an expression). |
| 11 | B | CONCATENATEX ( TOPN ( 3, VALUES ( Products[Category] ), [Total Revenue] ), Products[Category], ", ", [Total Revenue], DESC ) builds the sorted string. |
| 12 | — | Model answer: choose the AVERAGEX measure. The calculated column is computed once at refresh with no filter context, so its value is each product's all-time revenue and does not change when a Year slicer is applied; the AVERAGE of it is therefore wrong for any filtered view and costs storage. The AVERAGEX measure iterates the products visible in the current context, transitions into each one's revenue for the selected year, and skips products with no sales in that period, so it responds to every slicer. |
