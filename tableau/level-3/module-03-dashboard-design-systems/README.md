# Module 03: Advanced dashboard design and design systems

**Course:** Tableau · Level 3 · Module 03
**Estimated time:** 60–70 min lecture + 90–95 min lab + 15 min quiz
**Previous:** Module 02, Advanced Prep and automation (flows and scripts; the workbook chain continues from `Meridian-L3-M01.twbx`, the Module 1 workbook on the **Meridian Sales (Certified)** published source)
**Next:** Module 04, Advanced calculations and data scaffolding (drops densified and scaffolded sheets into the templates built here; opens `Meridian-L3-M03.twbx`)

## Why this module matters

Modules 1 and 2 governed the data. This module governs what people see. After two years and six analysts, Meridian's dashboards contradict each other: Water Sports is forest green in one view and amber in another, fonts range from 9 to 14 point, four KPI tile designs exist and nobody has checked whether any of it is readable by a colour-blind or keyboard-only user. Dana Whitfield wants every dashboard recognisably Meridian's and the next one built in an afternoon. The answer is a design system: tokens (a palette family in `Preferences.tps`, a four-step type scale, an 8-px spacing grid), components (worksheets built once in a library workbook), templates (dashboards with parameter-action tabs, a collapsible filter pane, role-based and empty-state zones via dynamic zone visibility) and products (the Sales Overview, and Priya Natarajan's Web Sessions Overview, which the lab builds from the template in under 30 minutes by Replace Data Source). Quality is part of the system: WCAG contrast ratios computed in Python, a performance budget per template and three usability tests.

## Learning objectives

By the end of this module you will be able to:

1. **Define** the four layers of a dashboard design system (tokens, components, templates, products) and **place** a given change at the lowest layer that carries it.
2. **Author** a valid `Preferences.tps` with categorical (`regular`), sequential (`ordered-sequential`) and diverging (`ordered-diverging`) palettes, **validate** it with an XML parser and **assign** palettes at the field level.
3. **Build** a component library workbook (KPI tile with ▲▼, header, trend, ranked bar, highlight table, map, Tokens sheet) on an 8-px grid, and **reuse** components across workbooks with copy/paste and Replace Data Source, re-mapping fields with Replace References.
4. **Implement** four dynamic zone visibility patterns (tabbed dashboard via parameter actions, keyboard-reachable collapsible pane, role-based zone with `ISMEMBEROF()` and a Desktop fallback, empty state with a context-filtered FIXED count) and **state** the three requirements for a visibility field.
5. **Choose** between device layouts, separate dashboards and range sizing for a given audience, and **distinguish** safe from unsafe edits to `.twb` XML.
6. **Compute** WCAG 2.1 contrast ratios from the relative-luminance formula, **audit** a dashboard for text size, alt text, keyboard navigation and View Data, **set** a performance budget per template, and **plan** a 5-second test, task-completion test and heuristic review.

## Prerequisites

- Level 2 complete, in particular Module 7 (set and parameter actions, dynamic zone visibility, show/hide panels) and Module 10 (performance recording). Level 1 Module 10 introduced `Preferences.tps` and the eight-colour Meridian palette reused here.
- Level 3 Module 1 workbook `Meridian-L3-M01.twbx` or the certified published source on your Cloud site; `lab.md` has a *Rejoining* section (about 8 minutes) that rebuilds the minimum from `shared-data/data/L1-core/`.
- Tableau Desktop 2025.x (Creator); a Tableau Cloud site is optional (needed only for the real `ISMEMBEROF` group check and publishing the library to a locked project). Python 3 for the XML validation, the contrast script and the stretch goal.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (34 slide objects, 38 rendered slides, 4 quizzes; render with `node tools/build_deck.js tableau/level-3/module-03-dashboard-design-systems/deck.json`) |
| `module-03-dashboard-design-systems-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 03 in six parts: palette family, component library, Meridian Template with tabs and zones, accessibility pass, template applied to web sessions under 30 minutes, design documentation; saves `Meridian-L3-M03.twbx`, `Meridian-Web-Sessions.twbx`, `design-system.md` |
| `quiz.md` | 12-question knowledge check, 3 marked **[TDA]** |
| `snippets/Preferences.tps` | Three Meridian palettes (categorical 8, sequential green 7, diverging amber–slate 7); valid XML |
| `snippets/calculations.txt` | Every parameter, calculated field and action used in the lab |
| `snippets/contrast_check.py` | WCAG 2.1 contrast ratios for every palette colour against white and black (states the formula) |
| `snippets/swap_palette.py` | Stretch goal: swap a palette on every sheet of a copied `.twb` and embed the palette definitions |
| `snippets/design-system-template.md` | Skeleton for the `design-system.md` deliverable |

## How it fits the Meridian story

Dana's complaint about forty inconsistent dashboards becomes a library workbook and a template. The KPI tile shows 2025 revenue of $11,815,659.61 with ▲ 12.9% over 2024 and, when the year is switched to 2026, $10,757,140.20 with ▼ −9.0% (January–October only). The template's Stores tab ranks Grand Rapids ($823,480.17) first among physical stores; its empty-state zone appears when a user combines Format = Flagship with Region = Online, because the WEB store's format is Online; its analyst zone shows the store × category detail table (grand total $50,613,219.96) only to members of the Meridian Analysts group. The accessibility pass shows that only forest, berry, teal and charcoal (9.90:1) may carry text on white and that moss (2.17:1) must never do so. Priya's Web Sessions Overview is the proof of reuse: six Replace References mappings turn the sales template into a 300,000-session dashboard (6.38% conversion, $4,042,829.24 attributed revenue) in under 30 minutes. The capstone requires design-system template dashboards with dynamic zones built exactly this way.

## Certification mapping

Tableau Certified Data Analyst domain *Create content*: format dashboards and worksheets (custom palettes, fonts, number formats), dashboard objects and layout containers, device layouts, dashboard actions (parameter actions), dynamic zone visibility, and accessibility features. Three quiz questions are marked **[TDA]**.
