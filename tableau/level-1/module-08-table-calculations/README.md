# Module 08: Table calculations

**Course:** Tableau · Level 1 · Module 08
**Time:** 60 min lecture + 75–90 min lab
**Start from:** `Meridian-L1-M07.twbx` (Module 7 workbook: extract of the Meridian sales union related to Products, Stores, Customers and Dates, plus the Module 7 calculated fields)
**Deliver:** `Meridian-L1-M08.twbx` with worksheets **Running Total**, **YoY Growth**, **% of Total by Year**, **Store Rank in Region**, **3-Month Moving Avg** (names are required by Module 9), plus **Pareto Preview** and **% of Total (no Accessories)**

## What this module is

Module 7 taught calculated fields that Tableau sends to the data source. This module introduces the other family: **table calculations**, which Tableau computes itself on the aggregated query result already in the view. They are how you get running totals, year-over-year growth, percent of total, rank and moving averages in one or two clicks, and they are the part of Tableau most likely to produce a number that is quietly wrong because the view changed. The lecture covers what a table calc is and where it sits in the order of operations (last), the eleven Quick Table Calculations and the functions behind them (RUNNING_SUM, LOOKUP, TOTAL, RANK, WINDOW_AVG, INDEX, FIRST, LAST, SIZE), Compute Using with partitioning versus addressing walked through on a Category × Year grid, the Edit Table Calculation dialog and Specific Dimensions, nested and secondary calculations (the Pareto), the classic breakage when a dimension is added, filtering with a table calc so percentages do not re-base, and Show Missing Values for dates.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** where a table calculation is computed and why it is the last step in Tableau's order of operations, and **predict** how a dimension filter changes a percent of total.
2. **Apply** the Quick Table Calculations (Running Total, Difference, Percent Difference, Percent of Total, Rank, Moving Average) and **read** the formula each one generates.
3. **Set** Compute Using deliberately, choosing between Table (across), Table (down), Pane, Cell and Specific Dimensions, and **state** which fields are partitioning and which are addressing for a given view.
4. **Build** a nested table calculation with Add secondary calculation (running total of percent of total) and **interpret** it as a Pareto curve.
5. **Diagnose** a table calculation that changed when the view changed by reading the pill's "computed along" tooltip, and **fix** it with Specific Dimensions.
6. **Filter** a view with `LOOKUP(MIN([field]), 0)` so that rows are hidden without re-basing other table calculations.

## Prerequisites

- Modules 1–7, with `Meridian-L1-M07.twbx` saved. In particular: continuous vs discrete dates (Module 4), dual axis (Module 5), the order of operations (Module 6) and the calculation editor and aggregate calcs (Module 7). `lab.md` has a *Rejoining* section if the file is missing.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public.
- Data: `shared-data/data/L1-core/` (already inside the Module 7 workbook).

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 39 slides (43 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-1/module-08-table-calculations/deck.json` |
| `module-08-table-calculations-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | The lab: Parts A–G, checkpoints, troubleshooting, stretch goals, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Desktop Specialist style |
| `snippets/table_calcs.txt` | Every table calculation formula used in the lab, with its Compute Using setting |

## How it fits the Meridian story

Marcus Oyelaran (VP Retail Operations) is assembling his Sales dashboard in Module 9 and needs five analysis sheets that plain aggregates cannot produce: cumulative revenue, month-on-month growth versus last year, category mix by year, each store's rank within its region, and a smoothed trend. Tomás Reyes (Merchandising Director) adds a request for a first Pareto view of which subcategories make up 80% of revenue; the answer, 22 of 35, tells him Meridian's revenue tail is fat outside Water Sports. Every checkpoint in the lab comes from `shared-data/REFERENCE_NUMBERS.md` or is computed from the same data by the stated method (for example Water Sports is 39.23% of 2025 revenue and 42.78% of 2026 revenue to date; Meridian Grand Rapids is the top store in Central at $823,480.17).

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Running Total | Last point = $50,613,219.96; restarting per year (Compute Using → Specific Dimensions, Month of Order Date ticked, Year of Order Date unticked), Dec 2025 = $11,815,659.61 |
| YoY Growth | 2025 row: 20.03%, −0.17%, 16.95%, 11.69%, 18.24%, −2.32%, 21.06%, 16.61%, 17.62%, 7.44%, 12.39%, 13.83% |
| % of Total by Year | Water Sports: 37.78 / 37.62 / 38.01 / 39.23 / 42.78 % for 2022–2026; each column = 100% |
| Store Rank in Region | Rank 1: Grand Rapids (Central), Boston (East), Colorado Springs (Mountain), WEB (Online), Flagstaff (West) |
| 3-Month Moving Avg | Oct 2026: actual $786,398.48, moving average $1,138,876.64 |
| Pareto Preview | 22 of 35 subcategories reach 80% (81.50% at Helmets) |

## What's next

Module 9 (Dashboards) opens `Meridian-L1-M08.twbx` and assembles the five named sheets into Marcus's interactive Sales dashboard with layout containers, a fixed size, filter and highlight actions and a navigation button.
