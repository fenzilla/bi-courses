# Lab 06: Lena's time-intelligence pack

**Course:** Power BI · Level 2 · Module 06
**Time:** 85 minutes (Part A–C ≈ 45 min, Part D–F ≈ 40 min)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "I want one set of time comparisons everyone uses: prior year, year to date, fiscal year to date, rolling twelve months, month over month. And the 2026 growth number has to be honest about the fact that the year is not finished. While you are at it, Marcus needs month-end stock on hand that does not add up twelve snapshots."
**You will build:** fifteen time-intelligence measures on `Total Revenue`, a capped prior-year measure that fixes the partial-year comparison, three closing-balance variants of `Units On Hand`, an average-monthly-revenue measure, a verification matrix by Year/Month and a Revenue vs Revenue PY line chart.
**Start from:** `Meridian-L2-M05.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M06.pbix`

## Before you start

- Files needed: none to load if you have `Meridian-L2-M05.pbix`. All formulas are in `snippets/time_intelligence.dax`.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): requirements and how TI functions work ("Four requirements, checked before you start", "What happens inside CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(Dates[Date]))", "The first three measures of Lena's pack"), shifting periods ("Three ways to shift", "DATEADD vs PARALLELPERIOD on the same selection", "Jump to the neighbouring period: PREVIOUSMONTH and friends"), accumulating and rolling ("How DATESYTD builds its table", "TOTALYTD, the fiscal year and the QTD/MTD cousins", "Rolling 12 months: DATESINPERIOD vs DATESBETWEEN", "Rolling 12 months, written both ways", "Checkpoints for part three"), partial periods ("The partial-period problem: 2026 has January to October only", "Same period last year, capped at the last date with sales", "When the calendar is not a calendar"), semi-additive measures ("Meridian inventory: naive SUM vs closing balance", "Last date in the period vs last date with data", "Units On Hand: the closing-balance measure", "Demo: Units On Hand on a Year/Month matrix"), averages, naming and mistakes ("Averages over time are iterations over periods", "Naming convention for time-intelligence measures", "Common mistakes gallery").
- The reference numbers quoted in checkpoints come from `shared-data/REFERENCE_NUMBERS.md` ("Monthly revenue 2024 vs 2025", "Time-intelligence checkpoints", "Inventory (semi-additive)"). Values not in that file were computed in Python with pandas by filtering `sales_all.csv` on `OrderDate` and summing `LineTotal`, or filtering `inventory_snapshots.csv` on `SnapshotDate` and summing `UnitsOnHand`; the method is stated beside each one.
- Measure names must match this lab exactly. Module 7 opens your file and builds a calculation group next to them, and Modules 8–12 use `Revenue PY`, `Revenue YoY %`, `Revenue YTD`, `Revenue FYTD` and `Revenue Rolling 12M` by name.

### Rejoining if you don't have the previous file

1. **Home → Get data → Text/CSV**: load `products.csv`, `stores.csv`, `customers.csv` and `sales_all.csv` from `shared-data/data/L1-core/`, and `inventory_snapshots.csv` from `shared-data/data/L2-analyst/`. Rename the queries `Products`, `Stores`, `Customers`, `Sales`, `Inventory`. Click **Close & Apply**.
2. **File → Options and settings → Options → Current file → Data Load**: untick **Auto date/time**. Click **OK**.
3. **Home → New table** (Report view) and create the date table:

```dax
Dates =
ADDCOLUMNS (
    CALENDAR ( DATE ( 2022, 1, 1 ), DATE ( 2026, 12, 31 ) ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & QUARTER ( [Date] ),
    "MonthNumber", MONTH ( [Date] ),
    "MonthName", FORMAT ( [Date], "MMM" ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" ),
    "FiscalYear", IF ( MONTH ( [Date] ) >= 10, YEAR ( [Date] ) + 1, YEAR ( [Date] ) ),
    "FiscalQuarter", "FQ" & ( ( MOD ( MONTH ( [Date] ) + 2, 12 ) ) \ 3 + 1 )
)
```

4. Select `Dates` in the Data pane → **Table tools → Mark as date table → Mark as date table**, choose `Date`. Select `MonthName` → **Column tools → Sort by column → MonthNumber**.
5. In **Model view**, create single-direction, one-to-many relationships: `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`, `Inventory[StoreID]` → `Stores[StoreID]`, `Inventory[ProductID]` → `Products[ProductID]`, `Inventory[SnapshotDate]` → `Dates[Date]`.
6. **Home → Enter data**, name the table `_Measures`, click **Load**. With `_Measures` selected create `Total Revenue = SUM ( Sales[LineTotal] )`, format Currency, 2 decimals. Hide `Column1`.

