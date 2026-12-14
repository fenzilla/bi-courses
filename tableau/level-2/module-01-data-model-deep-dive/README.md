# Module 01: The Tableau data model deep dive

**Course:** Tableau · Level 2 · Module 01
**Estimated time:** 65 min lecture + 90 min lab
**Stakeholder:** Marcus Oyelaran, VP Retail Operations

## Overview

Level 1 ended with one fact table, Sales, related to four dimensions. Marcus now wants returns, monthly targets, month-end inventory and the employee roster in the same workbook, and he wants the revenue numbers to stay exactly what they were. Each new table has a different grain from Sales, so this module is about the one decision that determines whether a Tableau workbook is right: how tables are combined.

The lecture recaps the logical and physical layers with precise definitions, turns relationships / joins / blends into a decision tree, then goes deep on **multi-fact relationships** (Tableau 2024.2+): base tables, shared and unshared dimensions, and how Tableau shows fields from unrelated tables (the asterisk or blank). It shows the queries Tableau writes under different cardinality and referential-integrity settings, explains context-aware joins, quantifies the grain problem with Targets (a join inflates the target total 98×), covers data blending (primary/secondary, linking fields, the paperclip, aggregate-then-blend, when it is still the right tool) and cross-database joins, and closes with a verification routine, measure semantics across facts (including the semi-additive Inventory trap) and naming/documentation conventions.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** what a relationship, a join and a blend each do to rows, and **choose** among them for a given pair of tables using the decision tree.
2. **Build** a multi-fact model with several base tables sharing dimension tables, including a lookup table (Category) that lets a store × category × month fact meet an order-line fact.
3. **Predict** what Tableau shows when a view combines fields from unrelated tables, and **fix** it by slicing from a genuinely shared table.
4. **Set** cardinality and referential-integrity performance options correctly and **describe** how each changes the generated query and what goes wrong when the promise is false.
5. **Quantify** the duplication a physical join would cause between facts of different grain, and **demonstrate** it in a throwaway data source.
6. **Blend** a secondary data source on a linking field, **read** the paperclip and ATTR behaviour, and **verify** a model with View Data, a COUNT sheet and known totals.

## Prerequisites

- Level 1 completed (or equivalent): can connect, union, relate tables, build sheets, write aggregate calculated fields.
- `Meridian-L1-Capstone.twbx` with the **Meridian Sales** data source, or 20 minutes to rebuild it from `tableau/level-2/starter/README.md`.
- **Tableau Desktop 2024.2 or later** (multi-fact relationships), or Tableau Public (auto-updated; works for the whole lab).
- Access to `shared-data/data/L2-analyst/` and `shared-data/data/L1-core/messy/`.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 37 spec slides, 42 rendered (5 quizzes) |
| `module-01-data-model-deep-dive-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | Lab 1: Marcus's four new tables (Parts A–E, wrap-up, stretch goals, troubleshooting, answer key) |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Tableau Certified Data Analyst style |

## How it fits the Meridian story

Marcus hands over `returns.csv` (12,937 returns, $2,828,135.51 refunded), `targets_monthly.csv` (16,800 rows: 40 stores × 7 categories × 60 months, through December 2026), `inventory_snapshots.csv` (147,320 month-end rows) and `employees.csv` (255 people). The lab adds each one to **Meridian Sales** as a related table rather than a join, creates a seven-row `category.csv` so Targets and Products can share a Category dimension, and proves every step with reference numbers: Sales stays at 169,502 lines and $50,613,219.96; return rate by category (Footwear 15.49%, Apparel 13.65%); attainment by year (2025 = 93.93%); inventory's naive sum (9,892,629) against the true closing stock (134,219); headcount by region. A throwaway data source shows the join alternative (inner join: 12,937 rows, $3,203,965.94). Finance's budget spreadsheet stays separate and is blended on Store ID. Module 2 (Tableau Prep) builds its flow from the raw files, then opens the saved `Meridian-L2-M01.twbx`, adds its three Hyper outputs as extra data sources and saves it as `Meridian-L2-M02.twbx`; the model you build here carries unchanged through to the Level 2 capstone (Returns stays a second base table related to the dimensions, never joined to Sales).

## Certification mapping

Tableau Certified Data Analyst, domain *Connect to and transform data* (24%): create and manage the data model (relationships, joins, unions, blends), understand the logical and physical layers, performance options, and data blending; plus *Explore and analyze data* for measure semantics across facts and the semi-additive case introduced here and solved in Modules 3 and 5.
