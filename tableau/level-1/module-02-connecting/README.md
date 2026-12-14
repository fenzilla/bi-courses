# Module 02: Connecting to data

**Course:** Tableau · Level 1 · Module 02
**Estimated time:** 60 min lecture + 75–90 min lab
**Stakeholder:** Sam Kowalczyk, IT / Data Platform lead

## Overview

Module 1 connected to one CSV and built one bar chart. This module slows down on the place where every workbook begins, the Data Source page, and turns Sam's hand-over of 58 monthly sales files plus four reference files into a single, well-shaped data source called **Meridian Sales**. That data source is opened by every remaining Level 1 module.

The module covers connector families (file, server, saved data sources), the anatomy of the Data Source page including the logical and physical layers of the canvas, live vs extract (.hyper), the Data Interpreter (introduced; used in Module 3), unions (manual and wildcard) with the generated Path and Table Name fields, joins in the physical layer (inner, left, right, full outer, join calculations), relationships in the logical layer (noodles, cardinality and referential-integrity performance options, why relationships preserve grain), data source filters, renaming, hiding and retyping fields at the source, multiple connections and cross-database joins as a concept, and saving a data source as .tds/.tdsx.

## Learning objectives

By the end of this module you will be able to:

1. **Identify** the parts of the Data Source page (header, logical canvas, physical layer, data grid, metadata grid) and **explain** what each is for.
2. **Choose** between a live connection and an extract for a given source and **justify** the choice, including the Tableau Public constraint.
3. **Build** a wildcard union of files from a folder and **verify** it with row and file counts.
4. **Distinguish** a join from a relationship and **predict** when a join would duplicate rows.
5. **Create** relationships between a fact table and four dimension tables, **set** cardinality and referential-integrity performance options, and **verify** totals are not inflated.
6. **Tidy** a data source at the source (rename, hide, retype, filter) and **save** it as an extract and as a .tdsx.

## Prerequisites

- Module 1 completed: Tableau Desktop (2025.x) or Tableau Public installed; `Meridian-L1-M01.twbx` saved (the lab explains how to start cold if you do not have it).
- Access to `shared-data/data/L1-core/` including the `sales_monthly/` folder.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 spec slides, 42 rendered); render with `node tools/build_deck.js tableau/level-1/module-02-connecting/deck.json` |
| `module-02-connecting-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 2: Sam's hand-over (Parts A–E plus stretch goals) |
| `quiz.md` | 12-question knowledge check with answer key; 3 questions in Tableau Desktop Specialist style |

## How it fits the Meridian story

Sam Kowalczyk's platform team exports sales one month at a time, so the analytics team receives `sales_monthly/sales_2022-01.csv` through `sales_2026-10.csv` (58 files, 169,502 order lines) rather than one big file. Sam also hands over `products.csv` (343), `stores.csv` (40), `customers.csv` (24,000) and `dates.csv` (1,826). The lab unions the monthly files, relates Sales to the four dimensions on their keys, hides the union's technical fields, **renames every field with spaces** (`OrderDate` → `Order Date`, `LineTotal` → `Line Total`, `StoreID` → `Store ID`; the full table is in Lab 2 Part D), removes the Module 1 scaffolding, creates an extract and saves the workbook as `Meridian-L1-M02.twbx` with a single data source named **Meridian Sales**. Module 3 (Tomás's messy product export) opens that file and expects exactly that shape, and Modules 3–12 use the spaced field names throughout.

## Certification mapping

Tableau Desktop Specialist, domain *Connecting to and preparing data* (25% of the exam): create live connections and extracts, create and manage the data model (relationships and joins), union data, and manage data properties (rename, hide, change data type).
