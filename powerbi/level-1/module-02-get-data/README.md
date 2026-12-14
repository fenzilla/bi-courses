# Module 02: Getting data

**Course:** Power BI · Level 1 · Module 02
**Estimated time:** 60 min lecture + 75 min lab

## Overview

Module 1 loaded one tidy file. This module shows how Power BI Desktop connects to the kinds of sources a real analytics team receives: CSV extracts, an Excel workbook, a folder of monthly files, a web page, and (optionally) a database through ODBC. You learn to read the Get data gallery, the Text/CSV and Excel dialogs, and the Navigator; to choose between Load and Transform data; to use the Folder connector's **Combine files** feature and understand the helper queries it generates; and to recognise the three storage modes (Import, DirectQuery, Live connection) even though Level 1 stays in Import. The module closes with where credentials and privacy levels live and what Refresh actually does.

## Learning objectives

After this module you can:

1. **Locate** the right connector in the Get data dialog from a description of the source (file, database, online service, generic).
2. **Configure** the Text/CSV dialog (file origin/encoding, delimiter, data type detection) and **explain** the consequences of each choice.
3. **Distinguish** Excel sheets, tables and named ranges in the Navigator and **choose** the most reliable one to connect to.
4. **Combine** every file in a folder into one table with Folder → Combine & Transform Data, and **explain** the role of Sample File, Transform Sample File and the Transform File function.
5. **Compare** Import, DirectQuery and Live connection and **state** why Level 1 uses Import.
6. **Use** Data source settings to repoint a moved source or change credentials, and **describe** the five things Refresh does.

## Prerequisites

- Module 01 completed: Power BI Desktop installed, `Meridian-L1-M01.pbix` saved (a single query from `sales_all.csv`, a card and a column chart).
- `shared-data/data/L1-core/` available locally (CSV files, `meridian_core.xlsx`, `sales_monthly/`).
- Optional stretch goal: `shared-data/database/meridian.db` and the 64-bit SQLite ODBC driver by Christian Werner.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (36 slide objects, 40 rendered slides including 4 quizzes). Render with `node tools/build_deck.js powerbi/level-1/module-02-get-data/deck.json` |
| `lab.md` | Lab 2: Sam hands over the raw extracts |
| `quiz.md` | 12-question knowledge check with answer key |

## How it fits the Meridian story

Sam Kowalczyk, IT / Data Platform lead, hands the new analyst the raw extracts: four dimension CSVs, the `meridian_core.xlsx` workbook that some teams still maintain by hand, and the `sales_monthly/` folder where the point-of-sale system drops one file per month. The lab rebuilds `Meridian-L1-M01.pbix` on these sources and removes the one-off `sales_all.csv` query, producing `Meridian-L1-M02.pbix` with queries named **Products, Stores, Customers, Dates, Sales** (Sales from the Folder connector, 169,502 rows from 58 files). Module 3 opens that file and expects those five query names.

## Deck sections

1. Where data comes from: the Get data gallery and connector categories
2. Files: Text/CSV and Excel
3. Folders: many files, one table (Combine files, helper queries)
4. Web, databases via ODBC (SQLite), and the Navigator; Load vs Transform data
5. Storage modes (Import vs DirectQuery vs Live connection), data source settings, credentials, privacy levels, refresh

## Checkpoint numbers used

| Check | Value |
|---|---|
| Products rows | 343 |
| Stores rows | 40 |
| Customers rows | 24,000 |
| Dates rows | 1,826 |
| Sales rows (58 combined files) | 169,502 |
| Distinct `Source.Name` values | 58 |
| Total revenue (Sum of LineTotal) | $50,613,219.96 |
| 2025 revenue | $11,815,659.61 |
