# Module 07 knowledge check: Calculated fields I

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Exploring and analyzing data → creating calculated fields).

1. **[TDS]** Which formula returns the number of days between an order and its shipment?
   - A. `DATEADD('day', [Order Date], [Ship Date])`
   - B. `DATEDIFF('day', [Order Date], [Ship Date])`
   - C. `DATEPART('day', [Ship Date] - [Order Date])`
   - D. `DATETRUNC('day', [Ship Date]) - [Order Date]`

2. True or false: a calculated field changes the underlying CSV file so that other workbooks can use it.

3. You type `[Line Total] / SUM([Line Total])` and the status line shows a red triangle. What is the message, and what is the simplest fix that validates?
   - A. "Reference to undefined field"; drag the field in from the Data pane
   - B. "Cannot mix aggregate and non-aggregate arguments with this function"; aggregate the left side: `SUM([Line Total]) / SUM([Line Total])`
   - C. "Expected END"; add `END` to the formula
   - D. "Division by zero"; wrap the denominator in `ZN()`

4. **[TDS]** Lena needs Margin % by Region, weighted correctly by revenue. Which formula should the calculated field contain?
   - A. `AVG([Gross Margin] / [Line Total])`
   - B. `SUM([Gross Margin] / [Line Total])`
   - C. `SUM([Gross Margin]) / SUM([Line Total])`
   - D. `[Gross Margin] / [Line Total]`

5. Which pill label tells you a calculation contains its own aggregate function, so you cannot change its aggregation from the pill menu?
   - A. `SUM(…)`
   - B. `AGG(…)`
   - C. `ATTR(…)`
   - D. `CNTD(…)`

6. True or false: `CASE [Unit Price] WHEN < 50 THEN "Under $50" END` is a valid Tableau calculation.

7. **[TDS]** You need the text "July" from an Order Date of 2025-07-15 for a label. Which function returns it?
   - A. `DATEPART('month', [Order Date])`
   - B. `DATETRUNC('month', [Order Date])`
   - C. `DATENAME('month', [Order Date])`
   - D. `MONTH([Order Date])`

8. The calculation `"FY" + YEAR([Order Date])` will not validate. Why, and how do you fix it?
   - A. `YEAR` is an aggregate; wrap it in `ATTR`
   - B. You cannot concatenate a string and an integer; wrap the year in `STR()`
   - C. String literals must use single quotes
   - D. `+` is not allowed with strings; use `&` instead

9. Which statement about `ZN()` and `IFNULL()` is correct?
   - A. Both work on any data type and return 0 for nulls
   - B. `ZN` replaces a null number with 0; `IFNULL` replaces a null of any type with a value you choose
   - C. `ZN` tests for nulls and returns True/False; `IFNULL` returns 0
   - D. They are identical; `ZN` is the older name

10. **[TDS]** Where in the Data pane do you set a calculated field to always display as a percentage with two decimals, so every new sheet inherits it?
   - A. Right-click the field → Default Properties → Number Format…
   - B. Right-click the field → Edit… and add `ROUND(…, 4)`
   - C. Format → Font on any worksheet
   - D. Analysis → Aggregate Measures

11. **Scenario.** Priya asks for a quick check of average revenue per order on one sheet, "no need to clutter the workbook". Later she decides it belongs on every dashboard. What is the fastest workflow in Tableau, and what do you do at the second step? (2–3 sentences)

12. **Scenario.** Marcus wants stores split into "Small", "Medium" and "Large" based on `SquareFeet` thresholds of 8,000 and 14,000, and he wants to use the result on Color and as a filter. Would you write it with `IF` or `CASE`, will it be a dimension or a measure, and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | `DATEDIFF(date_part, start, end)` counts day boundaries from Order Date to Ship Date; Meridian's WEB average is 2.29 days. DATEADD shifts a date; DATEPART extracts a part; DATETRUNC rounds down. |
| 2 | False | The formula is stored in the workbook (or published data source) and evaluated at query time; nothing is written to the source file. |
| 3 | B | `[Line Total]` is one value per row, `SUM([Line Total])` is one per mark; Tableau refuses to combine them. Aggregating both sides validates (the result is 1 per mark; a real % of total is a table calculation in Module 08). |
| 4 | C | A ratio must be aggregated top and bottom, then divided: 46.02% for all of Meridian. A averages row percentages (44.61%, unweighted); B sums fractions into nonsense; D is row-level and would be summed into nonsense on a shelf. |
| 5 | B | `AGG(…)` marks an aggregate calculation whose aggregation is baked into the formula. `SUM`, `CNTD` and `ATTR` are aggregations Tableau applied to a row-level field, which you can change. |
| 6 | False | `CASE` compares one expression against exact values only; it cannot test a range. Use `IF [Unit Price] < 50 THEN … END`. |
| 7 | C | `DATENAME` returns the part as text ("July"). `DATEPART` and `MONTH` return the integer 7; `DATETRUNC` returns the date 2025-07-01. |
| 8 | B | Tableau does not implicitly convert types. `"FY" + STR(YEAR([Order Date]))` validates and returns "FY2025". |
| 9 | B | `ZN` is numbers-only and always substitutes 0; `IFNULL(field, replacement)` works for strings, dates and numbers with any replacement. |
| 10 | A | Default Properties → Number Format sets the field's display once for all sheets. ROUND changes the stored value; Format → Font and Aggregate Measures are unrelated. |
| 11 | — | Model answer: Double-click an empty spot on the Rows shelf and type `SUM([Line Total]) / COUNTD([Order ID])` as an ad-hoc calculation; it lives only on that shelf, so the Data pane stays clean. When Priya wants it everywhere, drag the pill from the shelf into the Data pane and name it (Average Order Value = $465.64), then set its default number format to Currency so every dashboard shows it consistently. |
| 12 | — | Model answer: Use `IF`, because the test is a range (`[SquareFeet] < 8000`, `< 14000`, else) and `CASE` can only match exact values. The result is a string with no aggregate function, so it is a row-level calculation and Tableau files it under Dimensions, which is exactly what makes it usable on Color and on the Filters shelf. (If Tableau guessed wrong, drag it from Measures to Dimensions.) |
