# Module 03: DAX II — evaluation context

**Course:** Power BI · Level 2 · Module 03
**Estimated time:** 60 min lecture + 90 min lab (≈ 2 h 30 min)
**Previous:** Module 02 (Power Query advanced) → `Meridian-L2-M02.pbix`
**Next:** Module 04 (DAX III: CALCULATE and filter modifiers) opens `Meridian-L2-M03.pbix`

## What this module covers

This is the most important conceptual module in Level 2. Every DAX formula is evaluated inside a **context**, and there are exactly two kinds. **Row context** is "the current row": it exists in calculated columns and inside iterator functions (SUMX, AVERAGEX, FILTER and friends), and nowhere else; it lets you reference a bare column, and it does *not* filter anything. **Filter context** is a set of filters on columns, created by a visual's rows, columns and legend, by slicers, by the Filters pane and by CALCULATE; it reduces the tables before an aggregation runs. The module traces one matrix cell (Category = Camping, Year = 2025) from filter context to the $1,718,974.56 it displays, explains why `SUM ( Sales[LineTotal] )` in a calculated column returns the grand total on every row, and then introduces **context transition**: CALCULATE, and every measure reference, converts the current row context into an equivalent filter context, which is why `CALCULATE ( SUM ( Sales[LineTotal] ) )` on Products gives product revenue. Along the way: RELATED vs RELATEDTABLE, the hidden CALCULATE around measures inside iterators, the duplicate-row trap, expanded tables (lightly), EARLIER and why VAR replaced it, and two debugging tools: DAX query view (EVALUATE, SUMMARIZECOLUMNS, DEFINE MEASURE) and a four-measure "context inspector".

The lab is built around **prediction**: students write down what each column or cell will show before building it, then check against the reference numbers.

## Learning objectives

By the end of this module you can:

1. **Identify** whether a given point in a DAX expression has a row context, a filter context, both or neither, and **state** where row context can exist.
2. **Predict** the value a measure shows in any cell of a matrix by listing the filters in that cell's filter context and the rows that survive them.
3. **Explain** why an aggregation in a calculated column ignores the current row, and **fix** it with CALCULATE, RELATED or RELATEDTABLE as appropriate.
4. **Describe** context transition and **predict** its effect on measures referenced inside iterators, including the duplicate-row pitfall.
5. **Rewrite** an EARLIER expression using VAR, and **explain** how nested row contexts resolve column references.
6. **Debug** a measure by making its filter context visible with inspector measures and by evaluating it in DAX query view with SUMMARIZECOLUMNS and DEFINE MEASURE.

## Prerequisites

- Level 1 complete, in particular Module 07 (measures, calculated columns, first exposure to filter context) and the `_Measures` table with `Total Revenue`.
- Level 2 Modules 01–02; `Meridian-L2-M02.pbix` saved. Only the five core tables and `Total Revenue` are actually used in this lab, so the rejoining path is short.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 37 slide objects, 42 rendered (5 quizzes), 5 sections. Render with `node tools/build_deck.js powerbi/level-2/module-03-evaluation-context/deck.json` |
| `lab.md` | Lab 3: predict-then-build calculated columns (Part A), the context inspector (B), the AVERAGEX context-transition trap (C), DAX query view (D), clean-up and save (E); three stretch goals |
| `quiz.md` | 14-question knowledge check in prediction style, 4 marked [PL-300] |
| `snippets/calculated_columns.dax` | Every calculated column from the lab and stretch goals, with expected values |
| `snippets/measures.dax` | Inspector and AVERAGEX measures, with expected values |
| `snippets/queries.dax` | DAX query view queries for Part D and troubleshooting |
| `module-03-evaluation-context-slides.pptx` | Rendered deck (the speaker notes are the lecture) |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Tomás Reyes**, Merchandising Director, wants lifetime revenue stored on every product and a first-order date on every customer so he can slice by them, and he wants to understand why a previous analyst's "product revenue" column showed fifty million dollars on every row. The lab reproduces that mistake deliberately, explains it, and fixes it three ways.

| Object | DAX | Expected |
|---|---|---|
| `Sales[All Revenue Wrong]` (deleted) | `SUM ( Sales[LineTotal] )` | $50,613,219.96 on all 169,502 rows |
| `Sales[Category]` | `RELATED ( Products[Category] )` | 7 distinct values |
| `Products[Product Revenue]` | `CALCULATE ( SUM ( Sales[LineTotal] ) )` | Top: Expedition Paddle 330, $803,626.14 |
| `Products[Product Revenue X]` | `SUMX ( RELATEDTABLE ( Sales ), Sales[LineTotal] )` | Identical to the above |
| `Customers[First Order Date]` | `CALCULATE ( MIN ( Sales[OrderDate] ) )` | 1,892 customers in 2025; 1,274 blank |
| `Customers[Order Count]` | `CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ) )` | 20,959 customers ≥ 2 |
| Inspector, Camping × 2025 | `COUNTROWS ( Sales )` etc. | 5,277 · 1 · True · 2025 |
| `Avg Product Revenue` | `AVERAGEX ( Products, [Total Revenue] )` | $147,560.41 (÷ 343; all products have sales) |
| `Avg Customer Revenue` | `AVERAGEX ( Customers, [Total Revenue] )` | $2,227.11 (÷ 22,726 buyers, not 24,000) |
| Revenue per Order by Category (query) | `DEFINE MEASURE ... DIVIDE ( [Total Revenue], DISTINCTCOUNT ( Sales[OrderID] ) )` | Water Sports 984.12 … Accessories 121.33 |

Values not in `REFERENCE_NUMBERS.md` (5,277 lines; $147,560.41; $2,227.11; per-category revenue per order; first-order-year counts) were computed in Python with pandas from `sales_all.csv` and `products.csv` by the same method the DAX uses; each is stated with its method in the lab checkpoints.

Module 04 opens `Meridian-L2-M03.pbix` and uses the inspector matrix to show what CALCULATE's filter arguments do to the filter context students can now see.

## Certification mapping

PL-300 · *Model the data*: "Create calculated columns", "Implement measures using DAX" (CALCULATE, iterators, context transition), "Use DAX query view to evaluate and troubleshoot DAX expressions". Four quiz questions are written in exam style.
