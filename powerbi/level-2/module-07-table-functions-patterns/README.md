# Module 07: DAX VI — table functions, calculation groups and field parameters

**Course:** Power BI · Level 2 · Module 07
**Estimated time:** 60 min lecture + 90 min lab (≈ 2 h 30 min)
**Previous:** Module 06 (DAX V: time intelligence) → `Meridian-L2-M06.pbix`
**Next:** Module 08 (Visual calculations and advanced visuals) opens `Meridian-L2-M07.pbix`

## What this module covers

The last pure-DAX module of Level 2 changes the unit of thought from a number to a table. You learn the table functions that underpin filters, iterators, calculated tables and queries (FILTER, ALL, VALUES, DISTINCT, SUMMARIZE for grouping, SUMMARIZECOLUMNS as the query engine's workhorse, ADDCOLUMNS, SELECTCOLUMNS, GROUPBY with CURRENTGROUP, CROSSJOIN, GENERATE, UNION/INTERSECT/EXCEPT, TOPN, CALCULATETABLE) and how to inspect them in DAX query view. You use them to build small dimension tables in DAX and to filter through a disconnected table with TREATAS (a virtual relationship). Then the productivity features: **calculation groups**, authored natively in Power BI Desktop's Model view, which transform any measure through `SELECTEDMEASURE ()` and carry their own format strings; **field parameters**, which let a reader swap the measure or the dimension on a visual; **what-if parameters** built on GENERATESERIES and SELECTEDVALUE; **dynamic format strings** on measures; and a one-slide awareness mention of **DAX user-defined functions** (preview). The module ends with a decision guide for choosing among techniques that overlap.

## Learning objectives

By the end of this module you can:

1. **Explain** where a table expression can be used in DAX and **evaluate** one in DAX query view to inspect its rows.
2. **Choose** between SUMMARIZE, SUMMARIZECOLUMNS, ADDCOLUMNS, GROUPBY, CROSSJOIN, GENERATE and TOPN for a given shape of table, and **write** the grouping-then-adding pattern correctly.
3. **Apply** a selection from a disconnected table to a measure with TREATAS and **contrast** it with a physical relationship.
4. **Build** a calculation group in Model view with calculation items, dynamic format strings, ordinals and precedence, and **diagnose** the implicit-measure and precedence pitfalls.
5. **Create** field parameters for measures and dimensions and a what-if numeric parameter, and **describe** how each is stored (NAMEOF table; GENERATESERIES + SELECTEDVALUE).
6. **Select** the appropriate technique (calculation group, field parameter, what-if, disconnected table, calculated table, dynamic format string) for a stakeholder request.

## Prerequisites

- Modules 01–06 of Level 2 completed; `Meridian-L2-M06.pbix` saved with: the multi-fact model (Sales, Returns, Targets, Inventory), a marked `Dates` table (`FiscalYear` with 1 October start), the `_Measures` table with `Total Revenue`, `Total Cost`, `Gross Margin`, `Margin %`, `Units Sold`, `Order Count`, `Return Count`, and Lena's time-intelligence pack (`Revenue PY`, `Revenue YoY %`, `Revenue YTD`, `Revenue FYTD`, `Revenue Rolling 12M`).
- Comfortable with CALCULATE and filter modifiers (Module 04), iterators and VAR (Module 05), and the time-intelligence functions (Module 06).
- Power BI Desktop: a 2025 or later monthly release so that calculation group authoring is available in Model view (if *Calculation groups* is missing from the Model explorer, enable it under **File → Options and settings → Options → Preview features**). Python 3 with pandas is optional, for verifying the what-if checkpoint.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 slide objects, 41 rendered; 4 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-07-table-functions-patterns/deck.json` |
| `module-07-table-functions-patterns-slides.pptx` | Rendered deck (the speaker notes are the lecture) |
| `lab.md` | Lab 7: Parts A–E (calculation group, field parameters, what-if, TREATAS, table functions) plus three stretch goals |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/calculation-group.dax` | The six `Time Calculations` items and format string |
| `snippets/field-parameters.dax` | Generated `Measure Selector` / `Dimension Selector` tables, with the Group column |
| `snippets/what-if.dax` | `Discount Scenario`, `Projected Revenue`, `Revenue Delta vs Actual` |
| `snippets/treatas.dax` | `Region Selector` and `Revenue for Selected Regions` |
| `snippets/table-functions.dax` | DAX query view queries and `Top 10 Products` |
| `snippets/stretch.dax` | `Currency` group, GROUPBY and GENERATE examples |
| `snippets/expected_values.py` | Computes every checkpoint number from `sales_all.csv` |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Lena Okafor**, Finance Controller, liked the Module 6 pack but can see where it leads: Marcus wants prior-year and YTD views of units and inventory, Tomás wants them for returns, and every new measure would mean five more variants. She asks for "one switch". The `Time Calculations` calculation group is that switch; applied to `Total Revenue` it reproduces the Module 6 numbers exactly (2025 YoY 12.90 %, 2025 YTD through June $4,921,695.53, rolling 12 months to October 2026 $13,068,366.99), and applied to `Units Sold` it produces the 11.6 % unit growth nobody had written a measure for. **Dana Whitfield**, CEO, wants a page where she chooses what to look at; two field parameters give her a single chart that switches between five measures and four breakdowns. Lena's follow-up, "what would revenue have been at a flat 10 % discount", becomes a what-if slider: $49,135,867.26, which is $1,477,352.70 below actual because Meridian's real average line discount is 7.29 %. **Marcus Oyelaran** gets a region comparison card that follows his selection without filtering the rest of the page, built on a disconnected table and TREATAS. The module closes with **Tomás Reyes**'s Top 10 Products table, produced first as a query and then as a calculated table, with every value checked against `REFERENCE_NUMBERS.md`.
