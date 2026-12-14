# Proposal: Power BI and Tableau Course Series

Two parallel course series, each in three levels, each level a mix of lecture decks (PowerPoint) and hands-on labs that build on one shared dataset toward a capstone project. Designed to work both instructor-led and self-paced.

---

## 1. How each course is organized

```
Course (Power BI or Tableau)
└── Level 1 / Level 2 / Level 3
    ├── 00  Level guide (syllabus, setup, schedule, grading rubric)
    ├── Module 01 .. NN
    │   ├── Lecture deck   (.pptx, 25-45 slides, speaker notes on every slide)
    │   ├── Lab            (.md + .pdf, 45-90 min, numbered steps, screenshots placeholders,
    │   │                   checkpoints, "stretch" tasks, answer key)
    │   ├── Knowledge check (10-15 questions, answers at the end)
    │   └── Code/snippets  (DAX, M, calculated fields, LOD expressions as copy-paste text)
    └── Capstone
        ├── Project brief (business scenario, required deliverables)
        ├── Rubric
        └── Reference solution walkthrough
```

**Self-paced vs. instructor-led.** Every deck has full speaker notes, so a self-taught student reads the notes as the lecture. Labs never assume the lecture was heard live: each lab opens with a one-paragraph recap of the concepts it exercises and links back to the matching slides.

**One story across the whole course.** All labs in both platforms use the same fictional company, **Meridian Outfitters** (an outdoor-gear retailer with online and store channels). Students load its data in Module 1, clean it in the ETL modules, model it, build calculations on it, visualize it, and ship a complete analytics solution for it at the end of each level. Each level adds new data (returns, HR, targets, web traffic, inventory) so the model grows with the student.

Using the same company in both courses also lets students who take both compare how each platform solves the same problem.

**Formative progression.** Each lab ends with a saved file that the next lab opens. Missed a lab? A "starter file" description plus the shared dataset lets you rejoin at any module. Level capstones are cumulative: they reuse the student's own files from the labs.

---

## 2. Power BI series

### Level 1: Foundations (Report Builder) — ~12 modules, ~30 hours
Target: zero to confidently building a clean, interactive report from Excel/CSV data.

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | The BI landscape and Power BI ecosystem | Desktop vs Service vs Fabric, licensing, the analytics workflow | Install, tour the UI, connect to Meridian sales CSV, first visual |
| 2 | Getting data | Connectors, Excel/CSV/folder/web, import vs DirectQuery (preview) | Connect to 5 sources, combine a folder of monthly files |
| 3 | Power Query essentials | Applied steps, data types, headers, split/merge, fill, pivot/unpivot | Clean the messy Products and Stores extracts |
| 4 | Power Query intermediate | Append vs merge, join kinds, grouping, parameters, query folding intro | Build a conformed Customers table from 3 regional files |
| 5 | Data modeling fundamentals | Facts vs dimensions, star schema, relationships, cardinality, filter direction | Build the Meridian star schema |
| 6 | Date tables and time basics | Why a date table, marking it, hierarchies, fiscal years | Build and mark a date table in M and in DAX |
| 7 | DAX I: calculated columns and measures | Row context vs filter context (gently), SUM/AVERAGE/COUNT/DIVIDE | First 10 measures, measure table, formatting |
| 8 | Core visuals | Choosing the right chart, bar/line/card/table/matrix/slicer, formatting | Build a 2-page Sales Overview |
| 9 | Interactivity | Cross-filtering, edit interactions, drill, tooltips, bookmarks, buttons | Add navigation, drill-through, and a reset bookmark |
| 10 | Report design and storytelling | Layout grids, color and accessibility, themes, mobile layout | Apply a theme; redesign a bad report (provided) |
| 11 | Publishing and sharing | Workspaces, dashboards, apps, scheduled refresh, gateways (concept) | Publish, build a dashboard, set up a refresh |
| 12 | Level 1 Capstone | — | **Meridian Sales Performance report**: 4 pages, 15+ measures, drill-through, published to Service |

