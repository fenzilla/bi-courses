# Module 02: Power Query advanced — M, functions, folding, dataflows

**Course:** Power BI · Level 2 · Module 02
**Estimated time:** 60–70 min lecture + 90 min lab
**Stakeholder:** Sam Kowalczyk, IT / Data Platform lead

## Where this fits in the Meridian story

Level 1 used Power Query through its dialogs. Module 1 of Level 2 added Returns, Targets, Inventory and Employees to the model (`Meridian-L2-M01.pbix`). Before the course moves into five modules of DAX, this module makes the data preparation layer production-grade, which is Sam's concern: three analysts have written the same trim-and-proper-case logic nine different ways, the `sales_monthly` folder load silently produces null rows when a legacy-format file lands in it, and nothing in the model is ready for incremental refresh. You write M directly, package the cleaning logic as two documented functions (`fnCleanText`, `fnParseDate`), make the folder combine tolerant with a schema-normalising function, create the `RangeStart`/`RangeEnd` parameters with a half-open filter on Sales, record and read Query Diagnostics, and (optionally) watch query folding against `meridian.db` over ODBC. Module 3 opens the result (`Meridian-L2-M02.pbix`) and expects the two parameters and both functions to be present; Level 3 switches the incremental refresh policy on.

## Learning objectives

By the end of this module you can:

1. **Read** any generated step in the Advanced Editor: `let`/`in`, `#"..."` identifiers, comma rules, list/record/table literals, type ascriptions, and **rewrite** the `each`/`_` shorthand in its explicit form.
2. **Define** a custom function with typed parameters, **document** it with `Documentation.*` metadata via `Value.ReplaceType`, and **invoke** it over a column with Add Column → Invoke Custom Function.
3. **Handle** errors deliberately: **distinguish** step errors from cell errors and **choose** between `try ... otherwise`, the `try` record (`HasError`), `Table.ReplaceErrorValues`, and Keep/Remove Errors.
4. **Predict and verify** query folding: **classify** sources as foldable or not, **read** the step folding indicators and View Native Query, **identify** the common folding breakers, and **use** Query Diagnostics to see where refresh time goes.
5. **Prepare** a fact table for incremental refresh by creating `RangeStart`/`RangeEnd` Date/Time parameters and a half-open filter that compares correctly against a Date column.
6. **Explain** dataflows Gen1 vs Gen2, privacy levels and the Formula.Firewall error, environment parameters, and when `Table.Buffer`/`List.Buffer` helps or hurts.

## Prerequisites

- Level 1 complete, in particular Module 3 (cleaning), Module 4 (append/merge, parameters, Combine Files and the odd file) and the capstone; Level 2 Module 1 complete with `Meridian-L2-M01.pbix` saved. The lab explains how to rejoin without it.
- Power BI Desktop, latest monthly release. Part F of the lab additionally needs the 64-bit SQLite ODBC driver; it is optional.
- The `shared-data/data/` folder on your machine (`L1-core/` and `database/meridian.db`).

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 36 slide objects, 40 rendered slides (4 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-02-power-query-advanced/deck.json` |
| `module-02-power-query-advanced-slides.pptx` | Rendered deck (the speaker notes are the lecture) |
| `lab.md` | Lab 2: Parts A–E required, Part F optional, three stretch goals, checkpoints, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check (4 PL-300-style) with answer key |
| `snippets/fnCleanText.m`, `fnCleanText_documented.m` | The cleaning function, short and documented forms |
| `snippets/fnParseDate.m`, `Test_fnParseDate.m` | Three-format date parser and its test list |
| `snippets/fnNormalizeSales.m` | Schema normaliser inserted into Transform Sample File |
| `snippets/RangeFilter.m` | The half-open `RangeStart`/`RangeEnd` filter step |
| `snippets/PartF_ODBC.m` | SQLite ODBC connection string |
| `snippets/Stretch.m` | Buffer experiment, Formula.Firewall demo, acronym-aware fnCleanText |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## Data used

| Path (under `shared-data/data/`) | Rows | Role |
|---|---|---|
| `L1-core/products.csv` (in the model) | 343 | `fnCleanText` on ProductName; 9 names contain the acronym PFD |
| `L1-core/customers.csv` (in the model) | 24,000 | `fnCleanText` on City (15,185 distinct, already clean) |
| `L1-core/customers_regional/customers_west.csv` | 10,465 | ISO dates |
| `L1-core/customers_regional/customers_central.csv` | 5,483 | `MM/DD/YYYY` dates → `fnParseDate` |
| `L1-core/customers_regional/customers_east.csv` | 8,052 | `dd-Mon-yyyy` dates → `fnParseDate` |
| `L1-core/sales_monthly/` (58 files) | 169,502 | Existing Sales source; `RangeStart`/`RangeEnd` filter |
| `L1-core/messy/sales_2024-07_legacy_format.csv` | 3,593 | Copied into the folder to break and then fix the combine |
| `database/meridian.db` | Sales 169,502 | Part F: folding indicators and View Native Query over ODBC |

Key numbers (computed with Python from the CSVs and the SQLite database; see the lab's answer key): with the legacy file in the folder the combine shows **173,095** rows (169,502 + 3,593) and, once normalised, July 2024 doubles to **7,186** lines and revenue to **$51,926,732.55**; removing the file restores **169,502** and **$50,613,219.96**. The RangeStart/RangeEnd filter leaves 169,502 unchanged; a 2025-only window gives **39,694**. Regional JoinDate spans 2012-01-01 to 2026-10-30 with **1,345** customers joining in 2026. WEB sales lines = **73,590** across **343** products.

## Deliverable

`Meridian-L2-M02.pbix` containing `fnCleanText`, `fnParseDate` and `fnNormalizeSales` as function queries, `RangeStart` and `RangeEnd` Date/Time parameters, a `FilterRange` step on Sales, a load-disabled `Lab2 Staging` group, and no diagnostics queries. Total Revenue still $50,613,219.96.
