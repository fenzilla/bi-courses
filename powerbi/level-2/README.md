# Power BI Level 2: Analyst (Modeler and DAX) — PL-300 readiness

**Audience:** completed Level 1 (or equivalent: can load, clean, model and visualise a star schema and write SUM / COUNTROWS / DIVIDE measures).
**Outcome:** build a multi-fact semantic model, write production DAX (evaluation context, CALCULATE, iterators, time intelligence, calculation groups), analyse with visual calculations and AI visuals, tune, secure and deploy it, then prove it in a graded capstone and sit the PL-300 with confidence.
**Time:** 12 modules × (60–70 min lecture + 85–90 min lab + 15 min quiz) ≈ 32 hours, plus a 6–8 hour capstone and a 60-minute practice exam.
**Tools:** Power BI Desktop (free, current monthly release, Windows only); a Microsoft Fabric trial, Pro or PPU workspace for Modules 10–12 (offline alternatives are provided and graded equally); DAX Studio (free, optional, Module 9); Tabular Editor 2 (free, optional, Modules 10–11); Git for Windows (Module 11); Python 3 with pandas (optional, to recompute checkpoints).
**Data:** `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/`. Every number in every lab is in `shared-data/REFERENCE_NUMBERS.md` (its last section collects the extra values Level 2 authors computed).

The level continues the Level 1 story: you are the analyst on the team at **Meridian Outfitters**, and the Level 1 model you built for Dana now has to carry returns, targets, inventory and the store organisation, be secured for five regional managers, run fast, and live in source control. Each lab is a request from a named stakeholder, and each lab opens the file the previous lab saved.

## Syllabus

