# Module 08: Core visuals

**Course:** Power BI · Level 1 · Module 08 of 12
**Estimated time:** 60 min lecture + 75–90 min lab (+ 15 min quiz)

## Overview

The first seven modules got, cleaned, modeled and calculated. This module makes the work visible. Students learn to choose a visual from the question a stakeholder is asking, build the core Power BI visuals from the Visualizations pane, format them with the Format pane, and control what they show with the Filter pane. The lab produces the first real report of the course: a two-page Sales Overview for Marcus Oyelaran, VP Retail Operations.

Interactivity between visuals (cross-filtering, drill-through, bookmarks) is deliberately left to Module 9; layout, color and storytelling to Module 10.

## Learning objectives

By the end of this module the student can:

1. **Classify** a business question as comparison, trend over time, part-to-whole, distribution, relationship or geographic, and **select** the appropriate visual for it.
2. **Build** cards, bar/column, line, combo, donut, table, matrix, slicer and bubble-map visuals by placing measures and columns in the correct field wells.
3. **Configure** a matrix with a row hierarchy, column field, subtotals and stepped layout, and **expand** a date hierarchy on a line chart to the month level.
4. **Format** any visual using the Visual and General tabs of the Format pane: title, data labels, axis display units, legend, gridlines; and **apply** conditional formatting (data bars, background color) to a matrix.
5. **Apply** filters at visual, page and report scope using Basic, Advanced, Top N and Relative date types, and **explain** how filters and slicers stack.
6. **Set** data categories so map visuals geocode correctly.

## Prerequisites

- Modules 1–7 completed; in particular `Meridian-L1-M07.pbix` with the star schema, a marked `Dates` table with the `Calendar` hierarchy (Year > Quarter > MonthName, Module 6), and the twelve measures in `_Measures` (Module 7): Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Line Count, Average Order Value, Lines per Order, Average Discount, Customer Count, Revenue per Customer.
- Power BI Desktop, current monthly release. No Service access needed.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slide objects (42 rendered; 5 quiz slides render as two each). Build with `node tools/build_deck.js powerbi/level-1/module-08-core-visuals/deck.json` |
| `lab.md` | Lab 08: Marcus's Sales Overview (two pages, Overview and Products) |
| `quiz.md` | 12-question knowledge check with answer key; 3 PL-300-style items |

No snippets folder: the lab adds no new measures beyond one optional stretch-goal constant.

## Lecture outline (deck sections)

1. Choosing a chart: six question types; the question → visual mapping table
2. The Visualizations pane and the chart family: field wells; card, KPI and new card; bar vs column, clustered vs stacked; line, area and combo; **demo**: revenue by month with an expanded date hierarchy; pie/donut/treemap used sparingly
3. Tables, matrices and slicers: table vs matrix; building the Category × Year matrix (stepped layout, subtotals); slicer styles (list, dropdown, between, relative date, hierarchy, newer button/list slicers)
4. Maps and the Format pane: bubble map, filled map, Azure Maps, shape map (preview); data categories; Format pane anatomy (Visual vs General); the five formatting elements; conditional formatting on tables and matrices
5. Filters, small multiples and tooltips: three filter scopes; four filter types; small multiples (brief); default tooltips

## Lab deliverable

`Meridian-L1-M08.pbix` with two pages:

- **Overview**: four cards (Total Revenue, Gross Margin, Margin %, Order Count); line chart of Total Revenue by month; clustered bar of Total Revenue by Category sorted descending; bubble map of Total Revenue by store (State > City, WEB excluded by a visual-level filter; Denver reads $781,737.50); Year slicer (dropdown, single select) and Region slicer (list).
- **Products**: matrix Category > Subcategory × Year with Total Revenue (data bars) and Margin %, stepped layout off; Top 10 products bar (Top N filter); brand donut; subcategory detail table.

Key checkpoints: Year 2025 → Total Revenue **$11,815,659.61**; Water Sports bar (no filter) **$19,838,886.94**; Water Sports × 2025 in the matrix **$4,634,831.55**; top product Expedition Paddle 330 **$803,626.14**.

## How it fits the Meridian story

Marcus Oyelaran, VP Retail Operations, has been waiting since Module 1 for something he can look at. The Overview page answers his four standing questions (how are we doing, how is it trending, which category leads, where do sales come from) and the Products page gives him the detail he needs for his next meeting with Tomás Reyes in Merchandising. The report is static for now; Module 9 makes it interactive (drill-through to store detail, product tooltips, navigation, a reset bookmark) and Module 10 restyles it with the Meridian theme. Module 9 depends on the two page names **Overview** and **Products**.

## Certification mapping

PL-300, *Visualize and analyze the data*: create reports (select an appropriate visualization, format and configure visualizations, apply slicing and filtering, use conditional formatting, apply Top N analysis). Roughly a third of this module's quiz is written in exam style.
