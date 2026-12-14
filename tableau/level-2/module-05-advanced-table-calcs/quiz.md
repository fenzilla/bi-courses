# Module 05 knowledge check: Advanced table calculations

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Explore and analyze data; Create content).

1. A formula contains `RUNNING_SUM(SUM([Line Total]) / TOTAL(SUM([Line Total])))`. How many Compute Using settings does this pill have?
   - A. One; Compute Using applies to the whole formula
   - B. Two; the Nested Calculations drop-down lists RUNNING_SUM and the inner TOTAL separately
   - C. Three; one each for RUNNING_SUM, SUM and TOTAL
   - D. None; nested calcs always use Table (across)

2. True or false: `WINDOW_SUM(SUM([Line Total]), -11, 0)` on the first mark of a partition returns null because the window is incomplete.

3. **[TDA]** You need revenue for the twelve months ending at each month on a continuous monthly axis. Which formula is correct?
   - A. `WINDOW_SUM(SUM([Line Total]), -12, 0)`
   - B. `WINDOW_SUM(SUM([Line Total]), -11, 0)`
   - C. `RUNNING_SUM(SUM([Line Total]))`
   - D. `WINDOW_SUM(SUM([Line Total]), -12, -1)`

4. **[TDA]** Marcus wants year-over-year growth as a single line on a continuous MONTH(Order Date) axis. The Quick Table Calculation *Percent Difference* compares with the previous month. What is the minimal change?
   - A. Switch Compute Using to Table (down)
   - B. Change the LOOKUP offset from −1 to −12 in the generated formula
   - C. Add YEAR(Order Date) to Color
   - D. Replace LOOKUP with PREVIOUS_VALUE

5. What does the argument of `PREVIOUS_VALUE(0)` mean?
   - A. The offset: look 0 marks back
   - B. The value returned on the first mark of each partition, where there is no previous value
   - C. The field whose previous value is returned
   - D. The partition index

6. True or false: `RUNNING_SUM(SUM([x]))` and `WINDOW_SUM(SUM([x]), FIRST(), 0)` return identical results.

7. Which expression is true only on the last mark of each partition?
   - A. `INDEX() = SIZE()`
   - B. `LAST() = 0`
   - C. `FIRST() = 0`
   - D. Both A and B

8. **[TDA]** Four stores have revenue 500, 400, 400, 300. Which function returns 1, 2, 2, 3?
   - A. RANK
   - B. RANK_UNIQUE
   - C. RANK_DENSE
   - D. RANK_MODIFIED

9. A view has Region and Store Name on Rows, Percent of Total on SUM(Line Total) computed by Store Name, and a filter `INDEX() <= [Top N]` computed by Store Name. With Top N = 3, what is the denominator of each store's percent?
   - A. The three visible stores in its region
   - B. All stores in its region, because the table-calc filter hides marks after the percent is computed
   - C. All 40 stores
   - D. The three visible stores across all regions

10. **[TDA]** A `LOOKUP(SUM([Line Total]), -12)` comparison is correct for most stores but lands on the wrong month for one store after a month in which that store had no sales. What fixes it?
    - A. Change the offset to −11
    - B. Right-click the date pill and choose Show Missing Values so the empty month exists as a mark
    - C. Add Store Name to Context
    - D. Replace LOOKUP with a FIXED LOD

11. **Scenario.** Lena wants each customer's lifetime revenue placed into $500 bands and used as a filter on several sheets. A colleague proposes `RUNNING_SUM(SUM([Line Total]))` computed by Customer ID. Which approach should you take and why? (2–3 sentences)

12. **Scenario.** Tomás complains that the Product Pareto sheet takes several seconds to render and asks whether a table-calc filter on `INDEX()` would speed it up. What do you tell him? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Every table function in a formula is addressed separately; here RUNNING_SUM and TOTAL each appear in Nested Calculations (SUM is an ordinary aggregate, not a table calc). |
| 2 | False | A window that reaches before the first mark simply gets shorter; the first mark returns its own value. That is why the lab hides the first eleven points with `INDEX() > 11`. |
| 3 | B | Offsets are inclusive and 0 is the current mark, so −11 to 0 is twelve marks. −12 to 0 is thirteen; −12 to −1 excludes the current month; RUNNING_SUM has no moving start. |
| 4 | B | The quick calc already uses LOOKUP; on a monthly axis the same month last year is twelve marks back. Table (down) needs a Year dimension on Rows; Color would partition, not offset. |
| 5 | B | PREVIOUS_VALUE returns the calculation's own previous result; its argument is the seed used on the first mark. |
| 6 | True | RUNNING_ functions are WINDOW_ functions with the start pinned to FIRST() and the end at the current mark. |
| 7 | D | LAST() is 0 on the last mark, and INDEX() equals SIZE() there too. FIRST() = 0 is the first mark. |
| 8 | C | RANK_DENSE closes the gap after a tie. RANK gives 1, 2, 2, 4; RANK_MODIFIED 1, 3, 3, 4; RANK_UNIQUE 1, 2, 3, 4. |
| 9 | B | Table-calc filters run last in the order of operations and only hide marks; the percent of total was computed over all stores in the partition (e.g. Grand Rapids stays 13.43% of Central). |
| 10 | B | LOOKUP counts marks, not months; a missing month shifts every later offset. Domain padding restores the empty month. −11 is simply wrong; context and FIXED do not create the missing mark. |
| 11 | — | Model answer: use an LOD, `{FIXED [Customer ID] : SUM([Line Total])}`, and bin it. A table calc exists only at mark level in one view, cannot be binned or used as a dimension filter, and changes when the view changes; a FIXED LOD is a row-level value computed in the query that every sheet can bin and filter. |
| 12 | — | Model answer: no. A table-calc filter runs after the full query returns and after every table calc is computed, so it hides marks without reducing the work. The sheet is slow because 343 marks with nested RUNNING_SUM/TOTAL are computed locally; to speed it up reduce marks (e.g. an ordinary Top filter on Product Name, or aggregate to Subcategory) or precompute with a FIXED LOD. |