| # | Module folder | Title | Lecture covers | Lab (stakeholder) → deliverable |
|---|---|---|---|---|
| 01 | [module-01-modeling-advanced](module-01-modeling-advanced/) | Modeling II: multiple facts and tricky relationships | Multi-fact stars and conformed dimensions; grain; bridge tables vs native many-to-many; bidirectional risks; snowflake, degenerate, junk, role-playing dimensions; SCD; surrogate keys; the blank row; PATH preview | Marcus (Retail Ops) adds returns, targets, stock and the org chart. `Returns`, `Targets`, `Category` (DISTINCT), `Employees` (+ `Path`, `Level`), `Inventory`; Return Count 12,937, Attainment % 2025 = 93.93%, naive stock 9,892,629 → `Meridian-L2-M01.pbix` |
| 02 | [module-02-power-query-advanced](module-02-power-query-advanced/) | Power Query advanced: M, functions, folding, dataflows | let/in, lists, records, tables; custom functions and documentation; try/otherwise, cell vs step errors; query folding, indicators, View Native Query; Query Diagnostics; incremental refresh prerequisites; dataflows; privacy levels; Table.Buffer | Sam (IT) wants one cleaning function. `fnCleanText`, `fnParseDate`, `fnNormalizeSales`; the legacy file survives the folder combine (173,095 → 169,502); `RangeStart`/`RangeEnd` with a half-open filter → `Meridian-L2-M02.pbix` |
| 03 | [module-03-evaluation-context](module-03-evaluation-context/) | DAX II: evaluation context | Row context vs filter context; why SUM in a calculated column returns the grand total; RELATED / RELATEDTABLE; context transition; the hidden CALCULATE in measures; EARLIER vs VAR; DAX query view | Tomás (Merchandising) wants lifetime product revenue and first-order dates. Predict-then-build columns; the four-measure context inspector (Camping × 2025 = 5,277 lines); AVERAGEX traps ($147,560.41) → `Meridian-L2-M03.pbix` |
| 04 | [module-04-calculate](module-04-calculate/) | DAX III: CALCULATE and filter modifiers | The four steps of CALCULATE; boolean vs table filters; ALL, ALLEXCEPT, ALLSELECTED, REMOVEFILTERS, VALUES, KEEPFILTERS; % of total patterns; USERELATIONSHIP; CROSSFILTER; RANKX; TOPN; common mistakes | Marcus wants shares and ranks that survive slicers. `% of Total Revenue` (Water Sports 39.20%), `Online Share %`, `Revenue by Ship Date`, `Category Rank`, `Top 10 Products Revenue` $6,881,731.20, `Attainment % (Stores only)` 85.51% → `Meridian-L2-M04.pbix` |
| 05 | [module-05-iterators-variables](module-05-iterators-variables/) | DAX IV: iterators and variables | SUMX / AVERAGEX / MEDIANX / MAXX / CONCATENATEX; context transition inside iterators; VAR/RETURN and scoping; weighted averages; replacing calculated columns; DIVIDE, COALESCE; DAX formatting | Lena (Finance) and Priya (E-commerce) want discounts and an order profile. `Discount Amount` $3,982,066.65, `Average Order Value (X)` $465.64, `Median Order Value` $294.98, `Orders over $1,000` 12,367; the VAR-outside-CALCULATE bug → `Meridian-L2-M05.pbix` |
| 06 | [module-06-time-intelligence](module-06-time-intelligence/) | DAX V: time intelligence | Date table requirements; shifting (DATEADD, SAMEPERIODLASTYEAR, PARALLELPERIOD); accumulating (DATESYTD, TOTALYTD with "9/30"); DATESINPERIOD rolling 12; partial periods; semi-additive measures (LASTNONBLANK, LASTNONBLANKVALUE); averages over months | Lena wants one agreed set of time comparisons. `Revenue PY`, `Revenue YoY %`, `Revenue YTD` ($4,921,695.53 at Jun 2025), `Revenue FYTD` ($12,961,664.15), `Revenue Rolling 12M` ($13,068,366.99), `Revenue PY (to date)` (2026 is +13.18%, not −8.96%), `Units On Hand` 134,219 → `Meridian-L2-M06.pbix` |
| 07 | [module-07-table-functions-patterns](module-07-table-functions-patterns/) | DAX VI: table functions, calculation groups, field parameters | SUMMARIZE, SUMMARIZECOLUMNS, ADDCOLUMNS, GROUPBY, CROSSJOIN, GENERATE, TOPN; calculated tables; TREATAS; calculation groups in Model view; field parameters; what-if parameters; dynamic format strings; DAX UDFs (preview) | Lena wants "one switch", Dana wants to choose. `Time Calculations` group (six items), `Measure Selector` / `Dimension Selector`, `Discount Scenario` → `Projected Revenue` $49,135,867.26 at 10%, `Region Selector` with TREATAS → `Meridian-L2-M07.pbix` |
| 08 | [module-08-visual-calcs-advanced-visuals](module-08-visual-calcs-advanced-visuals/) | Visual calculations and advanced visuals | RUNNINGSUM, MOVINGAVERAGE, PREVIOUS, RANK, COLLAPSE; decomposition tree; key influencers; smart narrative; anomaly detection; forecasting; clustering and play axis; small multiples; Card (new); conditional formatting with fx; dynamic titles; custom visuals | Marcus wants an **Analytics** page that explains the numbers. `Sales[Was Returned]` via LOOKUPVALUE; key influencers (Footwear, Apparel ≈ 2×); 6-month forecast; attainment icons (0 green, 35 amber, 5 red in 2025) → `Meridian-L2-M08.pbix` |
| 09 | [module-09-performance](module-09-performance/) | Performance tuning | The three clocks; VertiPaq storage and cardinality; Performance Analyzer; DAX Studio Server Timings and VertiPaq Analyzer; FE vs SE; CallbackDataID; six anti-patterns; report hygiene; Optimize ribbon; aggregations preview | Marcus says the page "takes forever". Six slow-but-correct measures replaced by fast twins with identical numbers; the model shrunk; an Apply all slicers button → `Meridian-L2-M09.pbix` |
| 10 | [module-10-security](module-10-security/) | Security | The six security layers; static and dynamic RLS with USERPRINCIPALNAME; hierarchy RLS with PATHCONTAINS; the direction problem; View as; workspace roles bypass RLS; OLS and masking; sensitivity labels; RLS performance and audit | Sam wants the model locked down. Hidden `Security Region Access` table; roles `Region Manager` (dynamic, "All" handled), `Store Manager` (Heidi Lee = $772,687.47), `Executive`; published and tested → `Meridian-L2-M10.pbix` |
| 11 | [module-11-deployment-lifecycle](module-11-deployment-lifecycle/) | Deployment and lifecycle management | PBIP and TMDL; Git for BI developers; Fabric workspace Git integration; deployment pipelines and rules; shared models and thin reports; endorsement; lineage and impact analysis; refresh monitoring; the XMLA endpoint (capacity only, read-only by default) | Sam wants source control and a Dev → Test → Prod path. PBIP in Git, `Net Revenue` $47,785,084.45 on a feature branch, pipeline with a `DataFolder` rule, thin report, certification, lineage → `Meridian-L2-M11.pbip` |
| 12 | [module-12-capstone](module-12-capstone/) | Level 2 capstone: Meridian Executive Analytics | Brief, rubric, build order, performance budget, pitfalls, presenting; the PL-300 exam, domain mapping and a study plan | Dana wants the Monday pack. Five secured pages on the full model, ≥25 verified measures, calculation group, visual calcs, dynamic RLS with an eight-user test matrix, performance budget, PBIP in Git with a Dev → Test pipeline, six-finding memo, model document → `Meridian-L2-Capstone.pbip`; then `practice-exam.md` (30 questions) |

