# Module 06: DAX V — time intelligence

**Course:** Power BI · Level 2 · Module 06
**Estimated time:** 60 min lecture + 85 min lab (≈ 2 h 25 min)
**Previous:** Module 05 (DAX IV: iterators and variables) → `Meridian-L2-M05.pbix`
**Next:** Module 07 (DAX VI: table functions, calculation groups, field parameters) opens `Meridian-L2-M06.pbix` and expects the measures listed below

## What this module covers

Almost every finance question is a comparison over time: prior year, year to date, fiscal year to date, rolling twelve months, month over month. DAX's **time-intelligence** functions answer them, and this module explains the single idea that makes them easy: each function returns a **table of dates** that CALCULATE uses to replace the current date filter. With that model in hand you learn the shifting family (DATEADD, SAMEPERIODLASTYEAR, PARALLELPERIOD, PREVIOUSMONTH and friends), the accumulating family (DATESYTD/QTD/MTD, TOTALYTD with Meridian's `"9/30"` fiscal year end, DATESINPERIOD and DATESBETWEEN for rolling windows), and the prerequisites that make them work (a marked, contiguous date table; relationships on `Dates[Date]`; auto date/time off).

Two traps get their own sections. **Partial periods:** Meridian's data ends on 2026-10-31, so a naive year-over-year for 2026 reads −8.96 % when like-for-like growth is +13.18 %; you learn to cap the prior-year dates at the same elapsed point. **Semi-additive measures:** inventory snapshots must be summed across stores but never across time; you build closing-balance measures with LASTDATE, LASTNONBLANK and LASTNONBLANKVALUE and see why the "last date in the period" and the "last date with data" differ. The module closes with averages over months (AVERAGEX over VALUES of a period column), a naming convention for time-intelligence measures, and a gallery of common mistakes.

## Learning objectives

By the end of this module you can:

1. **Verify** that a model meets the requirements for time intelligence (marked contiguous date table, relationships on the date column, auto date/time off) and **diagnose** the blank-result symptoms when it does not.
2. **Explain** how a time-intelligence function produces its result as a table of dates consumed by CALCULATE, and **trace** the evaluation for a given matrix row.
3. **Choose** between DATEADD, SAMEPERIODLASTYEAR, PARALLELPERIOD and the PREVIOUS/NEXT family for a given comparison, and **write** PY, YoY %, previous-month and MoM % measures.
4. **Write** YTD, QTD, MTD, fiscal YTD (year end `"9/30"`) and rolling 12-month measures, and **verify** them against reference values.
5. **Correct** a misleading partial-period comparison by capping prior-year dates at the last date with data, and **describe** why built-in functions fail on week-based calendars.
6. **Build** semi-additive closing-balance measures for inventory with LASTNONBLANK / LASTNONBLANKVALUE and **explain** when LASTDATE returns blank.

## Prerequisites

- Modules 01–05 of Level 2 completed; `Meridian-L2-M05.pbix` saved. The file contains: the multi-fact model (Sales, Returns, Targets, Inventory snapshots, Employees); a DAX `Dates` calculated table 2022-01-01 to 2026-12-31, marked as date table, with Year, Quarter, MonthNumber, MonthName, YearMonth, FiscalYear (starts 1 Oct) and FiscalQuarter; `Inventory` related to `Dates` on `SnapshotDate`; the `_Measures` table with `Total Revenue`.
- Solid understanding of CALCULATE filter arguments (Module 04) and context transition inside iterators (Modules 03 and 05); both are reused on every slide.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (38 slide objects, 43 rendered; 5 code slides, 5 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-06-time-intelligence/deck.json` |
| `lab.md` | Lab 6: Lena's time-intelligence pack, the partial-year fix, semi-additive inventory, averages, matrix and line chart |
| `quiz.md` | 14-question knowledge check, 5 marked [PL-300] |
| `snippets/time_intelligence.dax` | Every formula from the lab with expected values, plus the stretch goals |
| `module-06-time-intelligence-slides.pptx` | Rendered deck (the speaker notes are the lecture) |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Lena Okafor**, Finance Controller, wants one agreed set of time comparisons that every Meridian report uses, with an honest 2026 growth figure, and **Marcus Oyelaran** needs month-end units on hand that do not add twelve snapshots together. You build the pack on `Total Revenue` and the closing-balance measures on `Inventory`:

| Measure | Pattern | Checkpoint |
|---|---|---|
| Revenue PY | `CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )` | Jun 2025 = $1,373,751.16 |
| Revenue YoY, Revenue YoY % | difference and DIVIDE | 2023 14.13 %, 2024 11.73 %, 2025 12.90 % |
| Revenue Prev Month, Revenue MoM % | PREVIOUSMONTH | Oct 2026 −31.79 % |
| Revenue YTD, Revenue YTD PY, Revenue YTD YoY % | TOTALYTD, wrapped in SAMEPERIODLASTYEAR | Jun 2025: $4,921,695.53 / $4,503,952.28 / 9.28 % |
| Revenue FYTD | `TOTALYTD ( …, "9/30" )` | Sep 2026 = $12,961,664.15 (FY2026) |
| Revenue QTD, Revenue MTD | TOTALQTD, TOTALMTD | Dec 2025 QTD = $2,990,922.43 |
| Revenue Rolling 12M | DATESINPERIOD from MAX(Dates[Date]) | Oct 2026 = $13,068,366.99 |
| Revenue PY (to date), Revenue YoY % (to date) | SAMEPERIODLASTYEAR + `Dates[Date] <= EDATE ( last sales date, -12 )` | 2026: $9,504,432.82, +13.18 % (not −8.96 %) |
| Units On Hand (+ LASTDATE and LNBV variants); Module 01's `Units On Hand (naive, do not use)` deleted | LASTNONBLANK / LASTDATE / LASTNONBLANKVALUE | Total = 134,219; Jan 2026 = 109,641; naive SUM = 9,892,629 |
| Avg Monthly Revenue | `AVERAGEX ( VALUES ( Dates[YearMonth] ), [Total Revenue] )` | 2025 = $984,638.30 |

Module 07 builds a **Time Calculations** calculation group (Current, PY, YoY %, YTD, Rolling 12M, FYTD) alongside these measures and compares the two; the measures stay in the model (Modules 08–12 use `Revenue PY`, `Revenue YoY %`, `Revenue YTD`, `Revenue FYTD` and `Revenue Rolling 12M` by name), so the names above must match exactly. The `Dates` table runs to 2026-12-31 in both modules, which is why a Rolling 12M value on a Year row equals that year's total; Module 07 points this out again.

## Certification mapping

PL-300 · *Model the data → Create model calculations by using DAX*: "Implement time intelligence measures", "Create semi-additive measures", "Use CALCULATE to manipulate filters"; plus *Prepare the data / Design a semantic model*: "Create a date table" and "Configure table and column properties" (mark as date table). Five quiz questions are written in exam style.
