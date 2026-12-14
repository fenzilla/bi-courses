# Module 01: Enterprise architecture and composite models

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 01 of 10
**Estimated time:** 60–70 min lecture + 90 min lab (Parts A–B ≈ 60 min need Desktop, DAX Studio and a DirectQuery-capable database; Part C ≈ 20 min needs a workspace, with an offline alternative; Part D ≈ 10 min is writing)

## Learning objectives

By the end of this module you will be able to:

1. **Draw and explain** the three Power BI reference architectures (file-based with dataflows and a shared semantic model, lakehouse-centric with Direct Lake, hybrid) and **choose** one for a stated set of constraints.
2. **Select** a storage mode (Import, DirectQuery, Dual, Direct Lake) per table using the decision table of freshness, size, DAX limits, performance and cost, and **predict** the composite-model warning and limited relationships that follow.
3. **Build** a composite model that combines an Import star with a DirectQuery fact, applying the DirectQuery design rules (pushdown, integer keys, few visuals, query reduction, assume referential integrity only when true).
4. **Configure** a user-defined aggregation (aggregation table in Import, Dual dimensions, Manage aggregations mapping) and **verify** hits and misses with DAX Studio server timings.
5. **Publish** a shared semantic model, **create** a thin report and a DirectQuery-to-semantic-model composite, and **state** the chaining limits and security implications.
6. **Write** a one-page architecture decision record that justifies Import plus aggregations for Meridian, and **describe** workspace topology, naming, certification and ownership rules for an enterprise tenant.

## Prerequisites

- Level 2 complete, in particular: storage modes preview and aggregations concept (L2 Module 9), DAX Studio server timings (L2 Module 9), RLS (L2 Module 10), PBIP, thin reports and endorsement (L2 Module 11).
- `Meridian-L2-Capstone.pbip`, or 30 minutes with `powerbi/level-3/starter/README.md`.
- Power BI Desktop (2026 monthly release), DAX Studio (free); a Pro, PPU or Fabric-trial workspace named **Meridian Analytics (Dev)** for Part C. For the lab's DirectQuery table: SQL Server Express/LocalDB/Developer (free) or an Azure SQL Database, **or** a Fabric trial Lakehouse. The built-in ODBC connector is Import-only, so `meridian.db` cannot be the DirectQuery source; the lab explains the paths and gives an Import fallback.
- For lab Part C: a Pro, PPU or Fabric-trial workspace with the tenant setting *Allow DirectQuery connections to Power BI semantic models* on.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 38 spec slides → 42 rendered (4 quizzes). Build: `node tools/build_deck.js powerbi/level-3/module-01-enterprise-architecture/deck.json` |
| `module-01-enterprise-architecture-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 01: Parts A–D, stretch goals, troubleshooting, answer key |
| `quiz.md` | 12-question knowledge check, 2 marked [PL-300] and 2 marked [DP-600] |
| `snippets/web_sessions_sqlserver.sql` | Loads `web_sessions.csv` into SQL Server as `dbo.WebSessions` with `SessionDate`/`SessionHour` computed columns (Part A, Path 1) |
| `snippets/web_sessions_directquery.m` | The DirectQuery query (SQL Server and Lakehouse variants) |
| `snippets/web_sessions_fallback_import.m` | Import fallback from the CSV, with True/False → 1/0 and the two derived columns |
| `snippets/web_sessions_agg.m` | The `WebSessions_Agg` Group By (11,858 rows) |
| `snippets/dim_device_channel.m` | `WebDevice` and `WebChannel` Dual dimensions |
| `snippets/web_measures.dax` | Web measures (detail-table based) and Part C plan measures |
| `snippets/dax_studio_queries.dax` | Hit / miss / Dates-hit queries with expected values |
| `snippets/web_plans_2027.csv` | Five-row 2027 regional plan for the Part C local table |
| `snippets/adr_template.md` | Architecture decision record template for Part D |

Snippet extensions outside the authoring guide's list: `.md` (the ADR template) and `.csv` (the five-row plan table); both are copied, not run.

## How it fits the Meridian story

Priya Natarajan (E-commerce) wants the 300,000-row web-sessions table in the one model everyone trusts, without a two-hour refresh; Sam Kowalczyk (IT) insists it stays a single governed, certified model rather than a second copy of Sales. The student, now a senior analyst on the platform team, keeps the Level 2 star in Import, adds `WebSessions` in DirectQuery, and builds an 11,858-row aggregation table so that sessions by day, device and channel (Mobile 174,078 · Desktop 105,078 · Tablet 20,844; conversion 6.38%; attributed revenue $4,042,829.24) come from memory while SessionID-level questions fall through to the database. A thin report and a DirectQuery-to-semantic-model composite with a local 2027 plan table show how the rest of Meridian will consume the model, and a one-page ADR records why Import + aggregations beats all-Import, all-DirectQuery and (for now) Direct Lake. Module 2 lands the same data in a Fabric Lakehouse and rebuilds the model on Direct Lake (from the CSVs, not from this project), so the student can compare the two architectures first-hand; Module 3 then reopens `Meridian-L3-M01.pbip` to add incremental refresh to the Import star.

## Deliverable

`Meridian-L3-M01.pbip` (folder with `.Report/` and `.SemanticModel/`): the composite model with `WebSessions` (DirectQuery), `WebSessions_Agg` (Import, hidden, registered aggregation), `WebDevice` and `WebChannel` (Dual), five web measures; plus `Meridian-L3-M01-Thin.pbix`, `Meridian-L3-M01-Composite.pbix` and `ADR-001-storage-architecture.md`.

## Notes on product UI

Storage modes, Manage aggregations and the composite-model security prompt have been stable in Desktop for years. "DirectQuery for Power BI semantic models and Analysis Services" (the *Make changes to this model* button) is generally available but gated by a tenant setting. Direct Lake is covered conceptually here and hands-on in Module 2; its details (framing, fallback) change with Fabric releases, so the deck states behaviour at the level of principle. Large semantic model storage format requires capacity (Fabric trial is enough). DAX Studio labels for aggregation rewrite events have varied slightly between versions; the lab describes what to look for (`matchFound` / `attemptFailed`) rather than a button name.