Each module folder holds `README.md` (overview, objectives, file list), `deck.json` (the lecture, rendered to `module-XX-<slug>-slides.pptx`), `lab.md`, `quiz.md` and a `snippets/` folder with the DAX, M and scripts to copy. Module 12 replaces the lab and quiz with `project-brief.md`, `rubric.md`, `solution-walkthrough.md` and `practice-exam.md`. [`CURRICULUM.md`](CURRICULUM.md) is the one-page planning version of this table.

## Prerequisites and setup

1. **Level 1 complete**, or the equivalent skills. The file chain starts from `Meridian-L1-Capstone.pbix`.
2. **No Level 1 file?** Follow [`starter/README.md`](starter/README.md): about 20 minutes to rebuild the five-table star, the DAX `Dates` table (2022-01-01 to 2026-12-31, marked, fiscal year from 1 October, `Calendar` hierarchy), the inactive `ShipDate` relationship and the twelve core measures (Total Revenue … Revenue per Customer, including Line Count) in `_Measures`. Save it as `Meridian-L1-Capstone.pbix` and Lab 1 is true to the letter. The starter does not rebuild Level 1's pages, theme, `DataFolder` parameter or the Module 10 `Online Revenue` / `Online Share` measures; the labs say what to do when one of those is missing.
3. **Data.** Copy `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/` to a short local path (for example `C:\Meridian\data\`). Module 2 Part F optionally uses `shared-data/data/database/meridian.db` with the 64-bit SQLite ODBC driver; Module 9 stretch 2 touches `L3-enterprise/web_sessions.csv`.
4. **Desktop.** Power BI Desktop, any 2026 monthly release, from the Microsoft Store (Windows 10/11 64-bit; Mac users need a Windows VM or cloud desktop). Module 7 needs calculation-group authoring in Model view and Module 8 needs visual calculations, both generally available in 2025+ releases.
5. **Service access (Modules 10–12).** A work or school account with a Fabric trial, Pro or PPU workspace. Start the trial a week before Module 10 (**app.powerbi.com** → account manager → **Start trial**). Deployment pipelines, Git integration and the XMLA endpoint need capacity (a Fabric trial is enough); a Pro workspace on shared capacity has no XMLA endpoint, and on capacity it is read-only until an admin enables read-write. Every service step has an offline alternative worth the same marks.
6. **Optional tools.** DAX Studio (daxstudio.org) for Module 9; Tabular Editor 2 (tabulareditor.com) for Module 10 Part E and Module 11 stretch 2; Git for Windows and a text editor (VS Code) for Module 11; Python 3 with pandas to rerun `module-07-table-functions-patterns/snippets/expected_values.py` or recompute any checkpoint.
7. **Rendering the decks (instructors).** From the repository root: `node tools/build_all.js powerbi/level-2` (Node.js required). The speaker notes are the full lecture script.

## The file chain and what each module expects

Labs are cumulative: Lab N opens `Meridian-L2-M(N−1).pbix` and saves `Meridian-L2-MN.pbix`; Module 11 saves as a Power BI Project (`Meridian-L2-M11.pbip`) and the capstone continues as `Meridian-L2-Capstone.pbip`. Every lab has a **Rejoining** section that rebuilds the minimum from the CSVs, so a missed week never blocks the next one. Names matter: later modules look for these exactly, and the capstone brief (section 2.2a) lists the whole inheritance in one table.

| After module | Tables and columns in the model | Measures in `_Measures` (new) | Other objects later modules rely on |
|---|---|---|---|
| L1 / starter | `Sales`, `Products`, `Stores`, `Customers`, DAX `Dates` (marked, 1,826 rows, `Calendar` hierarchy, FiscalYear), inactive `Sales[ShipDate]` → `Dates[Date]` | Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Line Count, Customer Count, Average Order Value, Lines per Order, Average Discount, Revenue per Customer (a capstone file also has Online Revenue, Online Share and three title measures) | `_Measures`; auto date/time off |
| 01 | `Returns` (12,937), `Targets` (16,800), `Category` (7, `DISTINCT ( Products[Category] )`), `Employees` (255, + `Path`, `Level`), `Inventory` (147,320); `Stores` reloaded from `stores_with_managers.csv` | Return Count, Refund Amount, Return Rate, Target Revenue, Attainment %, Employee Count, Units On Hand (naive, do not use) | Returns, Targets and Inventory relate only to dimensions (never Returns → Sales); Products → Category ← Targets; pages Returns, Targets, Org, Inventory |
| 02 | — | — | function queries `fnCleanText`, `fnParseDate`, `fnNormalizeSales`; parameters `RangeStart`, `RangeEnd` (Date/Time); `FilterRange` step on Sales; load-disabled `Lab2 Staging` group |
| 03 | `Sales[Category]`, `Products[Product Revenue]` (and optional `Product Revenue X`), `Customers[First Order Date]`, `Customers[Order Count]` | Customer Rows, Rows In Context, Categories In Context, Is Category Filtered, Selected Year, Avg Line Revenue, Avg Product Revenue, Avg Customer Revenue | pages Lab 3 and Inspector |
| 04 | — | Revenue All Categories, % of Total Revenue, % of Category (parent), % of Visual Total, Online Revenue (if not from L1), Store Revenue, Online Share %, Water Sports Revenue, Water Sports Revenue (Keep), Revenue by Ship Date, Ship vs Order Difference, Target Revenue via Products, Revenue Ignoring Products, Category Rank, Store Rank in Region, Top 10 Products Revenue, Top 10 Products Share %, Attainment % (Stores only) | pages Shares, Channel, Ship date, Ranks, Attainment |
| 05 | — | Discount Amount, Gross Revenue, Discount %, Average Order Value (X), Median Order Value, Max Order Value, Average Basket Lines, Weighted Avg Discount, Revenue of Orders over $1,000, Orders over $1,000, Average Product Revenue, Top 3 Categories; Margin %, Discount % and Average Order Value (X) refactored with VAR | `Store Revenue` confirmed (from Module 04) |
| 06 | — | Revenue PY, Revenue YoY, Revenue YoY %, Revenue Prev Month, Revenue MoM %, Revenue YTD, Revenue YTD PY, Revenue YTD YoY %, Revenue FYTD, Revenue QTD, Revenue MTD, Revenue Rolling 12M, Revenue PY (to date), Revenue YoY % (to date), Units On Hand, Units On Hand (LASTDATE), Units On Hand (LNBV), Avg Monthly Revenue | naive stock measure deleted; page Time Intelligence; display folder Time Intelligence |
| 07 | calculation group `Time Calculations` (Current, PY, YoY %, YTD, Rolling 12M, FYTD); field parameters `Measure Selector`, `Dimension Selector`; what-if `Discount Scenario`; disconnected `Region Selector`; teaching table `Top 10 Products` | Projected Revenue, Revenue Delta vs Actual, Revenue for Selected Regions (+ generated Discount Scenario Value) | *Discourage implicit measures* is on; pages Time Calculations, Dana, Regions |
| 08 | `Sales[Was Returned]` (LOOKUPVALUE on OrderLineID), `Sales[Discount Band]`, `Stores[StoreID (clusters)]` | Analytics Title, Analytics Subtitle | page **Analytics** with visual calculations, decomposition tree, key influencers, narrative, anomaly detection, forecast |
| 09 | money columns as Fixed decimal; `Customers[BirthDate]` and unused columns removed (`Email` kept for Module 10); optional Option 2 moves `Was Returned` to Power Query and drops `Sales[OrderLineID]` | Top Product Revenue, Discounted Revenue (six `Bad …` measures created and deleted) | page Operations Overview with an Apply all slicers button; `perf_before.json` |
| 10 | hidden, unrelated `Security Region Access` (7 rows) | (Who Am I created and deleted) | roles **Region Manager**, **Store Manager**, **Executive**; optional OLS on `Customers[Email]`; published to **Meridian Dev** |
| 11 | — | Net Revenue | `Meridian-L2-M11.pbip` in Git (`.gitignore` excludes `.pbi/cache.abf`); description on Total Revenue; pipeline **Meridian Analytics** (Dev/Test/Prod) with a `DataFolder` rule; thin report **Meridian Exec (thin)** |
| 12 | model audited: teaching tables removed, zero bidirectional relationships | ≥25 measures incl. new Refund % of Revenue, Net Margin %, Target Revenue To Date, Attainment % To Date, Inventory Value at Cost, Lines Below Reorder Point, Promo Revenue %, New Customers, Returning Customers | `Meridian-L2-Capstone.pbip`: pages Executive summary · Sales vs target · Products & returns · Inventory · Customers; RLS test matrix; `PerformanceAnalyzer.json`; memo; model document |

Three naming rules keep the chain intact: **Returns is never related to Sales** (Module 1 explains why; Module 8 uses `LOOKUPVALUE` instead); **`Average Order Value` is Level 1's DIVIDE measure and `Average Order Value (X)` is Module 5's iterator** (both read $465.64); and **`Discount Amount` is the SUMX of Quantity × UnitPrice × Discount, $3,982,066.65** (gross − net, $3,982,188.11, is explained as a rounding variant, never used as the answer).

## Schedules

### 12-week cadence (one module per week, about 2.5–3 hours per week)

| Week | Module | Session plan | Homework |
|---|---|---|---|
| 1 | 01 | Starter check (15 min, for students without the Level 1 file) · lecture (65) · lab Parts A–B | Lab Parts C–D, quiz 1 |
| 2 | 02 | Lecture · lab Parts A–C | Lab Parts D–E (F optional), quiz 2 |
| 3 | 03 | Lecture · lab Parts A–B (predictions on paper) | Lab Parts C–E, quiz 3 |
| 4 | 04 | Lecture · lab Parts A–B | Lab Parts C–E, quiz 4 |
| 5 | 05 | Lecture · lab Parts A–C | Lab Parts D–E, quiz 5 |
| 6 | 06 | Lecture · lab Parts A–C | Lab Parts D–F, quiz 6; start the Fabric trial |
| 7 | 07 | Lecture · lab Parts A–B | Lab Parts C–E, quiz 7 |
| 8 | 08 | Lecture · lab Parts A–C | Lab Parts D–E, quiz 8; install DAX Studio |
| 9 | 09 | Lecture · lab Parts A–C | Lab Parts D–E, quiz 9 |
| 10 | 10 | Lecture · lab Parts A–D | Lab Parts E–F (or the questions at the end of F), quiz 10 |
| 11 | 11 | Lecture · lab Parts A–B (Desktop and Git) | Lab Parts C–F or their offline alternatives, quiz 11; read the capstone brief |
| 12 | 12 | Capstone launch deck (40 min) · model audit and measures (2 h) · pair check of values | Finish the capstone within two weeks; sit the practice exam before the final session; presentations in a follow-up session |

### 6-week cadence (two modules per week, about 5–6 hours per week; two evenings or one full day)

| Week | Modules | Notes |
|---|---|---|
| 1 | 01 + 02 | Run the starter recipe before the first session for anyone without `Meridian-L1-Capstone.pbix`; Lab 2 Part F is optional and needs the ODBC driver |
| 2 | 03 + 04 | The two conceptual DAX modules; insist on the written predictions in Lab 3, they are what makes Lab 4 easy |
| 3 | 05 + 06 | Iterators then time intelligence; check Checkpoint C4 of Lab 6 ($13,068,366.99 and the 2026-12-31 explanation) before Module 7, which builds on it |
| 4 | 07 + 08 | Calculation groups and the Analytics page; Module 8 needs a 2025+ Desktop release; start the Fabric trial this week |
| 5 | 09 + 10 | Performance then security; students without DAX Studio follow the *Without DAX Studio* steps; Lab 10 Part F needs the workspace |
| 6 | 11 + 12 | PBIP and pipeline, then the capstone launch; the capstone is finished as homework over the following two weeks, followed by the practice exam |

Self-paced learners: budget about 3 hours per module and 8 hours for the capstone, in order. Modules 3, 4 and 6 are the ones not to rush; everything after them assumes you can predict a filter context.

## Grading

| Component | Weight | How |
|---|---|---|
| Quizzes (Modules 1–11) | 20% | 12–14 questions each, answer key in `quiz.md`; 4–6 per quiz are marked **[PL-300]** exam style. Best 10 of 11 count. |
| Labs (Modules 1–11) | 40% | A lab is complete when its checkpoints match the answer key and the saved file opens with the expected objects; the Checkpoint boxes and the answer-key table in each `lab.md` are the marking scheme. Stretch goals are optional and earn no extra credit. |
| Capstone (Module 12) | 30% | 100-point rubric in `module-12-capstone/rubric.md`: Model 20 · DAX measures 25 · Time intelligence & semi-additive 10 · Visuals & analytics 15 · Security 10 · Performance & lifecycle 10 · Memo & documentation 10. Passing 70, distinction 85. A grader checks a submission in about 20 minutes with `solution-walkthrough.md`. |
| Practice exam (Module 12) | 10% | `practice-exam.md`: 30 PL-300-style questions, sat once under a 60-minute limit and self-marked from the key. Marked on completion and an honest score sheet submitted with the capstone, not on the score itself; its purpose is to tell the student whether to book the exam. |

Modules 10–12 accept the **offline alternative** (written plans and the documented UI paths) at full marks for students who cannot get a Fabric or Pro workspace.

## PL-300 mapping

Level 2 completes the PL-300 outline that Level 1 began. Exam-style quiz questions are marked **[PL-300]**; the capstone's `practice-exam.md` has 30 questions tagged by domain (8 Prepare · 8 Model · 8 Visualize · 6 Manage).

| PL-300 domain | Skill | Covered in |
|---|---|---|
| **Prepare the data** (25–30%) | Connect to sources; folding and native queries; profiling; cleaning; combining files; parameters; incremental refresh prerequisites; dataflows; privacy levels; Query Diagnostics | Level 1 Modules 2–4; **Level 2 Module 2** (M, functions, folding, diagnostics, RangeStart/RangeEnd) |
| **Model the data** (25–30%) | Star schema, multiple facts, bridge tables, many-to-many, role-playing dimensions, cardinality and direction, hierarchies, date tables | **Module 1** (model), **Module 4** (USERELATIONSHIP, CROSSFILTER), **Module 6** (date table requirements) |
| | Calculated tables and columns; evaluation context; CALCULATE and filter modifiers; iterators; variables; DAX query view | **Modules 3, 4, 5, 7** |
| | Time intelligence; semi-additive measures; calculation groups; field parameters; what-if parameters | **Modules 6, 7** |
| | Optimise model performance: remove columns, data types, cardinality, Performance Analyzer, DAX Studio, aggregations (concept) | **Module 9** |
| | Row-level security (static, dynamic, hierarchy), object-level security (concept), View as | **Module 10** |
| **Visualize and analyze the data** (25–30%) | Visuals, formatting, conditional formatting, small multiples, Card (new), slicers; accessibility and design | Level 1 Modules 8–10; **Module 8** (conditional formatting with measures, dynamic titles) |
| | AI visuals (decomposition tree, key influencers, smart narrative, Q&A), Analytics pane (anomaly detection, forecast, clustering), visual calculations | **Module 8** |
| | Identify patterns and trends; share of total, ranking, top N, running totals, moving averages | **Modules 4, 8** |
| **Manage and secure Power BI** (15–20%) | Workspaces and roles; publishing; apps; sharing; endorsement; lineage and impact analysis; refresh, gateways, failure notifications; sensitivity labels | Level 1 Module 11; **Module 11** (endorsement, lineage, refresh monitoring), **Module 10** (labels, workspace roles vs RLS) |
| | Deployment pipelines and rules; PBIP, TMDL and Git integration; XMLA endpoint and licensing; RLS assignment and testing in the Service | **Modules 10, 11** |

What the course does not cover and the exam may still ask: paginated reports, Power BI Report Server, Excel-centric features (Analyze in Excel is mentioned in Module 10 only), the mobile app beyond Level 1, and Dataverse / Azure-specific connectors. Level 3 covers DirectQuery, composite models, user-defined aggregations and Fabric items, which the PL-300 touches only lightly.

## The Meridian cast

Keep these names and roles exactly when you extend the course.

| Person | Role | Asks for (Level 2) |
|---|---|---|
| Dana Whitfield | CEO | the selector page (Module 7) and the executive pack (Module 12) |
| Marcus Oyelaran | VP Retail Operations | returns, targets, stock, the org chart (Module 1); shares and ranks (Module 4); the Analytics page (Module 8); the slow report (Module 9); inventory in the capstone |
| Priya Natarajan | Head of E-commerce | the order profile (Module 5); revenue by ship date (Module 4); online share and promos in the capstone |
| Tomás Reyes | Merchandising Director | product revenue and first-order dates (Module 3); returns by category; Net Revenue (Module 11) |
| Lena Okafor | Finance Controller | discounts and auditable ratios (Module 5); the time-intelligence pack (Module 6); the "one switch" calculation group (Module 7); margin after refunds in the capstone |
| Sam Kowalczyk | IT / Data Platform lead | reusable Power Query functions (Module 2); security (Module 10); source control and the pipeline (Module 11) |

## How to use this course

### Instructors

- **Before the cohort:** render the decks, run the starter recipe and Lab 1 yourself on a clean Windows machine with a current Desktop release, and confirm your tenant allows Fabric trials, workspace creation, deployment pipelines and Git integration (Module 11's README has a note on labels that move). Decide which cadence you run and send the Prerequisites section two weeks ahead.
- **Each session:** the deck's speaker notes are the lecture; `demo` slides are live demonstrations the lab then repeats. Every deck has 4–6 quiz slides for in-class checks. Hand off with the `lab` slide. Labs reference lecture content by quoted slide title, so you can find the slide quickly if a student asks where something was taught.
- **During labs:** the Checkpoint boxes are your walk-round tool; if a number differs, the Troubleshooting table in the same lab names the likely cause. Students who lose a file use the Rejoining section rather than your time. Every checkpoint value is in `shared-data/REFERENCE_NUMBERS.md`, including the Level 2 section at the end.
- **Keeping the chain intact:** the file-chain table above and the capstone brief's section 2.2a list what each module expects. If you rename an object in one module, change it in every later module, in `CURRICULUM.md` and here.
- **Grading:** quizzes self-mark from the answer key; labs are checked against the answer-key table; the capstone uses the rubric and the 20-minute grading walkthrough; the practice exam is marked on completion. `solution-walkthrough.md` is for graders only until students have submitted.
- **Numbers:** quote only values from `REFERENCE_NUMBERS.md`. If a new one is needed, compute it from the CSVs with the stated method and add it to the Level 2 section there.

### Self-paced learners

- Read each module's `README.md`, then the deck's speaker notes (open the `.pptx` in PowerPoint's Notes view, or read `deck.json`), then do the lab, then the quiz. The notes are the lecture; you miss nothing by not having an instructor.
- Do the modules in order and keep every `Meridian-L2-MXX.pbix`; name them exactly, because the next lab opens them by name. Save under the new name at the start of each lab (**File → Save as**) so the previous one is never overwritten.
- Verify every Checkpoint before moving on. A wrong number early (a missing relationship, a mis-named measure) surfaces as confusing errors three modules later; the Troubleshooting tables are written for exactly that.
- Write your predictions down in Lab 3 and keep a results table in Lab 9. Both labs are about reasoning, and the numbers alone do not teach it.
- If you cannot get a Fabric or Pro workspace, do Modules 1–9 in full and the offline alternatives in Modules 10–12; you lose nothing in the grading.
- Stretch goals are optional. Do them when a module felt easy.
- Finish with the capstone, write the memo and the model document, fill in the self-check, sit the practice exam under time, and only then read the solution walkthrough. Level 3 opens your capstone project on day one.
