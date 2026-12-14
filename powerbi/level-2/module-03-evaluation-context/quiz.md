# Module 03 knowledge check: DAX II — evaluation context

Answer all questions, then check the key at the bottom. Most questions ask you to **predict** a value; write the number down before you look. Questions marked **[PL-300]** are written in the style of that certification exam. Assume the Meridian model from Lab 3: Sales (169,502 lines, unique `OrderLineID`) related many-to-one to Products (343), Stores (40), Customers (24,000) and Dates, all single direction; `Total Revenue = SUM ( Sales[LineTotal] )` = $50,613,219.96.

1. You add a calculated column to Sales: `Line Share = Sales[LineTotal] / SUM ( Sales[LineTotal] )`. What does it show on a line whose LineTotal is $100?
   - A. The line's share of its order
   - B. 100 / 50,613,219.96, the line's share of all revenue
   - C. 1, because the row context restricts SUM to this row
   - D. An error: a column cannot mix a bare column reference with SUM

2. True or false: a row context exists in a measure placed in a card visual.

3. Which of these creates a row context?
   - A. A slicer on Products[Category]
   - B. The Filters pane
   - C. `SUMX ( Sales, ... )`
   - D. `CALCULATE ( ... )` in a measure

4. **[PL-300]** You need a calculated column on Products that returns each product's lifetime revenue. Which formula is correct?
   - A. `SUM ( Sales[LineTotal] )`
   - B. `CALCULATE ( SUM ( Sales[LineTotal] ) )`
   - C. `RELATED ( Sales[LineTotal] )`
   - D. `SUMX ( Products, Sales[LineTotal] )`

5. A matrix has Products[Category] on rows and Dates[Year] on columns with `Total Revenue` in values. What does the cell Camping × 2025 show, and how many filters does its filter context contain from the matrix?
   - A. $7,476,682.82; one filter
   - B. $1,718,974.56; two filters
   - C. $11,815,659.61; one filter
   - D. $1,718,974.56; one filter, because Year and Category combine into one

6. In the same matrix, what does the grand total (bottom-right) cell show for `Rows In Context = COUNTROWS ( Sales )`?
   - A. 169,502
   - B. The sum of all 35 inner cells, which may differ from 169,502
   - C. Blank, because no filter is applied
   - D. 35, one per cell

7. True or false: `Sales[Category] = RELATED ( Products[Category] )` works as a calculated column on Sales because the relationship is many-to-one from Sales to Products and RELATED follows it from the many side.

8. You write a calculated column on Customers: `Lines = COUNTROWS ( RELATEDTABLE ( Sales ) )`. Customer C000001 has 6 order lines. What does the row show?
   - A. 169,502
   - B. 6
   - C. 1
   - D. Blank

9. **[PL-300]** A measure is defined as `Avg Product Revenue = AVERAGEX ( Products, [Total Revenue] )`. In the model, 343 products all have sales. On a card with no filters, the measure returns:
   - A. $50,613,219.96
   - B. $147,560.41
   - C. $298.60
   - D. $465.64

10. The same measure is rewritten as `AVERAGEX ( Products, SUM ( Sales[LineTotal] ) )`. Now it returns:
    - A. $50,613,219.96
    - B. $147,560.41
    - C. 343 × $50,613,219.96
    - D. An error, because SUM cannot be used inside AVERAGEX

11. **[PL-300]** A table `Promo` has no unique key and contains two identical rows (PromoCode SPRING10, Discount 0.10). You add the calculated column `CALCULATE ( SUM ( Promo[Discount] ) )`. What does each of those two rows show, and why?
    - A. 0.10, because CALCULATE filters by the current row only
    - B. 0.20, because context transition filters by every column value and both rows match
    - C. Blank, because duplicate rows cannot be transitioned
    - D. An error: circular dependency

12. True or false: in `COUNTROWS ( FILTER ( Products, Products[ListPrice] > Products[ListPrice] ) )` written as a calculated column on Products, the first `Products[ListPrice]` refers to the inner FILTER row and the second refers to the outer calculated-column row.

