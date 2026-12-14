# Module 03: Level of Detail expressions I

**Course:** Tableau · Level 2 · Module 03
**Time:** 65 min lecture + 80–90 min lab
**Start from:** `Meridian-L2-M02.twbx` (Module 2 workbook: the "Meridian Sales" data source with Sales related to Products, Stores, Customers and Dates, the Module 1 facts Returns, Targets, Inventory and Employees and the Category table, plus the Level 1 calculated fields; the three Module 2 Prep outputs sit beside it as separate data sources and are not used here)
**Deliver:** `Meridian-L2-M03.twbx` with calculated fields **First Order Date**, **Cohort Year**, **Order Value** and **Order Value Band** (names are required by Module 4) and worksheets **Cohorts**, **New vs Returning**, **Order Value Histogram**, **Order Value Bands**, **Avg Store per Region**, **% of Region**, **% of Total (fixed)**

## What this module is

Level 1 gave you two places to compute a number: in the data source at the level of detail of the view (SUM, AVG, COUNTD) and in Tableau on top of the view (table calculations). This module adds the third, and the one Tableau is famous for: **Level of Detail (LOD) expressions**, which let you name the level at which a calculation runs, independently of what is on the shelves. The lecture covers why that matters (average order value cannot be built from a category-level view), the syntax `{FIXED [dim] : AGG(expr)}`, the three keywords FIXED, INCLUDE and EXCLUDE with a diagram for each, where LODs sit in the order of operations (FIXED before dimension filters, INCLUDE/EXCLUDE after) and the context-filter trick, why a FIXED result behaves like a column you can bin, filter and slice by, the classic patterns (first purchase date, cohort assignment, value at a higher grain, max per group, percent of total that ignores filters, count distinct at a higher level), a preview of nested LODs, LOD versus table calculation, performance notes and the two error messages everyone meets.

## Learning objectives

By the end of this module you will be able to:

1. **Identify** the level of detail of a view from its shelves and **explain** why an aggregate such as AVG(Line Total) cannot answer a question posed at another level (order, customer, store).
2. **Write** FIXED, INCLUDE and EXCLUDE expressions with correct syntax and **predict** the value each produces for a given view.
3. **Place** FIXED and INCLUDE/EXCLUDE in Tableau's order of operations and **predict** whether a dimension filter changes an LOD result; **apply** Add to Context to change that behaviour.
4. **Use** a FIXED result as a dimension, in bins, in a filter and inside another calculation (cohort year, order-value band).
5. **Choose** between an LOD expression and a table calculation for a request, using computation location, filter behaviour and portability as criteria.
6. **Diagnose** the "cannot mix aggregate and non-aggregate" and "cannot blend the secondary data source" errors and **fix** them.

## Prerequisites

- Level 1 complete, in particular the order of operations (L1 Module 6), the calculation editor and aggregate vs row-level calcs (L1 Module 7) and table calculations including percent of total (L1 Module 8).
- Level 2 Modules 1–2, with `Meridian-L2-M02.twbx` saved. `lab.md` has a *Rejoining* section that rebuilds the needed part of the data source from `shared-data/data/L1-core/` in about five minutes.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 38 slides (43 rendered; 5 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-03-lod-expressions-1/deck.json` |
| `module-03-lod-expressions-1-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–E, checkpoints with the method used to compute each value, troubleshooting, stretch goals, answer key |
| `quiz.md` | 14-question knowledge check with answer key; 5 questions in Tableau Certified Data Analyst style |
| `snippets/lod.txt` | Every calculated field used in the lab, in order |

## How it fits the Meridian story

Dana Whitfield (CEO) has asked two questions that the Level 1 workbook cannot answer: how many customers Meridian acquires each year, and how revenue splits between new and returning customers. Both need each customer's first order date, a value at the customer level that no view-level aggregate can produce. Tomás Reyes (Merchandising) wants to know how big Meridian's orders are and how much revenue rides on orders over $1,000 (answer: 12,367 orders, 11.4% of orders, 39.1% of revenue). Marcus Oyelaran (Retail Operations) wants average store revenue inside each Region bar and each category's share of its region. Lena Okafor (Finance) wants a share-of-company percentage that does not re-base when a dashboard viewer filters to one region, and then wants to understand why it sometimes should. Every checkpoint was computed in Python from `sales_all.csv` (joined to products and stores) by the method Tableau's LOD uses, and the lab states the method next to each number; the 2025 cohort count (1,892) and the grand totals come straight from `shared-data/REFERENCE_NUMBERS.md`.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Cohorts | COUNTD(Customer ID) by Cohort Year: 11,410 / 5,288 / 2,853 / 1,892 / 1,283 for 2022–2026; total 22,726 |
| New vs Returning | 2025: new $1,448,347.65 (12.26%), returning $10,367,311.96 |
| Order Value Histogram | Tallest bin 100–199 with 20,962 orders; 59 non-empty bins; last bin 7,200 |
| Order Value Bands | Under $100: 17,279 · $100–500: 58,715 · $500–1,000: 20,334 · $1,000+: 12,367 (39.10% of revenue) |
| Avg Store per Region | Central $766,296.14 · East $670,834.97 · Mountain $775,337.02 · Online $21,886,208.83 · West $768,647.10 |
| % of Region | Water Sports in Online = 38.75%; every region column sums to 100% |
| % of Total (fixed) | Online filtered: 43.24% (denominator $50,613,219.96); after Add to Context: 100% |

## What's next

Module 4 (LOD expressions II) opens `Meridian-L2-M03.twbx` and uses First Order Date, Cohort Year, Order Value and Order Value Band to build repeat-purchase rate (92.2% of buyers), new vs returning customers over time, basket size (1.56 lines per order), nested LODs for top product per subcategory and customer lifetime value bands.
