# Module 04 knowledge check: Advanced calculations and data scaffolding

Answer all questions, then check the key at the bottom. Most questions ask you to **predict** what a view will show or **diagnose** why it shows something else; work them out before you check. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains: Connect to and transform data; Explore and analyze data, including creating calculations, LOD expressions and table calculations).

1. A text table shows SUM(Line Total) by discrete Month(Order Date) for store S038 and the Camping category, with **Show Missing Values** turned on. April 2026 appears as an empty cell. What is behind that cell?
   - A. A row from the Dates table with no matching Sales
   - B. Nothing: Tableau padded the view between the first and last month present
   - C. A Sales row whose Line Total is null
   - D. An aggregate of zero that Tableau hides by default


2. True or false: `ZN(SUM([Line Total]))` turns a padded (Show Missing Values) cell into $0.


3. **[TDA]** Which calculation displays $0 in a padded month when computed along the month dimension?
   - A. `IFNULL(SUM([Line Total]), 0)`
   - B. `{FIXED DATETRUNC('month', [Order Date]) : SUM([Line Total])}`
   - C. `ZN(LOOKUP(SUM([Line Total]), 0))`
   - D. `ZN([Line Total])`


4. You replace Month(Order Date) from Sales with Month(Date) from the related Dates table and remove all date filters. The view for S038 × Camping now shows 60 months from January 2022, nearly all $0. Why?
   - A. The relationship is broken and every date matches every sale
   - B. Dates rows are real rows and are not removed by filters on Sales fields; the Store and Category filters only remove Sales rows
   - C. Show Missing Values padded back to the first date in dates.csv
   - D. The ZN() calculation created rows for every month


5. **[TDA]** Priya's Campaigns table has one row per campaign with Start Date and End Date. She needs the number of campaigns live on each day. Which modeling step produces the rows she needs?
   - A. Relate Campaigns to Sales on Start Date = Order Date
   - B. Join Campaigns to the Dates table with the clauses `Start Date <= Date` and `End Date >= Date`, producing one row per campaign per day
   - C. Union Campaigns with Dates and use Show Missing Values on Date
   - D. Create `{FIXED [Campaign ID] : COUNTD([Date])}`


6. True or false: `{FIXED [Store ID], [Product ID] : MAX(IF [Units On Hand] > 0 THEN [Snapshot Date] END)}` returns, for every inventory row, the latest month-end on which that store-product combination had stock, and the result can be used in a row-level DATEDIFF.


7. **Scenario.** Marcus asks for daily units on hand for every product in every store across 2022–2026, "with every day shown even if no snapshot exists". Inventory snapshots are month-end. What do you propose, and what number do you quote him? (2–3 sentences)


8. `In Range = [Order Date] > DATEADD('month', -[Months Back], [Anchor Date]) AND [Order Date] <= [Anchor Date]` with Anchor Date = 2026-10-31 and Months Back = 12. Which days are inside the window?
   - A. 2025-10-31 through 2026-10-31
   - B. 2025-11-01 through 2026-10-31
   - C. 2025-11-01 through 2026-10-30
   - D. 2025-10-01 through 2026-09-30


9. **[TDA]** Lena's fiscal year starts 1 October. `Fiscal Year Start = IF MONTH([Anchor Date]) >= 10 THEN MAKEDATE(YEAR([Anchor Date]), 10, 1) ELSE MAKEDATE(YEAR([Anchor Date]) - 1, 10, 1) END`. With Anchor Date = 2026-10-31, Revenue FYTD shows $786,398.48. Lena expected FY2026 ($12,961,664.15). What is true?
   - A. The calculation has an off-by-one error in the month comparison
   - B. The calculation is correct: 31 October 2026 is one month into FY2027, so FYTD is October 2026 only; anchor on 2026-09-30 for FY2026
   - C. MAKEDATE returns a string and the comparison fails
   - D. TODAY() overrode the parameter


10. **Scenario.** Tomás flags products whose name contains the word "Pro" with `CONTAINS([Product Name], 'Pro')`. Meridian has 32 products starting with "Pro" and the count matches today. Why might you still replace it with `REGEXP_MATCH([Product Name], '\bPro\b')`, and what does `SPLIT([Email], '@', -1)` have in common with that choice? (2–3 sentences)


