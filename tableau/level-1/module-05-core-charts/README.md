# Module 05: Core chart types

**Course:** Tableau · Level 1 · Module 05
**Time:** 60 min lecture + 75–90 min lab
**Start from:** `Meridian-L1-M04.twbx` (the Module 4 grammar workbook: extract of the 58-file sales union related to Products, Stores, Customers and Dates)
**Deliver:** `Meridian-L1-M05.twbx` with seven named worksheets

## What this module is

Module 4 taught the grammar of Tableau: dimensions and measures, discrete and continuous pills, the Marks card, level of detail. This module uses that grammar to build the charts an analyst makes every week, and, more importantly, to choose between them. Every chart starts from a stakeholder's question, so the lecture opens with a question-to-chart lookup table and then tours each chart type: bars (horizontal, vertical, stacked, side-by-side), lines and areas with continuous versus discrete dates, dual-axis combination charts and the Synchronize Axis decision, scatter plots with a trend-line preview, highlight tables and heat maps, treemaps and packed bubbles, symbol and filled maps (geographic roles, map layers, provided versus generated coordinates, unknown locations), text tables with totals, and the pie chart with its health warning. Show Me's field requirements per chart are covered because the Desktop Specialist exam asks about them.

## Learning objectives

By the end of this module you will be able to:

1. **Select** an appropriate chart type from a one-sentence business question (comparison, trend, relationship, part-to-whole, location, exact value) and justify the choice.
2. **Build** bar, line, area, scatter, highlight table, treemap and text-table views, and **state** which fields Show Me requires for each.
3. **Distinguish** discrete date parts from continuous date values on a shelf, predict the resulting view, and **format** date and currency axes (for example $ in millions, `mmm yyyy`).
4. **Construct** a dual-axis combination chart with independent mark types and **decide** whether to synchronize the axes based on the measures' units.
5. **Create** a symbol map from provided Latitude/Longitude fields using geographic roles, **style** it with Map Layers and Map Options, and **resolve** unknown locations and placeholder coordinates.
6. **Verify** each view against the Meridian reference numbers.

## Prerequisites

- Modules 1–4 completed, with `Meridian-L1-M04.twbx` saved. The lab's *Rejoining* section rebuilds a minimum data source from `sales_all.csv`, `products.csv` and `stores.csv` in about five minutes if the file is missing.
- Tableau Desktop 2025.x (trial or Creator) or Tableau Public. Everything in this module works in Tableau Public; the lab notes the save step difference.
- Data: `shared-data/data/L1-core/` only (already inside the Module 4 workbook).

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slide objects (42 rendered; five quizzes). Renders with `node tools/build_deck.js tableau/level-1/module-05-core-charts/deck.json` |
| `module-05-core-charts-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 05: Marcus's seven Sales Overview worksheets, with checkpoints, troubleshooting, stretch goals and answer key |
| `quiz.md` | 12-question knowledge check, four in Desktop Specialist exam style, with answer key |

No `snippets/` folder: the lab has only two calculated fields (`Gross Margin`, `Margin %`), both given in full in the lab and its answer key.

## Lecture outline (deck sections)

1. Choosing a chart by question: the question-to-chart table; Show Me requirements per chart type
2. Bars, lines and areas: horizontal vs vertical, stacked vs side-by-side and when stacked misleads; date parts vs date values vs exact date; axis number and date formats; demo of the revenue trend
3. Dual axis and combination charts: the six steps, Synchronize Axis and when not to, demo of revenue bars with a margin % line
4. Scatter, highlight table, heat map, treemap, packed bubbles, pie, crosstab and totals
5. Maps: geographic roles and geocoding, symbol vs filled map, Map Layers and Map Options, generated vs provided coordinates, the unknown indicator; demo of the store map

## The lab in one paragraph

Marcus Oyelaran, VP Retail Operations, wants one worksheet per question. Students build **Revenue Trend** (continuous monthly line, axis in $ millions), **Revenue by Category** (sorted horizontal bar with labels), **Category × Year** (highlight table, verified cell by cell against the "Revenue by year × category" table), **Units vs Margin** (scatter of 35 subcategories using a `Gross Margin` aggregate calculation, Category on Color, trend line preview), **Store Map** (symbol map on the Stores table's own Latitude/Longitude, sized by revenue, coloured by Region, with WEB filtered out because it carries Denver head-office placeholder coordinates), **Revenue & Margin %** (dual axis, bars and a `Margin %` line, axes deliberately not synchronized; yearly values 45.92% to 46.11%) and **Subcategory Treemap**. Stretch goals: a stacked area by Category and a filled map by State.

## How it fits the Meridian story

In Module 4 you learned why a blue pill and a green pill behave differently; now Marcus wants answers, not grammar lessons. The seven worksheets you save here are the first deliverables a stakeholder will actually look at. Module 6 (Priya) adds filters, parameters and a Region filter across all seven; Module 9 assembles them into Marcus's interactive Sales dashboard; the Level 1 capstone reuses the chart choices, and Module 7 explains the mechanics of the aggregate Gross Margin and Margin % fields you copy here. The worksheet names must therefore match the lab exactly.
