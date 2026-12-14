# Module 04: DAX VII — advanced patterns

**Course:** Power BI · Level 3 · Module 04
**Estimated time:** 60–70 min lecture + 90 min lab (≈ 2 h 40 min)
**Previous:** Module 03 (Incremental refresh and advanced Power Query) → `Meridian-L3-M03.pbip`
**Next:** Module 05 (Tabular Editor, DAX Studio and the external-tools ecosystem) opens `Meridian-L3-M04.pbip`

## What this module covers

The last pure-DAX module of the track stops teaching functions and starts teaching **patterns**: named, reusable solutions to business questions that every analytics team eventually gets asked. Each pattern is presented in the same four parts (business question, model shape, DAX, performance note) and verified against a number computed with Python. The ten patterns are: **dynamic segmentation** (a disconnected band table, optionally driven by a what-if parameter, that buckets a column's values at query time); **ABC / Pareto classification** as a static calculated column and as a dynamic measure with a what-if threshold; the **running total without a date** (ordering by a measure with RANKX, the Pareto curve); the **cohort retention matrix** (first-purchase cohort month × months since, with a disconnected `Months Since` table); **new / returning / lost customers** with explicit definitions and EXCEPT / INTERSECT; **basket analysis** (products bought together, using a second disconnected Products table and TREATAS or INTERSECT over order IDs); **period comparison with a disconnected selector** (a SWITCH selector and a second Dates copy with TREATAS); **currency conversion** with daily exchange rates (LOOKUPVALUE vs a relationship, daily-rate vs average-rate, a currency selector, a missing-rate check); **parent-child hierarchies** (PATH, PATHITEM, PATHLENGTH, PATHCONTAINS, a ragged hierarchy hidden with ISINSCOPE and a browse-depth measure); and **events in progress** (open orders between two dates, with the difference between `ALL ( Sales )` and `REMOVEFILTERS ( Dates )`). The deck closes with a one-table summary of what grows with the data for each pattern and how to contain it, which Module 05 turns into measured server timings.

## Learning objectives

By the end of this module you can:

1. **Describe** any DAX pattern in four parts (business question, model shape, DAX, performance note) and **verify** its result against an independent computation.
2. **Build** dynamic segmentation with a disconnected band table and **explain** why its cost is bands × distinct values of the segmented column.
3. **Contrast** a static calculated column with a dynamic measure for ABC classification, **implement** both, and **choose** the right one for a slicer versus a filtered view.
4. **Construct** a cohort retention matrix and new / returning / lost customer measures from set operations over distinct IDs, and **explain** why such measures are non-additive.
5. **Apply** TREATAS over a high-cardinality fact column (OrderID) for basket analysis and over a disconnected Dates copy for period comparison, and **state** the cost driver of each.
6. **Convert** revenue with daily exchange rates through LOOKUPVALUE or a relationship, **quantify** the daily-vs-average-rate difference, and **guard** against missing rates.
7. **Flatten** the Employees parent-child hierarchy with the PATH family, **roll up** store revenue with PATHCONTAINS and **hide** ragged levels with ISINSCOPE; **write** a two-date events-in-progress measure that respects other slicers.

## Prerequisites

- Level 3 Modules 01–03 completed; `Meridian-L3-M03.pbip` saved with the full model: `Sales` (Import over ODBC with the incremental refresh policy from Module 3), `Returns`, `Targets`, `Inventory`, `Employees` (with the `Path` column from Level 2 / the starter), `Category` bridge, marked `Dates`, the `Time Calculations` calculation group, the web-sessions aggregation from Module 1, and the `_Measures` table with `Total Revenue`, `Order Count` and Lena's time-intelligence pack (`Revenue PY`, `Revenue Rolling 12M`, `Revenue FYTD`). Module 2's Fabric items are not used.
- Level 2 DAX fluency: evaluation contexts and context transition (L2 M03–M04), iterators and variables (L2 M05), time intelligence (L2 M06), table functions, TREATAS, what-if parameters, calculation groups and dynamic format strings (L2 M07), PATH basics (L2 M01, M10).
- Power BI Desktop, a 2025 or later monthly release, saving in PBIP format. Python 3 with pandas is optional, to rerun `snippets/expected_values.py`.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 38 slide objects, 42 rendered slides, 4 quizzes. Render with `node tools/build_deck.js powerbi/level-3/module-04-advanced-dax-patterns/deck.json` |
| `module-04-advanced-dax-patterns-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 4: Parts A–G (cohort retention, ABC, price bands, basket affinity, currency, Employees hierarchy, open orders) plus three stretch goals |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/patterns.dax` | Every table, column and measure in lab order, plus the deck-only period-selector pattern |
| `snippets/expected_values.py` | Recomputes every checkpoint number from `shared-data/data/` with pandas and prints the method |

## The Meridian story

**Lena Okafor**, Finance Controller, needs 2025 revenue in euros for the European investor update and wants to know how wrong the average-rate shortcut is: converting day by day with `exchange_rates.csv` gives €11,309,440.71, converting the year total at the average 2025 rate gives €11,276,473.83, a gap of €32,966.87 (0.29 %) that comes from Meridian's July and December peaks. **Tomás Reyes**, Merchandising Director, wants a stable ABC class for his catalogue (A 130, B 96, C 117 products, matching `REFERENCE_NUMBERS.md`) and a dynamic version he can re-cut by year or category with a what-if threshold; he also wants revenue by price band (the four bands sum exactly to $50,613,219.96) and the companions of Meridian's best kayak, Expedition Kayak 960, which appears in 433 orders and is most often bought with Ultralight Paddle 510. **Priya Natarajan**, Head of E-commerce, gets a cohort retention matrix (the January 2024 cohort of 164 customers retains 9.15 % at month 3 and 4.27 % at month 12) and a daily count of open online orders, which peaks at 353 order lines on 7 December 2025. **Marcus Oyelaran**, VP Retail Operations, gets revenue rolled up his org chart with PATHCONTAINS: $50.6M at his level, each regional manager's region total beneath him, each store manager's store beneath them, with ISINSCOPE hiding the ragged levels. The stretch goal computes new, returning and lost customers by year; 1,892 new customers in 2025 ties back to the customer-analytics line of the reference numbers.

## Certification mapping

PL-300 · *Model the data*: "Create calculated columns" (static ABC, PATH family, Level columns), "Create calculated tables" (disconnected band, selector and filter tables), "Create measures using DAX" (iterators, CALCULATE modifiers, TREATAS, LOOKUPVALUE), "Create hierarchies" (parent-child, ragged), "Implement time intelligence" (period selector), and *Optimize model performance*: "Identify poorly performing measures" (the performance table). Four quiz questions are written in exam style.
