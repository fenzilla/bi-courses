# Module 02: Tableau Prep Builder

**Course:** Tableau · Level 2 · Module 02 of 12
**Estimated time:** 60 min lecture + 75–90 min lab (+15 min optional Cloud part)
**Deliverable:** `Meridian-L2-M02.tfl` with its three Hyper and three CSV outputs, and `Meridian-L2-M02.twbx` (the Module 1 workbook with the three Hyper outputs added as separate data sources)

## Overview

Level 1 taught you to clean data on the Data Source page of Tableau Desktop, one workbook at a time. This module moves that work into Tableau Prep Builder, where a *flow* is a saved, visual recipe: input steps read files or databases, clean steps fix values (rename, retype, filter, split, group by fuzzy match, replace, calculate), reshaping steps change the grain and shape (aggregate, pivot, join, union, new rows), and output steps write a Hyper extract, CSV, Excel file, database table or published data source. You learn to read Prep's diagnostics (the profile pane, the Changes pane, the join result summary, the Mismatched Fields pane), to make a flow portable with parameters, to keep it fast with incremental refresh, and to run it on a schedule with Prep Conductor. Because Prep Builder needs a Creator license, the module also gives a Desktop-only path (Data Interpreter, custom split, union, physical-layer join, custom SQL on SQLite) that reaches the same tables.

## Learning objectives

By the end of this module you can:

1. **Explain** where Prep Builder, the Desktop Data Source page and Prep Conductor each fit, and **decide** which to use for a given cleaning task.
2. **Configure** an input step (file settings, Data Interpreter, wildcard union, field selection, data sample) and **predict** how sampling affects counts seen during design versus after Run Flow.
3. **Apply** clean step operations, including Group Values by common characters, Replace with Null, type changes and calculated fields with `FLOAT`, `REPLACE`, `DATEPARSE` and `CASE`, to produce a 343-row product table and 24,000 conformed customers.
4. **Combine** data with join and union steps and **verify** the result from the Summary of Join Results and the Mismatched Fields pane.
5. **Aggregate** 169,502 sales lines to a store × month table of 2,214 rows and **write** multiple outputs (Hyper and CSV) from one flow, then **verify** counts in Desktop.
6. **Describe** flow parameters, incremental refresh, publishing and Prep Conductor scheduling and linked tasks, and **state** which require the Data Management add-on.

## Prerequisites

- Tableau Level 1 (especially Module 3, Data preparation in Desktop) and Level 2 Module 1.
- **Tableau Prep Builder 2025.x** (Creator license) and Tableau Desktop 2025.x. Tableau Public has no Prep Builder; those students follow the Desktop-only path at the end of the lab. Its store-month aggregate uses either a connection to `shared-data/data/database/meridian.db` (Tableau Desktop with an ODBC SQLite driver or the **Other Databases (JDBC)** connector; Tableau Public cannot connect to databases) or an aggregated extract of `sales_all.csv`, which works in Public.
- Optional for Part E: a Tableau Cloud site with the Data Management add-on.
- `Meridian-L2-M01.twbx` is needed only in Part D, where the three Hyper outputs are added to it and it is saved as `Meridian-L2-M02.twbx`. The flow itself starts from raw CSV files.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 35 spec slides (39 rendered). Build with `node tools/build_deck.js tableau/level-2/module-02-tableau-prep/deck.json` |
| `module-02-tableau-prep-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | Lab 02 in five parts: A) Tomás's product export, B) Priya's regional customers, C) lookup join and store-month aggregate, D) outputs and verification, E) optional publish/schedule/parameter; plus the Desktop-only path |
| `quiz.md` | 12-question knowledge check, 4 marked [TDA] |
| `snippets/category_managers.csv` | The 7-row lookup students create in Part C1 |
| `snippets/calculations.txt` | Every Prep calculation used in the lab |
| `snippets/store_month.sql` | Custom SQL for the Desktop-only aggregate |

Data used (all under `shared-data/data/L1-core/`):

- `messy/products_export_raw.csv` — 2 junk header rows, 24 spellings of 7 categories, spaces in names, `N/A` in Unit Cost (13 rows), `$` prefix on 31 List Price values, 18 exact duplicates, combined `Color/Size`.
- `customers_regional/customers_west.csv`, `customers_central.csv`, `customers_east.csv` — three layouts, three date formats, three tier encodings; union to 24,000 rows.
- `sales_all.csv` — 169,502 order lines, aggregated to store × month.
- `shared-data/data/database/meridian.db` — Desktop-only path (Tableau Desktop only; Tableau Public users take the aggregated-extract alternative).

## How it fits the Meridian story

Tomás Reyes (Merchandising) is tired of every analyst re-cleaning his ERP export differently and asks for a clean product table that exists on its own and refreshes. Priya Natarajan (E-commerce) receives West, Central and East customer extracts monthly in three layouts and wants one table with real dates and one spelling per loyalty tier. You build one flow with three branches, join products to a category-manager lookup, pre-aggregate sales to store-month for Lena's dashboards, and write everything to Hyper and CSV. Sam Kowalczyk's team can then schedule it with Prep Conductor.

Module 3 (LOD expressions I) opens `Meridian-L2-M02.twbx` and works in the **Meridian Sales** data source. The three Prep outputs (*Products Clean*, *Customers Clean*, *Store Month*) stay in the workbook as reference tables: *Store Month* is a quick check for Module 5's rolling totals, and Module 10 rebuilds the same store × month aggregate as an aggregated extract.

## Key numbers (answer key)

| Check | Value |
|---|---|
| Products after Data Interpreter / after dedupe | 361 / 343 rows; 7 categories; UnitCost nulls 13 → 12; ListPrice 0 nulls |
| Customers West / Central / East → union | 10,465 / 5,483 / 8,052 → 24,000; tiers None 10,737, Bronze 7,318, Silver 4,073, Gold 1,872; opt-in 14,387; joined 2025 = 1,653 |
| Products ⟕ category managers | 343 rows, 0 null managers; Water Sports (Ellie Marsh) 49 products |
| Store × month aggregate | 2,214 rows (36 × 58 + 52 + 29 + 17 + 28); Revenue $50,613,219.96; Orders 108,695; 475 rows in 2025; WEB 2025-07 $733,155.91 / 1,220 orders |
| Stretch: inner join with one misspelled lookup row | 294 rows (49 Water Sports products dropped) |

Values not in `shared-data/REFERENCE_NUMBERS.md` were computed with pandas and sqlite3 on the shared files; the method is stated beside each checkpoint in `lab.md`.

## Notes on product accuracy

Menu labels follow Prep Builder 2024–2025 releases. The clean step's *Remove duplicates* option exists only in recent versions, so the lab also gives the Aggregate-step method. Prep writes one table per output step, so the "meridian_clean" output set is three Hyper files (`meridian_clean_products.hyper`, `meridian_clean_customers.hyper`, `meridian_clean_store_month.hyper`) plus three CSVs. Scheduling and linked tasks require the Data Management add-on; manual runs of a published flow do not.
