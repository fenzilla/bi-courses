# Module 08 knowledge check: Table calculations

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Exploring and analyzing data; Understanding Tableau concepts).

1. Where is a table calculation computed?
   - A. In the data source, as part of the query Tableau sends
   - B. In Tableau, on the aggregated query result (the marks in the view)
   - C. In the extract, when the .hyper file is created
   - D. In the Dashboard pane, when the sheet is added to a dashboard

2. True or false: a table calculation can take a row-level field such as `[Line Total]` as its direct input, for example `RUNNING_SUM([Line Total])`.

3. **[TDS]** In Tableau's order of operations, where do table calculations sit?
   - A. Before context filters and after extract filters
   - B. Between dimension filters and measure filters
   - C. After measure filters, as the last step
   - D. At the same stage as data source filters

4. How can you tell that a pill on a shelf carries a table calculation?
   - A. The pill turns red
   - B. The pill shows a small triangle (Δ) icon
   - C. The pill shows "#" before the field name
   - D. The pill is moved automatically to the Detail card

5. Which formula does the **Percent of Total** quick table calculation generate for `SUM([Line Total])`?
   - A. `SUM([Line Total]) / TOTAL(SUM([Line Total]))`
   - B. `SUM([Line Total]) / SUM([Line Total])`
   - C. `RUNNING_SUM(SUM([Line Total])) / 100`
   - D. `LOOKUP(SUM([Line Total]), 0) / SIZE()`

6. **[TDS]** You have Category on Rows, YEAR(Order Date) on Columns and SUM(Line Total) on Text with a Percent of Total table calc. You want each **year's column** to sum to 100%. Which Compute Using setting is correct?
   - A. Table (across)
   - B. Table (down)
   - C. Cell
   - D. Table (across then down)

7. True or false: in the Edit Table Calculation dialog with **Specific Dimensions** selected, the dimensions you tick are the partitioning fields and the ones you leave unticked are the addressing fields.

8. Which function returns the value of the mark two positions **before** the current one in the addressing direction?
   - A. `WINDOW_SUM(SUM([x]), -2, -2)`
   - B. `LOOKUP(SUM([x]), 2)`
   - C. `LOOKUP(SUM([x]), -2)`
   - D. `INDEX() - 2`

9. **[TDS]** A worksheet has Region and Store Name on Rows with a Rank table calculation on SUM(Line Total), computed using Table (down). A colleague moves Region from Rows to Columns and the ranks change. Why?
   - A. Table (down) addresses whatever is currently on Rows, so the direction changed when the pill moved
   - B. Rank cannot be used with two dimensions in a view
   - C. Moving a pill always resets a table calc to Table (across)
   - D. The data source was re-queried and returned different totals

10. What does **Add secondary calculation** in the Edit Table Calculation dialog do?
    - A. Adds a second measure to the view
    - B. Runs a second table calculation on the output of the first (a nested table calc)
    - C. Duplicates the worksheet with the same table calc
    - D. Creates a parameter that switches between two calculations

11. **[TDS] Scenario.** Marcus wants a category text table showing each category's percent of **total company revenue**, but asks you to hide the Accessories row because it belongs to another VP. When you drag Category to the Filters shelf and untick Accessories, every percentage changes. Explain why, and describe the approach that hides the row while keeping the percentages of the full total. (2–4 sentences)

12. **Scenario.** Lena builds a running total of monthly revenue on a continuous month axis and it correctly ends at $50,613,219.96. She drags YEAR(Order Date) to Color, opens Edit Table Calculation, chooses Specific Dimensions and ticks both *Year of Order Date* and *Month of Order Date*. Now every year's segment continues climbing to the same grand total instead of restarting in January. What is wrong, and what single change in the dialog fixes it? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Tableau runs the query first, then computes the table calc on the returned marks; the data source never sees it. |
| 2 | False | Table calcs take aggregates as input: `RUNNING_SUM(SUM([Line Total]))`. A raw field inside a table function gives the "cannot mix aggregate and non-aggregate" error. |
| 3 | C | Table calcs are the last step: extract → data source → context → dimension → measure → table calc. That is why a dimension filter changes a percent of total. |
| 4 | B | The Δ triangle on the pill marks a table calc; hovering the pill shows how it is computed. |
| 5 | A | `TOTAL` returns the aggregate computed over the whole partition; dividing by it gives percent of total. |
| 6 | B | Table (down) addresses Category (on Rows) and partitions by Year (on Columns), so the calc runs down each year's column and each column sums to 100%. Table (across) would make each category row sum to 100%. |
| 7 | False | It is the reverse: ticked dimensions are addressed (the direction); unticked dimensions partition (where the calc restarts). |
| 8 | C | `LOOKUP(expr, offset)` with a negative offset looks back; −2 is two marks before. Option A also evaluates to that single mark's value for SUM, but LOOKUP is the direct answer and the one the quick calcs use. |
| 9 | A | Table (down) and Table (across) are shortcuts tied to shelf position. Using Specific Dimensions → Store Name would have kept the rank meaning when Region moved. |
| 10 | B | The secondary calc is nested on the primary's output; running total of percent of total (a Pareto) is the classic case. Each has its own Compute Using. |
| 11 | — | Model answer: a dimension filter runs before table calculations in the order of operations, so Percent of Total is recomputed over the six remaining categories and the denominator shrinks (Water Sports rises from 39.20% to 41.50%). Instead create a table-calc filter `LOOKUP(MIN([Category]), 0)`, drag it to Filters and untick Accessories; because it is a table calc it runs after Percent of Total and only hides the mark, leaving every other share computed over the full total. |
| 12 | — | Model answer: ticking both dimensions makes Tableau address Year as well as Month, so there is a single partition (the whole table) and the running total never restarts. In Edit Table Calculation choose Specific Dimensions and untick **Year of Order Date** (leave Month of Order Date ticked); Year becomes a partition and each year restarts from zero, with 2025 ending at $11,815,659.61. |
