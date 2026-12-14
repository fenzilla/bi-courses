# Module 06 knowledge check: DAX V — time intelligence

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of that certification exam (objective: *Model the data → Create model calculations by using DAX*, which includes time-intelligence and semi-additive measures).

1. What does a time-intelligence function such as `SAMEPERIODLASTYEAR ( Dates[Date] )` actually return?
   - A. A scalar revenue value for the prior year
   - B. A one-column table of dates that CALCULATE uses as a filter
   - C. A modified copy of the Dates table with a PriorYear column
   - D. A Boolean telling CALCULATE which year to use

2. True or false: Time-intelligence functions work correctly on `Sales[OrderDate]` as long as the Sales table is sorted by date.

3. **[PL-300]** You create `Revenue PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )`. In a matrix by `Dates[Year]` every row is blank. The relationship `Sales[OrderDate]` → `Dates[Date]` is active. What is the most likely cause?
   - A. `Dates` is not marked as a date table
   - B. The measure must use `Sales[OrderDate]` instead
   - C. `SAMEPERIODLASTYEAR` requires a second argument
   - D. The relationship must be bidirectional

4. A slicer selects 1–10 June 2025. Which function returns **all** of 2024, not just 1–10 June 2024?
   - A. `DATEADD ( Dates[Date], -1, YEAR )`
   - B. `SAMEPERIODLASTYEAR ( Dates[Date] )`
   - C. `PARALLELPERIOD ( Dates[Date], -1, YEAR )`
   - D. `PREVIOUSMONTH ( Dates[Date] )`

5. True or false: On a matrix row for March 2026, `PREVIOUSYEAR ( Dates[Date] )` returns March 2025.

6. **[PL-300]** Meridian's fiscal year runs from 1 October to 30 September. Which measure returns fiscal year-to-date revenue?
   - A. `TOTALYTD ( [Total Revenue], Dates[Date], "10/1" )`
   - B. `TOTALYTD ( [Total Revenue], Dates[Date], "9/30" )`
   - C. `TOTALYTD ( [Total Revenue], Dates[FiscalYear] )`
   - D. `CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date] ), Dates[FiscalYear] = 2026 )`

7. Which expression returns revenue for the twelve months ending on the last date of the current filter context?
   - A. `CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )`
   - B. `CALCULATE ( [Total Revenue], DATEADD ( Dates[Date], -12, MONTH ) )`
   - C. `CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], TODAY (), -12, MONTH ) )`
   - D. `CALCULATE ( [Total Revenue], PARALLELPERIOD ( Dates[Date], -12, MONTH ) )`

8. True or false: `Revenue Rolling 12M` evaluated on the December 2025 row must equal `Total Revenue` for calendar year 2025 ($11,815,659.61).

9. **Scenario.** Dana sees `Revenue YoY %` of −8.96 % for 2026 on the executive page and asks whether the business is shrinking. Sales data ends on 2026-10-31. What do you tell her, and how do you fix the measure? (2–3 sentences)

10. **[PL-300]** You need `Revenue PY (to date)` so that the 2026 row compares January–October 2026 with January–October 2025. Which filter should be added alongside `SAMEPERIODLASTYEAR ( Dates[Date] )` inside CALCULATE?
    - A. `Dates[Year] = 2025`
    - B. `Dates[Date] <= EDATE ( MAX ( Sales[OrderDate] ), -12 )` with the MAX captured in a VAR before CALCULATE
    - C. `REMOVEFILTERS ( Dates )`
    - D. `Dates[MonthNumber] <= 10`

11. Why do the built-in time-intelligence functions give wrong answers on a retail 4-4-5 week calendar?
    - A. They require the date table to contain week numbers
    - B. They shift by calendar days, months and years and know nothing about week-based periods or 53-week years
    - C. They only work on fiscal years that end on 31 December
    - D. They cannot be used with calculation groups