Check: a card with `Total Revenue` reads **$50,613,219.96** and `Inventory` has 147,320 rows in Table view.

---

## Part A: Check the requirements (≈8 min)

1. Open `Meridian-L2-M05.pbix`. **File → Save as** → `Meridian-L2-M06.pbix` so the Module 5 file stays intact.
2. **File → Options and settings → Options → Current file → Data Load**. Confirm **Auto date/time** is unticked. If it was ticked, untick it and click **OK**.
3. In **Model view**, select the `Dates` table. In the Properties pane confirm the table is marked as a date table (the **Table tools** ribbon shows **Mark as date table** with a tick, or the table header shows the date-table icon). If not: **Table tools → Mark as date table → Mark as date table**, column `Date`.
4. Still in Model view, hover the relationship line between `Sales` and `Dates`. Confirm it is `Sales[OrderDate]` → `Dates[Date]`, many-to-one, single direction, active. Confirm `Inventory[SnapshotDate]` → `Dates[Date]` exists and is active. If the Inventory relationship is missing, drag `Inventory[SnapshotDate]` onto `Dates[Date]`.
5. Switch to **Table view**, select `Dates`. In the status bar confirm **1,826 rows** (2022-01-01 to 2026-12-31: 365 × 3 + 366 + 365).
6. In **Report view**, add a **Matrix** visual. Rows: `Dates[Year]`, then `Dates[MonthName]` underneath. Values: `Total Revenue`. Use the **Expand all down one level in the hierarchy** button (forked arrow in the visual header) so months show under years. You will add every measure in this lab to this matrix.

> 📷 _Screenshot: Model view with Dates in the centre, Sales and Inventory both related to Dates[Date], and the Dates table showing the date-table icon._

> ✅ **Checkpoint A:** The matrix Total row reads **$50,613,219.96**, the 2025 row reads **$11,815,659.61**, and the Nov and Dec 2026 rows are blank (the calendar extends past the data; that is expected). Months sort Jan–Dec, not alphabetically. If they sort alphabetically, set **Column tools → Sort by column → MonthNumber** on `MonthName`.

## Part B: Shifting periods: PY, YoY, previous month (≈15 min)

Create each measure with `_Measures` selected in the Data pane, then **Home → New measure**. Set the format in the **Measure tools** ribbon immediately after pressing Enter. Add each one to the matrix as you go.

7. Create the prior-year measure. Format: Currency, 2 decimals.

```dax
Revenue PY =
CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
```

8. Create the difference. Format: Currency, 2 decimals.

```dax
Revenue YoY =
[Total Revenue] - [Revenue PY]
```

9. Create the ratio. Format: **Percentage**, 2 decimals.

```dax
Revenue YoY % =
DIVIDE ( [Revenue YoY], [Revenue PY] )
```

10. Collapse the matrix to years (the **Drill up** arrow) and read the four YoY % values. Then expand 2025 and read the monthly values against the "Monthly revenue 2024 vs 2025" table in REFERENCE_NUMBERS.

> ✅ **Checkpoint B1:** Year rows: 2022 blank, **2023 = 14.13 %**, **2024 = 11.73 %**, **2025 = 12.90 %**, 2026 = −8.96 % (the misleading one; Part D fixes it). 2025 months: **Jan 20.03 %**, **Feb −0.17 %**, **Jun −2.32 %**, **Jul 21.06 %**, **Dec 13.83 %**. `Revenue PY` for Jun 2025 = **$1,373,751.16** (June 2024).

11. Create the previous-month measure. Format: Currency, 2 decimals.

```dax
Revenue Prev Month =
CALCULATE ( [Total Revenue], PREVIOUSMONTH ( Dates[Date] ) )
```

12. Create month-over-month change. Format: Percentage, 2 decimals.

```dax
Revenue MoM % =
VAR Prev = [Revenue Prev Month]
RETURN
    DIVIDE ( [Total Revenue] - Prev, Prev )
```

13. Expand 2026 in the matrix and read the Oct 2026 row.

