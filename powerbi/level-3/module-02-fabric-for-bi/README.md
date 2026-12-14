# Module 02: Microsoft Fabric for the BI developer

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 02 of 10
**Estimated time:** 65 min lecture + 90 min lab (≈ 2¾ hours)
**Previous:** Module 01, Enterprise architecture and composite models (`Meridian-L3-M01.pbip`)
**Next:** Module 03, Incremental refresh and advanced Power Query (reopens `Meridian-L3-M01.pbip`, the Import star; this module's `Meridian-L3-M02.pbip` is a live-connected report)

## Overview

Module 1 drew the lakehouse-centric reference architecture; this module builds it. Students meet Fabric as a stack: OneLake at the bottom (one copy of the data as Delta Parquet), workloads as interchangeable engines over the same files, Power BI on top. They choose between Lakehouse, Warehouse and Eventhouse with a decision table, then move Meridian's data through a medallion pipeline: CSVs landed in a lakehouse (bronze), the Level 1 Module 3 products-cleaning recipe re-run as a Dataflow Gen2 writing `silver_products`, and a PySpark notebook building a V-Ordered gold star schema (`gold_fact_sales` with `LineMargin`, four dimensions, a generated fiscal date table). The payoff is a Direct Lake semantic model: how it transcodes Delta into VertiPaq, what framing is, why V-Order matters, when it falls back to DirectQuery and how to see that in Performance Analyzer, and when Import is still the better choice. The module closes with the operational side Sam cares about: capacity units, smoothing and throttling, Git integration and deployment pipelines for Fabric items, the security layers below the workspace role, and cost basics.

## Learning objectives

By the end of this module the student can:

1. **Describe** Fabric's workloads and OneLake, and **explain** why one Delta Parquet copy can serve Spark, T-SQL, KQL and Power BI.
2. **Choose** between a Lakehouse, a Warehouse and an Eventhouse for a given team and workload, and **state** what the SQL analytics endpoint can and cannot do.
3. **Build** a Dataflow Gen2 with a Lakehouse destination and a data pipeline that orchestrates a dataflow and a notebook on a schedule.
4. **Read and run** a PySpark notebook that reads bronze tables, derives columns, generates a fiscal date dimension and writes V-Ordered Delta tables, and **verify** results through the SQL analytics endpoint (169,502 rows; $50,613,219.96).
5. **Create** a Direct Lake semantic model in the web modeling experience (relationships, measures, date table), **explain** framing and fallback, **observe** fallback with DirectLakeBehavior and Performance Analyzer, and **compare** framing time with an Import refresh.
6. **Explain** capacity units, smoothing and throttling, Fabric security layers (workspace roles, item permissions, OneLake data access roles, SQL endpoint grants, RLS) and OneLake shortcuts, well enough to advise Sam on a production design.

## Prerequisites

- Level 2 complete, in particular Module 11 (PBIP, Git integration and deployment pipelines, publishing shared semantic models) and Level 1 Module 3 (the products_export_raw cleaning recipe reused in Part B).
- Level 3 Module 1 lecture (storage modes decision table; the lab file is not needed).
- A Fabric trial capacity or an F SKU workspace. Every lab part has a fallback using Power Query / Dataflows Gen1 and an Import model, which loses only the Direct Lake comparison.
- Power BI Desktop, current monthly release, with Power BI Project (.pbip) saving enabled.
- No Python or Spark experience assumed; the notebook is provided in full and explained line by line.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 33 spec slides → 37 rendered (4 quizzes). Build: `node tools/build_deck.js powerbi/level-3/module-02-fabric-for-bi/deck.json` |
| `module-02-fabric-for-bi-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 02: Parts A–F (workspace and bronze; Dataflow Gen2 to silver; notebook to gold; Direct Lake model, report and Import comparison; daily pipeline; OneLake shortcut exercise), fallback boxes per part, stretch goals, troubleshooting, answer key |
| `quiz.md` | 12-question knowledge check, 4 marked [DP-600], with answer key |
| `snippets/silver_products.m` | Full Dataflow Gen2 query for `silver_products` (Level 1 Module 3 recipe with explicit types for the Lakehouse destination) |
| `snippets/build_gold.py` | The seven-cell PySpark notebook that builds `gold_fact_sales`, `gold_dim_product`, `gold_dim_store`, `gold_dim_customer`, `gold_dim_date` with V-Order |
| `snippets/verify_gold.sql` | T-SQL checks for the SQL analytics endpoint |
| `snippets/measures.dax` | The six measures for the Direct Lake model plus the stretch `Revenue FYTD` |

## Where it fits in the Meridian story

Sam Kowalczyk wants Meridian's extracts landed once, cleaned once and modeled once, so the analytics team stops maintaining refresh schedules on laptops. The lab produces the workspace **Meridian Fabric (Dev)** and the lakehouse `meridian_lh` with bronze, silver and gold layers, the Direct Lake model `Meridian Gold`, and a daily pipeline. Those items persist: Module 6 publishes paginated reports against the model, Module 7 automates it through the Fabric REST API, Module 9 runs AI functions in a notebook on the same lakehouse, and the Level 3 capstone grows the gold layer into the Meridian Enterprise Analytics Platform. Module 3 returns to Desktop and Import to teach incremental refresh, which matters wherever Direct Lake is not available; its lab reopens `Meridian-L3-M01.pbip`, because this module's `Meridian-L3-M02.pbip` is a live connection with no Power Query of its own.

## Checkpoint numbers used

| Check | Value |
|---|---|
| `bronze_sales` / `gold_fact_sales` rows | 169,502 |
| `silver_products` / `gold_dim_product` rows; categories; non-null UnitCost | 343; 7; 331 |
| `gold_dim_store` / `gold_dim_customer` / `gold_dim_date` rows | 40 / 24,000 / 1,826 (522 weekend days) |
| Revenue / Cost / Margin | $50,613,219.96 / $27,320,441.90 / $23,292,778.06 |
| Orders / Units | 108,695 / 210,224 |
| 2025 revenue; Water Sports × 2025 | $11,815,659.61; $4,634,831.55 |
| FY2026 revenue through `gold_dim_date` (Oct 2025–Sep 2026) | $12,961,664.15 |
| Stretch: revenue after inserting one copy of SO-100001-1 | $50,613,309.20 (169,503 rows) |

## Certification mapping

**DP-600 (Fabric Analytics Engineer):** Implement and manage an analytics solution (workspace settings, capacity, security: workspace roles, item permissions, OneLake data access roles); Prepare data (ingest with dataflows, pipelines and notebooks; create a lakehouse; transform with PySpark and Power Query; implement a medallion/star schema); Implement and manage semantic models (choose Direct Lake vs Import vs DirectQuery, implement Direct Lake and its fallback behaviour, create relationships and measures in the web modeling experience). **PL-300:** storage mode selection and semantic model refresh concepts are touched but the module is primarily DP-600 territory.

## Author notes and uncertainties

- Fabric UI labels move between monthly releases. Where a label was uncertain the lab describes the location (for example, "the model-level Properties pane in the web modeling view" for the Direct Lake behaviour setting, "the mode switch at the top right of the lakehouse explorer" for the SQL analytics endpoint) and gives the XMLA/Tabular Editor route as an alternative.
- Direct Lake guardrail numbers, throttling thresholds and trial duration are deliberately not quoted; the deck points to Microsoft Learn for the current values.
- V-Order is set explicitly in the notebook under both the historical (`spark.sql.parquet.vorder.enabled`) and newer (`spark.sql.parquet.vorder.default`) setting names, because the default has changed across Fabric runtimes.
- OneLake data access roles and the "Direct Lake on OneLake" flavour are flagged in the notes as features whose preview/GA status should be checked in the student's tenant.
- Refresh durations in Part D5 are described qualitatively (seconds vs minutes); they depend on capacity load and cannot be given as fixed checkpoints.
