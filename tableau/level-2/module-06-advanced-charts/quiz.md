# Module 06 knowledge check: Advanced chart types

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Explore and analyze data — create advanced chart types, use table calculations and LOD expressions, add analytics objects).

1. In Tableau, what is a bump chart technically made of?
   - A. A built-in "Bump" mark type found in Show Me
   - B. A rank table calculation on Rows with a reversed axis, usually as a Line + Circle dual axis
   - C. A line chart with Rank on Color
   - D. A Gantt bar sized by rank

2. True or false: in a bump chart of category rank by year, the rank table calculation should compute using **Year of Order Date**.

3. **[TDA]** You build a waterfall of monthly revenue change using Gantt Bar marks on a running total. The bars appear to float *above* the running-total line instead of reaching down to the previous month's total. What is the most likely cause?
   - A. The axis is not reversed
   - B. Size holds the positive change; it must be the negative of the change
   - C. The running total should use WINDOW_SUM instead of RUNNING_SUM
   - D. Gantt bars require a date on Columns

4. A slope chart is the right choice when:
   - A. You have five or more time periods
   - B. You have exactly two periods and want to show how each item's value moved between them
   - C. The items have no natural order
   - D. You want to show the share of a whole

5. **[TDA]** In a Pareto chart of products, the cumulative line is `RUNNING_SUM(SUM([Line Total])) / TOTAL(SUM([Line Total]))` on a dual axis with the bars. Which statement is correct?
   - A. The two axes should be synchronized so the line and bars share a scale
   - B. The two axes should not be synchronized, because one is in dollars and the other is a percentage
   - C. The line must be computed using Table (down)
   - D. The reference line at 80% belongs on the dollar axis

6. Which expression on Size makes a Gantt bar span the correct number of days on a day-level date axis, given row-level `[Promo Start]` and `[Promo End]`?
   - A. `DATEDIFF('day', [Promo Start], [Promo End])`
   - B. `DATEDIFF('month', [Promo Start], [Promo End])`
   - C. `[Promo End] - [Promo Start]` as a string
   - D. `COUNTD([Order Date])`

7. True or false: `{FIXED [Promo Code] : MIN([Order Date])}` returns the same start date for a promo code whether or not Year is also in the view.

8. **[TDA]** You are building a bullet graph of store revenue against target from a model where Sales and Targets are separate fact tables related through shared Stores and Dates tables. You filter with `YEAR([Order Date]) = 2025` and every store shows attainment near 25%. Why?
   - A. The reference line scope is Per Pane
   - B. The filter on Order Date reaches Sales only; the target still sums all years. Filter on the shared Dates table's Year instead
   - C. SUM(Target Revenue) must be on Rows, not Detail
   - D. Distribution bands always divide the target by four

9. Why is the classic Tableau donut chart described as a trick?
   - A. Because MIN(0) secretly computes the share of each slice
   - B. Because it needs a Tableau extension
   - C. Because MIN(0) on Rows only invents an axis so two pie marks cards can be stacked; the inner pie just covers the centre and adds no analysis
   - D. Because donuts are not allowed in Tableau Public

10. **[TDA]** Which pair of calculations lays seven categories into a trellis with four columns, with the first panel in column 0 of row 0?
    - A. `INDEX() % 4` and `INDEX() / 4`
    - B. `(INDEX() - 1) % 4` and `INT((INDEX() - 1) / 4)`, both discrete and computed using Category
    - C. `RANK() % 4` and `RANK() / 4`
    - D. `SIZE() % 4` and `FIRST() / 4`

11. **Scenario.** Lena asks for a KPI tile showing 2025 margin % against 2024 with an arrow. You compute `[Margin % CY] - [Margin % PY]` and get 0.0007. How should you label it, and how do you produce and colour the arrow? (2–3 sentences)

12. **Scenario.** Priya asks for a Sankey of revenue flowing from the 7 categories to the 5 regions "like the one on the Tableau community site". You know how to densify data with a helper table and draw a sigmoid. What do you recommend, and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | There is no bump mark type; it is RANK/RANK_DENSE on Rows, Category on Color, a reversed axis and usually a Line + Circle dual axis. |
| 2 | False | Ranks must compare categories within each year, so Compute Using is Category only (Specific Dimensions), partitioned by Year. |
| 3 | B | A Gantt bar extends from the axis value in the direction of Size; a positive size draws upward from the running total. Size must be `-[Change]`. |
| 4 | B | Two periods, one line per item, values at both ends; more periods call for a line or bump chart. |
| 5 | B | Dollars and percent share no scale; synchronizing would flatten the line. Both calcs compute along Product Name; the 80% line goes on the percent axis. |
| 6 | A | Gantt Size is measured in axis units; a day axis needs days. Months would make bars about 30× too short. |
| 7 | True | FIXED ignores the view's dimensions; only the dimensions declared in the braces matter. To get a per-year start, declare `YEAR([Order Date])` inside the FIXED. |
| 8 | B | Only the shared Dates dimension filters both facts; 2025 actuals against five years of targets is roughly a quarter. Check SUM(Target Revenue) = 12,578,883 for 2025. |
| 9 | C | A constant aggregate gives both pies the same position for a dual axis; the second axis does no analysis. Tableau has pie marks but no donut mark. |
| 10 | B | INDEX starts at 1, so subtract 1; remainder gives the column, integer division the row; both must be discrete and compute using Category only. |
| 11 | — | Model answer: label it as a change in percentage points, "+0.07 pts" (46.09% vs 46.01%), not as a growth percentage, because margin % is a ratio and its change is a difference. Produce the arrow with `IF [Margin Change] >= 0 THEN UNICHAR(9650) ELSE UNICHAR(9660) END` on Label and colour with a separate discrete sign field (Up/Down) on Color, so you get two fixed colours rather than a gradient. |
| 12 | — | Model answer: show her a sorted bar or a grouped bar chart of category by region first, because 7 × 5 = 35 ribbons makes a Sankey hard to read and the question (which categories sell where) is answered faster by bars. If she still wants the Sankey, build the simplified two-step version (helper table with Path 1 and 49 plus bins to densify; sigmoid `1/(1+EXP(-T))` with Line marks on Path and running % of total on Size), flag that it is fragile, and check whether her Tableau Cloud release offers a native Sankey chart type. |