### Level 2: Analyst (Modeler and DAX) — ~12 modules, ~35 hours
Target: PL-300 readiness; robust models and real DAX.

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | Modeling II | Role-playing dimensions, many-to-many, bridge tables, bidirectional risk, inactive relationships | Add Returns and Targets; resolve a many-to-many |
| 2 | Power Query advanced | M language, custom functions, error handling, query folding diagnostics, dataflows | Write a reusable cleaning function; profile folding |
| 3 | DAX II: evaluation context deep dive | Row/filter context precisely, context transition, CALCULATE as the engine | Rebuild Level 1 measures "properly" |
| 4 | DAX III: CALCULATE and filter modifiers | FILTER, ALL, ALLSELECTED, REMOVEFILTERS, KEEPFILTERS, USERELATIONSHIP | % of total, ranking, shipped-vs-ordered dates |
| 5 | DAX IV: iterators and variables | SUMX/AVERAGEX, VAR/RETURN, performance implications | Margin, basket size, weighted averages |
| 6 | DAX V: time intelligence | DATEADD, SAMEPERIODLASTYEAR, DATESYTD, custom calendars, semi-additive | YoY, YTD, rolling 12, opening/closing inventory |
| 7 | DAX VI: table functions and patterns | SUMMARIZE, ADDCOLUMNS, TREATAS, calculation groups, field parameters | Dynamic measure selector, calculation group for time intel |
| 8 | Visual calculations and advanced visuals | Visual calcs, decomposition tree, key influencers, Q&A, custom visuals, conditional formatting | Analytics page with AI visuals |
| 9 | Performance tuning | VertiPaq, Performance Analyzer, DAX Studio, aggregations, storage modes | Diagnose and fix a slow report (provided) |
| 10 | Security | Row-level security (static/dynamic), object-level security, sensitivity labels | Dynamic RLS by region manager |
| 11 | Deployment and lifecycle | Deployment pipelines, PBIP/Git, parameters per environment, usage metrics | Dev→Test→Prod pipeline |
| 12 | Level 2 Capstone | — | **Meridian Executive Analytics**: full model with returns/targets/inventory, calculation groups, RLS, published via pipeline. Mapped to PL-300 domains. |

### Level 3: Advanced and Enterprise — ~10 modules, ~30 hours
Target: enterprise architecture, Fabric, automation, and governance.

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | Enterprise architecture | Shared semantic models, composite models, DirectQuery design, Direct Lake | Composite model over an imported core and DQ detail |
| 2 | Microsoft Fabric for the BI developer | OneLake, Lakehouse, Warehouse, Dataflows Gen2, pipelines, notebooks | Land Meridian raw files in a Lakehouse, build a Gen2 dataflow |
| 3 | Advanced M and dataflows | Incremental refresh, parameters, custom connectors overview | Incremental refresh on the 5-year sales history |
| 4 | DAX VII: advanced patterns | Dynamic segmentation, ABC, cohort/retention, basket analysis, what-if | Customer cohort retention and ABC product analysis |
| 5 | Tabular Editor and external tools | Tabular Editor, DAX Studio, ALM Toolkit, Best Practice Analyzer, TMDL | Scripted measure creation, BPA cleanup |
| 6 | Paginated reports | Report Builder, parameters, pixel-perfect, subscriptions | Monthly store P&L paginated report |
| 7 | Automation and APIs | REST API, PowerShell, Power Automate, embedding overview | Automate refresh and export via Power Automate |
| 8 | Governance and adoption | Tenant settings, certified datasets, lineage, data catalog, CoE patterns | Lineage and endorsement audit |
| 9 | Copilot and AI in Power BI | Copilot for DAX/report authoring, narrative visuals, AI functions | Use Copilot to draft and review measures |
| 10 | Level 3 Capstone | — | **Meridian Enterprise Platform**: Fabric Lakehouse → shared model → thin reports + paginated report, with pipeline, RLS, and documentation |

---

## 3. Tableau series

### Level 1: Foundations (Tableau Desktop Specialist level) — ~12 modules, ~30 hours

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | The Tableau ecosystem | Desktop/Public/Prep/Server/Cloud, licensing, the analytics workflow | Install Tableau Public or Desktop, tour UI, connect to Meridian CSV |
| 2 | Connecting to data | File vs server connections, live vs extract, data interpreter, unions, joins, **relationships** (logical layer) | Combine Meridian sales, products, stores |
| 3 | Data preparation in Desktop | Data types, aliases, hierarchies, groups, bins, splits, pivot | Clean and shape Products, create hierarchies |
| 4 | The grammar of Tableau | Dimensions vs measures, discrete vs continuous, marks card, Show Me, aggregation | Build 10 chart types from one sheet |
| 5 | Core chart types | Bar, line, area, scatter, maps, treemap, heat map, highlight tables, dual axis | Sales Overview worksheets |
| 6 | Filters, sorting, and parameters | Filter types and order of operations, context filters, top N, parameters as inputs | Dynamic Top N by parameter |
| 7 | Calculated fields I | Row-level calcs, string/date/logic functions, aggregate calcs | Margin, order lead time, category flags |
| 8 | Table calculations | Running total, % of total, rank, difference, compute-using, addressing/partitioning | YoY and running totals |
| 9 | Dashboards | Layout containers, tiled vs floating, actions (filter/highlight/URL), device layouts | Interactive Sales dashboard |
| 10 | Formatting and visual best practices | Color, fonts, tooltips, annotations, reference lines, accessibility | Redesign a bad dashboard (provided) |
| 11 | Stories, publishing, and sharing | Stories, Tableau Public, Cloud/Server basics, extracts and refresh | Publish and build a story |
| 12 | Level 1 Capstone | — | **Meridian Sales Performance dashboard** published to Tableau Public/Cloud |

