# Module 05: Tabular Editor, DAX Studio and the external-tools ecosystem

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 05 of 10
**Estimated time:** 70 min lecture + 90–100 min lab (two sittings) ≈ 2 h 50 min
**Previous:** Module 04 DAX VII: advanced patterns → `Meridian-L3-M04.pbip`
**Next:** Module 06 Paginated reports (builds on the published **Meridian Enterprise Model** and **Meridian Executive** from lab Part H; the `.pbip` is next opened by Module 09)

## What this module covers

Power BI Desktop hosts a local Analysis Services engine, and every tool in this module is a client of that engine (or of a workspace's XMLA endpoint). You learn how tools register on the **External Tools** ribbon (`.pbitool.json`), then work through the ecosystem: **Tabular Editor 2 vs 3**, the Tabular Object Model as a tree, **TMDL** and model-as-code, **C# scripting** that generates PY / YoY % / YTD variants for selected measures with folders, descriptions and format strings, the **Best Practice Analyzer** with Microsoft's rule set and custom Meridian rules, **calculation groups and object-level security** in Tabular Editor, macros and custom actions, **ALM Toolkit** schema compare and selective deploy (and when it beats deployment pipelines), **DAX Studio** server timings, query plans, VertiPaq Analyzer export, defined measures, file output and the benchmark feature, **Bravo**, **Measure Killer**, and **semantic-link** (`sempy`, `semantic-link-labs`) from Fabric notebooks. It closes with governance: XMLA Read Write, which tool writes are safe for Desktop, and committing tool changes to Git.

## Learning objectives

By the end of this module you can:

1. **Explain** how an external tool registers with Power BI Desktop and what `%server%` / `%database%` resolve to, and **distinguish** Tabular Editor 2 from Tabular Editor 3 by licence and capability.
2. **Write and run** a Tabular Editor C# script that uses `Model`, `Selected` and `Table.AddMeasure` to generate time-variant measures with `FormatString`, `DisplayFolder` and `Description`, and **verify** the results against reference numbers (2025 Total Revenue YoY % = 12.90 %, Units Sold YoY % = 11.64 %).
3. **Load** Microsoft's Best Practice Analyzer rules (or an offline file), **interpret** severities, **fix** findings in bulk and **document** warnings that are deliberately left; **author** a custom rule.
4. **Apply** object-level security to a column for a role in Tabular Editor, **test** it with View as, and **recognise** the resulting TMDL.
5. **Compare** two semantic models in ALM Toolkit and **deploy** a selected subset of objects while retaining the target's partitions and role members; **justify** when to use ALM Toolkit instead of a deployment pipeline.
6. **Read** DAX Studio Server Timings and the physical query plan's Records column to diagnose a FILTER-over-fact measure, **use** `DEFINE MEASURE` to test a rewrite, **export** VertiPaq metrics, and **run** a benchmark; **describe** what `sempy` and `semantic-link-labs` provide from a Fabric notebook.

## Prerequisites

- Level 3 Modules 01–04 (or at least `Meridian-L2-Capstone.pbip` with the `_Measures` table, the `Time Calculations` calculation group and the three RLS roles from Level 2 Module 10).
- Level 2 Module 09 (Performance tuning: VertiPaq, FE vs SE, first contact with DAX Studio) and Module 11 (PBIP, TMDL, Git, deployment pipelines, XMLA endpoint).
- Software, all free: Tabular Editor 2, DAX Studio, ALM Toolkit, Bravo for Power BI. Tabular Editor 3 (paid) may be used instead of TE2.
- Optional: a workspace on Fabric/Premium/PPU capacity with XMLA Read Write for lab Part E (ALM Toolkit against `Meridian-L3-M04` published to **Meridian Analytics (Test)**) and a Fabric capacity for the semantic-link stretch goal. Both have offline fallbacks. Part H publishes to **Meridian Analytics (Dev)**.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 35 spec slides → 39 rendered (4 quizzes). Build: `node tools/build_deck.js powerbi/level-3/module-05-external-tools/deck.json` |
| `module-05-external-tools-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 05, Parts A–H (H publishes the shared model **Meridian Enterprise Model** and the thin report **Meridian Executive**) plus stretch goals, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check; 2 marked [PL-300], 1 marked [DP-600] |
| `snippets/create_time_variants.csx` | Tabular Editor C# script: PY / YoY % / YTD for selected measures (Part B) |
| `snippets/set_descriptions_and_formats.csx` | Bulk fix for format strings, draft descriptions and Summarize By (Part C) |
| `snippets/bpa_rules_meridian.json` | Offline BPA rule file, 8 rules incl. two Meridian-specific ones (Part C) |
| `snippets/ols_customers_email.tmdl` | What the OLS rule looks like in the role's TMDL (Part D, reference) |
| `snippets/dax_studio_queries.dax` | Defined-measure query, FILTER vs boolean pair, verification query (Part F) |
| `snippets/semantic_link_demo.py` | Annotated Fabric notebook cells for `sempy` and `semantic-link-labs` (stretch) |
| `snippets/daxstudio.pbitool.json.example` | Example External Tools registration file (Part A, reference) |

Snippet extensions outside the authoring guide's list: `.csx` (Tabular Editor 2 C# scripts) and `.example` (a registration file students compare with, never copy into the External Tools folder).

## The Meridian story

**Sam Kowalczyk**, IT / Data Platform lead, wants the enterprise model maintained in a repeatable, governed way before it becomes the shared model for paginated reports (Module 6) and automation (Module 7). The lab generates eighteen time-variant measures by script for six KPIs that **Lena Okafor** and **Marcus Oyelaran** report on, makes the model pass a Best Practice Analyzer rule set, removes `Customers[Email]` for regional managers with object-level security, pushes only the new measures to Prod with ALM Toolkit, and documents a DAX Studio timings comparison with a VertiPaq export. Deliverable: `Meridian-L3-M05.pbip` plus `Meridian-L3-M05.vpax`, a short timings file, and the published **Meridian Enterprise Model** with the thin report **Meridian Executive** (`Meridian-Executive.pbix`) in **Meridian Analytics (Dev)**, which Modules 6–9 and the capstone build on.

Reference values used (REFERENCE_NUMBERS.md unless stated): revenue by year and YoY (2025: $11,815,659.61, 12.90 %); target vs actual by year; YTD to 30 June 2025 $4,921,695.53; FY2026 $12,961,664.15; revenue by channel and year; revenue by region; revenue per physical store by region (appendix); column cardinalities (Level 2 Module 9). Computed by the module author with pandas over `sales_all.csv`, `returns.csv` and `targets_monthly.csv`, grouped by calendar year: Units Sold 2024 → 2025 = 44,211 → 49,357 (**11.64 %**); Gross Margin $4,815,626.61 → $5,445,304.14 (**13.08 %**); Order Count 22,860 → 25,485 (**11.48 %**); Return Count by ReturnDate 2,758 → 2,982 (**8.12 %**); Target Revenue $11,456,056 → $12,578,883 (**9.80 %**).

## Certification mapping

PL-300 · *Model the data: optimize model performance* (identify poorly performing measures with Performance Analyzer and DAX Studio; improve performance by choosing optimal data types and summarization) and *Secure and maintain Power BI: configure object-level security*. DP-600 · *Implement and manage semantic models* (use external tools such as Tabular Editor and DAX Studio; implement OLS; optimise with the Best Practice Analyzer; use semantic link in notebooks). Three quiz questions are written in exam style.
