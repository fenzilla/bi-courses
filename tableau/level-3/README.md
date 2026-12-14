# Tableau Level 3: Advanced and Enterprise

**Audience:** analysts who completed Tableau Level 2 (the multi-fact Meridian model, LODs, advanced table calculations, actions and dynamic zone visibility, a Tableau Cloud site with projects, permissions and row-level security).
**Outcome:** design, build, automate and govern an enterprise Tableau platform: certified published and virtual data sources, Prep flows on a schedule with a Python script step, a dashboard design system, scaffold and regex calculations, the Embedding, REST, Metadata and VizQL Data Service APIs, Tableau Pulse and the AI features, administration and governance, TabPy, an honest Tableau-vs-Power BI comparison, and a capstone that assembles all of it into one documented architecture.
**Time:** 10 modules × (60–75 min lecture + 90 min lab + 15 min quiz) plus a 10–12 hour capstone, about 30 hours in all.
**Data:** all of `shared-data/data/` (`L1-core/`, `L2-analyst/`, `L3-enterprise/web_sessions.csv`, `database/meridian.db`) plus each module's `snippets/`. Reference totals live in `shared-data/REFERENCE_NUMBERS.md`; its appendices "Level 3: enterprise architecture (Module 1)", "Level 3, Module 2", "Level 3, Module 3", "Level 3, Module 6" and "Values computed by Tableau Level 3 authors" hold the numbers the Level 3 labs added.

The story continues. You are still the analyst at Meridian Outfitters (39 stores, the WEB shop, $50,613,219.96 of sales since January 2022), but three more analysts are joining and Sam Kowalczyk (IT / Data Platform lead) will not let them build on copies of your model. Level 3 moves the work off one laptop: the model becomes a certified product, the flow runs on a schedule, every dashboard looks like one team built it, the executive dashboard lives in the board portal, Dana follows metrics on her phone, and somebody who is not you can run the platform from a one-page runbook. Each lab is a request from a named stakeholder (Dana Whitfield, CEO; Marcus Oyelaran, VP Retail Operations; Priya Natarajan, Head of E-commerce; Tomás Reyes, Merchandising Director; Lena Okafor, Finance Controller; Sam Kowalczyk, IT / Data Platform lead).

## Syllabus

