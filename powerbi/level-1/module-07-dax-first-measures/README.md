# Module 07: DAX I — calculated columns and measures

**Course:** Power BI · Level 1 · Module 07
**Estimated time:** 60 min lecture + 75 min lab (≈ 2 h 15 min)
**Previous:** Module 06 (Date tables and time basics) → `Meridian-L1-M06.pbix`
**Next:** Module 08 (Core visuals) opens `Meridian-L1-M07.pbix`

## What this module covers

The model you built in Modules 05 and 06 can finally calculate something. This module introduces DAX (Data Analysis Expressions), the formula language of Power BI, and the two objects you create with it most often: **measures** and **calculated columns**. You learn the aggregation functions that cover most Level 1 reports (SUM, AVERAGE, MIN, MAX, COUNT, COUNTA, COUNTROWS, DISTINCTCOUNT), why every division in a measure uses DIVIDE, and the single most important idea in Power BI, **filter context**: each cell of a visual filters the model, then the measure runs on the rows that are left. The module closes with the housekeeping habits that make a model pleasant to inherit: a `_Measures` table, formats, naming conventions, quick measures (briefly) and readable, commented DAX.

## Learning objectives

By the end of this module you can:

1. **Explain** what DAX is and name the three objects it produces (measures, calculated columns, calculated tables).
2. **Distinguish** a calculated column from a measure by when it is computed, where it is stored, and which context it runs in, and **choose** the right one for a given request.
3. **Write** explicit measures using SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT and DIVIDE, referencing other measures by name.
4. **Describe** how a visual's filter context determines a measure's value, using a matrix by Year as the example.
5. **Organize** measures in a dedicated `_Measures` table with correct formats and Title Case names.
6. **Format** DAX in the DAX Formatter style with comments.

## Prerequisites

- Modules 01–06 completed; `Meridian-L1-M06.pbix` saved (star schema: Sales → Products, Stores, Customers, Dates; DAX date table marked as date table; auto date/time off).
- Comfort with Excel formulas such as `=SUM(B2:B500)` and `=A2/B2`.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (39 slide objects, 43 rendered; 5 quizzes). Render with `node tools/build_deck.js powerbi/level-1/module-07-dax-first-measures/deck.json` |
| `lab.md` | Lab 7: build the `_Measures` table and twelve measures, one calculated column, verification matrices |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300] |
| `snippets/measures.dax` | Every formula from the lab, formatted, with expected values |

## The Meridian story

**Lena Okafor**, Finance Controller, has been reading revenue off a card labelled "Sum of LineTotal" since Module 01 and does not trust it. She asks for a set of named, formatted, documented measures, above all **Gross Margin** and **Margin %**, that every report at Meridian uses the same way. You build the first twelve:

| Measure | DAX | Expected (no filters) |
|---|---|---|
| Total Revenue | `SUM ( Sales[LineTotal] )` | $50,613,219.96 |
| Total Cost | `SUM ( Sales[LineCost] )` | $27,320,441.90 |
| Gross Margin | `[Total Revenue] - [Total Cost]` | $23,292,778.06 |
| Margin % | `DIVIDE ( [Gross Margin], [Total Revenue] )` | 46.02% |
| Units Sold | `SUM ( Sales[Quantity] )` | 210,224 |
| Order Count | `DISTINCTCOUNT ( Sales[OrderID] )` | 108,695 |
| Line Count | `COUNTROWS ( Sales )` | 169,502 |
| Customer Count | `DISTINCTCOUNT ( Sales[CustomerID] )` | 22,726 |
| Average Order Value | `DIVIDE ( [Total Revenue], [Order Count] )` | $465.64 |
| Lines per Order | `DIVIDE ( [Line Count], [Order Count] )` | 1.56 |
| Average Discount | `AVERAGE ( Sales[Discount] )` | 7.29% |
| Revenue per Customer | `DIVIDE ( [Total Revenue], [Customer Count] )` | $2,227.11 |

Module 08 (Marcus's Sales Overview) and every later module build visuals on these twelve measures, so the names and the `_Measures` table must match exactly.

## Certification mapping

PL-300 · *Model the data*: "Create calculated columns", "Create measures", "Implement measures using DAX", "Use basic statistical functions", and the first exposure to filter context. Three quiz questions are written in exam style.
