# Module 01: The BI landscape and the Power BI ecosystem

**Course:** Power BI · Level 1 · Module 01 of 12
**Previous module:** none (this is the first)
**Next module:** 02 Getting data (opens `Meridian-L1-M01.pbix`)

## What this module covers

The first module gives you the map before the territory. You learn what business intelligence is and why Meridian Outfitters needs it, walk the six-step analytics workflow that structures the whole course, and meet the pieces of Power BI: Desktop, the Service, Mobile and Microsoft Fabric, together with what the Free, Pro, Premium Per User and Fabric capacity licences actually permit. The second half is a guided tour of the Power BI Desktop window, and the lab gets Desktop installed and produces your first two visuals from real Meridian data.

## Learning objectives

By the end of this module you will be able to:

1. **Define** business intelligence and **place** a stakeholder request on the six-step analytics workflow (get, transform, model, calculate, visualize, share).
2. **Distinguish** Power BI Desktop from the Power BI Service and **explain** where Mobile and Microsoft Fabric fit.
3. **Compare** the Free, Pro, Premium Per User and Fabric capacity licences and **predict** whether a given user can view a given report.
4. **Locate** the four views (Report, Table, Model, DAX query), the six ribbon tabs and the Filters, Visualizations and Data panes in Power BI Desktop.
5. **Install** Power BI Desktop, **load** a CSV file with Get data, and **build** a card and a column chart using default summarization and the automatic date hierarchy.
6. **Save** a `.pbix` file with the course naming convention and **verify** it against a reference number.

## Prerequisites

- Comfortable with Excel: adding up a column, making a chart, using worksheet tabs.
- No Power BI experience.
- A 64-bit Windows 10 or Windows 11 machine, or a way to run Windows on a Mac (Windows VM, Parallels, or a cloud Windows desktop; see the lab).
- A local copy of `shared-data/data/L1-core/`.

## Estimated time

| Part | Time |
|---|---|
| Lecture (deck, 36 slides) | 60 min |
| Lab 01 | 60–75 min (plus up to 15 min to install Desktop) |
| Quiz | 15 min |
| **Total** | **≈ 2.5 hours** |

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; renders with `node tools/build_deck.js powerbi/level-1/module-01-landscape/deck.json` |
| `lab.md` | Lab 01: install Desktop, tour the UI, load `sales_all.csv`, build a revenue card and a revenue-by-year chart, save `Meridian-L1-M01.pbix` |
| `quiz.md` | 12-question knowledge check with answer key |

Data used: `shared-data/data/L1-core/sales_all.csv` (169,502 order lines).

## How it fits the Meridian story

You are the new analyst on Meridian Outfitters' analytics team. Dana Whitfield, the CEO, wants one trusted number before anything else: total revenue since 2022 and the trend by year. With a single table and no formulas, you give her **$50,613,219.96** and five yearly columns, saved as `Meridian-L1-M01.pbix`. In Module 02, Sam Kowalczyk (IT) hands over the rest of the raw extracts, and that file becomes the foundation for the whole Level 1 chain, ending in the Module 12 capstone.

## Reference numbers used

| Checkpoint | Value |
|---|---|
| Rows in `sales_all.csv` | 169,502 |
| Total revenue (Sum of LineTotal) | $50,613,219.96 |
| Revenue 2022 / 2023 / 2024 / 2025 / 2026 (Jan–Oct) | $8,207,620.96 / $9,366,952.25 / $10,465,846.94 / $11,815,659.61 / $10,757,140.20 |
| Stretch: units, distinct orders | 210,224; 108,695 |