| # | Module | Lecture (60–75 min) | Lab (stakeholder → deliverable) | Checkpoint you can verify |
|---|---|---|---|---|
| 01 | [Enterprise data architecture](module-01-enterprise-data-architecture/) | Reference architecture, published sources as products, extract strategy, virtual connections and data policies, Catalog | Sam: curate, comment, folder and certify **Meridian Sales (Certified)** in Meridian Analytics/Prod with an incremental extract; prove the refresh with 20 November rows; virtual connection **Meridian DB - Retail** with the *Regional access* data policy (fallback: data source filter); lineage, impact analysis, quality warning; `data-source-spec.md` → `Meridian-L3-M01.twbx` | 169,502 → 169,522 lines, +$12,602.67; Catherine King West $9,223,765.26 |
| 02 | [Advanced Prep and automation](module-02-advanced-prep/) | Prep Conductor, flow parameters, incremental refresh, wildcard unions and drift, script steps, Hyper API and `tableauserverclient` | Sam and Priya: parameterise the Level 2 flow, incremental `sales_clean`, TabPy script step scoring RFM, publish and link on Conductor, `build_hyper.py` + `publish_datasource.py`, a failure drill → `Meridian-L3-M02.tfl`, `Meridian-L3-M02-sales.tfl`, published *Meridian Customers (RFM)*, *Meridian Sales (Clean)*, *Meridian Web Sessions*, check workbook `Meridian-L3-M02.twbx` | 169,502 → 0 → 40 rows; Champions 3,404 of 22,726; 300,000 sessions |
| 03 | [Advanced dashboard design and design systems](module-03-dashboard-design-systems/) | Tokens, components, templates, dynamic zone visibility patterns, responsive strategies, .twb templating, accessibility, performance budgets, UX testing | Dana and Priya: `Preferences.tps` palette family, component library, **Meridian Template** with tabs, filter pane, analyst zone and empty state, WCAG pass, Web Sessions Overview in under 30 minutes, `design-system.md` → `Meridian-L3-M03.twbx` (+ `Meridian-Design-System.twbx`, `Meridian-Web-Sessions.twbx`) | 2025 KPI $11,815,659.61 ▲ 12.9%; charcoal 9.90:1; 6.38% conversion |
| 04 | [Advanced calculations and data scaffolding](module-04-advanced-calculations/) | Densification vs scaffolds, date scaffolds, events in progress, inventory aging, Anchor Date vs TODAY(), regex, retention, blends, maintainable calcs | Marcus, Priya, Lena, Tomás, Dana: Padding vs Scaffold, inventory aging, 220-row Campaign Days, In Range / LY / FYTD, six parsing fields, 2024 cohort retention → `Meridian-L3-M04.twbx` | Apr 2026 = $0 for S038 Camping; 42 zero-stock combos; rolling 12 $13,068,366.99 (+13.21%); 32 Pro products; 2024-Q1 cohort 560, 22.9% |
| 05 | [Extensions, embedding and APIs](module-05-extensions-embedding-apis/) | Developer surface map, Extensions API, Embedding API v3 and connected apps, REST via `tableauserverclient`, Metadata API, VizQL Data Service, webhooks, security | Priya, Sam, Tomás, Lena: embed page + JWT minter, admin script, two GraphQL queries, VDS query, Selection Summary extension, webhook; every script has `--dry-run` → `snippets/` + `Meridian-L3-M05.twbx` | Water Sports + Camping = 27,315,569.76; five regional totals from VDS |
| 06 | [Tableau Pulse and AI](module-06-pulse-ai/) | The AI feature map, Pulse object model and metric definitions, insight types, Tableau Agent, Explain Data, governance and the validation log | Dana, Lena, Sam: five Pulse metrics (**Revenue, Margin %, Orders, Online Share %, Return Rate**) with goals from the 2026 targets, validated insights, corrected Agent drafts, Explain Data verified by hand, `pulse-metrics-spec.md`; full fallback without Pulse → `Meridian-L3-M06.twbx` | Oct 2026 $786,398.48, −31.79% vs Sep, +15.70% vs Oct 2025; 6 planted errors found |
| 07 | [Governance and administration](module-07-governance-administration/) | Blueprint framework, Cloud vs Server administration, identity and licensing, Advanced Management, Admin Insights, lifecycle, permissions, certification, migration, operating rhythm | Sam: governance audit on sample Admin Insights exports, BI Health dashboard, lifecycle policy + `stale_content.py`, Certified / Sandbox / Archive project design with **Meridian Viewers / Analysts / Stewards**, 12-criterion certification checklist, Dev → Prod migration plan, `Meridian-BI-Standards.md` → `governance/` (+ `Meridian-L3-M07.twbx`, BI Health on sample data) | 20 active users; 63.0% view rate; 76.9% refresh success; 4 stale items, 412.4 MB |
| 08 | [Statistics and advanced analytics with TabPy](module-08-statistics-advanced-analytics/) | Analytics extensions, TabPy setup and security, SCRIPT_ functions as table calcs, deployed functions, live vs batch scoring, MODEL_ recap, interpreting outputs, privacy | Priya: churn model trained in Python and deployed to TabPy, live scoring by Customer ID, model card, z-score and isolation-forest anomalies, Python forecast vs Tableau's, Prep batch scoring → `Meridian-L3-M08.twbx`, `churn_model.json`, `forecast_compare.csv` | AUC 0.4992 (no signal, reported honestly); July 2026 z = 2.165; Dec 2026 forecast $1,728,158.30 |
| 09 | [Tableau and Power BI: an honest comparison](module-09-tableau-vs-power-bi/) | Two philosophies, modeling, calculations, visuals, interactivity, governance, licensing shape, ecosystems, performance, AI, choosing, coexistence, migration | Dana: rebuild the Power BI Level 1 Executive summary in Tableau (optional reverse build), 15-construct cheat sheet, one-page platform memo → `Meridian-L3-M09.twbx` + `translation-cheatsheet.md` + `platform-recommendation.md` | $50,613,219.96 · 46.02% · 108,695; Water Sports 39.20%; Grand Rapids $823,480.17 |
| 10 | [Capstone: Meridian Enterprise Analytics](module-10-capstone/) | Brief, rubric, build order, architecture review protocol, presenting in 15 minutes, what comes after Level 3 | Sam and Dana: architecture document, Conductor flow → certified source with incremental extract and data policy/RLS tested as 7 users, template dashboards with scaffolds and a churn view, five Pulse metrics, embed page + REST + Metadata scripts, governance pack, runbook, 15-minute presentation; 20-item practice exam → `Meridian-L3-Capstone/` | 169,502 → 169,542 lines; 7-user RLS matrix; 2,281 top-decile customers, 35 ≥ $5,000; Oct 2026 revenue 95.49% of goal |