> ✅ **Checkpoint B2:** Oct 2026: `Total Revenue` = **$786,398.48**, `Revenue Prev Month` = **$1,152,825.72** (Sep 2026), `Revenue MoM %` = **−31.79 %**. Method: SUM of LineTotal for OrderDate in Sep 2026 and Oct 2026 from `sales_all.csv`. On Year rows `Revenue Prev Month` shows the month before 1 January (December of the prior year); that is how PREVIOUSMONTH behaves on a multi-month selection and is why MoM % is only meaningful at month level.

## Part C: Accumulating: YTD, fiscal YTD, QTD, MTD, rolling 12 (≈22 min)

14. Create calendar year-to-date. Format: Currency, 2 decimals.

```dax
Revenue YTD =
TOTALYTD ( [Total Revenue], Dates[Date] )
```

15. Create the prior-year YTD. Note that you wrap the YTD measure, not the base measure, so the accumulation happens inside the shifted context. Format: Currency, 2 decimals.

```dax
Revenue YTD PY =
CALCULATE ( [Revenue YTD], SAMEPERIODLASTYEAR ( Dates[Date] ) )
```

16. Create the YTD growth ratio. Format: Percentage, 2 decimals.

```dax
Revenue YTD YoY % =
VAR PY = [Revenue YTD PY]
RETURN
    DIVIDE ( [Revenue YTD] - PY, PY )
```

17. Expand 2025 in the matrix and read the Jun 2025 row.

> ✅ **Checkpoint C1:** Jun 2025: `Revenue YTD` = **$4,921,695.53**, `Revenue YTD PY` = **$4,503,952.28**, `Revenue YTD YoY %` = **9.28 %** (all three from REFERENCE_NUMBERS "Time-intelligence checkpoints"). Dec 2025 `Revenue YTD` = **$11,815,659.61**, equal to the 2025 year total.

18. Create the fiscal year-to-date measure. Meridian's fiscal year starts 1 October, so it **ends 30 September**: the literal is `"9/30"`. Format: Currency, 2 decimals.

```dax
Revenue FYTD =
TOTALYTD ( [Total Revenue], Dates[Date], "9/30" )
```

19. Expand 2026 and read Sep 2026 and Oct 2026.

> ✅ **Checkpoint C2:** Sep 2026 `Revenue FYTD` = **$12,961,664.15** (all of FY2026, Oct 2025–Sep 2026, from REFERENCE_NUMBERS). Oct 2026 `Revenue FYTD` = **$786,398.48** (FY2027 has just started, so FYTD equals the single month). Mar 2026 `Revenue FYTD` = **$4,820,112.81** (method: SUM of LineTotal for OrderDate 2025-10-01 to 2026-03-31). If Sep 2026 shows **$10,757,140.20** instead, the literal was ignored or mistyped; see Troubleshooting.

20. Create the quarter- and month-to-date measures. Format both Currency, 2 decimals.

```dax
Revenue QTD =
TOTALQTD ( [Total Revenue], Dates[Date] )
```

```dax
Revenue MTD =
TOTALMTD ( [Total Revenue], Dates[Date] )
```

> ✅ **Checkpoint C3:** Dec 2025 `Revenue QTD` = **$2,990,922.43** (Q4 2025, REFERENCE_NUMBERS). Nov 2025 `Revenue QTD` = **$1,464,384.21** (Oct + Nov 2025: 679,695.64 + 784,688.57). At month level `Revenue MTD` equals `Total Revenue` on every row, which is correct: MTD only differs from the total when the visual is at day level. Optional check: a card filtered to `Dates[Date]` 2026-10-01 to 2026-10-15 reads `Revenue MTD` = **$378,240.93** (method: SUM of LineTotal for those 15 days).

21. Create the rolling twelve months measure. Format: Currency, 2 decimals.

```dax
Revenue Rolling 12M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)
```

22. Read Oct 2026, Dec 2025 and Jun 2026 in the matrix.

> ✅ **Checkpoint C4:** Oct 2026 `Revenue Rolling 12M` = **$13,068,366.99** (REFERENCE_NUMBERS). Dec 2025 = **$11,815,659.61**, identical to the 2025 calendar year, which proves the window is exactly twelve months. Jun 2026 = **$12,567,355.88** (method: SUM of LineTotal for OrderDate 2025-07-01 to 2026-06-30). On the **2026** row and on the Total row the measure shows **$10,757,140.20**: MAX(Dates[Date]) is 2026-12-31 there because `Dates` runs to the end of 2026, so the window is Jan–Dec 2026, which contains only ten months of sales. That is the partial-period problem of Part D, and it is also why Module 07's calculation group shows the same $10,757,140.20 on the 2026 row: to read the true rolling figure at year level you filter the dates to 2025-11-01 → 2026-10-31 (a date slicer), as Module 07 does.

