# Power BI Level 3: Advanced and Enterprise

**Audience:** analysts who completed Level 2 (strong DAX, a secured and deployed model) and now own the platform around it.
**Outcome:** design, build, automate, govern and defend an enterprise Power BI / Fabric solution: composite models and aggregations, a Fabric lakehouse with Direct Lake, incremental refresh, advanced DAX patterns, external tools, paginated reports, REST automation and embedding, governance, Copilot, and an architecture capstone with a practice exam for DP-600.
**Time:** 9 modules × (60–75 min lecture + 90 min lab + 15 min quiz) ≈ 25 hours, plus a 10–12 hour capstone and a 45-minute practice exam.
**Tools:** Power BI Desktop (2026 monthly release); a Microsoft Fabric trial capacity (every lab that needs one has a graded "no capacity / offline" fallback); Tabular Editor 2, DAX Studio, ALM Toolkit, Bravo (all free); Power BI Report Builder; PowerShell with `MicrosoftPowerBIMgmt`; Python 3 (pandas optional); SQL Server Express or LocalDB for Module 1's DirectQuery table.
**Data:** all of `shared-data/data/` (`L1-core/`, `L2-analyst/`, `L3-enterprise/`) and `shared-data/data/database/meridian.db`. Every number quoted in a lab is in `shared-data/REFERENCE_NUMBERS.md` or its appendix (Level 3 sections for Modules 1–6, 9 and 10).

The story continues from Levels 1 and 2: you are now the senior analyst on **Meridian Outfitters'** platform team. Sam Kowalczyk (IT / Data Platform lead) is the stakeholder for most of the level; Dana, Marcus, Priya, Tomás and Lena ask for the analytical pieces, and the capstone asks you to assemble everything into one platform and defend it.

## Syllabus

