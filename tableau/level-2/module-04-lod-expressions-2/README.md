# Module 04: Level of Detail expressions II

**Course:** Tableau · Level 2 · Module 04
**Time:** 60–70 min lecture + 80–90 min lab
**Start from:** `Meridian-L2-M03.twbx` (Module 3 workbook: the Module 1 multi-table model plus the LOD fields First Order Date, Cohort Year, Is New Customer, Order Value, Order Value Band, % of Total (fixed))
**Deliver:** `Meridian-L2-M04.twbx` with the calculated fields **Orders per Customer**, **Customer Lifetime Revenue**, **CLV Band** and the parameter **CLV Threshold** (names are required by Module 5), plus the worksheets Repeat Rate, Orders Histogram, Customer Status by Year, Basket Size, Category Share, Top Product per Subcategory, CLV Bands, High Value Customers and Returners

## What this module is

Module 3 introduced FIXED, INCLUDE and EXCLUDE and their place in the order of operations. This module makes LODs a working tool. The lecture covers nested LODs (the inner expression is computed first; the max-of-sums pattern for "top product per subcategory"), FIXED on several dimensions including date parts, a four-question decision table for choosing between an LOD and a table calculation, and a cookbook of seven patterns: repeat purchase rate, new versus returning revenue over time, basket size and the "AVG of a FIXED" trap, share of category inside a filtered view (where FIXED, FIXED with a context filter, EXCLUDE and a table calc give different, each-correct numbers), FIXED on a year, customer lifetime value bands, and "customers who bought X and Y" with a conditional SUM inside FIXED. It then covers what changes in a multi-table model (the measure's table sets the grain; the "unrelated" case; two copies of a key giving two denominators), parameters and sets inside LODs, what each keyword costs, and a six-step method for debugging an LOD that returns the wrong number.

## Learning objectives

By the end of this module you will be able to:

1. **Write** a nested LOD expression and **explain** the order in which Tableau evaluates the inner and outer levels, using it to find the top product in each of Meridian's 35 subcategories.
2. **Choose** between FIXED, INCLUDE/EXCLUDE and a table calculation for a given business question by applying the decision table (responds to filters? dimension in the view? row-level value needed? depends on neighbouring marks?).
3. **Build** the customer-analytics patterns (repeat purchase rate, new vs returning status, basket size, lifetime value bands, "bought both categories") and **verify** each against a stated method and reference value.
4. **Diagnose** why `AVG` of a FIXED value is row-weighted and **replace** it with a COUNTD-based denominator.
5. **Predict** which table an LOD aggregates in a relationship model, **recognise** the unrelated case, and **explain** why the Sales and Customers copies of Customer ID give 22,726 and 24,000 as denominators.
6. **Use** a parameter inside a FIXED expression for a dynamic threshold and **describe** the performance difference between FIXED and INCLUDE/EXCLUDE on live connections versus extracts.

## Prerequisites

- Modules 1–3 of Level 2, with `Meridian-L2-M03.twbx` saved. In particular: the Module 1 relationship model (Returns as a second base table related to Products, Stores, Customers and Dates, not to Sales), the LOD syntax and order of operations from Module 3, and Level 1 Module 8 (table calculations, Compute Using). `lab.md` has a *Rejoining* section if the file is missing.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public.
- Data: `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/returns.csv` (already inside the Module 3 workbook).

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 38 slides (43 rendered; 5 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-04-lod-expressions-2/deck.json` |
| `module-04-lod-expressions-2-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-04-lod-expressions-2-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–G, checkpoints with stated methods, troubleshooting, three stretch goals, answer key |
| `quiz.md` | 14-question knowledge check with answer key; 5 questions in Certified Data Analyst style |
| `snippets/lod2.txt` | Every LOD and supporting formula used in the lab, with the expected value beside it |

## How it fits the Meridian story

Tomás Reyes (Merchandising Director) wants to understand customer loyalty and product leadership: 92.2% of Meridian's 22,726 buyers have ordered at least twice, the typical basket is 1.56 lines and 1.93 units, and the share of revenue from first-year customers has fallen from 40.6% in 2023 to 8.9% in 2026 as the base matures. The nested LOD names the leader of every subcategory (Expedition Kayak 960 for Kayaks, Ultralight Jacket 520 for Jackets, Expedition Paddle 330 overall at $803,626.14). Priya Natarajan (Head of E-commerce) needs shares that behave correctly under an Online filter: Kayaks are 24.72% of all Water Sports, 24.73% of online Water Sports, but online Kayaks are only 10.57% of total Water Sports, and the lab shows which LOD keyword produces each. Lena Okafor's lifetime value bands show that the $2k–5k band (9,510 customers) carries $29.6M of the $50.6M total, with a CLV Threshold parameter that flags 1,363 customers at $5,000 and up. Finally a cross-fact LOD on the Returns table shows that 9,483 customers (41.7% of buyers) have returned at least one item. Every checkpoint is quoted from `shared-data/REFERENCE_NUMBERS.md` or computed by the stated method with Python over `sales_all.csv` and `returns.csv`.

## Checkpoints at a glance

| Part | Verify |
|---|---|
| A | Repeat Purchase Rate 92.2% (20,959 / 22,726); histogram peak 3,612 customers at 4 orders |
| B | 2025 revenue: New $1,448,347.65, Returning $10,367,311.96; 1,892 new customers in 2025 |
| C | 1.56 lines and 1.93 units per order; the row-weighted AVG reads 1.98 |
| D | Kayaks 24.72% of Water Sports; with Region = Online, FIXED 10.57% vs EXCLUDE 24.73% |
| E | 35 top products; Kayaks → Expedition Kayak 960 $662,568.73; winners total $9,363,829.40 |
| F | Bands 2,338 / 9,515 / 9,510 / 1,363 customers; High Value at $5,000 = 1,363 |
| G | 9,483 customers ever returned; 41.7% of buyers (39.5% of all 24,000) |

## What's next

Module 5 (Advanced table calculations) opens `Meridian-L2-M04.twbx` and builds WINDOW functions, LOOKUP at any granularity, RANK variants and table-calc filters on top of the LOD fields, including the cases where only a table calculation will do.
