# Module 04: The grammar of Tableau

**Course:** Tableau · Level 1 · Module 04
**Estimated time:** 60 min lecture + 75 min lab
**Previous:** Module 03, Data preparation in Desktop (`Meridian-L1-M03.twbx`)
**Next:** Module 05, Core chart types (opens `Meridian-L1-M04.twbx`)

## Why this module matters

Modules 01–03 got data into Tableau and cleaned it. From here on, everything you build is a sentence in one small language: a field is a dimension or a measure, a pill is discrete (blue) or continuous (green), a measure is aggregated somehow, and the dimensions in the view fix its level of detail. Every chart in Modules 05–12 is a combination of those few rules. Students who learn the grammar stop guessing with Show Me and start predicting what a drag will do before they do it.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** what VizQL does when you drop a field on a shelf (drag → query → render) and predict the resulting marks.
2. **Classify** any field as a dimension or measure and as discrete or continuous, and **convert** between them when a view needs it.
3. **Choose** the right aggregation (SUM, AVG, MEDIAN, COUNT, COUNTD, MIN, MAX, ATTR) for a question, and **interpret** the `*` that ATTR returns.
4. **State** the level of detail of a view from the pills on its shelves and Marks card, and **change** it deliberately with Detail.
5. **Build** a sorted bar, a side-by-side bar, a date line, a Measure Names/Measure Values table and a scatter without Show Me.
6. **Use** date parts, date values and exact dates correctly, and **switch** between them on a pill.

## Prerequisites

- Modules 01–03 completed, or the *Rejoining* steps in `lab.md`.
- Tableau Desktop 2025.x (or Tableau Public; differences are noted in the lab).
- `shared-data/data/L1-core/` on your machine.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (39 slide objects, 44 rendered slides; render with `node tools/build_deck.js tableau/level-1/module-04-grammar-of-tableau/deck.json`) |
| `module-04-grammar-of-tableau-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 04: ten views, one rule each, saved as `Meridian-L1-M04.twbx` |
| `quiz.md` | 12-question knowledge check with 4 Tableau Desktop Specialist style questions |

## How it fits the Meridian story

Tomás Reyes (Merchandising Director) handed over clean product data in Module 03, and Module 02 had already renamed every field with spaces (`Line Total`, `Order Date`), which is how this module writes them. Now Dana Whitfield, CEO, has asked a simple question ("which categories make the money, and is it the same every year?") and you discover that Tableau can answer it ten different ways depending on how you phrase the view. Lab 04 builds those ten views from the single **Meridian Sales** data source, each one demonstrating one grammatical rule, and checks every number against `shared-data/REFERENCE_NUMBERS.md` (Water Sports = $19,838,886.94; 22,726 distinct customers; 169,502 lines in 108,695 orders).

## Certification mapping

Tableau Desktop Specialist domain *Understanding Tableau concepts* (dimensions vs measures, discrete vs continuous, aggregation, level of detail) and *Exploring and analyzing data* (sorting, Show Me, Measure Names/Values, dates).
