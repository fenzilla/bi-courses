# Module 06: Filters, sorting and parameters

**Course:** Tableau · Level 1 (Foundations) · Module 06 of 12
**Estimated time:** 60 min lecture + 75–90 min lab
**Stakeholder:** Priya Natarajan, Head of E-commerce

## Overview

Module 5 built Marcus's seven Sales Overview worksheets; they show everything, all the time. This module teaches you to control what a view shows and to hand that control to the viewer. You learn every filter type Tableau offers, the fixed order in which Tableau applies them (and why a Top N filter appears to ignore a region filter until you promote the region to context), the filter cards and scope settings viewers interact with, nested sorting, and parameters: single-value, workbook-level variables that drive filters, calculations, reference lines and Top N.

The lab turns Priya's request into a workbook where she can pick a region, choose how many top products to see, and swap the category chart between Revenue, Units and Gross Margin, all without touching the Data pane.

## Learning objectives

By the end of this module you can:

1. **Apply** dimension (General, Wildcard, Condition, Top), measure, relative date, context, data source and extract filters, and **choose** the right type for a business request.
2. **Sequence** Tableau's order of operations (extract → data source → context → sets / condition / Top N / FIXED → dimension → measure → table calc) and **explain** why a Top N filter ignores an ordinary dimension filter.
3. **Diagnose** the "Top N ignores my filter" problem and **fix** it with Add to Context, verifying the result against a known answer.
4. **Configure** filter cards (display modes, Only Relevant Values vs All Values in Database, Customize) and **set** their scope with Apply to Worksheets.
5. **Create** parameters with the correct data type and allowable values (List, Range), **show** them, and **use** them in a Top filter, a CASE calculated field and a sheet title.
6. **Apply** a nested sort so an inner dimension is ranked within each member of an outer dimension.

## Prerequisites

- Modules 1–5 of this course, in particular Module 4 (discrete vs continuous, aggregation, basic sorting) and Module 5 (the Sales Overview sheets and the `Gross Margin` and `Margin %` calculated fields).
- `Meridian-L1-M05.twbx` saved at the end of Lab 5. The lab explains how to rejoin from the raw CSV files if you do not have it.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works in Tableau Public.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; render with `node tools/build_deck.js tableau/level-1/module-06-filters-sorting-parameters/deck.json` (39 rendered slides, 4 quizzes) |
| `module-06-filters-sorting-parameters-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 6, Parts A–F plus stretch goals, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check with 4 Desktop Specialist exam-style questions |

Data: `shared-data/data/L1-core/` (`sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`), already packaged inside `Meridian-L1-M05.twbx`.

## Lecture outline (deck.json)

1. **Filter types** — dimension filter tabs, measure and date filters, data source and extract filters; demo; quiz.
2. **The order of operations** — the layered diagram, dimension vs context filter, the five-step fix for Top N; quiz.
3. **Filter cards and interaction** — display modes, Apply to Worksheets, Only Relevant Values, Keep Only / Exclude; demo; quiz.
4. **Sorting revisited** — nested sort vs default sort, sorting by a field not in the view.
5. **Parameters** — what they are, the Create Parameter dialog, where they can be used, the Select Measure CASE pattern (code), the Top N by parameter pattern (steps), dynamic parameters and a preview of parameter actions; demo; quiz.
6. Lab hand-off, summary, resources, closing.

## Lab summary (lab.md)

| Part | Build | Checkpoint |
|---|---|---|
| A | Region filter card (Multiple Values List), Apply to Worksheets → All Using This Data Source | Online only = $21,886,208.83 |
| B | Sheet **Top N Products**; parameter `Top N` (Integer, range 5–25, step 5, default 10); Top filter by parameter | Top 10 led by Expedition Paddle 330 $803,626.14 |
| C | Select Mountain, observe the wrong top N, explain the order of operations, fix with Add to Context | Mountain top 5 led by Storm Paddle 160 $83,201.40 |
| D | Margin % at least 0.45 on the category sheet; Last 12 months anchored to 2026-10-31 on Revenue Trend | Camping removed (44.71%); rolling 12 months = $13,068,366.99 |
| E | Parameter `Select Measure` (String list) and calc `Selected Measure` (CASE); used in bars and title | Revenue $50,613,219.96 / Units 210,224 / Gross Margin $23,292,778.06 |
| F | Nested sort of Subcategory within Category | Kayaks $4,903,817.80 first within Water Sports |

Deliverable: `Meridian-L1-M06.twbx`.

## How it fits the Meridian story

Priya runs the online channel, which is now almost half of Meridian's revenue, and she is tired of asking for a new chart every time she wants a different region or a different number of products. The parameters and filters built here are the first self-service controls in the course. Module 7 opens `Meridian-L1-M06.twbx` and expects the `Top N` and `Select Measure` parameters, the Region filter on all worksheets and the Region context filter; it uses the `Selected Measure` CASE calculation as its opening example of an aggregate calculation. The same parameters return in Module 9 (dashboards) and in the Level 1 capstone.

## Exam mapping (Tableau Desktop Specialist)

- Exploring and analyzing data: create and apply filters (dimension, measure, date, context, Top N), create and use parameters, sort data (including nested sort).
- Understanding Tableau concepts: Tableau's order of operations; the difference between a filter and a parameter.
