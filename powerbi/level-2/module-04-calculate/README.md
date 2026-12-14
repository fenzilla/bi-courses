# Module 04: DAX III — CALCULATE and filter modifiers

**Course:** Power BI · Level 2 · Module 04
**Estimated time:** 60 min lecture + 85 min lab (≈ 2 h 25 min)
**Previous:** Module 03 (DAX II: evaluation context) → `Meridian-L2-M03.pbix`
**Next:** Module 05 (DAX IV: iterators and variables) opens `Meridian-L2-M04.pbix`

## What this module covers

Module 03 explained the two evaluation contexts and showed CALCULATE performing context transition. This module studies CALCULATE itself, the only DAX function that changes the filter context, and the family of functions that go inside it. You learn the precise order in which CALCULATE works (filter arguments are evaluated in the original context, context transition happens, filters are applied by overwriting existing filters on the same columns, then the expression is evaluated), why a boolean filter argument is shorthand for `FILTER ( ALL ( column ), condition )` and what that forbids, and what each modifier does to the filters that reach the expression: ALL, ALLEXCEPT, ALLSELECTED, REMOVEFILTERS, VALUES and KEEPFILTERS. You apply them to the three percent-of-total patterns (grand total, parent, visual total), use USERELATIONSHIP to report on the inactive ShipDate relationship, use CROSSFILTER to change a relationship's direction inside one measure, rank with RANKX and sum the top N with TOPN, and finish with the mistakes that appear in every cohort's files and a look at CALCULATETABLE.

## Learning objectives

By the end of this module you can:

1. **Predict** the result of a CALCULATE by walking its four steps (evaluate filter arguments in the original context, context transition, overwrite/add filters, evaluate), including when several filter arguments or nested CALCULATEs are involved.
2. **Rewrite** a boolean filter argument as its `FILTER ( ALL ( column ), condition )` equivalent and **state** why it cannot reference two columns or a measure.
3. **Choose** between ALL, ALLEXCEPT, ALLSELECTED, REMOVEFILTERS, VALUES and KEEPFILTERS for a given "ignore or respect this filter" request, and **explain** which filters survive in each case.
4. **Build** the three % of total measures (grand total, parent, visual total) and **verify** them against the Meridian year × category reference numbers.
5. **Write** measures that use USERELATIONSHIP on the inactive `Sales[ShipDate]` relationship and CROSSFILTER to change relationship direction, without altering the model.
6. **Rank** categories and stores with RANKX over ALL/ALLEXCEPT and **sum** the top N products with TOPN inside CALCULATE, avoiding the "everything ranks 1" and total-row traps.

## Prerequisites

- Modules 01–03 of Level 2 completed; `Meridian-L2-M03.pbix` saved. The model has facts Sales, Returns, Targets, Inventory; dimensions Products, Stores, Customers, Dates (marked as date table), Category (built from Products with DISTINCT in Module 01), Employees; the inactive `Sales[ShipDate] → Dates[Date]` relationship; and the measures Total Revenue, Line Count, Order Count, Return Count and Target Revenue.
- Comfort with the Module 03 vocabulary: row context, filter context, context transition, expanded table.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (38 slide objects, 43 rendered; 5 quizzes, 5 code slides, 1 demo). Render with `node tools/build_deck.js powerbi/level-2/module-04-calculate/deck.json` |
| `lab.md` | Lab 4: Marcus's share-and-rank pack, Parts A–E plus stretch goals |
| `quiz.md` | 14-question knowledge check, 5 marked [PL-300] |
| `snippets/measures.dax` | Every formula from the lab, formatted, with expected values |
| `module-04-calculate-slides.pptx` | Rendered deck (the speaker notes are the lecture) |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Marcus Oyelaran**, VP Retail Operations, has the Module 03 model and a list of questions that all turn out to be CALCULATE questions: what share of revenue is each category and each subcategory within its category; how big is the online channel and is its share still growing; which category and which store in each region lead; how much do the top ten products bring in; what do the physical stores achieve against target; and, for Priya's e-commerce team, what does revenue look like by the month goods actually shipped. He also wants the percentages to behave sensibly when he clicks a slicer, which is where the three denominators come in. You build the pack:

| Measure | Pattern | Expected (no filters unless stated) |
|---|---|---|
| Revenue All Categories | `CALCULATE ( [Total Revenue], ALL ( Products[Category] ) )` | $50,613,219.96 on every Category row |
| % of Total Revenue | REMOVEFILTERS () denominator | Water Sports 39.20% |
| % of Category (parent) | ALLEXCEPT ( Products, Products[Category] ) | Kayaks 24.72% of Water Sports; Sleeping Bags 22.26% of Camping |
| % of Visual Total | ALLSELECTED () | Camping 41.71% when Camping, Hiking, Climbing are selected |
| Online Revenue / Store Revenue | boolean filter on `Stores[Channel]` (Level 1 Module 10 already has `Online Revenue` with this formula; keep it) | $21,886,208.83 / $28,727,011.13 |
| Online Share % | DIVIDE of the two (the two-measure form of Level 1's `Online Share`) | 43.24% (by year 36.04 → 49.00%) |
| Water Sports Revenue (Keep) | KEEPFILTERS | BLANK when the slicer is Camping |
| Revenue by Ship Date | USERELATIONSHIP ( Sales[ShipDate], Dates[Date] ) | WEB Sep 2026: $648,018.47 vs $601,959.21 by order date |
| Target Revenue via Products | CROSSFILTER ( Products[Category], Category[Category], Both ) | Water Sports target $22,656,032.00 |
| Category Rank | RANKX ( ALL ( Products[Category] ), ... ) | Water Sports 1 … Accessories 7 |
| Store Rank in Region | RANKX ( ALLEXCEPT ( Stores, Stores[Region] ), ... ) | Grand Rapids, Colorado Springs, Boston, Flagstaff are #1 |
| Top 10 Products Revenue | CALCULATE with TOPN ( 10, ALL ( Products ), ... ) | $6,881,731.20 (13.60%) |
| Attainment % (Stores only) | boolean filters on numerator and denominator (alongside Module 01's `Attainment %`) | 85.51% all years |

Module 05 opens `Meridian-L2-M04.pbix` and continues from RANKX and TOPN into the iterator family and variables.

## Certification mapping

PL-300 · *Model the data → Create model calculations by using DAX*: "Use CALCULATE to manipulate filters", "Implement time intelligence measures" (role-playing date via USERELATIONSHIP), "Use basic statistical functions", and *Design and implement a data model*: "Configure a role-playing dimension", "Configure bidirectional cross-filtering". Five quiz questions are written in exam style.
