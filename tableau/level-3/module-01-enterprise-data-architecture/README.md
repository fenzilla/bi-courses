# Module 01: Enterprise data architecture

**Course:** Tableau · Level 3 · Module 01
**Estimated time:** 65 min lecture + 90 min lab (Parts A–E) + 15 min quiz
**Previous:** Tableau Level 2 capstone (`Meridian-L2-Capstone.twbx`: the multi-fact Meridian Sales model with Returns, Targets, Inventory and Employees, an RLS data source filter, published to a Tableau Cloud site). Missing it? `tableau/level-3/starter/README.md` rebuilds the Level 2 end state in about 30 minutes.
**Next:** Module 02, Advanced Prep and automation (a Prep lab: it starts from the Level 2 flow `Meridian-L2-M02.tfl`, not from this workbook, and publishes *Meridian Sales (Clean)* and *Meridian Customers (RFM)* beside the certified source). `Meridian-L3-M01.twbx` is next opened by Module 03.

## Why this module matters

Level 2 ended with one analyst, one data source and one site, and it works. Level 3 starts with the question Sam Kowalczyk (IT / Data Platform lead) asks before three more analysts join: how does Meridian run many data sources, for years, without four different revenue numbers, credentials scattered through workbooks, and a row-level security rule that one workbook forgot? This module answers with architecture. You draw a reference architecture for Meridian (source systems → Prep/ELT → published data sources → certified workbooks → consumers) and map it onto the Tableau Cloud object model with the governance that belongs to each layer. You learn to treat a published data source as a product with an owner, curated names, field comments, folders, hidden technical fields, default properties, a certification earned against written criteria, a revision history and a retirement plan. You choose an extract strategy (full vs incremental, aggregated, logical vs physical table storage, extract filters, refresh windows, Bridge pools) and weigh live against extract at scale. You centralize security with a virtual connection and a data policy, and stack the security layers from site to row. And you use Tableau Catalog (lineage, impact analysis, data quality warnings) to make change safe.

## Learning objectives

By the end of this module you will be able to:

1. **Draw** Meridian's reference architecture (source systems → Prep/ELT → published data sources → certified workbooks → consumers), **map** each element to a Tableau Cloud object (site, project, virtual connection, published data source, workbook) and **state** the governance decision that belongs to each layer.
2. **Curate** a published data source as a product: business field names, comments on key fields, topic folders, hidden technical fields, default number formats and aggregations, a description, a certification note written against explicit criteria, and a one-page spec; and **decide** when a model should be published rather than embedded.
3. **Choose and configure** an extract strategy: incremental refresh with a named new-rows column (`Order Date`), full refresh for dimensions, aggregated extracts for executive views, Logical vs Physical Tables storage, extract filters and refresh windows; **explain** when Tableau Bridge pools are needed and **verify** an incremental refresh by row count (169,502 → 169,522) and revenue (+$12,602.67).
4. **Compare** live connections and extracts at scale on freshness, performance, source load, security and Cloud reachability, and **recommend** one per Meridian source.
5. **Build** a virtual connection with centralized credentials and a row-level data policy using an entitlement table, a policy column and the condition `USERNAME() = [Email] AND ([Region] = [Store Region] OR [Region] = "All")`; **test** it with Filter as User against the regional revenue table; and **implement** the same rule as a data source filter when Data Management is not available.
6. **Use** Tableau Catalog to read lineage, run impact analysis before renaming a field, set a data quality warning and observe where it surfaces; **apply** a naming convention, project taxonomy and Dev → Prod → deprecation lifecycle to Meridian's assets.

## Prerequisites