11. A retention sheet has Cohort Quarter on Color, Quarters Since Cohort on Columns and `COUNTD([Customer ID]) / COUNTD([Customer ID])` on Rows. Every mark reads 100%. Which denominator fixes it?
   - A. `MIN({FIXED [Cohort Quarter] : COUNTD([Customer ID])})`
   - B. `TOTAL(COUNTD([Customer ID]))` computed along Cohort Quarter
   - C. `{FIXED : COUNTD([Customer ID])}`
   - D. `COUNTD({FIXED [Cohort Quarter] : [Customer ID]})`


12. A Sankey-style flow is built from a union of Sales with itself, a Path field equal to 1 in one copy and 49 in the other, bins of size 1 on Path, and Show Missing Values. Which statement about the 47 intermediate points is correct?
   - A. They are rows in the union, 49 per category–channel pair
   - B. They are padded cells with no rows; only table calculations such as INDEX() and RUNNING_SUM() can compute on them
   - C. They are created by a FIXED LOD on Path
   - D. They are stored in the extract after the first refresh

---
## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Show Missing Values is domain padding: Tableau fills the gap in the view; no row, from Sales or Dates, exists behind the cell. |
| 2 | False | SUM is never evaluated on a padded cell, so ZN has nothing to wrap; you need a table calculation (`ZN(LOOKUP(SUM(x), 0))`) or a real scaffold row. |
| 3 | C | LOOKUP is a table calc and runs on every cell of the finished grid, padded ones included; ZN then replaces the null. A, B and D all operate on rows, and there are none. |
| 4 | B | Date comes from the Dates table, whose rows survive filters on Sales fields; bound the axis with a filter on a Dates field (Date range), not with a Sales field. |
| 5 | B | Events in progress need one row per event per day; an inequality join of the events table to a Dates scaffold produces exactly that. A relationship on Start Date gives one day per campaign; a union or an LOD gives no new rows. |
| 6 | True | The IF turns zero-stock snapshots into null so MAX ignores them; FIXED makes the result row-level, so `DATEDIFF('month', [Last Movement Date], [Anchor Date])` is valid. |
| 7 | — | Model answer: scaffold at the grain of the data, not the request. Days × 40 stores × 343 products is 1,826 × 40 × 343 = 25,052,720 rows (148× the Sales table) to display values that only change at month-end; propose Month-ends × Stores × Products (the 147,320 snapshot rows, already dense) related to Dates, with the Dates scaffold supplying any month-end that has no snapshot, and if a daily axis is truly required, show the month-end value held across the month with a continuous axis rather than materialising daily rows. Quote 134,219 units at 2026-10-31. |
| 8 | B | `>` on the start excludes 2025-10-31 (the date 12 months back); `<=` on the end includes the anchor day. The window is 1 Nov 2025 – 31 Oct 2026 = $13,068,366.99. |
| 9 | B | October is the first month of Meridian's fiscal year, so an anchor of 2026-10-31 is in FY2027; the calculation is right and the expectation was wrong. Anchor 2026-09-30 gives the full FY2026. |
| 10 | — | Model answer: CONTAINS has no word boundaries, so a future product such as "Protection Pack" or "Prototype Pro" would be flagged wrongly; `\b` restricts the match to the whole word "Pro" and the count stays 32 as the catalogue grows. SPLIT with the negative token -1 is the same kind of defensive choice: it takes the last piece counting from the right, so the domain is correct however many pieces precede the @ (or however many dots are in the local part). Both patterns are written for the data you will get, not only the data you have. |
| 11 | A | The cohort size must be computed before dimension filters and per cohort: FIXED on Cohort Quarter with COUNTD inside the braces, then MIN in the view so the ratio has two aggregates. B shrinks under filters, C is the company total, D is invalid (no aggregation inside the LOD). |
| 12 | B | The union holds two real rows per pair (Path 1 and 49); bins plus Show Missing Values pad the 47 between them in the view. INDEX(), the sigmoid built on it and the RUNNING_SUM positions are table calculations and therefore see the padded cells; nothing is stored. |
