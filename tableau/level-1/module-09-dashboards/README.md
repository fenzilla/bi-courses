# Module 09: Dashboards

**Course:** Tableau · Level 1 · Module 09
**Estimated time:** 60 min lecture + 80–90 min lab + 15 min quiz
**Previous:** Module 08, Table calculations (`Meridian-L1-M08.twbx`)
**Next:** Module 10, Formatting and visual best practices (opens `Meridian-L1-M09.twbx` and expects dashboards named **Sales Overview** and **Products**)

## Why this module matters

Modules 05–08 produced a stack of worksheets: a monthly trend, a category bar, a store map, a treemap, a highlight table, a Top N view driven by a parameter, and a set of table-calculation sheets. Marcus Oyelaran, VP Retail Operations, does not want eight tabs. He wants one screen that shows how Meridian is doing and responds when he clicks a category or a region. This module turns worksheets into that screen. It is also the module where most beginner Tableau work goes wrong: dashboards that break on another monitor, filters that only affect one chart, legends squashing the map, and buttons that do nothing. You learn the frame first (fixed size, tiled layout, nested containers), then the supporting objects, then the actions that make sheets talk to each other.

## Learning objectives

By the end of this module you will be able to:

1. **Distinguish** a worksheet, a dashboard and a story, and **explain** why a dashboard holds no data of its own (and therefore why a KPI tile is a text worksheet).
2. **Set up** a dashboard with a fixed size (1200 × 800), **nest** horizontal and vertical layout containers, **distribute** contents evenly and **adjust** padding, borders and backgrounds in the Layout tab, using the Item hierarchy to fix stray items.
3. **Decide** when to float an item (filter cards, legends, small overlays) and when to keep it tiled, and **control** a filter card's display mode and *Apply to Worksheets* scope.
4. **Add** Text, Navigation, Blank, Download and other objects, and **write** dynamic sheet titles that insert fields and parameters.
5. **Create and configure** Filter, Highlight and Go to URL actions, **choose** the right trigger (Hover, Select, Menu) and clearing behaviour (Show all values, Leave the filter, Exclude all values), and **use** the *Use as Filter* shortcut.
6. **Add** a Phone device layout and a show/hide button for a filter panel, and **state** three habits that keep a dashboard fast (fewer sheets, fixed size, fewer filter cards).

## Prerequisites

- Modules 01–08 completed, in particular the Sales Overview worksheets from Module 05 (Revenue Trend, Revenue by Category, Store Map, Subcategory Treemap, Category × Year), the **Top N** parameter and Top N Products sheet from Module 06, `Gross Margin` and `Margin %` from Module 05, and `Average Order Value` from Module 07. `lab.md` has a *Rejoining* section that rebuilds the minimum set in about ten minutes.
- Tableau Desktop 2025.x or Tableau Public (differences noted in the lab: the Download object is not available in Public).
- `shared-data/data/L1-core/` on your machine for rejoining.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 slide objects, 42 rendered slides, 5 quizzes; render with `node tools/build_deck.js tableau/level-1/module-09-dashboards/deck.json`) |
| `module-09-dashboards-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 09: four KPI sheets, the Sales Overview and Products dashboards, actions, navigation, show/hide panel and a phone layout; saves `Meridian-L1-M09.twbx` |
| `quiz.md` | 12-question knowledge check with 4 Tableau Desktop Specialist style questions |

No snippets folder: the lab reuses three calculated fields and sets four number formats, all given inline and in the answer key.

## How it fits the Meridian story

Marcus's request is the first "real" deliverable of the course: an interactive **Sales Overview** with a KPI row ($50.6M revenue, 46.0% margin, 108,695 orders, $466 average order value), the monthly trend, revenue by category and the store map, where clicking **Water Sports** filters everything to $19.8M and choosing **Mountain** in the Region dropdown shows $4,652,022.13. A second **Products** dashboard carries Tomás Reyes's Top N products, treemap and category-by-year table, linked to the first with Navigation buttons. Module 10 formats these two dashboards, Module 11 turns them into a story and publishes them, and the Module 12 capstone asks for three dashboards built the same way.

## Certification mapping

Tableau Desktop Specialist domain *Sharing insights* (create a dashboard, add dashboard objects, dashboard actions, device layouts, filter cards and legends on dashboards) and *Understanding Tableau concepts* (worksheet vs dashboard vs story).