Each module folder holds `README.md` (overview, objectives, file list, honesty notes), `deck.json` (the lecture spec) and its rendered `module-XX-<slug>-slides.pptx`, `lab.md`, `quiz.md` and a `snippets/` folder with the files the lab copies from (CSV test data, Python scripts, calculation registers, templates). Module 10 replaces the lab and quiz with `project-brief.md`, `rubric.md`, `solution-walkthrough.md` and `practice-exam.md`. Decks are rendered with `node tools/build_all.js tableau/level-3` from the repository root; do not edit the `.pptx` files by hand.

## Prerequisites and the starter

You need `Meridian-L2-Capstone.twbx`: the Level 2 **Meridian Sales** data source (Sales union related to Products, Stores, Customers, Dates, Returns, Targets with the Category bridge, Inventory, Employees; the entitlement table cross-joined into Stores; the `RLS Allowed` data source filter; the core calculations) and a Tableau Cloud site with the `Meridian Analytics` → `Dev` / `Prod` projects from Level 2 Module 11. If you do not have the file, `starter/README.md` rebuilds it in about 50 minutes (20 for the Level 2 starter it points to, 30 for the Level 2 additions), with a checkpoint after every step. No Level 3 lab needs the Level 2 dashboards.

Field names: every Level 3 lab writes the Level 2 names with spaces (`[Line Total]`, `[Line Cost]`, `[Order Date]`, `[Target Revenue]`, `[Units On Hand]` …). Lab 1 renames a few fields as a curation and release exercise and restores the ones later labs depend on in its wrap-up; if you kept business names such as `Cost` or `Target`, read them for `Line Cost` and `Target Revenue` wherever a later lab writes those.

## Tools and licences per module

Level 3 cannot be done on Tableau Public alone: publishing data sources, user identity, Pulse, the APIs and administration all need a **Tableau Cloud** site where you are a site administrator (a trial or developer site works). Some labs also need the Data Management add-on, a local TabPy, Node or Python packages. Every one of those labs states a fallback that is graded identically.