| # | Module folder | Title | Lecture covers | Lab (stakeholder) → deliverable |
|---|---|---|---|---|
| 01 | [module-01-enterprise-architecture](module-01-enterprise-architecture/) | Enterprise architecture and composite models | Reference architectures; storage modes (Import, DirectQuery, Dual, Direct Lake); composite models and chaining; DirectQuery design rules; user-defined aggregations; large model format; golden dataset, certification, workspace topology | Priya and Sam: Import star + `WebSessions` in DirectQuery (SQL Server or Lakehouse SQL endpoint; Import fallback) with the 11,858-row `WebSessions_Agg`, Dual dimensions, hits/misses proven in DAX Studio; publish to **Meridian Analytics (Dev)**; thin report; composite over the model; an ADR → `Meridian-L3-M01.pbip` |
| 02 | [module-02-fabric-for-bi](module-02-fabric-for-bi/) | Microsoft Fabric for the BI developer | OneLake; Lakehouse vs Warehouse vs Eventhouse; Dataflows Gen2; pipelines; PySpark for BI people; Delta and the SQL analytics endpoint; Direct Lake, framing and fallback; shortcuts; capacity units; medallion; Git integration | Sam: workspace **Meridian Fabric (Dev)**, lakehouse `meridian_lh` with bronze/silver/gold, Dataflow Gen2, notebook, Direct Lake model `Meridian Gold`, daily pipeline; compare framing with an Import refresh → Fabric items + `Meridian-L3-M02.pbip` (live-connected) |
| 03 | [module-03-incremental-refresh-advanced-m](module-03-incremental-refresh-advanced-m/) | Incremental refresh and advanced Power Query | RangeStart/RangeEnd, folding, policy, partitions (Year / YearQn / YearQnMM names), detect data changes, hybrid tables, XMLA partition management, bootstrap; dataflow incremental refresh; custom connectors; recursion, generics, schema drift, `Web.Contents` paging; enhanced refresh and orchestration | Sam: reopen `Meridian-L3-M01.pbip`; `Sales` from `meridian.db` over ODBC (Import) with a folding filter and a 5-year / 1-month policy; partitions over XMLA; bootstrap with TMSL; `fnGetPages`; recursion; dry-run enhanced refresh script → `Meridian-L3-M03.pbip` |
| 04 | [module-04-advanced-dax-patterns](module-04-advanced-dax-patterns/) | DAX VII: advanced patterns | Dynamic segmentation; ABC static vs dynamic; running total without a date; cohort retention; new/returning/lost; basket analysis; period comparison; currency conversion; parent-child hierarchies; events in progress; performance per pattern | Lena, Tomás, Priya, Marcus: cohort matrix (Jan 2024: 164, 9.15% at month 3), ABC 130/96/117, price bands, basket affinity (Expedition Kayak 960: 433 orders), EUR daily vs average rate (€11,309,440.71 vs €11,276,473.83), Org Hierarchy, open orders (peak 353 on 2025-12-07) → `Meridian-L3-M04.pbip` |
| 05 | [module-05-external-tools](module-05-external-tools/) | Tabular Editor, DAX Studio and the external-tools ecosystem | External Tools registration; TE2 vs TE3; TOM, TMDL, C# scripting; Best Practice Analyzer; OLS and calculation groups in TE; ALM Toolkit; DAX Studio timings, plans, VertiPaq, benchmark; Bravo, Measure Killer, semantic-link | Sam: 18 scripted time variants, BPA zero errors, OLS on `Customers[Email]` for **Region Manager**, selective ALM deploy, FILTER-vs-boolean trace, Bravo format; **Part H publishes the shared model as Meridian Enterprise Model and the thin report Meridian Executive** → `Meridian-L3-M05.pbip` + `.vpax` + `Meridian-Executive.pbix` |
| 06 | [module-06-paginated-reports](module-06-paginated-reports/) | Paginated reports | When paginated beats interactive; Report Builder; DAX datasets with `@` parameters; cascading parameters; tablix, groups, totals; VB expressions and conditional formatting; page setup; exports; publishing requirements; subscriptions; the paginated report visual; RLS | Marcus: `Meridian-Store-PnL.rdl` on **Meridian Enterprise Model**, Store × Month parameters, matrix on the `Category[Category]` bridge (Seattle Dec 2025: $19,223 / 98.0%), PDF/Excel export, published as **Meridian Store P&L**, two subscriptions, embedded in **Meridian Executive**, RLS test → `.rdl` + published report (no `.pbip` change) |
| 07 | [module-07-automation-apis](module-07-automation-apis/) | Automation, APIs and embedding | Service principals and tokens; REST endpoints (refresh, enhanced refresh, export to file, admin scan, activity events); PowerShell and Python; Fabric REST and `fab`; Power Automate; six embedding models and the JavaScript SDK; profiles; XMLA/TOM; throttling; hygiene | Sam and Marcus: app registration (or the "if you cannot" path), `list_and_refresh.ps1`, `export_report.py` (West PDF $9,223,765.26; enhanced refresh of `2026Q1`…`2026Q411`), Power Automate flow, secure embed and app-owns-data pages, `admin_scan.py` → `Meridian-L3-M07-scripts/` (no `.pbip` change) |
| 08 | [module-08-governance-adoption](module-08-governance-adoption/) | Governance and adoption | Adoption roadmap; tenant settings; capacity metrics; domains; endorsement, lineage, impact analysis, catalog; activity and scan APIs; workspace, model and report standards; pipelines and approvals; CoE; protection, DLP, residency; cost | Sam: activity findings and lineage map from sample data, endorsement and labels in Dev, two measure descriptions added to `Meridian-L3-M05.pbip` and republished, `Meridian-BI-Standards.md`, pipeline rules and roles table, 25-setting tenant review → `governance/` |
| 09 | [module-09-copilot-ai](module-09-copilot-ai/) | Copilot and AI in Power BI | The AI feature map and its requirements; Prep data for AI (descriptions, synonyms, verified answers, AI instructions); Copilot DAX and the review order; report page generation and critique; narrative visual; AI functions; data agents; limits and governance of AI | Dana and Sam: reopen `Meridian-L3-M05.pbip`; descriptions, synonyms, 5 verified answers; eight Copilot measures reviewed (three planted errors); Returns overview page; narrative visual on **Meridian Executive**; classify 50 complaints in a notebook; a data agent with a test log → `Meridian-L3-M09.pbip` |
| 10 | [module-10-capstone](module-10-capstone/) | Level 3 capstone: Meridian Enterprise Analytics Platform | Brief, rubric, architecture review protocol, presenting an architecture in 15 minutes; 20-question DP-600 / PL-300 practice exam | Sam and Dana: architecture document, lakehouse (or dataflow fallback), certified composite model with incremental refresh, patterns, RLS + OLS, BPA clean, Copilot-prepared; thin report and paginated P&L; automation with dry runs and a nightly schedule; governance pack; runbook; 15-minute presentation → `Meridian-L3-Capstone/` in Git |

