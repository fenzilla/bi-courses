# Module 06: Advanced chart types

**Course:** Tableau · Level 2 · Module 06
**Time:** 60–70 min lecture + 90 min lab
**Start from:** `Meridian-L2-M05.twbx` (Module 5 workbook: the Module 1 multi-fact model with Sales, Returns, Targets, Inventory, Employees and Category; Level 1 field renames; the Module 3–5 LOD and table calculations)
**Deliver:** `Meridian-L2-M06.twbx` with worksheets **Bump: Category Rank by Year**, **Slope: Region 2024→2025**, **Waterfall: 2025 Monthly Change**, **Pareto: Products**, **Gantt: Promo Campaigns**, **Bullet: Store Revenue vs Target 2025**, **Calendar: 2025 Daily Revenue** and **KPI Tiles** (names are required by Module 7), plus the optional **Gantt: Store Openings**, **KPI Tiles - Orders** and **KPI Tiles - Margin**

## What this module is

Modules 3 to 5 taught the two calculation engines behind every advanced Tableau chart: Level of Detail expressions and table calculations. This module spends them on charts. None of the charts here is a separate chart type in Tableau; each is an ordinary bar, line, circle, square or Gantt mark arranged by a recipe of shelves, dual axes and calculations. The lecture gives every chart the same treatment: the business question it answers, the recipe, and the situation in which you should not use it. It covers the bump chart (rank table calc, reversed dual axis), slope chart, waterfall (Gantt bar on a running sum with a negative size), Pareto (nested table calc on a dual axis with 80/20 reference lines), Gantt (DATEDIFF size, LOD start date), bullet graph (reference line and distribution band from the Targets fact), donut (the MIN(0) dual-axis trick and why it is a trick), lollipop and barbell, sparklines, KPI tiles with ▲▼ via UNICHAR and colour by sign, calendar heat map (WEEKDAY columns, WEEK rows, square marks), histogram and box plot, small multiples with INDEX arithmetic, and Sankey basics with data densification as stretch material. It closes with a chart-to-question-to-technique table and the selection rule that runs through the whole module: a chart earns its place only when it beats a sorted bar chart on speed or honesty.

## Learning objectives

By the end of this module you will be able to:

1. **Decompose** any advanced chart into shelves, mark types, dual axes and calculations, and **state** in one sentence the question it answers.
2. **Build** a bump chart with `RANK_DENSE`, a reversed synchronized dual axis and Compute Using set to the ranked dimension, and a slope chart from two discrete periods with line-end labels.
3. **Build** a waterfall from Gantt Bar marks on `RUNNING_SUM` with `-[Change]` on Size, and a Pareto with a running-total-of-percent-of-total line, an `INDEX()/SIZE()` axis and 80/20 reference lines.
4. **Size** Gantt bars with `DATEDIFF` from `FIXED` LOD start and end dates, and **explain** why Size is measured in axis units.
5. **Construct** a bullet graph from a second fact table using a per-cell reference line and a 60/80/100% distribution band, and **diagnose** a year filter that reaches only one fact.
6. **Produce** KPI tiles with `UNICHAR(9650)`/`UNICHAR(9660)` arrows coloured by a sign field, a calendar heat map from date parts, and a 2 × 4 trellis from `(INDEX()-1) % 4` and `INT((INDEX()-1)/4)`; **judge** when a donut or Sankey is a trick that does not earn its place.

## Prerequisites