- Tableau Level 2 completed, in particular Module 01 (the multi-fact model), Module 10 (extract tuning: aggregated extracts, 2,214 Store × Month rows) and Module 11 (Tableau Cloud projects, publishing, the entitlement-table RLS filter, certification and lineage basics).
- Tableau Desktop 2025.x (Creator) signed in to a **Tableau Cloud** site where you are a site administrator (your Level 2 trial site). Tableau Public cannot do this lab: no publishing of data sources, no user identity, no virtual connections.
- **Data Management add-on** for virtual connections, data policies, Catalog lineage and data quality warnings. The lab marks every step that needs it and gives a fallback (a data source filter with the same logic; Connected Workbooks instead of lineage).
- A SQL database Tableau Cloud can reach, for the virtual connection: an instructor-provided endpoint, your own PostgreSQL / MySQL / Snowflake trial loaded with `snippets/load_entitlements.py`, or Tableau Bridge with an ODBC/JDBC driver for the SQLite file. Without one, use the fallback.
- Python 3 with pandas (and SQLAlchemy plus a driver if you load a cloud database) for `snippets/load_entitlements.py`.
- `shared-data/data/` on your machine: `L1-core/sales_monthly/`, `L2-analyst/security_region_access.csv`, `database/meridian.db`.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 35 slide objects, 39 rendered slides, 4 quizzes (render with `node tools/build_deck.js tableau/level-3/module-01-enterprise-data-architecture/deck.json`) |
| `module-01-enterprise-data-architecture-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 1: curate and certify `Meridian Sales (Certified)` with an incremental extract (Part A); verify incremental refresh with 20 November 2026 rows (Part B); virtual connection `Meridian DB - Retail` with the `Regional access` data policy, tested as regional managers, with a data source filter fallback (Part C); Catalog lineage, impact analysis, data quality warning (Part D); the product spec (Part E); saves `Meridian-L3-M01.twbx` |
| `quiz.md` | 12-question knowledge check: 2 **[TDA]** and 2 **[Tableau Server/Cloud admin]** exam-style questions, 2 scenarios |
| `snippets/new_rows_2026-11.csv` | 20 order lines (14 orders) dated November 2026 with valid keys; revenue $12,602.67, cost $6,048.24, 33 units. Dropped into `sales_monthly/` as `sales_2026-11.csv` for the incremental refresh test |
| `snippets/policy_condition.txt` | The data policy condition, the fallback data source filter calculation, and the group-based alternative |
| `snippets/field_comments.md` | Comment text for the 15 key fields |
| `snippets/load_entitlements.py` | Adds `security_region_access.csv` to a copy of `meridian.db` as `SecurityRegionAccess`; optionally copies Sales (as the `vw_SalesDetail` view, which carries Region), Stores, Products, Dates and the entitlement table to a SQL database Tableau Cloud can reach |
| `snippets/data-source-spec-template.md` | Template for `data-source-spec.md` (Part E) |

## How it fits the Meridian story

Dana's Monday meeting now runs on the Level 2 capstone workbook, and Marcus has asked for three more store dashboards from three analysts. Sam will not let that happen on embedded copies of the model. In the lab you turn the Level 2 **Meridian Sales** model into **Meridian Sales (Certified)** in `Meridian Analytics/Prod`: curated names, comments on the 15 fields people ask about, six folders (Keys, Dates, Money, Geography, Returns, Targets), hidden technical fields, default formats, an incremental extract identified by `Order Date`, a description and a certification note. You prove the refresh does what the spec says by appending 20 November 2026 orders (169,502 → 169,522 rows, revenue $50,613,219.96 → $50,625,822.63). You then move security up a level: a virtual connection over the Meridian database with a data policy built on `security_region_access.csv`, tested with Filter as User so that Catherine King sees West ($9,223,765.26) and Luis Brown sees East ($8,720,854.58) while Marcus and Dana see everything. Finally you use Catalog to look at lineage, run impact analysis before renaming `Line Total` to `Revenue`, flag the partial November with a data quality warning, and write the one-page product spec Sam asked for. Module 2 builds the Prep/ELT box of the architecture diagram and publishes two more sources into `Prod` beside the certified one; Module 3 reopens this workbook; Module 7 returns to the top layers of the security stack.

## Certification mapping

Tableau Certified Data Analyst domain *Publish and manage content* (publish data sources, certification, data source descriptions and field comments, revision history) and *Connect to and transform data* (extracts: incremental refresh, storage modes, extract filters, aggregation). Tableau Server/Cloud administration objectives: Bridge, virtual connections and data policies, Catalog lineage and data quality warnings, content governance. Two quiz questions are marked **[TDA]** and two **[Tableau Server/Cloud admin]**.
