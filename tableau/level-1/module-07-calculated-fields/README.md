# Module 07: Calculated fields I

**Course:** Tableau · Level 1 · Module 07
**Estimated time:** 60 min lecture + 75 min lab
**Previous:** Module 06 (`Meridian-L1-M06.twbx`: filters, sorting and parameters; the workbook already contains the calcs Gross Margin, Margin % and Selected Measure)
**Next:** Module 08 Table calculations (opens `Meridian-L1-M07.twbx` and expects every calculation from this module in a Data pane folder called **Calculations**)

## Learning objectives

By the end of this module you will be able to:

1. **Create and edit** a calculated field in the calculation editor, using autocomplete, the function reference pane, drag-and-drop of fields and `//` comments, and read the status line to confirm the calculation is valid.
2. **Classify** a calculation as row-level, aggregate or table calculation, and **explain** why Tableau raises "Cannot mix aggregate and non-aggregate arguments" and how to fix it with aggregation or `ATTR`.
3. **Write** calculations with the core number, string, date, logical and type-conversion functions (ROUND, ZN, SPLIT, CONTAINS, REPLACE, DATEDIFF, DATETRUNC, DATEPART, DATEADD, IF/ELSEIF, CASE/WHEN, IIF, ISNULL, IFNULL, STR, INT, DATE).
4. **Distinguish** `SUM([A]) / SUM([B])` from `SUM([A] / [B])` and **compute** Meridian's Margin % (46.02%) and Average Order Value ($465.64) correctly as ratios of aggregates.
5. **Verify** each calculation against a known total using a checkpoint worksheet.
6. **Organize** a workbook with ad-hoc calculations, default number formats on calculated fields, and Data pane folders.

## Prerequisites

- Modules 01–06 of this course, in particular Module 04 (dimensions vs measures, aggregation, level of detail of a view) and Module 06 (the `Selected Measure` CASE calc driven by a parameter).
- `Meridian-L1-M06.twbx`, or the four files listed under *Rejoining* in `lab.md`.
- Tableau Desktop 2025.x or Tableau Public. Everything in this module works identically in both.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 39 slides (43 rendered; 4 quizzes). Build with `node tools/build_deck.js tableau/level-1/module-07-calculated-fields/deck.json` |
| `module-07-calculated-fields-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 07: Lena's finance calculations (four parts, 75 min, 8 checkpoints) |
| `quiz.md` | 12-question knowledge check, 4 marked **[TDS]** |
| `snippets/calculations.txt` | Every calculated field from the lab and stretch goals, ready to paste |

## Deck outline

1. **The calculation editor**: what a calculated field is; three ways to open the editor; anatomy (name box, formula area, status line, function reference, drag-and-drop); a first calc with `//` comments; the three kinds of calculation plus an LOD teaser; demo: Order Lead Time by channel.
2. **Row-level vs aggregate**: the compare table; the "Cannot mix" error and its two fixes; `SUM/SUM` vs `AVG(ratio)` with Margin % (46.02% vs 44.61%); reading pills.
3. **Function families**: number (ROUND, ABS, ZN, DIV, INT); string (LEFT, RIGHT, MID, LEN, SPLIT, CONTAINS, STARTSWITH, UPPER, LOWER, TRIM, REPLACE, FIND, `+`); date (DATEDIFF, DATETRUNC, DATEPART, DATENAME, DATEADD, TODAY, NOW, MAKEDATE, DATE) with a DATETRUNC/DATEPART/DATENAME comparison; logical (IF/ELSEIF/ELSE/END, CASE/WHEN, IIF, ISNULL, IFNULL, ZN, AND/OR/NOT, IN) with an IF-vs-CASE decision table; type conversion (STR, INT, FLOAT, DATE, DATETIME, DATEPARSE); demo: Season and Price Band.
4. **Working efficiently**: ad-hoc calculations by double-clicking a shelf; default number format on calcs; folders and Group by Folder; performance notes (170k rows are trivial; extracts materialize row-level calcs).

## How it fits the Meridian story

Lena Okafor, Finance Controller, is tired of rebuilding the same derived numbers every month-end. In the lab you give her a reusable set of fields: shipping lead time (WEB averages 2.29 days, stores 0), discount flags and the dollars discounted ($3,982,066.65 as the row-level SUM of Quantity × Unit Price × Discount), price bands, meteorological seasons (Summer carries $19.1M of the $50.6M), customer age at order (average 46.11), Average Order Value ($465.64) and an October-start fiscal-year label (FY2026 = $12,961,664.15). You also deliberately trigger and fix the "Cannot mix" error, so that when Module 08 turns `Share of Revenue` into a real percent-of-total table calculation you already know why the naive version failed. Module 12's capstone requires at least 12 calculated fields; after this module you have 14.

## Checkpoint sources

Values quoted in the lab come from `shared-data/REFERENCE_NUMBERS.md` where available (revenue, margin, AOV, FY2026, WEB ship lag). The remaining checkpoints (discount amount, price-band counts, season revenue, age statistics, stretch goals) were computed with pandas over `sales_all.csv` joined to `customers.csv`, `products.csv` and `stores.csv`, using the same rules as the Tableau formulas (year-boundary difference for age, Sunday = 1 for weekday). The method is stated next to each checkpoint.
