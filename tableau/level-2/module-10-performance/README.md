# Module 10: Performance

**Course:** Tableau · Level 2 · Module 10
**Estimated time:** 60 min lecture + 90 min lab (Parts A–D) + 15 min quiz
**Previous:** Module 09, Analytics pane and statistics (`Meridian-L2-M09.twbx`: about 40 sheets, the Level 1 dashboards and the Module 7 **Drill-into-set** dashboard, LODs, table calcs, maps, a forecast and clusters)
**Next:** Module 11, Tableau Cloud/Server for analysts (opens `Meridian-L2-M10.twbx`)

## Why this module matters

Nine modules of building have produced a large workbook, and Sam Kowalczyk (IT / Data Platform lead) is now hearing that Marcus's store dashboards take twenty seconds to open. Most analysts respond to that with guesses: "it's the LODs", "it's the live connection". This module replaces guessing with measurement. You learn the five stages Tableau goes through on every refresh (connect → query → compute → layout → render), how to record a performance session and read the Performance Summary workbook, which data-side levers (extracts, hidden fields, extract filters, aggregation, materialized calculations, relationships) and which workbook-side levers (filter design, calculation patterns, sheets, marks, fixed size) move the clock, how the Workbook Optimizer checks a workbook against Tableau's rule set, and a four-step tuning loop: measure, change one thing, re-measure, keep or revert.

## Learning objectives

By the end of this module you will be able to:

1. **Name** the stage (connect, query, compute, layout, render) a slow view is spending time in, and **map** each Performance Recorder event type (Connecting to Data Source, Compiling Query, Executing Query, Geocoding, Computing Layout, Blending Data, Server Rendering) to that stage and to a fix.
2. **Record** a performance session in Tableau Desktop (**Help → Settings and Performance → Start/Stop Performance Recording**), **save** the summary workbook, and **read** the timeline, the events sorted by duration and the query text to identify the top three events.
3. **Tune an extract** by hiding unused fields, adding an extract filter (Order Date ≥ 2024-01-01 keeps 109,645 of 169,502 lines), aggregating to visible dimensions (Store × Month = 2,214 rows), understanding Logical vs Physical Tables extract storage (and why a relationship model stays on Logical Tables), materializing calculations with **Compute Calculations Now** and configuring incremental refresh; and **explain** why relationships usually generate leaner queries than joins.
4. **Design filters for speed**: use a context filter for a low-cardinality, rarely changed field; remove *Only relevant values*; replace high-cardinality quick filters (Customer ID, Product Name) with actions or wildcard match; prefer continuous date ranges, the Apply button and data source filters.
5. **Rank calculation patterns by cost** (row-level string functions, COUNTD, FIXED vs INCLUDE/EXCLUDE LODs, table calcs on large crosstabs, nested IF vs CASE, row-level date parsing) and **rewrite** a string LOD as a dimension-table or source-side field.
6. **Apply dashboard design rules for speed** (fewer sheets, fixed 1400 × 900 size (the Level 2 standard set in Module 07), fewer marks, fewer filter cards, lean maps and images), **run** the Workbook Optimizer before and after, and **document** gains in a one-page report using the measure → change one thing → re-measure method.

## Prerequisites

- Modules 01–09 completed, in particular the data model from Module 01, `Order Value = {FIXED [Order ID] : SUM([Line Total])}` from Module 03 the Module 07 Drill-into-set dashboard and the Module 09 analytics sheets. `lab.md` has a *Rejoining* section that rebuilds the minimum in about ten minutes.
- Tableau Desktop 2025.x (Creator trial or license). **Tableau Public cannot record performance** and may not expose the Workbook Optimizer; the lab gives a stopwatch alternative and marks which checkpoints still apply.
- `shared-data/data/L1-core/` on your machine (for rejoining and for the aggregated extract). Python 3 with pandas is optional, for verifying the row-count checkpoints yourself.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 33 slide objects, 37 rendered slides, 4 quizzes (render with `node tools/build_deck.js tableau/level-2/module-10-performance/deck.json`) |
| `module-10-performance-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-10-performance-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | Lab 10: build and record the Slow Dashboard (Part A), eight measured optimizations plus a Store × Month aggregate extract (Part B), Workbook Optimizer before/after (Part C), one-page performance report for Sam (Part D); saves `Meridian-L2-M10.twbx` |
| `quiz.md` | 12-question knowledge check with 4 Tableau Certified Data Analyst style questions |
| `snippets/perf_report_template.md` | The one-page performance report template students fill in for Part D |

## How it fits the Meridian story

Sam Kowalczyk needs evidence before he will publish Marcus's dashboards to the whole retail operations team on Tableau Cloud. In the lab you first build what a well-meaning analyst might build: a **Slow Dashboard** with a 169,502-mark scatter of order lines, a crosstab of Order Line ID × Category, six *Only relevant values* quick filters (including Customer ID with 22,726 values and Product Name), a string LOD `{FIXED [Customer ID] : MAX(UPPER([Email]))}` and Automatic sizing. You record it, read the top five events, then apply eight optimizations one at a time with before/after timings, build an aggregated Store × Month extract (2,214 rows) for the summary dashboard and an "ops" extract filtered to 2024 onward (109,645 lines), run the Workbook Optimizer before and after, and hand Sam a one-page report. Module 11 publishes the tuned `Meridian-L2-M10.twbx` to Tableau Cloud, where extract refresh schedules, caching and row-level security build directly on today's ideas.

## Certification mapping

Tableau Certified Data Analyst domains *Connect to and transform data* (create and tune extracts: filters, aggregation, hidden fields, incremental refresh; relationships vs joins) and *Create content* / *Publish and manage* (dashboard performance best practices, Workbook Optimizer, performance recording). Four quiz questions are marked **[TDA]**.
