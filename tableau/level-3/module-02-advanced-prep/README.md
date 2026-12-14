# Module 02: Advanced Prep and automation

**Course:** Tableau · Level 3 · Module 02 of 10
**Estimated time:** 60–70 min lecture + 90 min lab (Part E can be finished after class)
**Deliverable:** `Meridian-L3-M02.tfl`, `Meridian-L3-M02-sales.tfl`, `snippets/` (scripts), published sources *Meridian Customers (RFM)* and *Meridian Sales (Clean)*, and `Meridian-L3-M02.twbx`

## Overview

Level 2 Module 2 built the `meridian_clean` flow and ran it from a laptop. This module turns Prep into a production tool. You publish flows to Tableau Cloud and run them with Prep Conductor (schedules, linked tasks, run history, alerts; the Data Management add-on), make one flow serve Dev and Prod with parameters (string, number, date; in input paths, filters, calculations and output names; prompted at run time), load only new rows with incremental refresh (input field, output append, when it resets), and absorb a folder of monthly files with a wildcard union while reading the Mismatched Fields pane for schema drift. You extend Prep with a Python script step through TabPy (a pandas DataFrame in and out, the `get_output_schema` contract, connection setup), write outputs to published data sources and databases, version and promote flows Dev → Prod, and compare Prep honestly with dbt and Fabric pipelines. Finally you leave the Prep window: the Hyper API and `pantab` build a 300,000-row `.hyper` from Python, and `tableauserverclient` publishes it with a personal access token and triggers a refresh. Monitoring and a failure playbook run through the whole module and end the lab with a deliberate break-and-fix drill.

## Learning objectives

By the end of this module you can:

1. **Publish** a flow to Tableau Cloud, **configure** a schedule and a linked task on Prep Conductor, **read** run history, and **state** which of these require the Data Management add-on.
2. **Parameterise** a flow (`InputFolder` in every input path, `RunYear` in a filter and an output name) and **run** it with a run-time prompt, producing 475 store-months for 2025 and 400 for 2026.
3. **Configure** incremental refresh on a wildcard-union input (input field, output, Append) and **predict** its behaviour: 169,502 rows, then 0 new, then 40 new, and why corrections to past dates are ignored.
4. **Write and connect** a TabPy script step with a `get_output_schema` contract that scores 22,726 customers on recency, frequency and monetary value into seven segments, and **verify** the counts against a standalone run of the same Python.
5. **Build** a `.hyper` with `pantab` and **publish** it with `tableauserverclient` using PAT authentication, first in dry-run mode and then for real.
6. **Diagnose** a silent schema-drift failure and a loud join failure, **fix** each upstream and in the flow, and **choose** between Prep and dbt/Fabric pipelines for a given transformation.

## Prerequisites

