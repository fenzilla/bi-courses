# Module 03: Power Query essentials

**Course:** Power BI · Level 1 · Module 03
**Estimated time:** 60 min lecture + 75 min lab
**Deck:** `deck.json` (39 rendered slides) · **Lab:** `lab.md` · **Quiz:** `quiz.md`

## Overview

In Module 2 you connected to Meridian's files and loaded them as they arrived. Real data rarely arrives that clean. This module introduces the Power Query editor, the part of Power BI Desktop where you clean and reshape data *before* it reaches the model, and the idea that makes it powerful: every click is recorded as an **applied step**, and the whole recipe replays on every refresh.

You learn the editor's layout (Queries pane, data preview, Query Settings and Applied Steps, the Home / Transform / Add Column / View ribbon tabs), why data types and locale matter, and a toolbox of everyday transformations: Remove Top Rows, Use First Row as Headers, Remove Columns / Remove Other Columns, Remove Duplicates, Trim / Clean / Capitalize Each Word / UPPER / lower, Replace Values (including `N/A` → `null`), Split Column, Merge Columns, Fill Down, and Pivot / Unpivot. You finish with the View tab's profiling tools (Column quality, distribution, profile) and a read-only look at the M code in the formula bar and Advanced Editor.

## Learning objectives

By the end of this module you can:

1. **Navigate** the Power Query editor and **explain** how the Applied Steps list replays a recorded recipe on refresh.
2. **Choose** the correct data type (Whole Number, Fixed Decimal Number, Decimal Number, Text, Date) for a column and **explain** why types are set last, after cleaning.
3. **Apply** row and column transformations (Remove Top Rows, Use First Row as Headers, Remove Columns, Remove Duplicates) to a raw export and **verify** the resulting row count.
4. **Clean** text with Trim, Clean, Capitalize Each Word and Replace Values, and **restructure** columns with Split Column and Merge Columns.
5. **Unpivot** a wide month-per-column table into a tall StoreID / Month / Value table and **predict** the resulting row count.
6. **Use** Column quality, distribution and profile to find data problems, and **read** a single M step in the formula bar.

## Prerequisites

- Module 02 completed: `Meridian-L1-M02.pbix` containing the queries **Products, Stores, Customers, Dates, Sales** (Sales combined from the `sales_monthly/` folder, with its Helper queries group).
- Power BI Desktop, latest monthly release.
- The `shared-data/data/L1-core/` folder, in particular `messy/products_export_raw.csv` and `messy/store_budget_2026_wide.csv`.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; render with `node tools/build_deck.js powerbi/level-1/module-03-power-query-essentials/deck.json` |
| `lab.md` | Lab 3: clean Tomás's product export (Part A), unpivot Marcus's budget (Part B), profile Sales (Part C) |
| `quiz.md` | 12-question knowledge check with answer key |

No `snippets/` folder: the lab is entirely UI-driven and the few M lines shown are read-only.

## How it fits the Meridian story

Tomás Reyes, Merchandising Director, sends the product master export straight from the ERP system: two junk header rows, Category typed 24 different ways, stray spaces in product names, `N/A` for unknown unit costs, `$` prefixes on some list prices, 18 exact duplicate rows and a combined `Color/Size` column. You turn it into a tidy 343-row Products table that matches `products.csv` column for column, and make it the model's Products query in place of the one loaded in Module 2. Marcus Oyelaran, VP Retail Operations, adds a 2026 store budget in a wide layout (one column per month) that you unpivot to 480 rows ready for target-vs-actual work in later modules.

**Deliverable:** `Meridian-L1-M03.pbix` with loaded queries Products (built from `messy/products_export_raw.csv`), StoreBudget2026, Stores, Customers, Dates, Sales, plus the load-disabled `Products_Original` (the Module 2 query) and the Sales helper-query group. Module 4 opens this file.

## Key numbers used in the lab

| Checkpoint | Value | Method |
|---|---|---|
| Raw export rows (after skipping 2 junk rows and promoting headers) | 361 | pandas `read_csv(skiprows=2)` |
| Rows after Remove Duplicates | 343 | `drop_duplicates()` on all columns |
| Distinct Category spellings before / after cleaning | 24 / 7 | `value_counts()` before and after `str.strip().str.title()` |
| Null UnitCost after dedup | 12 (13 before dedup) | count of `N/A` |
| Water Sports products | 49 | `Category == "Water Sports"` on `products.csv` |
| StoreBudget2026 rows | 480 | 40 stores × 12 months |
| Total 2026 budget | 50,881,000 | sum of all month columns |
| Sales Discount range / distinct values | 0 to 0.3 / 7 | min, max, nunique on `sales_all.csv` |
| Sales LineTotal empty count | 0 | `isna().sum()` |