## Part D: The partial-year fix (≈10 min)

The 2026 row of `Revenue YoY %` reads −8.96 % because `Revenue PY` returns all twelve months of 2025 ($11,815,659.61) while 2026 holds only January to October ($10,757,140.20).

23. Create the capped prior-year measure. The variables are evaluated in the row's filter context before CALCULATE changes it, so `LastSalesDate` is 2026-10-31 on the 2026 row and 2025-12-31 on the 2025 row. Format: Currency, 2 decimals.

```dax
Revenue PY (to date) =
VAR LastSalesDate = MAX ( Sales[OrderDate] )
VAR LastDateLY = EDATE ( LastSalesDate, -12 )
RETURN
    CALCULATE (
        [Total Revenue],
        SAMEPERIODLASTYEAR ( Dates[Date] ),
        Dates[Date] <= LastDateLY
    )
```

24. Create the fair growth ratio. Format: Percentage, 2 decimals.

```dax
Revenue YoY % (to date) =
VAR PY = [Revenue PY (to date)]
RETURN
    DIVIDE ( [Total Revenue] - PY, PY )
```

25. Collapse the matrix to years and compare the two YoY % columns side by side.

> ✅ **Checkpoint D:** 2026 row: `Revenue PY (to date)` = **$9,504,432.82** (method: SUM of LineTotal for OrderDate 2025-01-01 to 2025-10-31), `Revenue YoY % (to date)` = **13.18 %** versus −8.96 % for the naive measure. 2023, 2024 and 2025 rows are unchanged (14.13 %, 11.73 %, 12.90 %), because for a complete year `LastDateLY` is 31 December of the prior year and the cap removes nothing. Month rows are also unchanged. Oct 2026 shows **15.70 %** in both columns.

## Part E: Semi-additive inventory (≈15 min)

26. Add a second **Matrix** to the page. Rows: `Dates[Year]`, `Dates[MonthName]`. Values: drag `Inventory[UnitsOnHand]` directly; it becomes an implicit **Sum of UnitsOnHand**. Expand to months. Note the Jan 2026 and Oct 2026 values, then collapse to years and read the Total.

> ✅ **Checkpoint E1 (the wrong answer, on purpose):** Jan 2026 = **109,641**, Oct 2026 = **134,219** (both correct at month level), but Year 2026 = **1,810,662**, Year 2025 = **2,020,716** and the Total = **9,892,629** (REFERENCE_NUMBERS "naive SUM over all snapshots"). Nobody holds ten million units; the sum has added month-end balances across time.

27. Create the closing-balance measure with `_Measures` selected. Format: Whole number, thousands separator.

```dax
Units On Hand =
CALCULATE (
    SUM ( Inventory[UnitsOnHand] ),
    LASTNONBLANK ( Dates[Date], CALCULATE ( SUM ( Inventory[UnitsOnHand] ) ) )
)
```

28. Create the simpler LASTDATE variant. Same format.

```dax
Units On Hand (LASTDATE) =
CALCULATE ( SUM ( Inventory[UnitsOnHand] ), LASTDATE ( Dates[Date] ) )
```

29. Create the compact LASTNONBLANKVALUE variant. Same format.

```dax
Units On Hand (LNBV) =
LASTNONBLANKVALUE ( Dates[Date], SUM ( Inventory[UnitsOnHand] ) )
```

30. Remove **Sum of UnitsOnHand** from the inventory matrix and add the three measures. Expand and collapse and compare the Total and Year rows. Then delete Module 01's `Units On Hand (naive, do not use)` from `_Measures` (right-click → **Delete from model**); if it sits on the Module 01 **Inventory** page, replace it there with `Units On Hand`. From now on `Units On Hand` is the only stock measure, and Module 07's calculation group, Module 10's roles and the capstone use it by this name.