- Tableau Level 2 (especially Module 2, Tableau Prep Builder) and Level 3 Module 1 (published sources, projects Dev/Prod on the Cloud site).
- **Tableau Prep Builder 2025.x** and **Tableau Desktop 2025.x** (Creator). A **Tableau Cloud** site; **Data Management** for schedules and linked tasks (the lab gives a run-manually fallback).
- **Python 3.9+** with `pandas`; `tabpy` for the script step; `pantab` and `tableauserverclient` for the real runs in Part E (both scripts have a `--dry-run` mode that needs only pandas and no network).
- `Meridian-L2-M02.tfl` (the Level 2 flow). The lab says how to rebuild the two branches it touches if the file is missing.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 35 spec slides (39 rendered: 4 quizzes count double). Build with `node tools/build_deck.js tableau/level-3/module-02-advanced-prep/deck.json` |
| `module-02-advanced-prep-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 02 in six parts: A) parameterise the Level 2 flow, B) incremental refresh over `sales_monthly/`, C) TabPy script step scoring RFM, D) publish, schedule and link on Conductor (with fallback), E) pantab + tableauserverclient, F) failure drill |
| `quiz.md` | 12-question knowledge check, 4 marked [TDA] |
| `snippets/rfm_score.py` | The script step: `rfm_score(df)` and `get_output_schema()`; runs standalone to print the expected segment counts |
| `snippets/sales_2026-11.csv` | 40 valid November 2026 order lines (23 orders SO-208801…SO-208823, real customer/product/store keys, $13,023.14) dropped into the folder in Part B. Numbered apart from Module 1's `new_rows_2026-11.csv` (20 lines, SO-208696…SO-208709, $12,602.67) so the two test files can coexist |
| `snippets/build_hyper.py` | pantab: `web_sessions.csv` (300,000 rows) → `web_sessions.hyper`; `--dry-run` prints the schema only |
| `snippets/publish_datasource.py` | tableauserverclient: PAT sign-in, publish to a project, trigger refresh; `--dry-run` prints the calls |

Data used:

- `shared-data/data/L1-core/sales_monthly/` (58 files → 169,502 rows), `sales_all.csv`, `customers_regional/`, `messy/products_export_raw.csv`, `category_managers.csv` (Level 2 lookup).
- `shared-data/data/L3-enterprise/web_sessions.csv` (300,000 rows).
- Students work on a **copy** of `L1-core` because Parts B and F add files to it.

## How it fits the Meridian story

Sam Kowalczyk (IT / Data Platform) wants the Level 2 flow off analysts' laptops: scheduled, loading only the new month, and alerting when it breaks. Priya Natarajan (E-commerce) wants every customer scored on recency, frequency and spend, and the 300,000 web sessions landed as a Hyper file nightly without clicks. You deliver a sales flow with incremental refresh publishing *Meridian Sales (Clean)*, a customer flow with a Python script step publishing *Meridian Customers (RFM)* as a linked task after it, and two Python scripts for the web sessions. Module 1's reference architecture (sources → Prep → published sources → certified workbooks) gains its clock: Prep Conductor.

Module 3 (Advanced dashboard design and design systems) opens `Meridian-L3-M01.twbx`, the Module 1 workbook on *Meridian Sales (Certified)*; the workbook chain skips this module's `Meridian-L3-M02.twbx`, which holds only the two check sheets. *Meridian Customers (RFM)* and *Meridian Sales (Clean)* from this module return in the Module 10 capstone, where the flow becomes `Meridian-Sales-Flow.tfl`.

## Key numbers (answer key)

| Check | Value |
|---|---|
| Store-months with RunYear = 2025 / 2026 | 475 rows · $11,815,659.61 · 25,485 orders / 400 rows · $10,757,140.20 · 21,946 orders |
| Incremental runs | 169,502 → 0 → 40 rows; `sales_clean` 169,542 rows, MAX(OrderDate) 2026-11-18, $50,626,243.10 |
| Customers scored (buyers) | 22,726; SUM(Monetary) $50,613,219.96; quintile bands 4,545 × 4 + 4,546 |
| RFM segments (of 24,000 customers) | Loyal 5,687 · Lost 3,573 · Recent 3,493 · Champions 3,404 · Big Spenders 2,644 · Needs Attention 2,026 · At Risk 1,899 · Never purchased 1,274 |
| Score extremes | 775 customers "555"; 1,099 "111" |
| web_sessions.hyper | 300,000 rows; Mobile 174,078 · Desktop 105,078 · Tablet 20,844; 126,000 identified |
| Failure drill F1 | 40 rows with null StoreID; after merge + full refresh 169,582 rows, $50,639,266.24 |

Values not in `shared-data/REFERENCE_NUMBERS.md` were computed with pandas (`snippets/rfm_score.py` reproduces the RFM numbers; the method is stated beside each checkpoint in `lab.md`). RFM quintile = ceil(rank × 5 ÷ 22,726) with ties broken by CustomerID, recency measured to 2026-10-31.

## Notes on product accuracy

Dialog labels follow Prep Builder and Tableau Cloud 2024–2025 releases; the Tableau Help pages on the resources slide are authoritative where a label differs. Date-typed flow parameters exist from 2023.2; the lab uses a Number parameter so it runs on older releases. The *Require selection at run time* option for parameters and the exact wording of Prep's missing-field error vary by release, and the lab says so. Incremental refresh over a wildcard-union input has been supported for file inputs for several releases; the lab gives a single-file alternative if a release greys it out. A script step runs on Conductor only if the site has an Analytics Extension configured, which trial sites usually do not; the lab's fallback runs the flow from Prep Builder, whose *Publish as data source* output still writes to the site. `pantab` is a community library maintained alongside the Hyper API; pin its version. Flow failure emails and subscriptions, schedules and linked tasks are Prep Conductor features (Data Management); publishing and Run Now are not.