| Module | Tableau Cloud site | Data Management add-on | TabPy | Python / Node | Fallback when something is missing |
|---|---|---|---|---|---|
| 01 | Required (publish, certify, Filter as User) | Virtual connection, data policy, Catalog lineage, quality warning (Part C, Part D) | — | Python 3 + pandas for `load_entitlements.py`; SQLAlchemy and a driver only if you load a cloud database | Part C-alt: the same rule as a data source filter; Connected Workbooks instead of lineage |
| 02 | Required for publishing; a `Dev` and `Prod` project | Prep Conductor schedules and linked tasks (Part D) | Local TabPy for the script step (Part C); Conductor runs a script step only with a site analytics extension | Python 3.9+ with pandas; `tabpy`; `pantab` and `tableauserverclient` for the real runs | Run both flows from Prep Builder in order; `build_hyper.py` and `publish_datasource.py` have `--dry-run` |
| 03 | Optional (group check with `ISMEMBEROF`, publishing the library) | — | — | Python 3, no packages (XML check, contrast script, stretch) | `Preview Role` parameter stands in for the group; Tableau Public works for everything else |
| 04 | Not needed | — | — | None (values computed by the author; method stated) | Part C builds its own local source; inequality join needs both files in one connection, two fallbacks given |
| 05 | Full mode only (connected app, PAT, webhooks) | — | — | Python 3.10+ with `requests`; `PyJWT` and `tableauserverclient` for full mode; a browser; Desktop for Part E | Every script runs offline with `--dry-run`; Tableau Public embed fallback; all checkpoints stated for dry-run |
| 06 | Required for Pulse (Cloud only); Tableau+ for Tableau Agent | — | — | None | Design document plus the audit of `snippets/ai_outputs.md` (six planted errors), graded identically |
| 07 | Optional (everything runs on the sample exports) | Content Migration Tool is described, not required | — | Python 3; `tableauserverclient` only for a real run of `stale_content.py` | Sample CSVs give every checkpoint; manual migration sequence with a `tableauserverclient` sketch |
| 08 | Not needed in the lab (Cloud needs a site analytics extension for SCRIPT_ fields) | — | Local TabPy for Parts B and C (`pip install tabpy tabpy-client`) | Python 3.9+ with pandas and numpy; `scikit-learn`, `statsmodels` optional; Prep Builder optional for Part E | Parts A, D and E run offline; students without TabPy read the expected views for B and C |
| 09 | Optional (certified source as the preferred Rejoining route) | — | — | Power BI Desktop for the optional Part B only | Tableau Public works for Part A |
| 10 | Required (a Creator seat; the grader signs in) | Virtual connection, Conductor | TabPy where available | Python 3 with pandas, `tableauserverclient`, `PyJWT`; `pantab` optional | Documented fallbacks earn the same points: data source filter, external schedule, pre-scored CSV, Public embed with printed claims, a *Metrics* sheet |

Honesty notes, module by module: nothing in this repository was executed against a live Tableau site, Prep Conductor, Pulse or TabPy; menu labels are described as of Tableau 2025.x and Tableau Cloud 2026 releases with the Help pages as the authority where a label differs; Pulse, Tableau Agent and their licensing move fastest (Module 6); the Module 4 inequality join only works inside one connection; the Module 8 churn model is correctly built and finds nothing (hold-out AUC 0.4992) because the synthetic generator assigns orders at random, so the model card is the lesson and no module promises risk bands; the Module 5 and Module 10 scripts were validated in `--dry-run` mode only.

## Schedules

**10-week schedule (one module a week, about 3 hours of class time plus homework).**

| Week | Module | In class | Homework |
|---|---|---|---|
| 1 | 01 | Lecture; Lab 01 Parts A–B (curate, publish, incremental proof) | Parts C–E (virtual connection or C-alt, Catalog, spec); quiz; starter if you lack the Level 2 file |
| 2 | 02 | Lecture; Lab 02 Parts A–C (parameters, incremental, TabPy step) | Parts D–F (Conductor, Python, failure drill); quiz |
| 3 | 03 | Lecture; Lab 03 Parts A–C (palettes, library, template) | Parts D–F (accessibility, timed web-sessions build, design doc); quiz |
| 4 | 04 | Lecture; Lab 04 Parts A–C (scaffold, aging, campaigns) | Parts D–F (dynamic ranges, regex, retention); quiz |
| 5 | 05 | Lecture; Lab 05 in dry-run, all six parts | Full mode for the parts your site supports; quiz |
| 6 | 06 | Lecture; Lab 06 Parts A–B (metrics, validation) | Parts C–E (Agent review, Explain Data, spec); quiz |
| 7 | 07 | Lecture; Lab 07 Parts A–B (audit, BI Health, lifecycle) | Parts C–F (permissions, checklist, migration, standards); quiz |
| 8 | 08 | Lecture; Lab 08 Parts A–B (train, deploy, live scoring) | Parts C–E (anomalies, forecast, batch); quiz |
| 9 | 09 | Lecture; Lab 09 Part A (rebuild) and Part C started | Parts C–D (cheat sheet, memo); Part B for dual-course students; quiz |
| 10 | 10 | Capstone launch deck; architecture document workshop; data platform session | Finish the capstone over two to three weeks; presentations in a closing session |

