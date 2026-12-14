# Module 04: Advanced calculations and data scaffolding

**Course:** Tableau · Level 3 · Module 04
**Time:** 65 min lecture + 90 min lab
**Previous:** Module 03, Advanced dashboard design and design systems (`Meridian-L3-M03.twbx`: the Level 2 multi-fact Meridian Sales model with the design-system components and template dashboard)
**Next:** Module 05, Extensions, embedding and APIs (opens `Meridian-L3-M04.twbx` in its Part E to add the *Category bar* sheet and the *Extension test* dashboard; its other parts run against your Cloud site and the scripts in its `snippets/`)
**Start from:** `Meridian-L3-M03.twbx`
**Deliver:** `Meridian-L3-M04.twbx` with parameters **Anchor Date** and **Months Back**, calculated fields **Revenue In Range**, **Revenue In Range LY**, **Revenue FYTD**, **Last Movement Date**, **Months Since Last Movement**, the six parsing fields and the four retention fields (names are required by the Module 10 capstone's Stores tab), a local **Meridian Campaigns** data source built from `snippets/campaigns.csv`, and worksheets **Padding**, **Scaffold**, **Inventory aging**, **Zero stock trend**, **Active campaigns**, **Campaign revenue**, **Dynamic range**, **Parsing check**, **Retention**

## What this module is

Levels 1 and 2 taught you to compute from rows that exist. This module is about the rows that do not: the month with no sales, the campaign that ran for four weeks but is stored as one row, the quarter in which a cohort went quiet. Tableau has two answers. It can **densify** the view itself (domain padding with Show Missing Values, continuous axes and bins; domain completion when table calculations address several dimensions), which creates marks with no rows behind them, so filters, LODs and row-level calculations cannot see them. Or you can give it real rows with a **scaffold**, usually the Dates table you already own, related to the fact so every day exists whether or not anything happened. The lecture names both mechanisms, lists exactly when Tableau pads, and shows the four scaffold patterns (months with no sales, events in progress through an inequality join, inventory aging with a FIXED last-movement date, cumulative customers), with the row-explosion arithmetic that keeps scaffolds affordable. It then covers dynamic date ranges with an Anchor Date parameter versus TODAY() (last N months, same period last year, fiscal year to date from 1 October), string parsing with REGEXP_EXTRACT, REGEXP_EXTRACT_NTH, REGEXP_REPLACE, REGEXP_MATCH and SPLIT with negative tokens on Meridian's SKU, promo code, email and product name, a retention curve from a FIXED cohort plus the Dates scaffold, the rules for calculations across data sources (blends, ATTR, limitations), and the habits that keep a workbook with sixty calculations maintainable (comments, naming, folders, a calc register, one job per calc, a checkpoint number for each). A Sankey-style flow built from a two-row union scaffold is explained as the canonical deliberate use of padding and is marked advanced.

## Learning objectives

By the end of this module you will be able to:

1. **Distinguish** domain padding from scaffold rows in a view and **predict** how a filter, a ZN(), an LOD and a table calculation behave on each.
2. **Build** a Dates scaffold view that shows months with no sales as true zeros, **bound** it with a filter on the scaffold's own date, and **explain** why Order Date on the shelf would not work.
3. **Construct** an events-in-progress table by joining an events table to Dates on `[Start] <= [Date] AND [End] >= [Date]`, **compute** the resulting row count before building, and **count** concurrent events and revenue inside each window.
4. **Write** a FIXED LOD that returns the last date a condition held at a chosen grain (inventory last movement) and **derive** an aging bucket from it against a parameter anchor.
5. **Implement** parameter-driven rolling, same-period-last-year and fiscal-year-to-date windows with correct inclusive/exclusive boundaries and **justify** choosing an Anchor Date parameter over TODAY().
6. **Parse** structured strings with REGEXP_EXTRACT, REGEXP_REPLACE, REGEXP_MATCH and SPLIT(-1), **cast** the results, and **document** each calculation (comment, name, folder) so a colleague can maintain it.

## Prerequisites

- Level 2 complete, in particular LOD expressions (L2 Modules 3–4), advanced table calculations including LOOKUP, INDEX, RUNNING_SUM and compute-using (L2 Module 5), the multi-fact model with Inventory related to Dates (L2 Module 1) and the semi-additive closing-balance pattern.
- Level 3 Modules 1–3, with `Meridian-L3-M03.twbx` saved. `lab.md` has a *Rejoining* section that rebuilds the needed data source from `shared-data/data/L1-core/` and `L2-analyst/` in about five minutes. If the workbook is connected to the published certified source from Module 1, the lab still works: Part C builds its own small local data source.
- Tableau Desktop 2025.x (Creator). Everything in the lab also works in Tableau Public except saving a packaged workbook with a local file data source to disk; Public users save to their profile.
- Python 3 with pandas is **not** required; the checkpoint values were computed by the module author and the method is stated beside each number.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slides (41 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-3/module-04-advanced-calculations/deck.json` |
| `module-04-advanced-calculations-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 4: Parts A–F (scaffold vs padding; inventory aging; campaign events in progress; dynamic ranges; regex; retention), checkpoints with the method used to compute each value, troubleshooting, three stretch goals including the Sankey recipe, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 3 questions in Tableau Certified Data Analyst style |
| `snippets/calcs.txt` | Every calculated field and parameter used in the lab, in order, each with a `//` comment in the format the deck prescribes (this file doubles as the module's calc register) |
| `snippets/campaigns.csv` | Eight invented promo campaigns (CampaignID, CampaignName, Owner, StartDate, EndDate; 2–6 weeks each, March 2025 – August 2026, one 7-day overlap) for Part C. The only new data in the module |

## How it fits the Meridian story

Marcus Oyelaran (Retail Operations) wants every month for every store, including the empty ones, and wants to know how long each store-product line has been sitting at zero stock: Meridian Portland (ME), opened June 2025, sold no Camping in April 2026, and 42 of the 2,540 store-product combinations held zero units on 31 October 2026, 36 of them for one month, 5 for two, 1 for four. Priya Natarajan (E-commerce) has eight campaigns with start and end dates and wants concurrent campaigns per day and revenue inside each window: Summer Trail 2026 covered $2,324,024.33 over 42 days and Black Friday Week overlapped Holiday Gift Guide for seven days worth $427,465.73. Lena Okafor (Finance) wants a rolling-12 and a fiscal-year-to-date figure that she can re-anchor to any month-end: $13,068,366.99 for the twelve months to October 2026, 13.21% above the prior twelve, and $12,961,664.15 for FY2026 when anchored on 30 September. Tomás Reyes (Merchandising) wants the category code and the Pro flag parsed from SKU and product name (7 codes, 32 Pro products). Dana Whitfield (CEO) wants to see whether 2024's new customers come back: 22.9% of the 560 customers acquired in Q1 2024 bought again the next quarter, and the curve oscillates between 18% and 29% with a dip every first quarter. Every checkpoint was computed in Python by the method stated next to it; the rolling-12, FY2026, October 2026 and inventory numbers are also in `shared-data/REFERENCE_NUMBERS.md`.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Padding / Scaffold | S038 × Camping Jun 2025–Oct 2026: 17 months, 16 with sales, Apr 2026 = $0 (padded cell needs `ZN(LOOKUP(SUM(x),0))`; scaffold row needs only `ZN(SUM(x))`); 60 months without a Dates filter |
| Inventory aging | Months since last movement 0 / 1 / 2 / 4 = 2,498 / 36 / 5 / 1 combos; 42 at zero units on 2026-10-31; Units at Anchor 134,219 |
| Zero stock trend | Nov 2025 → Oct 2026: 52, 57, 59, 33, 17, 7, 9, 4, 7, 9, 18, 42 |
| Active campaigns / Campaign revenue | 220 Campaign Days rows; 456 / 206 / 7 days with 0 / 1 / 2 live campaigns; Summer Trail 2026 $2,324,024.33; total $8,791,874.83 (deduped $8,364,409.10) |
| Dynamic range | Rolling 12 $13,068,366.99; LY $11,543,712.01; +13.21%; FYTD @2026-10-31 $786,398.48, @2026-09-30 $12,961,664.15 |
| Parsing check | 7 SKU codes mapping one-to-one onto Category; Promo Pct ÷ 100 = Discount on every promo line; domains 8,014 / 8,010 / 7,976; 32 Pro products ($4,191,487.08) |
| Retention | 2024-Q1 cohort 560; 22.9% in Q+1, 25.9% in Q+2, 27.1% in Q+3; 2026-Q4 (9.5%) flagged partial |

## What's next

Module 5 (Extensions, embedding and APIs) opens `Meridian-L3-M04.twbx` for its extension part (a *Category bar* sheet and an *Extension test* dashboard, saved as `Meridian-L3-M05.twbx`), embeds the Level 2 Executive dashboard with the Embedding API, automates the site with `tableauserverclient`, and queries the Metadata API for everything downstream of the certified source. The Module 10 capstone reuses **Anchor Date**, **Months Back** and **Revenue In Range** by name on its Stores tab and the scaffold, aging and regex calcs from `snippets/calcs.txt`.

## Honesty notes

- **Part C's inequality join.** Joining `campaigns.csv` to `dates.csv` on `StartDate <= Date AND EndDate >= Date` needs both files in the **same** text-file connection; a cross-database join only offers `=`. The lab's troubleshooting table gives two fallbacks that produce the same 220 rows (same connection, or a `1 = 1` join calculation plus a data source filter). The 220-row count and the campaign revenues were computed with pandas, not in Tableau.
- Checkpoint values were computed by the module author with pandas by the method stated beside each number and re-verified in the Level 3 consistency pass; the ones that are also in `shared-data/REFERENCE_NUMBERS.md` are listed in its appendix "Values computed by Tableau Level 3 authors".
- Tableau Public can do every part except saving the packaged workbook with the local `Meridian Campaigns` source to disk; Public users save to their profile.
