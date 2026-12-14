# Module 05: DAX IV — iterators and variables

**Course:** Power BI · Level 2 · Module 05
**Estimated time:** 60 min lecture + 90 min lab (≈ 2 h 30 min)
**Previous:** Module 04 (DAX III: CALCULATE and filter modifiers) → `Meridian-L2-M04.pbix`
**Next:** Module 06 (DAX V: time intelligence) opens `Meridian-L2-M05.pbix`

## What this module covers

Modules 03 and 04 gave you the two evaluation contexts and the one function that changes them. This module combines them. An **iterator** (any DAX function ending in X: SUMX, AVERAGEX, MINX, MAXX, COUNTX, COUNTAX, PRODUCTX, CONCATENATEX, RANKX) takes a table and an expression, evaluates the expression once per row in a row context, and aggregates. When the expression is a **measure**, context transition fires for each row, which is how one line of DAX turns 169,502 order lines into a per-order average, median or maximum. You learn to choose the table you iterate (the fact table for line-level math, `VALUES ( key )` for a coarser grain), what nesting costs, and why `SUM ( col )` is just `SUMX ( table, col )`.

The second half introduces **VAR / RETURN**: syntax, scoping, the rule that a variable is evaluated once where it is declared (so a VAR above CALCULATE never responds to the filter), and using variables for readability and debugging. The module closes with three production patterns: weighted averages, replacing calculated columns with SUMX, and error-proof division with DIVIDE, ISBLANK, COALESCE and IFERROR; plus DAX Formatter conventions and the performance habits (filter instead of IF, keep the formula engine out of the row) that Module 09 measures properly.

## Learning objectives

By the end of this module you can:

1. **Explain** how an iterator evaluates (table argument → row context → row expression → aggregation) and **state** why `SUM` cannot accept an expression while `SUMX` can.
2. **Write** per-order and per-product measures with `AVERAGEX`, `MEDIANX`, `MAXX` and `FILTER` over `VALUES ( key )`, and **describe** the context transition that a measure reference triggers inside them.
3. **Choose** the table to iterate for a given business question (line, order, product, store) and **estimate** the cost of nested iterators.
4. **Refactor** measures with `VAR` / `RETURN`, **predict** the value of a variable declared outside versus inside `CALCULATE`, and **debug** a measure by returning an intermediate variable.
5. **Implement** a weighted average with `SUMX ( value × weight ) / SUM ( weight )` and **justify** when it differs from a simple `AVERAGE`.
6. **Apply** `DIVIDE`, `COALESCE`, `ISBLANK` and `IFERROR` correctly and **format** DAX in the DAX Formatter long style.

## Prerequisites

- Modules 01–04 of Level 2 completed; `Meridian-L2-M04.pbix` saved (Level 1 star schema plus Returns, Targets, Category, Employees, Inventory; `_Measures` table with `Total Revenue`, `Total Cost`, `Gross Margin`, `Margin %`, `Order Count`, `Line Count`, `Average Order Value`, `Average Discount`; Module 4 % of total, channel (`Online Revenue`, `Store Revenue`) and ranking measures).
- Comfortable with row context vs filter context (Module 03) and CALCULATE filter arguments (Module 04).

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (36 slide objects, 40 rendered; 5 sections, 4 quizzes, 5 code slides). Render with `node tools/build_deck.js powerbi/level-2/module-05-iterators-variables/deck.json` |
| `module-05-iterators-variables-slides.pptx` | Rendered deck (regenerate after editing `deck.json`; the speaker notes are the lecture) |
| `lab.md` | Lab 5: Lena's and Priya's measure pack — 14 iterator measures, 3 VAR refactors, 1 debugging exercise, 3 stretch goals |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/measures.dax` | Every formula from the lab, formatted, with expected values |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Lena Okafor**, Finance Controller, wants to know how many list-price dollars Meridian gives away in discounts and what share of gross that is, and she wants the existing ratios rewritten so an auditor can read them line by line. **Priya Natarajan**, Head of E-commerce, wants an order profile: average, median and largest order, lines per basket, and how much revenue sits in orders over $1,000. **Tomás Reyes** adds an average-revenue-per-product measure and a dynamic "top 3 categories" title. Along the way you inherit a measure from Marcus's team that "doesn't respond to the filter", and you diagnose it as a VAR declared outside CALCULATE.

Expected values (computed with Python over `shared-data/data/L1-core/sales_all.csv`, methods stated in the lab answer key): Discount Amount $3,982,066.65 · Gross Revenue $54,595,408.07 · Discount % 7.29% · Average Order Value (X) $465.64 · Median Order Value $294.98 · Max Order Value $7,229.94 · Average Basket Lines 1.56 · Weighted Avg Discount 7.2938% vs simple 7.2868% · Orders over $1,000 = 12,367 holding $19,792,052.45 · Average Product Revenue $147,560.41 · Top 3 Categories "Water Sports, Camping, Climbing" · Store Revenue $28,727,011.13 (the Module 4 measure, confirmed after the debugging exercise) · Revenue per Square Foot $66.88 (stretch).

## Notes for instructors

- `Gross Revenue − Total Revenue` = $3,982,188.11, which is $121.46 more than the SUMX `Discount Amount`, because `LineTotal` was rounded to cents per line in the source. The lab uses this to show that an iterator recomputes from components; keep the SUMX figure as the answer.
- All 343 products have sales on the whole model, so `Average Product Revenue` equals revenue ÷ 343 unfiltered. The lab filters to Meridian Portland (S038; 308 products sold) to show AVERAGEX skipping blanks ($787.42 vs $707.07).
- `MEDIANX` is used in the lab as a sibling of `AVERAGEX`; it is not covered on its own slide beyond the X-family table's mention of same-shape functions.