**5-week schedule (two modules a week, about 6 hours of class time plus 4–5 hours of homework).** Each session covers two lectures (shortened to 45 minutes by skipping the in-deck quizzes, which students do at home) and the first half of each lab.

| Week | Modules | Note |
|---|---|---|
| 1 | 01 + 02 | Check every student's Cloud site and Data Management status before class; C-alt and the Prep Builder fallback keep both labs on schedule |
| 2 | 03 + 04 | Lab 03 Part E is timed (under 30 minutes) and works well live; Lab 04 Parts D–F are homework |
| 3 | 05 + 06 | Do Lab 05 entirely in dry-run in class; Lab 06 Parts A–B need the site, the rest does not |
| 4 | 07 + 08 | Lab 07 needs no site; start TabPy before class for Lab 08 Part B |
| 5 | 09 + 10 | Lab 09 Part A in class; capstone launched in class and submitted three weeks later, with the presentation session scheduled then |

Self-paced learners: budget 3 hours per module and 10–12 hours for the capstone, and do the modules in order; every lab has a *Rejoining* section that rebuilds the minimum you need in 5–15 minutes if a file is lost, and every part that depends on a licence or a server has a fallback.

## Grading

| Component | Weight | How it is scored |
|---|---|---|
| Quizzes (Modules 01–09) | 20% | Nine knowledge checks of 12–13 questions, each with an answer key and one-line explanations; average of the best 8 |
| Labs (Modules 01–09) | 40% | Each lab is pass / revise on its checkpoints: every checkpoint number matches `REFERENCE_NUMBERS.md` (or the method stated beside it), the deliverable opens or runs (`--dry-run` transcripts count), and documented fallbacks are graded identically to the primary route. Instructors may spot-check two checkpoints per lab |
| Capstone (Module 10) | 30% | 100-point rubric in `module-10-capstone/rubric.md` (architecture 20, data platform 20, dashboards and calculations 15, analytics and AI 10, delivery and automation 15, governance and security 10, presentation and runbook 10). Pass 70, distinction 85; one resubmission allowed; the presentation is scored live |
| Practice exam (Module 10) | 10% | The 20-item enterprise scenario exam in `module-10-capstone/practice-exam.md`, taken once under time (40 minutes) and marked with its key |

Cohorts that do not grade the practice exam fold its 10% into the capstone (40%).

## Certification mapping

Level 3 is not written for one exam. It closes the **Tableau Certified Data Analyst** thread that Level 2 prepared and opens the **Tableau Server / Cloud administration** path.

| Route | Domains touched in Level 3 | Where |
|---|---|---|
| Tableau Certified Data Analyst (recap) | *Connect to and transform data* (extracts, incremental refresh, published and virtual sources, Prep flows); *Explore and analyze data* (LODs with scaffolds, table calculations, regex, SCRIPT_ functions); *Create content* (design systems, dynamic zone visibility, accessibility, actions); *Publish and manage content* (certification, descriptions and comments, permissions, schedules, lineage) | Quiz questions marked **[TDA]** in Modules 01–09; the Module 10 deck slide "What comes after Level 3" recaps the exam; the Level 2 capstone practice exam remains the rehearsal |
| Tableau Server Certified Associate / Tableau Cloud administration | Sites, site roles and groups; identity (SAML, SCIM); licensing; Bridge; virtual connections and data policies; Catalog, lineage and quality warnings; Admin Insights; content lifecycle; Advanced Management (Resource Monitoring Tool, Content Migration Tool, activity log); upgrades and backups vs Cloud release management | Modules 01 and 07 (quiz questions marked **[Tableau Server/Cloud admin]**), Module 02 (Conductor), Module 05 (REST, connected apps, webhooks); the 20-item practice exam in Module 10 is tagged by topic |
| PL-300 (for dual-course students) | *Model the data*, *Visualize and analyze the data*, *Deploy and maintain assets* | Module 09 quiz questions marked **[PL-300]** and its Part B |

