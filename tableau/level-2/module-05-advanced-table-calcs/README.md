# Module 05: Advanced table calculations

**Course:** Tableau · Level 2 · Module 05
**Time:** 65 min lecture + 80–90 min lab
**Start from:** `Meridian-L2-M04.twbx` (Module 4 workbook: the Meridian multi-fact model with the Level 2 LOD calculations)
**Deliver:** `Meridian-L2-M05.twbx` with worksheets **Rolling 12M**, **YoY Monthly**, **Bump Chart Ranks**, **Region Top N**, **Product Pareto** (names are required by Module 6), plus **Label Last Point**, **Running Max** and **Moving Avg (Padded)**

## What this module is

Level 1 Module 8 introduced table calculations through the Quick Table Calculation menu and taught Compute Using. This module makes you fluent in the functions underneath, so you can write any order-dependent calculation and control exactly how it is addressed. The lecture covers nested and secondary calculations (each piece with its own Compute Using), the WINDOW_ family with start and end offsets, LOOKUP for period-over-period at any granularity (LOOKUP(−12) on a monthly axis versus the Quick YoY crosstab), PREVIOUS_VALUE as calculation memory, the RUNNING_ family, FIRST/LAST/INDEX/SIZE for positional logic, the five RANK variants, table-calc filters (the LOOKUP trick, INDEX filters, hide versus filter), Show Missing Values and domain padding, table calcs on dual axes, the decision rule for switching to LOD expressions, a preview of SCRIPT_ functions for Level 3, and where table calculations are computed and what that means for performance.

## Learning objectives

By the end of this module you will be able to:

1. **Address** each piece of a nested table calculation separately in the Nested Calculations drop-down, and **diagnose** a Pareto curve that does not end at 100%.
2. **Write** WINDOW_, RUNNING_, LOOKUP and PREVIOUS_VALUE formulas with the correct inclusive offsets, and **compute** a rolling 12-month total and a monthly-grain year-over-year on one continuous axis.
3. **Use** INDEX, FIRST, LAST and SIZE to filter and label by position: a parameter-driven Top N inside each region, a last-point label and a last-N-months filter.
4. **Choose** among RANK, RANK_DENSE, RANK_MODIFIED, RANK_UNIQUE and RANK_PERCENTILE for a given requirement and **predict** their output on a tie.
5. **Explain** why a table-calc filter hides marks without re-basing totals or shortening windows, and **contrast** it with a dimension filter and with the Level 1 Top filter + context approach.
6. **Decide** when a table calculation breaks (missing dates, view changes, need to bin or filter the result) and whether the fix is Show Missing Values or an LOD expression.

## Prerequisites

- Level 1 Module 8 (table calculations: Compute Using, Quick Table Calculations, secondary calculations, the LOOKUP filter) and Level 2 Modules 3–4 (LOD expressions and the LOD vs table calc decision table).
- `Meridian-L2-M04.twbx` saved. `lab.md` has a *Rejoining* section that starts from `sales_all.csv`, `products.csv`, `stores.csv` and `customers.csv` if the file is missing.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public; the SCRIPT_ functions are preview-only and need an analytics extension, which Public does not offer.
- Data: `shared-data/data/L1-core/` (already inside the Module 4 workbook).

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 34 slides (38 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-05-advanced-table-calcs/deck.json` |
| `module-05-advanced-table-calcs-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-05-advanced-table-calcs-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–H, checkpoints, troubleshooting, stretch goals, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Certified Data Analyst style |
| `snippets/table_calcs_2.txt` | Every table calculation used in the lab, with its Compute Using setting |

## How it fits the Meridian story

Marcus Oyelaran (VP Retail Operations) wants trend views that do not mislead: a trailing twelve-month revenue line whose first eleven points are hidden rather than quietly short, year-over-year on the same monthly axis, a view of how category ranks move each year, and a top-N-stores-per-region table he can change with a slider. Tomás Reyes (Merchandising Director) wants to know how many products carry 80% of revenue (172 of 343 by Product ID, a far flatter curve than the 80/20 rule) and which months set an all-time revenue record (13, the latest July 2026 at $1,667,118.48). Lena Okafor's annualised run rate uses the same rolling window: $13,068,366.99 for the twelve months ending October 2026. Every checkpoint in the lab comes from `shared-data/REFERENCE_NUMBERS.md` or is computed from `sales_all.csv` by the method stated in the lab.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Rolling 12M | Oct 2026 = $13,068,366.99; first visible point Dec 2022 = $8,207,620.96; 47 visible points |
| YoY Monthly | Jan 2025 = 20.03%; Oct 2026 = 15.70%; 2022 null |
| Label Last Point | One label, $786,398.48 at Oct 2026 |
| Bump Chart Ranks | Water Sports 1 and Accessories 7 every year; Apparel drops to 6 and Hiking rises to 4 in 2026 |
| Region Top N | Top 3: Grand Rapids / Columbus / Minneapolis (Central); Boston / Philadelphia / Asheville (East); Colorado Springs / Bozeman / Denver (Mountain); Flagstaff / Los Angeles / Salt Lake City (West) |
| Product Pareto | 172 of 343 products (by Product ID) reach 80% (79.94% at 171, 80.16% at 172); 69.98% at product 130 |
| Running Max | 13 record months; running max ends at $1,667,118.48 |
| Moving Avg (Padded) | Portland × Camping gap at Apr 2026; May 2026 average $1,730.09 unpadded vs $2,254.53 padded |

## What's next

Module 6 (Advanced chart types) opens `Meridian-L2-M05.twbx`, turns Bump Chart Ranks into a bump chart and Product Pareto into the dual-axis Pareto, and builds KPI tiles whose ▲▼ arrows carry the year-over-year idea from YoY Monthly.
