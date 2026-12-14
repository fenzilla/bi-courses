# Module 07 knowledge check: DAX I — calculated columns and measures

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of that certification exam (objective: *Model the data → Create model calculations by using DAX*).

1. In DAX, what does `Sales[LineTotal]` refer to?
   - A. The cell in row "Sales" and column "LineTotal"
   - B. The `LineTotal` column of the `Sales` table
   - C. A measure named LineTotal
   - D. A named range called Sales

2. True or false: A calculated column is recomputed every time a user changes a slicer.

3. Which statement about measures is correct?
   - A. A measure stores one value per row of its home table
   - B. A measure can be placed on the axis of a bar chart
   - C. A measure is evaluated when a visual asks for it, in that cell's filter context
   - D. A measure must be created in the table whose columns it references

4. **[PL-300]** You need to let report users filter a slicer by product price band ("Under $50", "$50–$200", "Over $200"), derived from `Products[ListPrice]`. What should you create?
   - A. A measure that returns the band text
   - B. A calculated column on the `Products` table
   - C. A calculated column on the `Sales` table
   - D. A calculated table

5. `Sales` has 169,502 rows and 108,695 distinct `OrderID` values. Which formula returns the number of orders?
   - A. `COUNT ( Sales[OrderID] )`
   - B. `COUNTROWS ( Sales )`
   - C. `COUNTA ( Sales[OrderID] )`
   - D. `DISTINCTCOUNT ( Sales[OrderID] )`

6. True or false: `COUNTROWS` takes a table as its argument, while `COUNT` takes a column.

7. **[PL-300]** A matrix shows `[Total Revenue] / [Order Count]` by Store and Year. For a store that opened in 2025, the 2022 and 2023 cells display an infinity symbol. You must make those cells blank without filtering the matrix. What should you do?
   - A. Change `Order Count` to use `COUNTROWS`
   - B. Replace the expression with `DIVIDE ( [Total Revenue], [Order Count] )`
   - C. Convert the measure to a calculated column
   - D. Set the relationship between Stores and Sales to bidirectional

8. What does `DIVIDE ( [Gross Margin], [Total Revenue], 0 )` return when `Total Revenue` is blank?
   - A. An error
   - B. BLANK
   - C. 0
   - D. Infinity

9. A card shows `Total Revenue` = $50,613,219.96. You add a slicer on `Dates[Year]` and pick 2025; the card now reads $11,815,659.61. Which best describes what happened?
   - A. Power BI rewrote the formula to sum only 2025 rows
   - B. The slicer filtered `Dates`, the relationship propagated the filter to `Sales`, and `SUM` ran on the remaining rows
   - C. A calculated column for 2025 was added automatically
   - D. The measure's home table changed to `Dates`

10. **Scenario.** Lena asks for "Margin %" on a matrix by Year and wants the Total row to show the overall margin percentage for the company. A colleague proposes a calculated column `Sales[Line Margin %] = (Sales[LineTotal] - Sales[LineCost]) / Sales[LineTotal]` and averaging it in the matrix. Will this give Lena the number she wants? What should you build instead, and why? (2–3 sentences)

11. **[PL-300]** You create a measure `Gross Margin = Sales[LineTotal] - Sales[LineCost]` and receive the error "A single value for column 'LineTotal' in table 'Sales' cannot be determined." What is the cause?
    - A. The columns are hidden in report view
    - B. A measure has no row context, so a bare column reference cannot be resolved; the columns must be aggregated
    - C. `LineTotal` is formatted as text
    - D. The measure was created in the wrong table

12. **Scenario.** Marcus opens the model and finds measures named `Sum of LineTotal`, `rev_total`, `Sales OrderCnt` and `AOV`, scattered across the `Sales` and `Dates` tables. List three specific things you would change so a report builder who has never seen the model can find and understand the measures. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | `Table[Column]` always means "the Column column of the Table table"; DAX has no cell addresses. A measure reference has no table prefix: `[Total Revenue]`. |
| 2 | False | Calculated columns are computed once at data refresh and stored per row; only measures recompute when the filter context changes. |
| 3 | C | Measures compute at query time in the filter context of each visual cell. They store nothing (A), cannot be an axis or slicer (B), and can live in any table, such as `_Measures` (D). |
| 4 | B | Slicers need stored values, so a column is required; the band is a per-product attribute, so it belongs on the 343-row `Products` table, not on 169,502 `Sales` rows. |
| 5 | D | `COUNT`, `COUNTA` and `COUNTROWS` all return 169,502 because `OrderID` repeats on every line of an order; `DISTINCTCOUNT` returns 108,695. |
| 6 | True | `COUNTROWS ( Sales )` counts rows of a table; `COUNT ( Sales[Quantity] )` counts non-blank numeric values in a column. |
| 7 | B | Infinity means division by zero: before the store opened, `Order Count` is blank (treated as 0). `DIVIDE` returns BLANK for a zero or blank denominator. The other options do not address the division. |
| 8 | C | The optional third argument is the alternate result returned when the denominator is zero or blank; without it, `DIVIDE` returns BLANK. |
| 9 | B | The formula never changes. The slicer adds `Dates[Year] = 2025` to the filter context; the one-to-many Dates → Sales relationship filters `Sales`; `SUM` aggregates the rows left. |
| 10 | — | Model answer: No. Averaging per-line percentages gives a simple mean of line ratios, not total margin ÷ total revenue, so the Total row (and each year) will differ from the true 46.02%. Build a measure `Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )`: as a ratio of two measures it re-aggregates correctly in every cell, including the Total row, and uses no stored column. |
| 11 | B | In a measure there is no "current row", so `Sales[LineTotal]` alone has no single value. Write `SUM ( Sales[LineTotal] ) - SUM ( Sales[LineCost] )` or, better, `[Total Revenue] - [Total Cost]`. |
| 12 | — | Model answer (any three): move all measures into a dedicated `_Measures` table (Enter data, hide the column) so they appear at the top of the Data pane; rename to Title Case business names with no table prefixes or abbreviations (`Total Revenue`, `Order Count`, `Average Order Value`); replace the implicit `Sum of LineTotal` with an explicit measure and hide the raw numeric columns; set a format on every measure (Currency, Percentage, Whole number) so visuals inherit it; format the DAX in DAX Formatter style with a one-line comment. |