> ✅ **Checkpoint E2:** Month rows are identical for all three measures (Jan 2026 = **109,641**, Oct 2026 = **134,219**). Year 2025 = **100,816** for all three (the 2025-12-31 snapshot; method: SUM of UnitsOnHand where SnapshotDate = 2025-12-31). Year 2026 and Total: `Units On Hand` and `Units On Hand (LNBV)` = **134,219** (REFERENCE_NUMBERS: units on hand at 2026-10-31); `Units On Hand (LASTDATE)` = **blank**, because the last date in context is 2026-12-31 and no snapshot exists there. Nov and Dec 2026 month rows are blank for all three.

31. Optional: add `Stores[Region]` as a column to the inventory matrix. Each region's Total is that region's closing balance at 2026-10-31, and the Online column is **56,838** (42.3 % of 134,219, matching REFERENCE_NUMBERS "WEB share of 2026-10-31 units"). Summing across stores at one date is correct; that is what "semi-additive" means.

## Part F: Averages, a report page and the line chart (≈15 min)

32. Create the average-monthly-revenue measure. Format: Currency, 2 decimals.

```dax
Avg Monthly Revenue =
AVERAGEX ( VALUES ( Dates[YearMonth] ), [Total Revenue] )
```

33. Add it to the revenue matrix.

> ✅ **Checkpoint F1:** Total = **$872,641.72** (50,613,219.96 ÷ 58 months with sales; Nov–Dec 2026 evaluate to blank and AVERAGEX ignores blanks). 2025 = **$984,638.30** (11,815,659.61 ÷ 12). 2026 = **$1,075,714.02** (10,757,140.20 ÷ 10). At month level the measure equals `Total Revenue`.

