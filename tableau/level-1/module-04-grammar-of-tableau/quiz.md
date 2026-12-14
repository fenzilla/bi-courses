# Module 04 knowledge check: The grammar of Tableau

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Understanding Tableau concepts / Exploring and analyzing data).

1. You drag `Line Total` to Columns and `Category` to Rows. What does Tableau do with `Line Total`?
   - A. Lists every one of the 169,502 values as a separate header
   - B. Wraps it in SUM and draws one bar per Category
   - C. Converts it to a dimension
   - D. Asks you which aggregation to use

2. **[TDS]** Which statement about dimensions and measures is correct?
   - A. Dimensions are always text fields and measures are always numeric fields
   - B. A field's role is fixed by its data type and cannot be changed
   - C. Dimension and measure are roles: a numeric field such as `Product ID` can be used as a dimension
   - D. Measures create headers and dimensions create axes

3. **[TDS]** A pill on the Columns shelf is green. What does that tell you?
   - A. The field is a measure
   - B. The field is continuous and will produce an axis
   - C. The field is a date
   - D. The field has been filtered

4. True or false: converting `SUM(Quantity)` to Discrete on a shelf turns its axis into text headers without changing the numbers.

5. Dana asks "how many customers have ever bought from us?" You put `Customer ID` on Text and get 169,502. What went wrong?
   - A. The relationship to Customers is broken
   - B. Tableau used COUNT, which counts rows; you need COUNTD, which counts distinct values
   - C. The view needs `Order Date` on Rows first
   - D. Customer ID must be converted to a measure first

6. **[TDS]** You place `Store Name` on Rows and `Category` on the Label property. Every mark shows an asterisk (*). Why?
   - A. Category has null values
   - B. Label aggregates dimensions with ATTR, and each store sells several categories, so there is no single value
   - C. The label font is too small to display the text
   - D. Category must be placed on Rows before it can be labelled

7. A bar chart has `Category` on Rows and `SUM(Line Total)` on Columns (7 marks). Which of the following changes the number of marks?
   - A. Adding `Region` to Tooltip
   - B. Adding `Region` to Filters and keeping all values ticked
   - C. Adding `Region` to Detail
   - D. Changing SUM to AVG

8. True or false: unticking **Analysis → Aggregate Measures** makes every underlying row its own mark, so you should filter the view down first.

9. **[TDS]** You want a single line showing revenue for each of the 58 months from January 2022 to October 2026. Which `Order Date` option on Columns is correct?
   - A. The discrete (blue) Month date part
   - B. The continuous (green) Month date value
   - C. YEAR with the + sign expanded to QUARTER and MONTH
   - D. Exact Date converted to Discrete

10. Which of these cannot be done with Show Me, and so must be built by hand?
    - A. A bar chart from one dimension and one measure
    - B. A scatter plot from two measures
    - C. A dual-axis combination chart (bars and a line on one view)
    - D. A highlight table from two dimensions and one measure

11. **Scenario.** Tomás wants the Category bar chart ordered by total units sold, but the chart must keep showing revenue, and the order must stay correct when next month's data arrives. Which approach do you take and why? (2–3 sentences)

12. **Scenario.** Lena says the stacked bar you sent her "doesn't add up" to her spreadsheet totals for Water Sports by Region. Describe how you would check whether the problem is in the numbers or in the picture, naming the Tableau feature you would use and the reference value you expect for Water Sports / Online. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Measures are aggregated by default; SUM is the default aggregation, and Category as a dimension gives one mark per value. |
| 2 | C | Role is a choice, not a type: right-click → Convert to Dimension/Measure. Identifiers like Product ID are numeric but used as dimensions. |
| 3 | B | Green = continuous = axis. Blue = discrete = headers. Pill color says nothing about dimension vs measure on its own. |
| 4 | True | Discrete/continuous is independent of aggregation; the SUM is unchanged, only the rendering (headers instead of an axis). |
| 5 | B | COUNT counts non-null rows (169,502); COUNTD(Customer ID) = 22,726 buyers. |
| 6 | B | ATTR returns the value if unique within the mark, otherwise *. A dimension pill on Rows would instead change the level of detail (280 rows). |
| 7 | C | Detail adds a dimension to the level of detail (7 × 5 = 35 marks). Tooltip and Filters do not change it; changing the aggregation changes the values, not the mark count. |
| 8 | True | With aggregation off, every row is a mark; on the full table that is 169,502 marks. The lab filters to Bozeman, February 2025 (8 lines). |
| 9 | B | A continuous date value truncated to month gives one point per month in time. The date part collapses all years into 12 months; expanded YEAR gives nested headers, not a line. |
| 10 | C | Show Me offers single-mark-type charts from field counts; dual axis, bar-in-bar and other combinations are built manually (Module 05). |
| 11 | — | Model answer: right-click the Category pill → Sort... → Sort By Field, choose Quantity with SUM, descending. The Field sort can use a measure that is not in the view, so revenue stays on the axis, and because it is a rule rather than a manual order it re-evaluates when data changes. Apparel (34,451 units) comes first and Water Sports (27,084) last. |
| 12 | — | Model answer: right-click the sheet tab → Duplicate as Crosstab to see the same Category × Region level of detail as a text table (or use Analysis → View Data). Compare the cells to REFERENCE_NUMBERS.md: Water Sports / Online should be $8,479,866.43 and the Water Sports total $19,838,886.94. If the crosstab matches, the numbers are right and the issue is the picture (for example a hidden sort or a different Region definition in Lena's sheet); if not, check the Sales–Stores relationship key. |