- Modules 1–5 of Level 2, with `Meridian-L2-M05.twbx` saved. In particular: the multi-fact model and the shared Dates table (Module 1), `FIXED` LODs (Module 3), and `RANK_DENSE`, `RUNNING_SUM`, `LOOKUP`, `INDEX`, `SIZE`, `LAST` and Compute Using with Specific Dimensions (Module 5). From Level 1: dual axes (L1 Module 5), the Analytics pane basics and date parts (L1 Module 4). `lab.md` has a *Rejoining* section if the file is missing.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public.
- Data: `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/targets_monthly.csv` (already inside the Module 5 workbook).

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slides (41 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-06-advanced-charts/deck.json` |
| `module-06-advanced-charts-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-06-advanced-charts-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–H (eight charts), checkpoints, three stretch charts, troubleshooting, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Certified Data Analyst style |
| `snippets/charts.txt` | Every calculation used in the lab, with the shelf recipe and Compute Using setting for each chart, plus reference snippets for the barbell, sparkline, histogram and Sankey |

## How it fits the Meridian story

Dana Whitfield (CEO) wants a one-page 2025 review she can read in a minute, and each chart answers one of her questions on behalf of a colleague. Tomás Reyes gets the bump chart (Water Sports is rank 1 and Accessories rank 7 in every year; Footwear and Hiking swap places; Apparel slips to 6th in the incomplete 2026) and the Pareto (172 of 343 products by Product ID, half the catalogue, are needed to reach 80% of revenue, so Meridian does not follow 80/20). The slope chart shows Online and East growing about 19% from 2024 to 2025 while Central and Mountain are flat. Lena Okafor's waterfall builds 2025 month by month to $11,815,659.61, with September the largest fall and December the largest rise. Priya Natarajan's Gantt of promo codes reveals that all five codes ran every day from January 2022 to October 2026 (1,764 days each): they are permanent discounts, not campaigns; a second Gantt of the three newest stores (881, 834 and 499 days trading) shows the recipe with real variation. Marcus Oyelaran's bullet graph shows no store reaching its 2025 target: Salt Lake City leads at 97.53% and Portland, which opened in June 2025 against a full-year target, trails at 54.17%. The calendar heat map finds the year's biggest day, Sunday 7 December 2025 at $91,067.30, and the KPI tiles give Dana her three arrows: revenue ▲ 12.90%, orders ▲ 11.48%, margin % ▲ 0.07 points. Every checkpoint is from `shared-data/REFERENCE_NUMBERS.md` or computed from the same data by the stated method.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Bump: Category Rank by Year | Water Sports 1 and Accessories 7 every year; Footwear/Hiking 5/6 (2022, 2025) vs 6/5 (2023, 2024); 2026: Hiking 4, Footwear 5, Apparel 6 |
| Slope: Region 2024→2025 | Online $4,538,679.80 → $5,393,310.76 (+18.83%); East +19.47%; West +5.14%; Central +2.47%; Mountain +2.37% |
| Waterfall: 2025 Monthly Change | Running total June = $4,921,695.53; December = $11,815,659.61; Sep −414,389.38 largest fall; Dec +741,849.65 largest rise |
| Pareto: Products | 172 of 343 products (50.15%) reach 80% (80.16%); top 20% of products = 50.02% of revenue |
| Gantt: Promo Campaigns | All five codes 2022-01-01 → 2026-10-31 = 1,764 days; per year 364/364/365/364/303; stores 881/834/499 days |
| Bullet: Store Revenue vs Target 2025 | Total 93.93%; Salt Lake City 97.53%, Minneapolis 97.04%, San Diego 96.92%; Tampa 88.89%, Boston 87.29%, Portland 54.17% |
| Calendar: 2025 Daily Revenue | Sun 7 Dec 2025 = $91,067.30 (max); Tue 25 Feb = $5,775.02 (min) |
| KPI Tiles | Revenue ▲ 12.90%; Orders ▲ 11.48% (25,485 vs 22,860); Margin % ▲ 0.07 pts (46.09% vs 46.01%) |
| Stretch | Donut: Online 43.24%; Lollipop: Kayaks $4,903,817.80 top; Trellis: 7 panels in 2 × 4 |

## What's next

Module 7 (Sets, groups and dynamic interactivity) opens `Meridian-L2-M06.twbx` and makes these sheets talk to each other: set actions to drill into regions, a parameter action on the KPI tiles to switch the trend measure, dynamic zone visibility to swap a map for a table, and a collapsible filter panel.