13. **[PL-300]** You want to test a new measure's results grouped by Products[Category] without adding anything to the model or building a visual. Which approach fits?
    - A. Create the measure, build a matrix, then delete the measure
    - B. In DAX query view, use `DEFINE MEASURE` followed by `EVALUATE SUMMARIZECOLUMNS ( Products[Category], ... )`
    - C. Add a calculated table with `SUMMARIZE` and view it in Table view
    - D. Use Performance Analyzer to copy the visual's query

14. **Scenario.** Tomás Reyes has a Category × Year matrix with `Total Revenue` and a Region slicer set to West. He adds your `Is Category Filtered = ISFILTERED ( Products[Category] )` measure and is surprised that the grand total row says *False* even though "Region is filtering everything". Explain in 2–3 sentences why it says False and what would have to change in the model for it to say True.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The numerator reads the current row (row context); SUM has no filter context in a calculated column and returns the grand total, so every line shows its share of all revenue. |
| 2 | False | Row context exists only in calculated columns and inside iterators. A measure on a card has filter context (possibly empty) and no row context. |
| 3 | C | Iterators (SUMX, AVERAGEX, FILTER, ADDCOLUMNS) create a row context for each row they visit. Slicers, the Filters pane and CALCULATE create or modify filter context. |
| 4 | B | CALCULATE performs context transition: the current Products row becomes a filter that flows to Sales, so SUM returns that product's revenue. A returns the grand total; C is invalid (RELATED goes many-to-one and Sales is the many side); D iterates Products but Sales[LineTotal] has no row. |
| 5 | B | Two filters: Products[Category] = Camping and Dates[Year] = 2025. They flow to Sales and leave 5,277 lines summing to $1,718,974.56 (REFERENCE_NUMBERS year × category). |
| 6 | A | The grand total has no matrix filters, so COUNTROWS counts the whole Sales table. The inner cells also sum to 169,502 here, but the total is a separate evaluation, not a sum of cells. |
| 7 | True | RELATED is used in a row context on the many side and walks the active many-to-one relationship to return a single value from the one side. |
| 8 | B | RELATEDTABLE is CALCULATETABLE in disguise: it transitions the current Customers row into a filter and returns that customer's 6 Sales rows. |
| 9 | B | The measure reference carries a hidden CALCULATE, so each product row transitions and returns its own revenue; the average of 343 non-blank values that sum to $50,613,219.96 is $147,560.41. |
| 10 | A | Without CALCULATE there is no transition; each of the 343 iterations returns the grand total and their average is the grand total. (C would be the SUMX result.) |
| 11 | B | Context transition filters by all column values of the current row. Two identical rows produce a filter matching both, so the SUM is 0.10 + 0.10 = 0.20 on each. Give the table a unique key. |
| 12 | False | Both references resolve to the innermost row context, the FILTER row. The comparison is always false, FILTER returns an empty table and COUNTROWS returns blank. Use a VAR (or EARLIER) to reach the outer row. |
| 13 | B | DAX query view runs EVALUATE queries against the model; DEFINE MEASURE creates a query-scoped measure that does not change the model. SUMMARIZECOLUMNS groups by Category and evaluates the measure per group. |
| 14 | — | Model answer: the grand total cell has no matrix filter on Category, and the Region slicer filters Stores, which flows to Sales through the one-to-many relationship but does not continue up to Products, because filters travel only from the one side to the many side. ISFILTERED ( Products[Category] ) therefore sees no filter and returns False. It would return True only if a filter reached Products, for example by making the Sales → Products relationship bidirectional (which Module 01 advised against) or by adding a Category slicer. |

**Certification mapping.** Questions 4, 9, 11 and 13 map to PL-300 *Model the data*: "Create calculated columns", "Implement measures using DAX" (including CALCULATE and iterators), and "Use DAX query view to evaluate and troubleshoot DAX expressions".