34. Tidy the revenue matrix so it reads as Lena's pack. Values, in order: `Total Revenue`, `Revenue PY`, `Revenue YoY %`, `Revenue PY (to date)`, `Revenue YoY % (to date)`, `Revenue YTD`, `Revenue YTD PY`, `Revenue YTD YoY %`, `Revenue FYTD`, `Revenue QTD`, `Revenue Rolling 12M`, `Revenue Prev Month`, `Revenue MoM %`, `Avg Monthly Revenue`. Leave `Revenue MTD` in the model but off the matrix.
35. Hide the empty future months: select the revenue matrix, open the **Filters** pane, drag `Total Revenue` into **Filters on this visual** and set **Show items when the value → is not blank**. Nov and Dec 2026 disappear.
36. Add a **Line chart**. X-axis: `Dates[Date]` (if a date hierarchy appears, click the field's drop-down and choose the `Date` column, not the hierarchy, then set the x-axis **Type** to **Continuous** in the Format pane). Y-axis: `Total Revenue` and `Revenue PY`. Apply the same **is not blank** visual filter on `Total Revenue`.
37. The chart plots daily points and is noisy. Change the x-axis to months: remove `Dates[Date]` and put `Dates[YearMonth]` on the X-axis instead (Type becomes Categorical). The `Revenue PY` line now runs one year behind the `Total Revenue` line and starts in Jan 2023.

> 📷 _Screenshot: a line chart by YearMonth with two lines, Total Revenue and Revenue PY, showing the summer peaks offset by one year, and the matrix with fourteen measure columns beside it._

38. Rename the page `Time Intelligence`. Select `_Measures` and, for each new measure, set **Measure tools → Properties → Display folder** to `Time Intelligence` (optional but recommended; multi-select measures in the Model view Properties pane to do it in one go).

> ✅ **Checkpoint F2:** The line chart's `Revenue PY` point for 2025-06 equals **$1,373,751.16** when hovered (June 2024 revenue); the `Total Revenue` point for 2025-07 is **$1,590,105.83**, the highest month of 2025.

## Wrap-up

- **File → Save** as `Meridian-L2-M06.pbix`.
- What you built: fifteen time-intelligence measures following the `<Base> <Modifier>` naming convention; a capped prior-year measure that reports 2026 growth as 13.18 % instead of −8.96 %; three closing-balance variants of `Units On Hand` showing 134,219 units at 2026-10-31 instead of a 9.9 million naive sum (Module 01's naive measure deleted); `Avg Monthly Revenue`; a Time Intelligence report page.
- What's next: Module 7 opens this file and builds a **Time Calculations** calculation group (Current, PY, YoY %, YTD, Rolling 12M, FYTD) next to the Revenue time-intelligence measures so the same patterns apply to Margin, Units and Orders without fifteen more measures each. Keep the measures: Modules 8–12 use them by name.

## Stretch goals

1. **Same weekday last year.** Retail comparisons often shift by 364 days (52 weeks) so that a Saturday compares with a Saturday. Create `Revenue Same Weekday LY = CALCULATE ( [Total Revenue], DATEADD ( Dates[Date], -364, DAY ) )` and compare it with `Revenue PY` for Jan–Oct 2026. Discuss: when is it better, and what happens after a 53-week year? — *Answer:* For the 2026 row, the 364-day shift covers 2025-01-02 to 2025-11-01 and returns **$9,515,393.19** (method: SUM of LineTotal over that range), giving 13.05 % growth versus 13.18 % with the date-aligned cap. It is better for weekly-pattern businesses (Meridian has a weekend lift), but every five or six years the shift drifts a whole week from the calendar and must be re-based with a 371-day shift, which is why 4-4-5 calendars use week-offset columns instead (Module 7).
2. **Fiscal YTD with DATESYTD.** Rewrite the fiscal measure in long form and add a channel filter: `Revenue FYTD Online = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date], "9/30" ), Stores[Channel] = "Online" )`. — *Answer:* The unfiltered long form `CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date], "9/30" ) )` returns exactly the same values as `Revenue FYTD` (Sep 2026 = $12,961,664.15). The Online variant is smaller; verify it is less than the total and that the two channels add up to the total on every row (Store + Online = all revenue, because every sale has a StoreID).
3. **Blank the YoY grand total.** The Total row of `Revenue YoY %` compares 2022–2026 with 2021–2025 and is meaningless. Make it blank. — *Answer:* `Revenue YoY % (safe) = IF ( HASONEVALUE ( Dates[Year] ), [Revenue YoY %] )`. On Year and Month rows exactly one year is in context so the value shows; on the Total row HASONEVALUE is false and the result is blank.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Revenue PY` is blank on every row | The Dates table is not marked as a date table, or the relationship is on `Sales[ShipDate]` | **Table tools → Mark as date table**; in Model view check the active relationship uses `OrderDate` |
| Error "Function 'DATEADD' only works with contiguous date selections" | A slicer or filter selects non-adjacent periods (e.g. Jan and Mar) | Select a continuous range, use a Year/Month hierarchy slicer, or use PARALLELPERIOD for whole-period shifts |
| `Revenue FYTD` at Sep 2026 shows $10,757,140.20 (same as YTD) | The year-end literal was omitted, or your Desktop locale reads `"9/30"` as day/month and ignored it | Re-type the measure with `"9/30"`; on a day-first regional setting try `"30/9"` and check Sep 2026 = $12,961,664.15 |
| `Units On Hand (LASTDATE)` is blank at Year 2026 and Total | Expected: the last date in context is 2026-12-31 and there is no snapshot that day | Use `Units On Hand` (LASTNONBLANK) or `Units On Hand (LNBV)`; keep the LASTDATE version only as a teaching comparison |
| `Units On Hand` equals the naive sum at Year level | The inner `CALCULATE` around `SUM ( Inventory[UnitsOnHand] )` was omitted, so LASTNONBLANK saw a constant and returned the last calendar date | Re-type the measure with the inner CALCULATE, or use LASTNONBLANKVALUE |
| Months sort alphabetically (Apr, Aug, Dec…) | `MonthName` has no Sort by column | Select `Dates[MonthName]` → **Column tools → Sort by column → MonthNumber** |
| Line chart shows a date hierarchy (Year/Quarter/Month/Day) | Auto date/time is on, or the field was added as a hierarchy | Untick Auto date/time in Options; in the visual's field well choose the `Date` column, not the hierarchy |

## Answer key

All formulas used in this lab, in order (also in `snippets/time_intelligence.dax`):

```dax
-- Rejoining only
Dates =
ADDCOLUMNS (
    CALENDAR ( DATE ( 2022, 1, 1 ), DATE ( 2026, 12, 31 ) ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & QUARTER ( [Date] ),
    "MonthNumber", MONTH ( [Date] ),
    "MonthName", FORMAT ( [Date], "MMM" ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" ),
    "FiscalYear", IF ( MONTH ( [Date] ) >= 10, YEAR ( [Date] ) + 1, YEAR ( [Date] ) ),
    "FiscalQuarter", "FQ" & ( ( MOD ( MONTH ( [Date] ) + 2, 12 ) ) \ 3 + 1 )
)

Total Revenue = SUM ( Sales[LineTotal] )

-- Part B
Revenue PY =
CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )

Revenue YoY =
[Total Revenue] - [Revenue PY]

Revenue YoY % =
DIVIDE ( [Revenue YoY], [Revenue PY] )

Revenue Prev Month =
CALCULATE ( [Total Revenue], PREVIOUSMONTH ( Dates[Date] ) )

Revenue MoM % =
VAR Prev = [Revenue Prev Month]
RETURN
    DIVIDE ( [Total Revenue] - Prev, Prev )

-- Part C
Revenue YTD =
TOTALYTD ( [Total Revenue], Dates[Date] )

Revenue YTD PY =
CALCULATE ( [Revenue YTD], SAMEPERIODLASTYEAR ( Dates[Date] ) )

Revenue YTD YoY % =
VAR PY = [Revenue YTD PY]
RETURN
    DIVIDE ( [Revenue YTD] - PY, PY )

Revenue FYTD =
TOTALYTD ( [Total Revenue], Dates[Date], "9/30" )

Revenue QTD =
TOTALQTD ( [Total Revenue], Dates[Date] )

Revenue MTD =
TOTALMTD ( [Total Revenue], Dates[Date] )

Revenue Rolling 12M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)

-- Part D
Revenue PY (to date) =
VAR LastSalesDate = MAX ( Sales[OrderDate] )
VAR LastDateLY = EDATE ( LastSalesDate, -12 )
RETURN
    CALCULATE (
        [Total Revenue],
        SAMEPERIODLASTYEAR ( Dates[Date] ),
        Dates[Date] <= LastDateLY
    )

Revenue YoY % (to date) =
VAR PY = [Revenue PY (to date)]
RETURN
    DIVIDE ( [Total Revenue] - PY, PY )

-- Part E
Units On Hand =
CALCULATE (
    SUM ( Inventory[UnitsOnHand] ),
    LASTNONBLANK ( Dates[Date], CALCULATE ( SUM ( Inventory[UnitsOnHand] ) ) )
)

Units On Hand (LASTDATE) =
CALCULATE ( SUM ( Inventory[UnitsOnHand] ), LASTDATE ( Dates[Date] ) )

Units On Hand (LNBV) =
LASTNONBLANKVALUE ( Dates[Date], SUM ( Inventory[UnitsOnHand] ) )

-- Part F
Avg Monthly Revenue =
AVERAGEX ( VALUES ( Dates[YearMonth] ), [Total Revenue] )

-- Stretch
Revenue Same Weekday LY =
CALCULATE ( [Total Revenue], DATEADD ( Dates[Date], -364, DAY ) )

Revenue FYTD Online =
CALCULATE (
    [Total Revenue],
    DATESYTD ( Dates[Date], "9/30" ),
    Stores[Channel] = "Online"
)

Revenue YoY % (safe) =
IF ( HASONEVALUE ( Dates[Year] ), [Revenue YoY %] )
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Total $50,613,219.96; 2025 $11,815,659.61; Dates 1,826 rows |
| B1 | YoY % 2023 14.13 %, 2024 11.73 %, 2025 12.90 %, 2026 −8.96 %; Jun 2025 PY $1,373,751.16 |
| B2 | Oct 2026 Prev Month $1,152,825.72; MoM % −31.79 % |
| C1 | Jun 2025 YTD $4,921,695.53; YTD PY $4,503,952.28; YTD YoY % 9.28 % |
| C2 | Sep 2026 FYTD $12,961,664.15; Oct 2026 FYTD $786,398.48; Mar 2026 FYTD $4,820,112.81 |
| C3 | Dec 2025 QTD $2,990,922.43; Nov 2025 QTD $1,464,384.21; MTD 1–15 Oct 2026 $378,240.93 |
| C4 | Oct 2026 Rolling 12M $13,068,366.99; Dec 2025 $11,815,659.61; Jun 2026 $12,567,355.88 |
| D | 2026 PY (to date) $9,504,432.82; YoY % (to date) 13.18 % |
| E1 | Naive sum: Total 9,892,629; 2026 1,810,662; 2025 2,020,716 |
| E2 | Units On Hand Total and 2026 = 134,219; Jan 2026 109,641; 2025 100,816; LASTDATE variant blank at 2026/Total; Online 2026-10-31 56,838 |
| F1 | Avg Monthly Revenue Total $872,641.72; 2025 $984,638.30; 2026 $1,075,714.02 |
| F2 | Chart: 2025-06 Revenue PY $1,373,751.16; 2025-07 Total Revenue $1,590,105.83 |
