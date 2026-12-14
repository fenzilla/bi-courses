# Module 09: Interactivity

**Course:** Power BI · Level 1 · Module 09 of 12
**Estimated time:** 60 min lecture + 75 min lab (plus ~20 min if rejoining without the Module 8 file)

## Overview

Module 8 gave Marcus a two-page Sales Overview. This module makes it interactive. You learn how visuals react to each other and how to control that per visual, how readers drill along hierarchies, how to put store-level detail one right-click away with a drill-through page, how to show a mini-dashboard on hover with a report page tooltip, how bookmarks capture report state, and how buttons, navigators and synced slicers turn a set of pages into something that feels like an application. The lecture closes with a short tour of the Q&A visual, Focus mode, Spotlight and sorting.

## Learning objectives

By the end of this module you can:

1. **Distinguish** cross-filtering from cross-highlighting and **configure** the interaction (filter, highlight, none) for any source–target pair with Edit interactions.
2. **Apply** the four drill actions (drill up, drill down, go to next level, expand next level) to a hierarchy and **explain** how drill differs from drill-through.
3. **Build** a drill-through page with a drill-through field, Keep all filters and the automatic back button, and **test** it from a data point.
4. **Build** a report page tooltip (page type Tooltip, Allow use as tooltip) and **assign** it to a visual.
5. **Create and update** bookmarks that capture data, display and current-page state, and **wire** them to buttons, including a Reset button that works on any page.
6. **Add** page navigation with a page navigator or buttons, **hide** detail pages, and **sync** a slicer across pages.

## Prerequisites

- Modules 1–8 completed; in particular the `Calendar` hierarchy on Dates (Module 6), the `_Measures` table (Module 7) and the Overview and Products pages (Module 8).
- `Meridian-L1-M08.pbix`. The lab has a rejoining section if you do not have it.
- Power BI Desktop, latest monthly release. No Service account needed.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 35 spec slides / 40 rendered (five quizzes); render with `node tools/build_deck.js powerbi/level-1/module-09-interactivity/deck.json` |
| `lab.md` | Lab 09: Parts A–E plus three stretch goals, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check with answer key; three questions marked [PL-300] |

## How it fits the Meridian story

Marcus Oyelaran (VP Retail Operations) has been using the Sales Overview for a week and comes back with four requests: clicking a category should filter the trend rather than highlight it, right-clicking a city should open that store's own page, hovering a product should tell him more, and he wants a Reset button because he loses track of filters. Tomás Reyes (Merchandising) benefits from the product tooltip. The lab builds exactly these: a **Store detail** drill-through page keyed on `Stores[StoreName]` (tested with Meridian Denver: $781,737.50 revenue, 1,650 orders, all years), a **Product tooltip** page on the Top 10 products bar, **Reset view** and **Water Sports focus** bookmarks, a navigation row, hidden detail pages and a synced Year slicer.

Lab 9 saves `Meridian-L1-M09.pbix`. Module 10 (Report design and storytelling) opens it and expects the Store detail page, the Product tooltip page, the navigation buttons, the Reset bookmark and the synced slicers.

## Deck outline

1. Cross-filtering and interactions (compare, Edit interactions icons, steps, quiz)
2. Drilling into hierarchies (four actions, comparison table, drill vs drill-through, quiz)
3. Drill-through and tooltips (how it works, live demo of the Store detail page, tooltip settings, drill-through vs tooltip, quiz)
4. Bookmarks, buttons and navigation (what a bookmark captures, bookmark workflow, Bookmarks and Selection panes, button types, states and navigator, Sync slicers and hidden pages, quiz)
5. Q&A, Focus mode, Spotlight and sorting (quiz)
6. Lab hand-off, summary, resources, closing

## Certification mapping

PL-300, *Visualize and analyze the data*: configure report interactivity (edit interactions, drill-through, report page tooltips, bookmarks, buttons and navigation, sync slicers) and identify patterns and trends (drill down, Q&A). Quiz questions 4, 6 and 7 are written in exam style.