Each module folder holds `README.md` (overview, objectives, files, how it fits the story), `deck.json` (the lecture, rendered to `module-XX-<slug>-slides.pptx`), `lab.md`, `quiz.md` and a `snippets/` folder. Module 10 replaces the lab and quiz with `project-brief.md`, `rubric.md`, `solution-walkthrough.md` and `practice-exam.md`.

## Prerequisites and setup

1. **Level 2 complete**, or at least fluent: evaluation contexts and CALCULATE, iterators, time intelligence, calculation groups, performance tuning with DAX Studio, dynamic RLS, PBIP and deployment pipelines. Level 3 does not re-teach them.
2. **The starting file.** Lab 1 opens `Meridian-L2-Capstone.pbip`. If you do not have it, [starter/README.md](starter/README.md) rebuilds the Level 2 end state in about 30 minutes: the Level 1 star, the Level 2 facts (Returns, Targets, Inventory), Employees with its `Path` column, the hidden `Security Region Access` table, the `Category` bridge, the `Time Calculations` calculation group, the core measures and the three Level 2 RLS roles **Region Manager**, **Store Manager** and **Executive**. Save it under that exact name.
3. **Windows and Power BI Desktop** (a 2026 monthly release) with **Power BI Project (.pbip)** saving on. Every model deliverable in this level is a PBIP folder.
4. **Data.** Copy `shared-data/data/` to a short local path (for example `C:\Meridian\data\`) and `shared-data/data/database/meridian.db` next to it; install the 64-bit SQLite ODBC driver (Module 3) and, for Module 1, SQL Server Express/LocalDB or use a Fabric Lakehouse.
5. **Account and capacity.** A work or school account with a **Microsoft Fabric trial** (start it a week before Module 1 from the account manager in the Service; tenant admins sometimes block self-service trials, so ask early). The Level 2 workspaces **Meridian Analytics (Dev)**, **(Test)** and **(Prod)** are reused; create **Meridian Analytics (Dev)** in Module 1 if you do not have it. Module 2 creates **Meridian Fabric (Dev)** on the trial capacity. Students without any capacity complete every lab through its fallback and lose no marks.
6. **Rendering the decks (instructors).** From the repository root, `node tools/build_all.js powerbi/level-3` (Node.js required) renders every `module-XX-<slug>-slides.pptx`; the speaker notes are the full lecture.

## Tools and licences by module

| Module | Needs | Licence / capacity | If you do not have it |
|---|---|---|---|
| 01 | Desktop, DAX Studio, SQL Server Express/LocalDB **or** a Fabric Lakehouse (the built-in ODBC connector is Import-only, so `meridian.db` cannot be the DirectQuery source) | Pro, PPU or trial workspace for Part C | Import fallback from the CSV with a simulated aggregation; offline alternative for Part C |
| 02 | Fabric portal, Desktop | **Fabric trial capacity** | Power Query / Dataflows Gen1 and an Import model, saved as `Meridian-L3-M02.pbip` |
| 03 | Desktop, 64-bit SQLite ODBC driver, on-premises data gateway, Tabular Editor 2, optionally SSMS and DAX Studio, PowerShell | Fabric/Premium/PPU for the XMLA endpoint (Parts B–C, F) | Pro route (refresh history and row counts); Part C read-and-predict; Part F dry run |
| 04 | Desktop; Python 3 with pandas optional (`snippets/expected_values.py`) | none | — |
| 05 | Tabular Editor 2, DAX Studio, ALM Toolkit, Bravo (all free) | XMLA Read Write capacity for Part E; a workspace for Part H | Part E against a second Desktop window; Part H built locally and published later |
| 06 | Power BI Report Builder, Desktop | Pro, PPU or trial workspace for Parts D–F | Parts A–C need read access to the model only; Part D questions answered in writing |
| 07 | PowerShell 7 with `MicrosoftPowerBIMgmt`, Python 3.10+ (`msal`, `requests` for live mode), browser | Entra app registration approved by a Fabric admin; capacity for export and enhanced refresh | Every script has `-WhatIf` / `--dry-run` with expected output in `snippets/samples/` |
| 08 | Python 3.10+ (standard library), Desktop, browser | Dev workspace for Part C | Offline impact analysis on the sample scan |
| 09 | Desktop, Tabular Editor 2, Fabric portal | Fabric trial (F64-equivalent) with the Copilot tenant setting on | `snippets/copilot_outputs.md` review exercise; classic Smart narrative; hand classification |
| 10 | Everything above, Git | Fabric trial for the lakehouse, Direct Lake experiment, pipelines and certification | Dataflow fallback and offline alternatives earn the same points when chosen and justified |

## The file chain and what each module expects

Labs are cumulative, with three deliberate breaks that every "Start from" and "Rejoining" section states. Names matter; later modules, scripts and sample files look for them exactly.

| After module | Model project | Published / other deliverables later modules rely on |
|---|---|---|
| Starter | `Meridian-L2-Capstone.pbip`: star + Returns, Targets, Inventory, Employees (`Path`), `Security Region Access` (hidden), `Category`, `Time Calculations`, roles **Region Manager**, **Store Manager**, **Executive** | — |
| 01 | `Meridian-L3-M01.pbip`: + `WebSessions` (DirectQuery), `WebSessions_Agg` (Import, hidden, registered), `WebDevice`/`WebChannel` (Dual), five web measures | `Meridian-L3-M01-Thin.pbix`, `Meridian-L3-M01-Composite.pbix`, `ADR-001-storage-architecture.md`; workspace **Meridian Analytics (Dev)** |
| 02 | `Meridian-L3-M02.pbip`: a **live connection** to the Direct Lake model `Meridian Gold` (not reopened by any later module) | Workspace **Meridian Fabric (Dev)**, lakehouse `meridian_lh` (bronze/silver/gold), `df_silver_products`, `nb_build_gold`, `pl_daily_gold`; reused in Modules 9 and 10 |
| 03 | `Meridian-L3-M03.pbip` (saved from **M01**): `RangeStart`/`RangeEnd`, `Sales` from `meridian.db` over ODBC (Import) with the 5-year / 1-month policy, `fnGetPages`, `StoreEvents`, `Recursion_Demo` | Published model with partitions `2022`…`2026Q411` (names depend on the refresh date) |
| 04 | `Meridian-L3-M04.pbip`: `Cohort Month`, `Months Since`, `ABC Class`, `ABC A Threshold`, `Price Bands`, `Products Filter`, `ExchangeRates`, `Currency Selector`, Level 1–5 columns, `Org Hierarchy`, `Manager Path`, the pattern measures | — |
| 05 | `Meridian-L3-M05.pbip`: 18 time variants in `Time variants\…`, BPA-clean metadata, OLS `Customers[Email] = none` for Region Manager, formatted DAX | **Meridian Enterprise Model** (Promoted) and the thin report **Meridian Executive** (`Meridian-Executive.pbix`) in **Meridian Analytics (Dev)**; `Meridian-L3-M04` published to **(Test)** as the ALM target; `Meridian-L3-M05.vpax`, `lab05-timings.md` |
| 06 | unchanged | `Meridian-Store-PnL.rdl`, published as **Meridian Store P&L** with two subscriptions; **Store P&L** page in **Meridian Executive** |
| 07 | unchanged | `Meridian-L3-M07-scripts/` (scripts, `config.env` without secrets, dry-run logs, `inventory.json`, `Meridian-West.pdf`); app `Meridian-BI-Automation`; flow `Meridian alert to West PDF` |
| 08 | `Meridian-L3-M05.pbip` with descriptions on `Total Revenue` and `Net Revenue`, republished | `governance/` (findings, lineage map, endorsement log, `Meridian-BI-Standards.md`, pipeline rules, tenant review); report Promoted; label applied or recorded |
| 09 | `Meridian-L3-M09.pbip` (saved from **M05**): descriptions on every visible measure, synonyms, AI schema and instructions, verified answers, reviewed Copilot measures, **Returns overview** page | Notebook with `complaints_classified`; data agent `Meridian Analyst`; **Meridian Executive** with a narrative visual |
| 10 | `Meridian-L3-Capstone/model/Meridian-L3-Capstone.pbip` (from **M09**) | The repository: `docs/`, `reports/` (`Meridian-Exec.pbip`, `Store-PnL.rdl`), `fabric/`, `automation/`, `governance/`, `tests/`, `Self-check.md` |

Conventions that hold across the level: anything that touches Targets groups on the `Category[Category]` bridge, never `Products[Category]`; attainment colour bands are green ≥ 95%, amber 85–95%, red < 85%; incremental-refresh partition names follow Power BI's Year / YearQn / YearQnMM scheme (`2022`, `2026Q1`, `2026Q410`) and depend on the refresh date, so read them from Tabular Editor before you script against them.

## Schedules

### 10-week cadence (one module per week, about 3 hours per week)

| Week | Module | Session plan | Homework |
|---|---|---|---|
| 1 | 01 | Setup check: Fabric trial started, SQL Server or Lakehouse ready (15 min) · lecture (70) · lab Parts A–B | Lab Parts C–D, quiz 1 |
| 2 | 02 | Lecture · lab Parts A–D (capacity) | Lab Parts E–F, quiz 2; keep `Meridian-L3-M01.pbip` for next week |
| 3 | 03 | Lecture · lab Parts A, B, D | Lab Parts C, E, F (dry run), quiz 3 |
| 4 | 04 | Lecture · lab Parts A–D | Lab Parts E–G, quiz 4 |
| 5 | 05 | Lecture · lab Parts A–D (offline) | Lab Parts E–H (publish!), quiz 5; install Report Builder |
| 6 | 06 | Lecture · lab Parts A–C | Lab Parts D–F, quiz 6; request the app registration for Module 7 |
| 7 | 07 | Lecture · lab Parts A–C (dry run in class) | Lab Parts D–F, quiz 7 |
| 8 | 08 | Lecture · lab Parts A, B, D | Lab Parts C, E, F, quiz 8 |
| 9 | 09 | Lecture · lab Parts A–C | Lab Parts D–F, quiz 9; read the capstone brief and rubric |
| 10 | 10 | Launch deck (40 min) · architecture options workshop in pairs (40) · build session | Finish the capstone over two to three weeks; presentations and the practice exam in a follow-up session |

### 5-week cadence (two modules per week, about 6 hours per week; two evenings or one full day)

| Week | Modules | Notes |
|---|---|---|
| 1 | 01 + 02 | The trial capacity, SQL Server (or Lakehouse) and DAX Studio must be ready before the first session; send the setup section two weeks ahead. Module 2 is the longest hands-on Fabric lab; keep Part F as reading |
| 2 | 03 + 04 | Module 3 reopens `Meridian-L3-M01.pbip`, not the Module 2 project; check everyone has it before starting. Module 4 is pure Desktop and can be split A–D / E–G |
| 3 | 05 + 06 | Module 5 Part H must be finished before Module 6 starts: Module 6 reads **Meridian Enterprise Model** and **Meridian Executive** from the Service |
| 4 | 07 + 08 | Both labs run fully in dry-run / sample-data mode; students with an approved app registration run Module 7 live. Module 8 Part C republishes `Meridian-L3-M05.pbip` |
| 5 | 09 + 10 | Module 9, then the capstone launch; the capstone itself is finished as homework over two to three weeks, with the practice exam after submission |

Self-paced learners: budget about 3 hours per module and do them in order. Do not skip Module 5 Part H or Module 8 Part C even if you skip the stretch goals: Modules 6–9 and the capstone depend on the published **Meridian Enterprise Model** and **Meridian Executive**.

## Grading

| Component | Weight | How |
|---|---|---|
| Quizzes (Modules 1–9) | 20% | 12 questions each, answer key in `quiz.md`; 2–4 per quiz are marked **[PL-300]** or **[DP-600]** exam style. Best 8 of 9 count. |
| Labs (Modules 1–9) | 40% | A lab is complete when its checkpoints match the answer key and the deliverable (project folder, `.rdl`, scripts folder or `governance/` folder) opens with the expected objects; the Checkpoint boxes and the answer-key table in each `lab.md` are the marking scheme. Fallback and dry-run routes are graded equally. Stretch goals earn no extra credit. |
| Capstone (Module 10) | 30% | 100-point rubric in `module-10-capstone/rubric.md`: Architecture document 20 · Data platform & model 25 · Security & governance 15 · Automation & lifecycle 15 · Reports 10 · Presentation & runbook 15. Passing 70, distinction 85. A grader checks a repository in 30 minutes with `solution-walkthrough.md` Part 12. |
| Practice exam (Module 10) | 10% | `module-10-capstone/practice-exam.md`: 20 DP-600 / PL-300-style scenario questions, 45 minutes, closed book; 14+ passes, 17+ means you are ready to book DP-600. |

## Certification mapping

Levels 1–2 plus Level 3 Modules 4–6 and 9 cover PL-300 (Power BI Data Analyst) completely; Level 3 is where most of DP-600 (Fabric Analytics Engineer) is exercised. Exam-style quiz questions carry the tag of the exam they imitate.

| Module | PL-300 | DP-600 |
|---|---|---|
| 01 | Model the data: storage modes, aggregations, composite models; Deploy: shared semantic models, Build permission, endorsement | Implement and manage semantic models: choose a storage mode, implement aggregations, large semantic model format, DirectQuery design |
| 02 | Prepare the data: concepts only | Implement an analytics solution (workspaces, capacity, security); Prepare data (lakehouse, Dataflows Gen2, notebooks, pipelines, medallion); Direct Lake and fallback |
| 03 | Prepare the data: incremental refresh, folding, parameters, advanced M | Semantic models: incremental refresh, partitions over XMLA, hybrid tables, enhanced refresh, orchestration |
| 04 | Model the data: calculated tables and columns, DAX patterns, hierarchies, performance of measures | Optimise semantic models: pattern cost awareness |
| 05 | Optimise model performance (DAX Studio); Secure: object-level security | Semantic models: external tools (TE2, DAX Studio, ALM Toolkit), BPA, OLS, semantic link |
| 06 | Visualize and analyze: choosing paginated reports; Deploy: subscriptions, licensing | Secure data: RLS carry-over to paginated reports and subscriptions |
| 07 | Deploy and maintain assets: refresh, REST API concepts, embedding options | Analytics solution: service principals, REST and Fabric APIs, deployment automation, admin scan |
| 08 | Deploy and maintain assets: tenant settings, endorsement, lineage, impact analysis, workspace roles | Plan and manage: governance, admin portal, capacity metrics, domains, protection |
| 09 | Model the data: metadata quality (descriptions, synonyms); Copilot review | Analytics solution: Copilot requirements, AI governance, data agents |
| 10 | Everything above in one build | Everything above; `practice-exam.md` maps each question to its objective |

## The Meridian cast

Keep these names and roles exactly; the capstone grader reads them.

| Person | Role | Asks for in Level 3 |
|---|---|---|
| Dana Whitfield | CEO | Copilot she can trust, agreeing Monday numbers, the capstone presentation (Modules 9, 10) |
| Marcus Oyelaran | VP Retail Operations | the Store P&L, the West PDF on alert, revenue up his management chain (Modules 4, 6, 7) |
| Priya Natarajan | Head of E-commerce | web sessions in the one model, cohorts and open orders, the store-events API (Modules 1, 3, 4) |
| Tomás Reyes | Merchandising Director | ABC classes, price bands, basket companions, the returns page and complaint classification (Modules 4, 9) |
| Lena Okafor | Finance Controller | revenue in euros, fiscal variants, Finance's thin reports (Modules 4, 5, 8) |
| Sam Kowalczyk | IT / Data Platform lead | the architecture, Fabric, refresh, external tools, automation, governance, the platform (Modules 1, 2, 3, 5, 7, 8, 10) |

RLS test users (`security_region_access.csv`): Catherine King (West), Kari Anderson (Mountain), Stacie Ross (Central), Luis Brown (East), Benjamin Garcia (Online), with Marcus and Dana as `All`; Heidi Lee is the Seattle (S001) store manager.

## How to use this course

### Instructors

- **Before the cohort:** render the decks, start a Fabric trial on your own tenant and confirm students can too; install SQL Server Express (or prepare a class Lakehouse) for Module 1; ask your Fabric administrator early for the Module 7 app registration and tenant settings, and for the Copilot setting Module 9 needs. Decide the cadence and send the setup section two weeks ahead.
- **Each session:** the deck's speaker notes are the lecture; `demo` slides are live demonstrations the lab repeats. Hand off with the `lab` slide. Each deck has 4 quiz slides for in-class checks.
- **During labs:** the Checkpoint boxes are your walk-round tool and the Troubleshooting table names the likely cause of a wrong number. Students who lose a file use the lab's Rejoining section; the three chain breaks (Module 3 reopens M01, Module 9 reopens M05) are the places to check at the start of a session.
- **Fallbacks are first-class.** Every capacity- or tenant-dependent part has an offline, dry-run or Pro route with the same checkpoints; grade them equally and say so on day one, or students without a trial disengage.
- **Keeping the chain intact:** the file-chain table above lists what each module expects. If you rename an item, change every later module, `CURRICULUM.md` and this guide; Module 7's scripts and Module 8's samples carry the names `Meridian Analytics (Dev)`, `Meridian Enterprise Model` and `Meridian Executive`.
- **Grading:** quizzes self-mark; labs are checked against the answer-key table; the capstone uses the rubric, the panel scorecard and the 30-minute grading walkthrough. Keep `solution-walkthrough.md` from students until they have submitted.
- **Numbers:** quote only values from `shared-data/REFERENCE_NUMBERS.md` (the Level 3 appendix sections hold the values module authors computed, with the method). If you need a new one, compute it the same way and add it there.

### Self-paced learners

- Read each module's `README.md`, then the deck's speaker notes (`.pptx` Notes view or `deck.json`), then do the lab, then the quiz. The notes are the lecture.
- Do the modules in order and keep every `Meridian-L3-MXX.pbip`; **File → Save as** the new name at the start of each lab so the previous project survives. Keep `Meridian-L3-M01.pbip` (Module 3 needs it) and `Meridian-L3-M05.pbip` (Modules 8 and 9 need it).
- Publish when a lab says so: Module 5 Part H is not optional. Without it, use each later module's Rejoining section, which publishes and renames the items in five minutes.
- Verify every Checkpoint. A missing relationship or a wrong role name surfaces as a confusing error several modules later; the names in the file-chain table are exact.
- If you cannot get a Fabric trial, do every fallback. You lose nothing in the grading, and the capstone's dataflow fallback is a legitimate architecture when its options table assesses Direct Lake honestly.
- Finish with the capstone, record your presentation, fill in `Self-check.md`, then read the walkthrough, sit the practice exam and book DP-600.
