# Module 04: Power Query intermediate

**Course:** Power BI · Level 1 · Module 04
**Estimated time:** 60 min lecture + 75–90 min lab
**Stakeholder:** Priya Natarajan, Head of E-commerce

## Where this fits in the Meridian story

In Module 3 you cleaned one messy table (the ERP product export). Now the problem is several tables that must become one. Meridian's customer list arrives as three regional extracts in `customers_regional/`, each in a different layout, and Priya needs a single clean list of all 24,000 customers for an e-mail campaign. You conform the three files to one schema, append them, and replace the Customers table that Module 2 loaded from `customers.csv`. You also give every product a category manager through a merge, use Group By to spot the three newest stores, and introduce a `DataFolder` parameter so the file no longer depends on a hard-coded path. Module 5 opens the result (`Meridian-L1-M04.pbix`) and builds the star schema from it.

## Learning objectives

By the end of this module you can:

1. **Choose** between Append and Merge for a given combining problem and **explain** why column names must agree before an append.
2. **Perform** a merge with the correct join kind, **expand** only the needed columns, and **use** a Left Anti join to find unmatched keys.
3. **Build** conditional columns and custom columns in M (`Text.Proper`, `Text.BeforeDelimiter`/`Text.AfterDelimiter`, `Date.FromText` with a culture) to conform differently formatted files.
4. **Summarise** a table with Group By on a Reference query and **compare** the result with a lookup via a merge.
5. **Create** a text parameter and **rewrite** a Source step to use it; **manage** queries with the Query Dependencies view, Reference vs Duplicate, groups and Enable load.
6. **Describe** query folding (what folds, why it matters, how View Native Query indicates it) and **diagnose** the "one odd file in the folder" failure of Combine Files.

## Prerequisites

- Modules 1–3 complete; `Meridian-L1-M03.pbix` saved (Products built from `messy/products_export_raw.csv` and cleaned to 343 rows, the load-disabled `Products_Original`, Stores, Customers from `customers.csv`, Dates, Sales from the `sales_monthly/` folder, StoreBudget2026). The lab explains how to rejoin without it.
- Power BI Desktop, latest monthly release.
- The `shared-data/data/L1-core/` folder on your machine.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 slide objects, 41 rendered slides; render with `node tools/build_deck.js powerbi/level-1/module-04-power-query-intermediate/deck.json`) |
| `lab.md` | Lab 4: Parts A–D plus a stretch goal, checkpoints, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check with answer key |

## Data used

| Path (under `shared-data/data/L1-core/`) | Rows | Role |
|---|---|---|
| `customers_regional/customers_west.csv` | 10,465 | Reference layout (standard headers, ISO dates) |
| `customers_regional/customers_central.csv` | 5,483 | `Full Name`, `MM/DD/YYYY` dates, renamed headers, lowercase tier, Y/N opt-in |
| `customers_regional/customers_east.csv` | 8,052 | `"Last, First"` names, `dd-Mon-yyyy` dates, tier code 0–3, snake_case, 1/0 opt-in |
| `messy/products_export_raw.csv` (the source of `Products` since M03) | 343 | Merge target for the CategoryManager lookup |
| `stores.csv` | 40 | Merge target for the Group By result |
| `sales_monthly/` (58 files) | 169,502 | Group By on StoreID |
| `messy/sales_2024-07_legacy_format.csv` | 3,593 | Stretch: the odd file in the folder |

Key numbers (computed with Python from the CSVs; see the lab's answer key): appended Customers = **24,000** rows (10,465 + 5,483 + 8,052); distinct LoyaltyTier = **4** (None 10,737 · Bronze 7,318 · Silver 4,073 · Gold 1,872); sales lines for the three newest stores S037 = 1,394, S038 = 814, S039 = 1,345; WEB = 73,590.

## Deliverable

`Meridian-L1-M04.pbix` containing the `DataFolder` parameter (used by the Products, Sales and Customers staging sources), the appended 24,000-row `Customers` table (12 columns, no `Region`: region analysis in every later module uses `Stores[Region]`), `Products` with a `Manager` column, and staging queries with load disabled.
