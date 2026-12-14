# Module 03: Data preparation in Desktop

**Course:** Tableau · Level 1 · Module 03 of 12
**Estimated time:** 60 min lecture + 75–90 min lab
**Deliverable:** `Meridian-L1-M03.twbx`

## Overview

Module 2 got Meridian's data into Tableau. Module 3 makes it fit to analyse without leaving Tableau Desktop. You learn what a field *is* (data type, dimension or measure, discrete or continuous, geographic role), how to correct Tableau's guesses, and how to set field-level defaults (number format, aggregation, color, sort, comment) and aliases once instead of on every sheet. You then build the structures later modules depend on: hierarchies you can drill, groups that merge members, bins for histograms and a first look at sets. Finally you reshape messy files at the Data Source page: the Data Interpreter for junk header rows, Split and Custom Split for combined columns, Pivot for wide-to-tall, and Replace Data Source for swapping one source for another.

## Learning objectives

By the end of this module you can:

1. **Identify** a field's data type, role and mode from its Data pane icon and pill color, and **change** each one (type on the Data Source page or Data pane, role via Convert to Dimension/Measure, mode via Discrete/Continuous).
2. **Assign** geographic roles to State and City and **explain** why State must accompany City to disambiguate places like Portland.
3. **Configure** default properties (number format, aggregation, color, sort, comment) and aliases so that every sheet inherits them.
4. **Build** a drillable hierarchy, a static group with and without *Other*, a bin field of a given size, and a computed Top N set, and **state** when a CASE calculation is a better choice than a group.
5. **Reshape** a raw export on the Data Source page using the Data Interpreter, Custom Split and Pivot, and **count** the rows and nulls produced at each step.
6. **Diagnose** a field with Describe and View Data, and **repoint** a workbook with Replace Data Source and Replace References.

## Prerequisites

- Module 1 (Desktop UI tour) and Module 2 (connecting, relationships, extracts).
- `Meridian-L1-M02.twbx` saved from Lab 02 with the data source **Meridian Sales** (the 58-file union related to Products, Stores, Customers and Dates, fields renamed with spaces). The lab's *Rejoining* section explains how to rebuild a close-enough version from `sales_all.csv`, `products.csv`, `stores.csv` and `customers.csv` if it is missing.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Public.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 35 spec slides (39 rendered). Build with `node tools/build_deck.js tableau/level-1/module-03-data-prep-in-desktop/deck.json` |
| `module-03-data-prep-in-desktop-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 03 in three parts: A) Tomás's raw product export, B) enriching Meridian Sales, C) pivoting Lena's budget file |
| `quiz.md` | 13-question knowledge check, 3 marked [TDS] |

Data used (all under `shared-data/data/L1-core/`):

- `messy/products_export_raw.csv` — 2 junk header rows, mixed-case Category with trailing spaces, `N/A` in Unit Cost, `$` prefix on 31 List Price values, 18 exact duplicate rows, combined `Color/Size` column.
- `messy/store_budget_2026_wide.csv` — 40 stores × 12 monthly Budget columns; pivots to 480 rows.
- The **Meridian Sales** source from Module 2 (the wildcard union of `sales_monthly/` related to Products, Stores, Customers and Dates, with spaced field names), already inside `Meridian-L1-M02.twbx`.

## How it fits the Meridian story

Tomás Reyes (Merchandising) hands you a raw ERP product export and asks for trustworthy categories and prices plus the ability to drill from category to product and compare the house brand to partner brands. Lena Okafor (Finance) adds the 2026 store budget, laid out one column per month. You clean both inside Desktop and save a workbook with three data sources: **Products Raw**, **Meridian Sales** and **Store Budget 2026**.

Module 4 (The grammar of Tableau) opens `Meridian-L1-M03.twbx` and relies on:

- hierarchies **Product** (Category → Subcategory → Product Name) and **Location** (Region → State → City) in Meridian Sales,
- the **Brand Type** group (House / Partner),
- the second data source **Products Raw**.

## Key numbers (answer key)

| Check | Value |
|---|---|
| Products Raw rows after Data Interpreter | 361 (343 distinct Product Id; 18 duplicates) |
| Null Unit Cost / null List Price after type change | 13 rows (12 products) / 31 rows (30 products) |
| Distinct Category Clean members | 7 |
| Brand Type: House / Partner revenue | $15,987,709.41 / $34,625,510.55 |
| Unit Price bins of 50: busiest bin | 100–149.99 with 26,164 order lines (28 non-empty bins) |
| Top 10 Products by Revenue set | Expedition Paddle 330 first ($803,626.14); top 10 total $6,881,731.20 |
| Store Budget 2026 after pivot | 480 rows; total $50,881,000 |

Values not in `shared-data/REFERENCE_NUMBERS.md` were computed with pandas on the shared CSVs; the method is stated beside each checkpoint in `lab.md`.