12. **[PL-300]** `Inventory` holds month-end snapshots of `UnitsOnHand`. A matrix by Year shows `SUM ( Inventory[UnitsOnHand] )` = 1,810,662 for 2026, but the warehouse team says stock at the end of October 2026 was 134,219. Which measure returns 134,219 on the 2026 row and on the Total row?
    - A. `CALCULATE ( SUM ( Inventory[UnitsOnHand] ), LASTDATE ( Dates[Date] ) )`
    - B. `AVERAGE ( Inventory[UnitsOnHand] )`
    - C. `CALCULATE ( SUM ( Inventory[UnitsOnHand] ), LASTNONBLANK ( Dates[Date], CALCULATE ( SUM ( Inventory[UnitsOnHand] ) ) ) )`
    - D. `SUMX ( VALUES ( Dates[YearMonth] ), CALCULATE ( SUM ( Inventory[UnitsOnHand] ) ) )`

13. **Scenario.** Marcus builds `Units On Hand (LASTDATE)` with `LASTDATE ( Dates[Date] )`. Month rows look right but the Year 2026 row and the Total row are blank. Explain why in one or two sentences and name the fix.

14. **[PL-300]** Lena wants the average revenue per month for the period selected in a Year slicer. Which measure is correct?
    - A. `AVERAGE ( Sales[LineTotal] )`
    - B. `DIVIDE ( [Total Revenue], 12 )`
    - C. `AVERAGEX ( VALUES ( Dates[YearMonth] ), [Total Revenue] )`
    - D. `AVERAGEX ( Sales, Sales[LineTotal] )`

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Every time-intelligence function is a table function returning dates; CALCULATE replaces the existing Dates[Date] filter with that table. |
| 2 | False | Fact date columns have gaps (days with no sales) and cannot be marked; always pass the marked date table's Date column. |
| 3 | A | Without the date-table mark, the Year filter from the matrix stays in place alongside the shifted dates and the intersection is empty, so every row is blank. B is backwards; C and D are false. |
| 4 | C | PARALLELPERIOD expands the selection to the whole year before shifting. DATEADD and SAMEPERIODLASTYEAR keep the 1–10 June shape; PREVIOUSMONTH returns May 2025. |
| 5 | False | PREVIOUSYEAR returns the entire previous year (all of 2025), not the same month; SAMEPERIODLASTYEAR returns March 2025. |
| 6 | B | The optional argument is the fiscal year END date. "10/1" would start the year on 2 October; C passes a non-date column; D uses the calendar year start and hard-codes a year. |
| 7 | A | DATESINPERIOD anchored at MAX(Dates[Date]) walks back exactly twelve months per row. B shifts the selection instead of extending it; C anchors every row at today; D is a shift of whole periods, not a window. |
| 8 | True | The window at 2025-12-31 is 2025-01-01 to 2025-12-31, which is calendar 2025; this is the standard sanity check for a rolling measure. |
| 9 | — | Model answer: the business grew; 2026 holds only ten months and the naive measure compares them with all twelve months of 2025. Cap the prior-year dates at the same elapsed point (Dates[Date] <= EDATE(last sales date, −12)), which gives Jan–Oct 2025 = $9,504,432.82 and +13.18 % growth, in line with monthly YoY figures around 15 % late in the year. |
| 10 | B | Multiple filter arguments on the same column are intersected, so the prior-year set is trimmed to dates on or before 2025-10-31. A hard-codes a year; C removes the date filter entirely; D would also trim complete prior years on the 2025 row and breaks for fiscal views. |
| 11 | B | Built-in functions assume the Gregorian calendar; week-based periods need offset columns (or a calculation group built on them, Module 7). |
| 12 | C | LASTNONBLANK finds the last date that has a snapshot (2026-10-31). A returns blank on 2026 and Total because the Dates table ends on 2026-12-31 with no snapshot; B averages rows, not balances; D sums across months again. |
| 13 | — | Model answer: LASTDATE takes the last date in the filter context, which for 2026 and the Total is 2026-12-31 because Dates covers the whole year, and no inventory snapshot exists on that date. Use LASTNONBLANK with CALCULATE(SUM(...)) or LASTNONBLANKVALUE so the measure finds the last date that actually has data (2026-10-31 = 134,219). |
| 14 | C | Iterate the months in context, evaluate the measure for each, and average the results ($984,638.30 for 2025). A and D average order lines (~$299); B assumes twelve months and is wrong for 2026's ten. |
