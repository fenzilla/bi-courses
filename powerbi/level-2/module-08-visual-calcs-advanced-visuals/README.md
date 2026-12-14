# Module 08: Visual calculations and advanced visuals

**Course:** Power BI · Level 2 (Analyst) · Module 8 of 12
**Estimated time:** 65 min lecture + 85 min lab (Parts A–E; stretch goals optional)

## Where this fits in the Meridian story

Marcus Oyelaran, VP Retail Operations, has the model you built across Modules 1–7 (Sales, Returns, Targets, Inventory, Employees, the "Time Calculations" calculation group and two field parameters). He now wants an **Analytics page** that explains *why* the numbers move rather than just reporting them: which months drive the year, where online revenue comes from, which products get returned, where the monthly line behaves unexpectedly, and what the next six months may look like. This module gives you two toolkits for that request: **visual calculations** (DAX evaluated on the visual's own result) and Power BI's **AI and advanced visuals**, finished with formatting that is driven by measures.

Module 9 opens the file you save here (`Meridian-L2-M08.pbix`) and tunes its performance.

## Learning objectives

After this module you can:

1. **Explain** how a visual calculation differs from a measure (evaluated on the visual matrix, scoped to one visual, not reusable) and **decide** which to use for a given request.
2. **Write** visual calculations with RUNNINGSUM, MOVINGAVERAGE, PREVIOUS, RANK, COLLAPSE and LOOKUP, including a reset at a hierarchy level, and **verify** them against reference numbers.
3. **Configure** the decomposition tree, key influencers, smart narrative, anomaly detection, forecasting and Q&A visuals, and **state** the data requirements of each.
4. **Build** a clustered scatter chart with a play axis, a small-multiples line chart, and the new card visual with reference labels.
5. **Apply** conditional formatting (icons, colours, data bars, web URLs) driven by rules or measures through the fx dialog, and **bind** titles and subtitles to text measures.
6. **Evaluate** a custom visual from AppSource (certified vs uncertified, organizational visuals) against governance requirements.

## Prerequisites

- Level 1 complete; Level 2 Modules 1–7 (especially Module 4 for % of total / ranking patterns and Module 6 for Revenue PY and YoY %).
- `Meridian-L2-M07.pbix`, or the rejoin instructions in `lab.md`.
- Power BI Desktop, a 2025 or later monthly release (visual calculations and Card (new) are generally available; the new slicer may need enabling under **File → Options → Preview features**).

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck (39 rendered slides, 4 quizzes). Build: `node tools/build_deck.js powerbi/level-2/module-08-visual-calcs-advanced-visuals/deck.json` |
| `module-08-visual-calcs-advanced-visuals-slides.pptx` | Rendered deck (the speaker notes are the lecture) |
| `lab.md` | Lab 8: Marcus's Analytics page (Parts A–E + stretch) → `Meridian-L2-M08.pbix` |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/visual-calculations.dax` | Part A visual calculations |
| `snippets/returned-flag.dax` | Part C `Sales[Was Returned]` and `Sales[Discount Band]` columns |
| `snippets/dynamic-titles.dax` | Title, subtitle and colour measures |
| `snippets/rejoin-measures.dax` | Measures assumed from earlier modules (`Units Sold`, `Target Revenue`, `Attainment %`, `Revenue PY`, `Revenue YoY %`, …) |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## Reference values used in this module

Computed from `shared-data/data` with the method stated in the lab (pandas, SUM of `LineTotal`):

- Grand running total: **$50,613,219.96**; 2025 running total: **$11,815,659.61**
- July 2025: rank 1 in 2025, 13.46 % of the year, MoM +18.49 %
- Decomposition path by High value: Online $21,886,208.83 → meridianoutfitters.com → Water Sports $8,479,866.43 → Meridian brand $2,588,861.44
- Return rate: 7.63 % overall; Footwear 15.49 %, Apparel 13.65 %
- 2025 attainment icons by store: 0 green, 35 amber, 5 red

## PL-300 mapping

Visualize and analyze the data: create and format visuals (conditional formatting, small multiples, card, slicer), use AI visuals (decomposition tree, key influencers, Q&A, smart narrative), apply advanced analytics (anomaly detection, forecasting, clustering), use visual calculations; Enhance reports for usability (Q&A configuration, synonyms).
