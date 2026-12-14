# Module 07: Sets, groups and dynamic interactivity

**Course:** Tableau · Level 2 · Module 07
**Estimated time:** 60–70 min lecture + 85–90 min lab + 15 min quiz
**Previous:** Module 06, Advanced chart types (`Meridian-L2-M06.twbx`, with the KPI tiles, bump, Pareto and bullet sheets; field names with spaces such as `Line Total`)
**Next:** Module 08, Maps and spatial analysis (opens `Meridian-L2-M07.twbx` and builds a new layered map, **Store Catchment**; the Map/Table toggle you build here is left unchanged)

## Why this module matters

Level 1 interactivity was subtractive: filter actions and filter cards remove data from view. Marcus Oyelaran, VP Retail Operations, wants the opposite. He wants to click two regions and see them against the whole company in every category, swap the trend between revenue, orders and margin by clicking the headline number, flip a map into a table when he needs the figures, and get back to the starting view. Those are set actions, parameter actions and dynamic zone visibility, the three features that turn a Tableau dashboard into a small application. This module teaches them properly, with the design decisions they force (what does running the action do, what does clearing it do, which fields may drive visibility) and an honest treatment of what Tableau cannot do: there is no bookmark-style reset-everything in Tableau Desktop.

## Learning objectives

By the end of this module you will be able to:

1. **Create** fixed, condition, Top N and combined sets, **expose** a fixed set through a set control (*Show Set*), and **use** a set as a TRUE/FALSE value inside calculations (`SUM(IF [Set] THEN [Line Total] END)`).
2. **Configure** a Change Set Values action (Assign / Add / Remove; clearing behaviour) and **build** the three canonical patterns: proportional brushing, drill into set (asymmetric drill-down) and selected-vs-rest.
3. **Configure** a Change Parameter action from a mark, **choose** the correct aggregation, and **swap** a measure or date grain with a `CASE` on the parameter and a dynamic title.
4. **Apply** dynamic zone visibility to containers using a boolean field or parameter, **state** its three requirements (boolean, single value, independent of the viz), and **contrast** it with legacy sheet swapping and the show/hide button.
5. **Design** reset behaviour per parameter, set and action, and **explain** to a stakeholder which parts of a dashboard a single click can and cannot reset.
6. **Add** legend-driven highlight actions and a Menu filter action that navigates to another dashboard carrying the selection, and **decide** between filter cards and actions using discoverability, context and query cost.

## Prerequisites

- Modules 01–06 of Level 2: the multi-fact model with Returns as a second base table related to Products, Stores, Customers and Dates (Module 01), `Margin %` and the KPI tile pattern (Level 1 Module 05/07, Level 2 Module 06), and the Level 1 **Store Map** sheet and **Products** dashboard (Level 1 Modules 05 and 09). Students who started Level 2 from `tableau/level-2/starter/` do not have those two Level 1 items; the lab's *Rejoining* steps 3–4 rebuild them in five minutes, and the whole *Rejoining* section rebuilds the minimum in about 12 minutes.
- Tableau Desktop 2025.x or Tableau Public. Everything in the lab works on Public; dynamic zone visibility needs 2022.3+, *Remove values from set* needs 2020.2+.
- `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/returns.csv` on your machine for rejoining.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (36 slide objects, 40 rendered slides, 4 quizzes; render with `node tools/build_deck.js tableau/level-2/module-07-sets-dynamic-interactivity/deck.json`) |
| `module-07-sets-dynamic-interactivity-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | Lab 07, the **Drill-into-set** dashboard in six parts: set + brushing, KPI parameter action, Map/Table dynamic zone visibility, filter panel + reset, legend highlight + navigation with context, combined set; saves `Meridian-L2-M07.twbx` |
| `quiz.md` | 12-question knowledge check with 4 Tableau Certified Data Analyst style questions |
| `snippets/interactivity.txt` | All calculated fields, set definitions and parameter settings used in the lab |

## How it fits the Meridian story

Marcus's **Drill-into-set** dashboard is the interactive heart of the Level 2 workbook. Clicking **West** then **Online** adds both regions to the `Selected Regions` set and the brushing bar shows Water Sports at $12,044,536.64 of $19,838,886.94 (60.7%), with the company total never leaving the screen. Clicking a KPI tile swaps the trend to Orders (25,485 in 2025) or Margin % (46.09%). A **Map/Table** toggle built with dynamic zone visibility stays in the workbook; Module 08 builds a separate layered map, Store Catchment, rather than changing it. For Tomás Reyes, a combined set of the Top 10 products and products returned more than 5% of the time turns out to be empty, because the ten best sellers are all Water Sports gear with a 3.83% category return rate, while 189 other products do cross the line; the stretch goal widens it to the Top 50, where five products qualify. The capstone (Module 12) requires set and parameter actions built exactly this way.

## Certification mapping

Tableau Certified Data Analyst domains *Explore and analyze data* (create and use sets, groups, parameters; conditional and Top N sets; combined sets) and *Create content* (dashboard actions: filter, highlight, set, parameter; dashboard objects and layout; show/hide and dynamic zone visibility). Four quiz questions are marked **[TDA]**.
