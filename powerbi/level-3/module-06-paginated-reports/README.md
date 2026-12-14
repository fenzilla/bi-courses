# Module 06: Paginated reports

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 06 of 10
**Estimated time:** 60–70 minutes lecture + 90 minutes lab (stretch goals extra)
**Previous:** Module 05 Tabular Editor, DAX Studio and the external-tools ecosystem (`Meridian-L3-M05.pbip`, published to **Meridian Analytics (Dev)** as the shared semantic model **Meridian Enterprise Model** with the thin report **Meridian Executive**) · **Next:** Module 07 Automation, APIs and embedding (scripts the refresh of the model and the export of the executive report; the `.pbip` is untouched until Module 09)

## Why this module exists

Everything so far has been an interactive report: a canvas, slicers, cross-filtering. Marcus Oyelaran, VP Retail Operations, now asks for something an interactive report does badly: a one-page monthly profit and loss statement per store, identical in layout every month, colour-coded, emailed as a PDF to each store manager, with the figures matching the certified model to the cent. That is a paginated report. This module teaches Power BI Report Builder and the RDL report model: DAX datasets with parameters against the published semantic model, the tablix, Visual Basic expressions, page setup for print, export renderers, publishing and licensing, subscriptions with parameter values, the paginated report visual, and how row-level security behaves.

## Learning objectives

After this module you can:

1. **Decide** when a request calls for a paginated report rather than an interactive one (fixed layout, print, long operational lists, true data exports, parameterised scheduled delivery) and **explain** the trade-offs.
2. **Build** datasets in Power BI Report Builder against a published Power BI semantic model using DAX (`EVALUATE SUMMARIZECOLUMNS`) with `@` parameters, and **configure** report parameters with available values, defaults and cascading from other datasets.
3. **Lay out** a matrix with groups and totals, **write** Visual Basic expressions (`Fields!`, `Parameters!`, `Globals!`, `IIF`, `Format`, `Lookup`) for values, conditional formatting, headers and footers, and **compute** totals of ratios correctly.
4. **Configure** page setup for print (size, margins, page breaks per group, repeating headers) and **compare** the output of the PDF, Excel, Word, CSV and other renderers.
5. **Publish** a paginated report, **state** the documented workspace and licence requirements, **create** subscriptions with parameter values, and **embed** the report in an interactive report with the paginated report visual driven by slicer fields.
6. **Explain** how row-level security on the semantic model applies to interactive viewing, the paginated report visual and subscriptions, and **identify** the performance limits of large paginated exports.

## Prerequisites

- Level 3 Modules 01–05; in particular the published **Meridian Enterprise Model** with the `Category` bridge table and the measures Total Revenue, Total Cost, Gross Margin, Target Revenue and Attainment % (all from Level 2 Module 01), and the Level 2 RLS roles for Part F.
- **Power BI Report Builder** (free Windows download; installed in Part A of the lab).
- A Fabric trial, Pro or PPU workspace for Parts D–F (publish, subscribe, embed, RLS test). Parts A–C work with read access to the model only.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 39 rendered slides including 4 quizzes (renders to `module-06-paginated-reports-slides.pptx` with `node tools/build_deck.js powerbi/level-3/module-06-paginated-reports/deck.json`) |
| `module-06-paginated-reports-slides.pptx` | Rendered deck |
| `lab.md` | Lab 06: install Report Builder, datasets and parameters, matrix and expressions, exports, publish and subscribe, paginated report visual, RLS test; two stretch goals (sparklines, one page per store) |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300] |
| `snippets/datasets.dax` | StoreList, MonthList, PnL, Trend12 and PnLMulti DAX queries |
| `snippets/expressions.txt` | Every VB expression used in the lab (values, totals, colours, header, footer, multi-value Join) |
| `snippets/Meridian-Store-PnL.rdl` | A minimal RDL 2016 skeleton: one data source, StoreList and PnL datasets, Store and YearMonth parameters, the P&L matrix with totals and colours, header and footer. Re-point the data source and it runs. Validated as well-formed XML. |

Snippet extensions outside the authoring guide's list: `.rdl` (Report Definition Language, opened in Power BI Report Builder) and `.txt` (VB expressions to paste).

Data used: none loaded directly; all datasets query the published semantic model. Expected values for Seattle (S001), Denver (S013) and Colorado Springs (S015) for December 2025 were computed with pandas over `shared-data/data/L1-core/sales_all.csv` joined to `products.csv` (SUM of LineTotal and LineCost by Category) and `shared-data/data/L2-analyst/targets_monthly.csv` (TargetRevenue for the store, year 2025, month 12); attainment = revenue ÷ target. They are recorded in the appendix of `shared-data/REFERENCE_NUMBERS.md`.

## How it fits the Meridian story

The Store P&L is the first report that leaves the screen: it is printed, emailed and filed. It must therefore read the same certified model as Dana's executive report, which is why every dataset calls model measures and never recomputes margin or attainment. Module 07 picks the report up and automates it: the export-to-file REST API renders it for all 39 stores, and a Power Automate flow emails it after refresh. The Level 3 capstone requires a paginated P&L as a graded item, grouped on the same `Category[Category]` bridge column. Lab deliverable: `Meridian-Store-PnL.rdl`, published as **Meridian Store P&L**, with two subscriptions and an embedded visual in **Meridian Executive**.
