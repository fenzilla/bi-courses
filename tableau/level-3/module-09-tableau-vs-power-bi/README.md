# Module 09: Tableau and Power BI, an honest comparison

**Course:** Tableau · Level 3 · Module 09
**Estimated time:** 65 min lecture + 90 min lab (+30 min optional Part B for dual-course students) + 15 min quiz
**Previous:** Module 08, Statistics and advanced analytics with TabPy (`Meridian-L3-M08.twbx`)
**Next:** Module 10, Level 3 capstone: Meridian Enterprise Analytics (opens `Meridian-L3-M09.twbx` and cites the Part D memo in its architecture document)

This module is also referenced from the Power BI course. It is written so that a Power BI student can read every comparison in reverse: each slide, lab part and quiz question names the construct in both tools.

## Why this module matters

You can now build almost anything in Tableau. Dana Whitfield, the CEO, has just been shown a Power BI page by a consultant, the store managers live in Microsoft Teams, and the analytics team swears by Tableau. The question she will ask is not "which is better" but "what translates, what does it cost, and which should Meridian standardise on". This module gives you the vocabulary and the evidence to answer that honestly: the two philosophies (VizQL worksheet-first versus semantic model + DAX model-first) and everything that follows from them in modeling, calculations, visuals, interactivity, governance, licensing shape, ecosystems, performance engines and AI features. It ends with a decision framework, a coexistence pattern built on a governed semantic layer, and a frank account of what a migration really involves.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** the worksheet-first (VizQL) and model-first (semantic model + DAX) philosophies and **predict** from them how each tool handles consistency, exploration and the modeling bottleneck.
2. **Translate** at least fifteen common constructs between the tools with correct syntax in both dialects (row-level calc ↔ calculated column/SUMX, aggregate calc ↔ measure, table calc ↔ visual calculation, LOD ↔ CALCULATE/iterators, parameter ↔ what-if/field parameter, `USERNAME()` filter ↔ RLS role, published data source ↔ shared semantic model, and more).
3. **Rebuild** a Power BI report page in Tableau to matching reference numbers, choosing the right equivalent for a slicer (scoped filter card), drill-through (Menu filter action) and "Edit interactions → None" (FIXED LOD).
4. **Identify** the interactivity each tool cannot reproduce from the other (set actions, parameter actions and data-driven zone visibility versus bookmarks and reset) and **document** the gaps for a stakeholder.
5. **Compare** governance, licensing shape (Creator/Explorer/Viewer versus Free/Pro/PPU/Fabric capacity), ecosystems, performance engines (Hyper versus VertiPaq; live/DirectQuery; extracts/Import; aggregations) and AI features (Pulse/Agent versus Copilot/data agents) without quoting prices that will go stale.
6. **Recommend** a platform strategy for Meridian in a one-page memo with a weighted criteria matrix, a specific call under stated assumptions, the opposite case, and a reversibility plan.

## Prerequisites

- Tableau Level 3 Modules 01–08, in particular Module 01 (published and virtual data sources, data policies), Module 03 (design system), Module 06 (Pulse and Tableau Agent) and Module 07 (governance and administration). Level 2 Modules 03–05 and 07 (LODs, table calcs, sets and parameter actions) supply the Tableau half of the translation table.
- Power BI knowledge is **not** required for Parts A, C and D: the lab explains each Power BI construct as it appears. Part B of the lab requires Power BI Level 1 (Modules 5, 7, 9) and ideally Level 2 (Modules 3–4, 7).
- Tableau Desktop 2025.x or Tableau Public; Power BI Desktop (current monthly release) for Part B only.
- `shared-data/data/L1-core/` for rejoining; `powerbi/level-1/module-12-capstone/solution-walkthrough.md` as the specification of the page you rebuild.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (33 slide objects, 37 rendered slides, 4 quizzes; render with `node tools/build_deck.js tableau/level-3/module-09-tableau-vs-power-bi/deck.json`) |
| `module-09-tableau-vs-power-bi-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 09 in four parts: A rebuild the Power BI Executive summary page in Tableau; B (dual-course students) rebuild the Tableau Drill-into-set behaviour in Power BI and document the gaps; C the 15-construct translation cheat sheet; D the one-page platform recommendation. Saves `Meridian-L3-M09.twbx`, `translation-cheatsheet.md`, `platform-recommendation.md` |
| `quiz.md` | 12-question knowledge check: 2 **[TDA]**, 2 **[PL-300]**, 2 scenarios |
| `snippets/lab-formulas.txt` | Every Tableau calculation and DAX formula in the lab |
| `snippets/translation-cheatsheet.md` | Model answer for Part C (27 constructs, interactivity gaps, vocabulary collisions) |
| `snippets/platform-recommendation.md` | Model answer for Part D: a specific call under stated assumptions, with the opposite case |

## How it fits the Meridian story

Dana wants the same executive page in both tools and a recommendation she can take to the board. In Part A you rebuild the Power BI Level 1 capstone's **Executive summary** (five KPI tiles, trend with YoY, category bar, channel mix, store map, Store Detail drill-through, Year slicer) as a Tableau dashboard from the certified source, hitting the same numbers: $50,613,219.96, 46.02%, 108,695 orders, Water Sports 39.20%, 2025 $11,815,659.61, Grand Rapids $823,480.17. Students who did both courses then rebuild Marcus's Level 2 **Drill-into-set** dashboard in Power BI with a disconnected slicer, `TREATAS`, a field parameter and bookmarks (Water Sports selected revenue $12,044,536.64 for Online + West) and write down what Power BI cannot do (click-to-add sets, parameter actions from marks, data-driven zone visibility) and what Tableau could not (a one-button reset). The cheat sheet and the memo become the platform-strategy section of the Module 10 architecture document. The model memo makes a specific call: given a Microsoft 365 E5 estate, no Salesforce CRM and about 60 viewers, standardise on Power BI for distribution over 24 months while keeping Tableau for the analytics team, governed by a shared semantic layer; it also shows why the opposite call is right if those assumptions change.

## Honesty notes

- No vendor tool converts a `.twb` to a `.pbix` or back; the lab and deck say so and budget for redesign.
- Licensing slides give **shape**, not prices; the Resources slide points to the vendor pages. Edition gating for Pulse, Tableau Agent and Copilot changes often: verify against your tenant.
- Visual calculations in Power BI and dynamic zone visibility in Tableau are described as generally available; Power BI "conditional visibility" of visuals is treated as unavailable until seen in the tenant.

## Certification mapping

Tableau Certified Data Analyst: *Explore and analyze data* (LOD expressions, table calculations, sets and parameters), *Create content* (dashboard actions, dynamic zone visibility), *Connect to and transform data* (published data sources, data source filters). PL-300: *Model the data* (calculated columns, CALCULATE and context transition, RLS), *Visualize and analyze the data* (bookmarks, drill-through, field parameters), *Deploy and maintain assets* (workspaces, apps, endorsement, licensing). Two quiz questions are marked **[TDA]** and two **[PL-300]**.
