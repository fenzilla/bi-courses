# Module 03 knowledge check: Level of Detail expressions I

Answer all questions, then check the key at the bottom. Most questions ask you to **predict** what a view will show; work them out before you check. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Explore and analyze data; Create calculations, including LOD expressions).

1. A worksheet has **Category** on Rows and **AVG(Line Total)** on Text. The Meridian data is at order-line grain. What does the Water Sports row show?
   - A. The average order value of orders containing Water Sports ($984.12)
   - B. The average order line value for Water Sports lines ($909.71)
   - C. The average revenue per Water Sports product
   - D. The average revenue per customer who bought Water Sports

2. True or false: in `{FIXED [Order ID] : [Line Total]}` the expression after the colon is valid because Line Total is numeric.

3. **[TDA]** Which expression returns, on every row, the earliest order date of that row's customer, regardless of the dimensions in the view?
   - A. `MIN({INCLUDE [Customer ID] : [Order Date]})`
   - B. `{FIXED [Customer ID] : MIN([Order Date])}`
   - C. `WINDOW_MIN(MIN([Order Date]))`
   - D. `{EXCLUDE [Customer ID] : MIN([Order Date])}`

4. A bar chart has **Region** on Columns and `AVG({INCLUDE [Store ID] : SUM([Line Total])})` on Rows. Predict the Online bar.
   - A. $21,886,208.83, because Online has one store so the average store equals the region total
   - B. $465.64, the average order value
   - C. $1,265,330.50, the average of all 40 stores
   - D. The bar is blank because INCLUDE needs Store ID in the view

5. In the same chart you change the wrapper from AVG to SUM. What happens to the Central bar?
   - A. It stays at $766,296.14
   - B. It becomes $6,130,369.16, identical to SUM(Line Total) for Central
   - C. It becomes 8, the number of stores
   - D. Tableau shows an error because SUM cannot wrap an INCLUDE expression

6. **[TDA]** A text table has **Region** on Columns and **Category** on Rows, with `SUM({EXCLUDE [Category] : SUM([Line Total])})` on Text. What is in the Water Sports / Online cell?
   - A. $8,479,866.43, Water Sports revenue in Online
   - B. $19,838,886.94, Water Sports revenue in all regions
   - C. $21,886,208.83, total Online revenue, repeated on every category row of the Online column
   - D. $50,613,219.96, the grand total

7. True or false: an EXCLUDE expression wrapped in MIN gives a different result from the same expression wrapped in SUM when each mark corresponds to exactly one value at the coarser level.

8. **[TDA]** A view contains `% of Total (fixed) = SUM([Line Total]) / SUM({FIXED : SUM([Line Total])})`, Region on Rows, and an ordinary (non-context) Region filter set to West only. Predict the West row.
   - A. 100%
   - B. 18.22% (West revenue divided by the company total)
   - C. 0%, because FIXED cannot see filtered rows
   - D. An error: a table-scoped LOD cannot be used with a filter

9. You right-click the Region filter from question 8 and choose **Add to Context**. Predict the West row now.
   - A. Still 18.22%
   - B. 100%
   - C. 43.24%
   - D. The pill turns grey but the number does not change until you refresh the extract

10. **[TDA]** In Tableau's order of operations, which statement is correct?
    - A. FIXED, INCLUDE and EXCLUDE are all computed after dimension filters
    - B. FIXED is computed after context filters but before dimension filters; INCLUDE and EXCLUDE after dimension filters
    - C. All LOD expressions are computed before context filters
    - D. LOD expressions are computed last, together with table calculations

11. `Order Value = {FIXED [Order ID] : SUM([Line Total])}`. You drag Order Value to Text on an otherwise empty sheet; Tableau wraps it as **AVG(Order Value)**. Predict the number and explain in one sentence.
    - A. $465.64, the average order value
    - B. $590.85, higher than the average order value because every order's total is repeated on each of its lines, so multi-line orders are weighted by their line count
    - C. $298.60, the average line value
    - D. $50,613,219.96, because FIXED with no view dimensions returns the grand total

12. Which of these can you do with `Order Value` from question 11 that you could **not** do with `{INCLUDE [Order ID] : SUM([Line Total])}`? Choose the best answer.
    - A. Wrap it in AVG
    - B. Right-click it and choose Create → Bins, then use the bins as a dimension for a histogram
    - C. Use it in a tooltip
    - D. Put it on Color as a continuous measure

13. **[TDA]** A workbook blends Returns (secondary) onto Sales (primary) with a paperclip on Order Line ID. You add `{FIXED [Order ID] : SUM([Refund Amount])}` from the secondary source and get the error *Cannot blend the secondary data source because one or more fields use an unsupported aggregation*. What is the best fix?
    - A. Wrap the LOD in ATTR
    - B. Change FIXED to INCLUDE
    - C. Replace the blend with a relationship between Sales and Returns (Module 1), so the LOD is computed in a single data source
    - D. Add Order ID to the Filters shelf and set it to context

14. **Scenario.** Marcus asks for two things on one dashboard: (1) a running total of monthly revenue for 2026, and (2) a histogram of how many orders fall into each $100 band of order value. Which tool do you use for each, and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The view is at Category level and the data at line level; AVG averages the lines that feed each mark. The order level exists only if you create it with `{FIXED [Order ID] : SUM([Line Total])}`. |
| 2 | False | The expression after the colon must be an aggregate (SUM, MIN, COUNTD, …); a bare field is a syntax error. |
| 3 | B | FIXED on Customer ID with MIN gives one date per customer, attached to every row, independent of the view. A is invalid (no aggregate inside), C is a table calc that depends on the view, D goes the wrong direction. |
| 4 | A | INCLUDE Store ID computes revenue at Region × Store; Online has a single store (WEB), so the average store is the whole region: $21,886,208.83. |
| 5 | B | SUM of the eight Central store totals is simply Central revenue, $6,130,369.16. Wrapping an INCLUDE in SUM returns you to the view-level aggregate, a useful sanity check. |
| 6 | C | EXCLUDE Category removes Category from the view's level: Region only. The Online total is replicated on every category row in that column. |
| 7 | False | Each mark sees exactly one coarser value, so SUM, MIN, MAX, AVG and ATTR of it are identical. |
| 8 | B | FIXED is computed before ordinary dimension filters, so the denominator stays at $50,613,219.96 and West = 9,223,765.26 / 50,613,219.96 = 18.22%. |
| 9 | B | Context filters run before FIXED. The denominator becomes West revenue, so West is 100%. |
| 10 | B | Extract → data source → context filters → (sets/conditional/Top N) → FIXED → dimension filters → INCLUDE/EXCLUDE → measure filters → table calcs. |
| 11 | B | $590.85. A FIXED result is row-level and repeated on each line; AVG over 169,502 lines weights a 3-line order three times. The true AOV is `SUM([Line Total]) / COUNTD([Order ID])` = $465.64. |
| 12 | B | Only FIXED results are row-level values that Tableau can bin and use as a dimension. INCLUDE/EXCLUDE results are aggregates that depend on the view. |
| 13 | C | LOD expressions are not supported on a blended secondary data source. Relationships (or a join) put both tables in one data source, where the LOD works. |
| 14 | — | Model answer: the running total is positional (each month plus the months before it as laid out in the view), so use the table calculation `RUNNING_SUM(SUM([Line Total]))`. The histogram needs each order's total as a row-level value to bin, which only `{FIXED [Order ID] : SUM([Line Total])}` provides; create bins of 100 on it and count distinct Order ID. A table calc cannot be binned or used as a dimension, and an LOD cannot see neighbouring marks. |
