# Module 05: Data modeling fundamentals

**Course:** Power BI · Level 1 · Module 05 of 12
**Estimated time:** 60 min lecture + 60–75 min lab (≈ 2¼ hours)
**Previous:** Module 04, Power Query intermediate (`Meridian-L1-M04.pbix`)
**Next:** Module 06, Date tables and time basics (opens `Meridian-L1-M05.pbix`)

## Overview

After four modules of getting and cleaning data, the student's file holds seven unrelated tables. This module connects them into a star schema and explains why that shape, and not one flat table, is the foundation of every correct Power BI report. Students see the double-counting problem live (every category showing the $50,613,219.96 grand total), learn the vocabulary of facts, dimensions and grain, build four many-to-one single-direction relationships, trace how a slicer click becomes a filtered number, and finish with the Model view tidy-up that makes a model pleasant to report on: hidden keys, no summarization on IDs, format strings, geography categories, sort by column and display folders.

## Learning objectives

By the end of this module the student can:

1. **Explain** why a single flat table double-counts and bloats, and reproduce the double-count problem in a visual.
2. **Classify** each Meridian table as a fact or a dimension and **state** its grain (Sales = order line; StoreBudget2026 = store × month).
3. **Create** many-to-one relationships in Model view with the correct cardinality, cross-filter direction (Single) and active flag, and **delete** unwanted autodetected relationships.
4. **Trace** filter propagation from a dimension column through a relationship into the fact table, and **predict** which visuals a slicer will and will not affect.
5. **Configure** column properties in Model view: hide in report view, default summarization, format strings (currency, percent, thousands separator), data categories, Sort by column and display folders.
6. **Verify** a model against reference numbers using a Category × Year matrix (2025 = $11,815,659.61) and a Region table (Online = $21,886,208.83).

## Prerequisites

- Modules 01–04 completed, with `Meridian-L1-M04.pbix` saved (Products 343 rows with the merged Category Manager column, Stores 40, Customers 24,000, Dates 1,826, Sales 169,502, StoreBudget2026 480, CategoryManager 7, parameter `DataFolder`). The lab explains how to rejoin from the raw CSV files if that file is missing.
- Power BI Desktop, current monthly release.
- Comfortable with Excel lookups (VLOOKUP/XLOOKUP) as a mental model for what a relationship replaces.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 38 spec slides (42 rendered; 4 quizzes). Render with `node tools/build_deck.js powerbi/level-1/module-05-data-modeling/deck.json` |
| `lab.md` | Lab 05: Build the Meridian star schema (Parts A–D, stretch goals, troubleshooting, answer key) |
| `quiz.md` | 13-question knowledge check, 3 marked [PL-300], with answer key |

No `snippets/` folder: this module uses no DAX or M formulas.

## Where it fits in the Meridian story

Marcus Oyelaran (VP Retail Operations) has noticed that every category in the draft report shows the same revenue. The analyst's job is to build the model that makes his store, region, category and year slicing trustworthy. The resulting star (Sales → Products, Stores, Customers, Dates) is the model that every later Level 1 module builds on: Module 6 swaps in a DAX date table and creates the inactive ShipDate relationship, Module 7 adds measures, Modules 8–10 build the reports, and the capstone publishes them. StoreBudget2026 is deliberately left unrelated as a second fact at a different grain; Level 2 picks it up for target-versus-actual modeling.

## Checkpoint numbers used

| Check | Value |
|---|---|
| Total revenue (every category before relationships; grand total after) | $50,613,219.96 |
| Water Sports, all years | $19,838,886.94 (39.20%) |
| 2025 revenue | $11,815,659.61 |
| Water Sports × 2025 | $4,634,831.55 |
| Region Online, all years | $21,886,208.83 |
| Average line discount | 7.29% |

## PL-300 mapping

Model the data → Design and implement a data model: define relationships and their cardinality and cross-filter direction; configure table and column properties (summarization, format, data category, sort by column, display folders, hide); design a star schema; identify fact and dimension tables; create role-playing dimensions with inactive relationships (preview).