### Level 2: Analyst (Certified Data Analyst level) — ~12 modules, ~35 hours

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | Data model deep dive | Relationships vs joins, multi-fact models, performance options, cross-database joins | Add Returns and Targets with relationships |
| 2 | Tableau Prep Builder | Flows, clean/aggregate/pivot/join/union, output to hyper and publish | Build the Meridian cleaning flow (optional if no Creator license: equivalent Desktop path provided) |
| 3 | Level of Detail expressions I | Order of operations, FIXED, INCLUDE, EXCLUDE | Customer first-purchase date, cohort assignment |
| 4 | Level of Detail expressions II | Nested LODs, LOD vs table calcs, common patterns | Basket size, repeat-purchase rate, % of category |
| 5 | Advanced table calculations | Nested table calcs, secondary calcs, lookups, WINDOW_ functions, moving averages | Rolling 12 months, rank within partition |
| 6 | Advanced charts | Bump, slope, waterfall, Pareto, Gantt, bullet, donut, Sankey (with data densification), sparklines | Build 6 advanced charts |
| 7 | Sets, groups, and dynamic parameters | Set actions, parameter actions, dynamic zone visibility, sheet swapping | Drill-into-set dashboard |
| 8 | Maps and spatial analysis | Geocoding, custom geocoding, spatial files/joins, buffer, density, map layers | Store catchment analysis |
| 9 | Analytics pane and statistics | Trend lines, forecasting, clustering, reference bands, distributions | Forecast and cluster stores |
| 10 | Performance | Performance recorder, extract tuning, filter ordering, calc optimization | Fix a slow workbook (provided) |
| 11 | Tableau Cloud/Server administration for analysts | Projects, permissions, row-level security via user filters/entitlement tables, subscriptions, data-driven alerts | Row-level security by region manager |
| 12 | Level 2 Capstone | — | **Meridian Executive Analytics** workbook: Prep flow (optional), LOD-driven KPIs, advanced charts, RLS, published with alerts |

### Level 3: Advanced and Enterprise — ~10 modules, ~30 hours

| # | Module | Lecture highlights | Lab |
|---|---|---|---|
| 1 | Enterprise data architecture | Published data sources, virtual connections, data policies, certification, lineage | Governed data source with data policy |
| 2 | Advanced Prep | Prep Conductor, scheduling, parameters, incremental refresh, R/Python steps | Scheduled incremental flow |
| 3 | Advanced dashboard design | Design systems, templating, dynamic zone visibility patterns, mobile-first | Reusable dashboard template |
| 4 | Advanced calculations and patterns | Data densification, scaffolding, date scaffolds, dynamic date ranges, string parsing | Scaffold-based inventory aging |
| 5 | Extensions, embedding, and APIs | Dashboard extensions, Embedding API, REST API, Metadata API, Hyper API | Embed a dashboard in a web page; query the Metadata API |
| 6 | Tableau Pulse and AI | Pulse metrics, Tableau Agent/Einstein, Explain Data, Ask Data lineage | Define Pulse metrics for Meridian KPIs |
| 7 | Governance and administration | Site roles, content management, Resource Monitoring, Advanced Management, usage analytics | Admin insights review |
| 8 | Statistics and advanced analytics | TabPy/Rserve integration, predictive modeling functions (MODEL_QUANTILE), custom analytics | Churn-risk score via MODEL functions |
| 9 | Tableau vs Power BI (and when to use each) | Honest comparison, migration patterns, coexistence | Rebuild one Power BI page in Tableau (or vice versa) |
| 10 | Level 3 Capstone | — | **Meridian Enterprise Analytics**: governed data source, Prep flow, template-based dashboards, Pulse metrics, embedded delivery, documentation |

---

## 4. The shared Meridian Outfitters dataset

Generated synthetically (Python) so it is license-free, realistic, and deliberately imperfect:

- **Core (Level 1):** Sales (~250k rows, 5 years), Products, Customers, Stores, Date. Includes planted problems: inconsistent casing, trailing spaces, mixed date formats, duplicate product rows, a region file in a different layout.
- **Level 2 additions:** Returns, Monthly Targets (by store/category), Inventory snapshots (semi-additive), Employees (for RLS).
- **Level 3 additions:** Web sessions (high volume for performance/incremental work), Store geometry (spatial), Exchange rates.

Delivered as CSV, Excel, and a SQLite file (so students can practice a database connection without installing a server). Both courses use identical files.

---

## 5. Open-source material to incorporate

| Source | License | How it will be used |
|---|---|---|
| MicrosoftLearning/PL-300-Microsoft-Power-BI-Data-Analyst | MIT | Lab structure and PL-300 domain mapping for Power BI Level 2; AdventureWorks files as optional alternate dataset |
| microsoft/pbilabs | CC-BY-4.0 | Lab ideas for Service, dashboards, and refresh |
| KoenVerbeeck/PowerBI-Course | MIT | Power Query and modeling exercise ideas |
| DataWithBaraa/tableau-ultimate-course | MIT | Slide outline and chart gallery for Tableau Level 1; cross-check topic coverage |
| Tableau's bundled Superstore sample | ships with Tableau | Used for a few "open the sample and compare" exercises only |

Everything will be rewritten against the Meridian dataset and credited in a SOURCES.md. Nothing copied wholesale.

---

## 6. Deliverable formats

- **Lecture decks:** .pptx, one per module, consistent template (title, agenda, concept slides with diagrams, demo slides, "try it" prompt, summary, further reading). Full speaker notes.
- **Labs:** Markdown (source) and PDF (student handout). Numbered steps, expected-result checkpoints, troubleshooting boxes, stretch goals, answer key with all DAX/M/calculated-field text.
- **Knowledge checks:** Markdown with answer key.
- **Capstone:** brief, rubric, reference solution walkthrough.
- **Datasets:** CSV, XLSX, SQLite, plus the Python generator script.
- **Repo layout:** one Git repository, `powerbi/` and `tableau/` folders with identical structure, plus `shared-data/`.

**One honest limitation.** I cannot run Power BI Desktop or Tableau Desktop here, so I cannot produce finished `.pbix` or `.twbx` solution files or real screenshots. Labs will include exact steps and every formula so the solution is fully reproducible, and screenshot placeholders will mark where you (or a TA) should drop images after a one-time pass through each lab in the apps. Where possible I will also provide text-based solution artifacts that the tools can import: Power BI Project (PBIP/TMDL) files for the semantic models, and Tableau `.tds` data source files and `.twb` XML where practical.

---

## 7. Scope summary

| | Power BI | Tableau |
|---|---|---|
| Modules | 34 | 34 |
| Lecture decks | 31 | 31 |
| Labs | 31 | 31 |
| Capstones | 3 | 3 |
| Approx. student hours | 95 | 95 |

That is roughly 62 decks and 62 labs. At ~30 slides each, about 1,900 slides total.

---

## 8. Proposed build order

1. **Foundation (first):** repo scaffold, Meridian data generator and files, PPTX template, lab template, level guides.
2. **Power BI Level 1** (12 modules) — complete, reviewed end-to-end.
3. **Tableau Level 1** (12 modules).
4. **Power BI Level 2**, then **Tableau Level 2**.
5. **Level 3** for both.
6. Cross-links, SOURCES.md, final consistency pass.

Delivering Level 1 of both platforms first gets something teachable into your hands early and lets you correct tone, depth, and format before the remaining 40 modules are built the same way.

---

## 9. Decisions I'd like from you (defaults in bold if you don't answer)

1. **Audience:** business users with Excel skills, or students with some SQL/programming? (**Default: Excel-literate business users for Level 1; assumes Level 1 for Level 2; Level 3 assumes Level 2.**)
2. **Session length for in-person teaching:** 60, 90, or 180 minutes? (**Default: decks sized for ~60 min lecture + 60-90 min lab.**)
3. **Tableau licensing:** do students have Tableau Creator (for Prep) or only Tableau Public? (**Default: Tableau Public works for Level 1; Prep modules marked optional with a Desktop-only alternative.**)
4. **Power BI Service access:** do students have Pro/Fabric trial accounts? (**Default: assume a Fabric trial; Service labs marked optional.**)
5. **Branding:** do you have a PowerPoint template or color scheme to use? (**Default: clean neutral template I design.**)
6. **Repo:** should I create a GitHub repository for this, or just build in this workspace?
7. **Anything to cut or add?** For example, a shorter "Level 0: Data literacy and visualization principles" shared by both courses, or certification practice exams (PL-300, Tableau Desktop Specialist / Certified Data Analyst).