## The file chain

Labs are cumulative, but Level 3 has two kinds of deliverable: a Tableau workbook that carries forward, and published assets, flows, scripts and documents that stay on the site or in your folder and are reused by later labs and the capstone. Two modules do not add a link to the workbook chain: Module 02 is a Prep lab that starts from the Level 2 flow, and Module 07 works on sample site exports.

```
Starter  Meridian-L2-Capstone.twbx (Level 2 model: Sales, Returns, Targets, Inventory, Employees,
         Products, Stores + entitlements, Customers, Dates, Category; RLS Allowed filter)
Lab 01   curate, comment, folder, hide; incremental extract on Order Date;
         publish + certify Meridian Sales (Certified) in Meridian Analytics/Prod;
         VC Meridian DB - Retail + policy Regional access (or C-alt) ──────► Meridian-L3-M01.twbx
         + site: Meridian Sales (Certified), Meridian Sales (VC) · + data-source-spec.md
Lab 02   starts from Meridian-L2-M02.tfl (Prep) ──► Meridian-L3-M02.tfl, Meridian-L3-M02-sales.tfl,
         snippets/ (rfm_score.py, build_hyper.py, publish_datasource.py)
         + site: Meridian Customers (RFM), Meridian Sales (Clean) in Prod; Meridian Web Sessions in Dev
         + Meridian-L3-M02.twbx (two check sheets; not opened by a later lab)
Lab 03   opens Meridian-L3-M01.twbx: palette family, component library, Meridian Template
         (tabs, filter pane, analyst zone, empty state) ───────────────────► Meridian-L3-M03.twbx
         (+ Meridian-Design-System.twbx, Meridian-Web-Sessions.twbx, design-system.md)
Lab 04   parameters Anchor Date, Months Back; Revenue In Range / LY / FYTD; inventory aging;
         Meridian Campaigns source; six regex fields; retention ───────────► Meridian-L3-M04.twbx
Lab 05   opens Meridian-L3-M04.twbx (Part E): Category bar sheet, Extension test dashboard ──► Meridian-L3-M05.twbx
         + snippets/ with out/ (embed/, tsc_admin.py, metadata_query.py, vds_query.py, extension/, webhook.py)
Lab 06   opens Meridian-L3-M05.twbx: Target 2026, Monthly Metrics, Category Share 2025, Rolling 12 Check,
         Margin Check, Water Sports Months, Store Revenue sheets ──────────► Meridian-L3-M06.twbx
         + site: five Pulse metrics · + pulse-metrics-spec.md
Lab 07   sample exports → BI Health workbook ─────────────────────────────► governance/ + Meridian-L3-M07.twbx
         (BI Health on sample data; not a link in the chain)
Lab 08   opens Meridian-L3-M06.twbx: As Of Date, RFM LODs, Churn Risk via TabPy, Churn Risk and
         Forecast Comparison dashboards ─────────────────────────────────► Meridian-L3-M08.twbx
         + snippets/churn_model.json, forecast_compare.csv, tabpy/
Lab 09   opens Meridian-L3-M08.twbx: Executive Summary + Store Detail dashboards ──► Meridian-L3-M09.twbx
         + translation-cheatsheet.md, platform-recommendation.md
Lab 10   everything above ──────────────────────────────────────────────► Meridian-L3-Capstone/
         (architecture.md, platform/, workbooks/Meridian-L3-Capstone.twbx, pulse/, delivery/,
          governance/, handover/, Self-check.md)
```

Conventions that hold across the level:

- **Names.** The certified source is **Meridian Sales (Certified)**; the virtual connection is **Meridian DB - Retail** with the policy **Regional access**; the Module 2 sources are **Meridian Customers (RFM)**, **Meridian Sales (Clean)** and **Meridian Web Sessions**; the template dashboard is **Meridian Template**; the palettes are **Meridian**, **Meridian Green** and **Meridian Amber-Slate**; the groups are **Meridian Viewers**, **Meridian Analysts** and **Meridian Stewards** (plus **Executives** for Pulse recommendations); the project tree starts as `Meridian Analytics` → `Dev` / `Prod` (Level 2) and becomes `Certified` (with domain sub-projects) / `Sandbox` / `Archive` / `Design System` in Module 7, which the capstone adopts; the Pulse metrics are **Revenue, Margin %, Orders, Online Share %, Return Rate**; the TabPy function is `churn_score` and the Tableau field **Churn Risk**; the parameters **Anchor Date**, **Months Back** and **As Of Date** are reused by name.
- **Two November test files.** Module 1's `new_rows_2026-11.csv` (20 lines, 14 orders SO-208696…SO-208709, $12,602.67) and Module 2's `sales_2026-11.csv` (40 lines, 23 orders SO-208801…SO-208823, $13,023.14) are both dropped into `sales_monthly/` as `sales_2026-11.csv` in their own lab and removed again in the wrap-up. They never overlap in order numbers, so the capstone can load either or both (renaming one) and says which: 169,522 / $50,625,822.63, 169,542 / $50,626,243.10, or 169,562 / $50,638,845.77.
- **Leave the shared data clean.** Labs 1 and 2 add files to `sales_monthly/` and republish; both wrap-ups remove them and refresh back to 169,502 rows and $50,613,219.96 so `REFERENCE_NUMBERS.md` stays true for the next module. Work on a copy of `L1-core/` where the lab says so.
- **Scripts.** Every Python script that touches a site has `--dry-run`, reads secrets from environment variables (`TABLEAU_PAT_NAME`, `TABLEAU_PAT_SECRET`, `TABLEAU_CA_*`) and is run as `python3 -I <script>` from the repository root unless the lab says otherwise.

## How to use this course

**Instructors.** Read `docs/AUTHORING_GUIDE.md`, then this level's `CURRICULUM.md` and each module's `README.md` (its honesty notes tell you what cannot be shown live). Before week 1, confirm every student has a Tableau Cloud site where they are a site administrator and find out who has Data Management and who can run a local TabPy; the per-module table above tells you which fallback to brief. Render the decks once with `node tools/build_all.js tableau/level-3` and present from the `.pptx`; the speaker notes are the full lecture. During labs, walk the checkpoints: every one is a number students can verify against `shared-data/REFERENCE_NUMBERS.md` or recompute by the method stated beside it. Collect the `.twbx`, the dry-run transcripts and the documents after each lab; grade the capstone with Part 9 of `module-10-capstone/solution-walkthrough.md` (a 30-minute pass) and the panel scorecard in `rubric.md`.

**Self-paced learners.** Work through the modules in order. For each one: read the README, read the deck's speaker notes, do the lab with the checkpoints as your safety net, run the scripts in `--dry-run` before full mode, then take the quiz and mark it with the key. Keep one folder for the whole level with every `Meridian-L3-MXX.twbx`, your `snippets/` copies with their `out/` folders, `governance/` and the documents; if you lose a workbook, use the next lab's *Rejoining* section. Expect about 3 hours per module and 10–12 hours for the capstone, and do not open `solution-walkthrough.md` until you have submitted.

**Everyone.** We cannot run Tableau, Prep, TabPy or a Cloud site inside this repository, so screenshots are described rather than included, menus are named as of Tableau 2025.x and Tableau Cloud 2026 releases, and any feature that is licence-, edition- or release-dependent is flagged in the text with a fallback. If a menu label differs on your version, the lab describes where to look as well as what it is called.
