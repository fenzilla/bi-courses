# Module 09: Performance tuning

**Course:** Power BI · Level 2 · Module 09
**Estimated time:** 65 min lecture + 90 min lab (≈ 2 h 35 min)
**Previous:** Module 08 (Visual calculations and advanced visuals) → `Meridian-L2-M08.pbix`
**Next:** Module 10 (Security) opens `Meridian-L2-M09.pbix`

## What this module covers

Every earlier module asked whether a number was right. This one asks how long it took and why. You learn where time goes in Power BI (refresh, query, render), how the VertiPaq storage engine stores data in columns with dictionary, value and run-length encoding, and why a column's cardinality (number of distinct values) matters more than its row count. You measure a slow report with **Performance Analyzer** inside Desktop and with **DAX Studio** (free, optional) alongside it: Server Timings, formula engine versus storage engine, SE query counts, CallbackDataID, query plans at a glance and VertiPaq Analyzer metrics. You then fix six DAX anti-patterns (table filters over the whole fact, nested iterators, IF inside SUMX, repeated SUMs, per-row CALCULATE, counts via SUMMARIZE) with rewrites that return identical results, and apply report-level hygiene: fewer visuals, no giant tables, the Apply all slicers button, query reduction settings and the Optimize ribbon. The module closes with a preview of aggregations, Large semantic model format, incremental refresh and storage modes, which Level 3 builds properly.

## Learning objectives

By the end of this module you can:

1. **Diagnose** which clock a slow report suffers from (refresh, query or render) using Performance Analyzer's DAX query / Visual display / Other split.
2. **Explain** how VertiPaq stores a column (columnar, dictionary vs value encoding, run-length encoding, segment sort order) and **predict** from cardinality which Meridian columns are expensive.
3. **Reduce** model size by removing or changing columns (unique text keys, datetime split, fixed decimal, free text, unused columns, calculated columns, Auto date/time) and **justify** the trade-off when a relationship depends on an expensive key.
4. **Read** DAX Studio Server Timings and VertiPaq Analyzer output: FE vs SE time, SE query count, CallbackDataID, largest columns.
5. **Rewrite** six anti-pattern measures into storage-engine-friendly equivalents and **verify** identical results against the reference numbers.
6. **Apply** report-level optimisations: visual count, Apply all slicers, query reduction presets, Pause visuals.

## Prerequisites

- Modules 01–08 completed; `Meridian-L2-M08.pbix` saved (full model with Sales, Returns, Targets, Inventory, Employees; Level 1 measures `Total Revenue`, `Total Cost`, `Gross Margin` in `_Measures`).
- Comfortable with CALCULATE, context transition and iterators (Modules 03–05).
- Optional: DAX Studio installed from daxstudio.org. Every lab step has a fallback without it.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (36 slide objects, 40 rendered; 4 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-09-performance/deck.json` |
| `lab.md` | Lab 9: the slow report. Parts A–E plus stretch goals |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/bad_measures.dax` | Six deliberately slow but correct measures students paste in (with expected values) |
| `snippets/good_measures.dax` | The fast equivalents with identical results, plus the TOPN variant and the aggregation measure |
| `snippets/sales_agg.m` | Power Query for the stretch-goal aggregation table (Month × Store × Category, 15,269 rows) |
| `module-09-performance-slides.pptx` | Rendered deck (the speaker notes are the lecture) |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Marcus Oyelaran**, VP Retail Operations, loves the analytics page from Module 8 but says it "takes forever after a slicer click", and **Sam Kowalczyk** adds that the file keeps growing. You rebuild a deliberately heavy page (a 169,502-row table, 12 visuals and six slow measures), record a Performance Analyzer baseline, then shrink the model, fix the DAX and lighten the page, re-measuring after each change. Nothing may change in the numbers:

| Measure | Expected (no filters) | Source |
|---|---|---|
| Online Revenue (exists from Level 1 Module 10 / Module 04) | $21,886,208.83 | REFERENCE_NUMBERS, revenue by region (Online) |
| Average Order Value (X) (exists from Module 05; Level 1's `Average Order Value` DIVIDE version gives the same number) | $465.64 | REFERENCE_NUMBERS, grand totals |
| Customer Count (Level 1) | 22,726 | REFERENCE_NUMBERS, customers who purchased |
| Margin % (Level 1, refactored with VAR in Module 05) | 46.02% | REFERENCE_NUMBERS, grand totals |
| Top Product Revenue | $803,626.14 | REFERENCE_NUMBERS, top 10 products (Expedition Paddle 330) |
| Discounted Revenue | $25,574,280.16 | Computed in Python: SUM(LineTotal) over the 91,627 lines with Discount > 0 |

Also computed for this module from `sales_all.csv` and `customers.csv`: column cardinalities (OrderLineID 169,502; OrderID 108,695; Customers[Email] 23,999; LineTotal 1,997; Discount 7) and the value of the *wrong* AOV variant ($590.85, line-weighted) that the lab uses to show that slow and wrong are different problems. Note the deliberate design of `Bad Avg Order Value`: it is a *slow but correct* nested iterator (a FILTER over all of Sales for every order) so that its fast twin returns the same $465.64; the $590.85 variant is quoted only as a warning, never pasted into the model.

## Certification mapping

PL-300 · *Model the data: Optimize model performance*: "Improve performance by identifying and removing unnecessary rows and columns", "Identify poorly performing measures, relationships, and visuals by using Performance Analyzer", "Improve performance by choosing optimal data types", "Improve performance by summarizing data". Four quiz questions are written in exam style.
