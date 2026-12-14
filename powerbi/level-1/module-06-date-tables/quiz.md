# Module 06 knowledge check: Date tables and time basics

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 Power BI Data Analyst exam (objective: *Design and implement a data model* — create a date table, configure relationships).

1. Which statement best describes a date table?
   - A. Any table that has at least one column of type Date
   - B. A table with exactly one row per day, no gaps, plus columns that describe each day
   - C. The hidden table Power BI creates for each date column
   - D. A table of the dates on which sales actually occurred

2. True or false: with auto date/time on, Power BI Desktop creates one hidden date table for every date column in the model, including `Customers[BirthDate]`.

3. Where do you switch off auto date/time for the file you currently have open?
   - A. Modeling → Manage relationships
   - B. File → Options and settings → Options → Current file → Data load
   - C. Table tools → Mark as date table
   - D. Model view → Properties → Advanced

4. **[PL-300]** You need a date table that always ends on 31 December of the last year in which Meridian has sales, while always starting on 1 January 2022. Which DAX expression should you use as the first argument of `ADDCOLUMNS`?
   - A. `CALENDARAUTO ( )`
   - B. `CALENDAR ( MIN ( Sales[OrderDate] ), MAX ( Sales[OrderDate] ) )`
   - C. `CALENDAR ( DATE ( 2022, 1, 1 ), DATE ( YEAR ( MAX ( Sales[OrderDate] ) ), 12, 31 ) )`
   - D. `CALENDAR ( DATE ( 2022, 1, 1 ), TODAY ( ) )`

5. In the Power Query M version of the date table, what does `List.Dates ( #date(2022,1,1), 1826, #duration(1,0,0,0) )` return?
   - A. A table with 1,826 rows
   - B. A list of 1,826 consecutive dates starting 1 January 2022
   - C. A list of 1,826 one-day durations
   - D. An error, because `List.Dates` needs an end date, not a count

6. True or false: a DAX calculated table such as `Dates` appears as a query in the Power Query editor.

7. **[PL-300]** A report author drags `Dates[MonthName]` onto a column chart and the months appear as April, August, December, February… What should you do in the model?
   - A. Change the data type of `MonthName` to Date
   - B. Set Sort by column on `MonthName` to `MonthNumber`
   - C. Mark `Dates` as a date table
   - D. Create a hierarchy Year > MonthName

8. Meridian's fiscal year starts 1 October. Under which fiscal year and fiscal quarter does revenue dated **15 December 2025** fall?
   - A. FY2025, FQ4
   - B. FY2025, FQ1
   - C. FY2026, FQ1
   - D. FY2026, FQ4

9. Why does the `Dates` table run to 31 December 2026 when Meridian's last order is 31 October 2026? Choose the best reason.
   - A. `CALENDAR` always rounds up to the end of the year
   - B. A date table should cover full years and extend past the fact data, so ship dates and future targets have rows to land on
   - C. Power BI requires every date table to end on 31 December
   - D. It is a mistake; the table should end on the last order date

10. **[PL-300]** The `Sales` table has `OrderDate` and `ShipDate`. Both must be analysed against the single `Dates` table. Which configuration is correct?
    - A. Two active relationships, one per column
    - B. One active relationship on `OrderDate` and one inactive relationship on `ShipDate`, activated in measures with `USERELATIONSHIP`
    - C. A single relationship on `ShipDate` only
    - D. A many-to-many relationship between `Sales` and `Dates`

11. **Scenario.** Lena says: "I only need fiscal-year totals for now. Can't I just write the October rule inside each measure instead of adding columns to the date table?" What do you recommend, and why? (2–3 sentences)

12. **Scenario.** Marcus wants a weekly sales trend. Tomás suggests adding `WEEKNUM ( Dates[Date] )` to the date table this afternoon. What should you check before you do, and what are the two common week definitions that could give different answers? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | One row per day, contiguous, with descriptive columns; a Sales date column (D) has gaps and the hidden tables (C) are the thing we turn off. |
| 2 | True | One hidden `LocalDateTable` per date column, which is why BirthDate makes the problem large; turn the feature off. |
| 3 | B | Options → Current file → Data load → clear Auto date/time; the Global page sets the default for new files. |
| 4 | C | Fixed start, end derived from the fact table; A would scan BirthDate back to the 1950s, B and D give partial years. |
| 5 | B | `List.Dates` takes a start, a count and a step and returns a list; `Table.FromList` turns it into a table afterwards. |
| 6 | False | Calculated tables are computed by the model engine after refresh and never appear in Power Query. |
| 7 | B | Text sorts alphabetically; Sort by column uses the one-to-one MonthNumber to fix the order everywhere. |
| 8 | C | December is month 12 ≥ 10, so FiscalYear = 2025 + 1 = 2026; Oct–Dec is the first fiscal quarter, FQ1. |
| 9 | B | Full years keep time intelligence correct; extending past the data gives November 2026 ship dates ($34,992.01) somewhere to land. |
| 10 | B | Only one relationship between two tables can be active; the second is inactive and a measure can switch to it with USERELATIONSHIP. |
| 11 | — | Model answer: put FiscalYear and FiscalQuarter on the date table, computed from one rule, so every measure, slicer and visual agrees and a future change to the fiscal start month is a one-line edit. Writing the rule inside measures duplicates logic, cannot be used on an axis or slicer, and drifts out of sync. |
| 12 | — | Model answer: check with Finance (Lena) which week definition Meridian uses before adding a column. `WEEKNUM` by default starts weeks on Sunday with week 1 containing 1 January; ISO weeks (`WEEKNUM ( date, 21 )`) start Monday and can place 1 January in week 52 or 53 of the prior year; a retail 4-4-5 fiscal week calendar needs a lookup table rather than a formula. An undefined week column is worse than none. |
