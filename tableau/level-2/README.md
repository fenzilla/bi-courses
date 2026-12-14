# Tableau Level 2: Analyst (Certified Data Analyst level)

**Audience:** analysts who completed Level 1 (or can connect, build charts and dashboards, write basic calculations and table calculations).
**Outcome:** model multi-fact data, master Level of Detail expressions and advanced table calculations, build advanced charts and maps, clean data with Tableau Prep, read Tableau's statistics honestly, tune a slow workbook, publish it to Tableau Cloud with row-level security, and sit the Tableau Certified Data Analyst exam with confidence.
**Time:** 12 modules × (60–75 min lecture + 75–90 min lab + 15 min quiz) plus a 6–8 hour capstone and a practice exam, about 35 hours in all.
**Data:** `shared-data/data/L1-core/` (the Level 1 sales model) plus `shared-data/data/L2-analyst/` (returns, monthly targets, inventory snapshots, employees, the RLS entitlement table). Module 8 also reads `L3-enterprise/stores.geojson`. Reference totals live in `shared-data/REFERENCE_NUMBERS.md` (the Level 2 facts section and the appendix "Values computed by Tableau Level 2 authors"); field definitions in `shared-data/DATA_DICTIONARY.md`.

The story continues from Level 1. You are the same analyst at Meridian Outfitters, and the stakeholders are the same six people: Dana Whitfield (CEO), Marcus Oyelaran (VP Retail Operations), Priya Natarajan (Head of E-commerce), Tomás Reyes (Merchandising Director), Lena Okafor (Finance Controller) and Sam Kowalczyk (IT / Data Platform lead). Level 1 ended with one fact table, Sales, and $50,613,219.96 of revenue. Level 2 adds the four tables Dana asked for at the end of Level 1 (returns, targets, stock, people), answers the questions a single-fact workbook cannot (true per-customer metrics, attainment, who returns what), and ends with one secured, tuned, published workbook in which each regional manager sees only their region.

## Syllabus

| # | Module | Lecture (60–75 min) | Lab (stakeholder → deliverable) | Checkpoint you can verify |
|---|---|---|---|---|
| 01 | [The Tableau data model deep dive](module-01-data-model-deep-dive/) | Logical vs physical layer, relationships vs joins vs blends, multi-fact relationships (2024.2+), performance options, blending, verification | Marcus: relate Returns (second base table), Targets through a seven-row Category table, Inventory and Employees; blend the 2026 budget → `Meridian-L2-M01.twbx` | Returns 12,937; attainment 2025 93.93%; units on hand 2026-10-31 = 134,219 (naive SUM 9,892,629) |
| 02 | [Tableau Prep Builder](module-02-tableau-prep/) | Flow, input, clean, aggregate, pivot, join, union, output, parameters, Prep Conductor, the Desktop-only alternative | Tomás and Priya: clean the product export, union three customer files, join a lookup, aggregate sales to store × month, three Hyper outputs added to the Module 1 workbook → `Meridian-L2-M02.tfl` + `Meridian-L2-M02.twbx` | 361 → 343 products; 24,000 customers; 2,214 store-months summing to $50,613,219.96 |
| 03 | [Level of Detail expressions I](module-03-lod-expressions-1/) | The level-of-detail problem, FIXED / INCLUDE / EXCLUDE, order of operations, FIXED results as row-level values | Dana, Tomás, Marcus, Lena: First Order Date, Cohort Year, Order Value and bands, average store per region, % of region, % of total with a context filter → `Meridian-L2-M03.twbx` | Cohort 2025 = 1,892; 12,367 orders over $1,000 = 39.10% of revenue |
| 04 | [Level of Detail expressions II](module-04-lod-expressions-2/) | Nested LODs, LOD vs table calc decision table, the customer-analytics cookbook, LODs across relationships, parameters inside LODs | Tomás and Priya: repeat rate, new vs returning, basket size, share under a filter, top product per subcategory, CLV bands with a threshold parameter, cross-fact returns → `Meridian-L2-M04.twbx` | Repeat Purchase Rate 92.2%; 1.56 lines per order; 9,483 customers ever returned |
| 05 | [Advanced table calculations](module-05-advanced-table-calcs/) | Nested calcs, WINDOW_, LOOKUP, PREVIOUS_VALUE, RUNNING_, INDEX / FIRST / LAST / SIZE, RANK variants, table-calc filters, Show Missing Values | Marcus and Tomás: Rolling 12M, YoY Monthly, Bump Chart Ranks, Region Top N, Product Pareto, Running Max, a padded moving average → `Meridian-L2-M05.twbx` | Rolling 12M Oct 2026 $13,068,366.99; 172 of 343 products reach 80%; 13 record months |
| 06 | [Advanced chart types](module-06-advanced-charts/) | Bump, slope, waterfall, Pareto, Gantt, bullet, donut, lollipop, sparklines, KPI tiles, calendar heat map, trellis, Sankey basics | Dana: eight charts for the 2025 review → `Meridian-L2-M06.twbx` | Sunday 7 Dec 2025 $91,067.30; Portland ME attainment 54.17%; revenue ▲ 12.90% |
| 07 | [Sets, groups and dynamic interactivity](module-07-sets-dynamic-interactivity/) | Sets and set actions, parameter actions, dynamic zone visibility, collapsible panels, reset patterns, legends and navigation | Marcus and Tomás: the **Drill-into-set** dashboard (1400 × 900) and a combined set of top sellers and high-return products → `Meridian-L2-M07.twbx` | Online + West: Water Sports $12,044,536.64 (60.7%); 189 high-return products, intersection with the Top 10 = 0 |
| 08 | [Maps and spatial analysis](module-08-maps-spatial/) | Geographic roles, custom geocoding, map layers, spatial files and joins, MAKEPOINT / DISTANCE / BUFFER / MAKELINE, density maps, when a map is wrong | Marcus: Store Catchment with 50 km rings, the GeoJSON store table, distance to HQ, state YoY, density, trailhead events on a **Meridian Spatial** copy → `Meridian-L2-M08.twbx` | 27 states, CA $3,095,628.83; Portland ME ≈ 2,894.9 km from HQ; Vermont +53.09%, Ohio −16.99% |
| 09 | [Analytics pane and statistics](module-09-analytics-pane-statistics/) | Reference lines and distributions, trend lines, forecasting, clustering, Explain Data, MODEL_QUANTILE / MODEL_PERCENTILE, interpretation traps | Lena and Marcus: forecast, discount-vs-margin trend, store clusters saved as **Store Cluster**, box plot, size model, Explain Data, percentile band → `Meridian-L2-M09.twbx` | Trend R² 0.009, p 0.589; Water Sports median order $1,004.99; three new stores form their own cluster |
| 10 | [Performance](module-10-performance/) | The five stages, Performance Recorder, extract tuning, filter and calculation cost, dashboard design, Workbook Optimizer | Sam: Slow Dashboard → Fast Dashboard (1400 × 900) with eight measured fixes, aggregated and filtered extracts, a one-page report → `Meridian-L2-M10.twbx` | 159 marks instead of 169,502; Ops extract 109,645 lines; Store Month extract 2,214 rows |
| 11 | [Tableau Cloud/Server for analysts](module-11-cloud-admin-for-analysts/) | Projects and permissions, site roles, publishing and refresh, Bridge, row-level security, subscriptions and alerts, certification and lineage, Admin Insights | Sam: Dev/Prod project tree, **Meridian Sales (RLS)** published with an entitlement-table data source filter, subscription, alert, certification → `Meridian-L2-M11.twbx` + published data source | Filter as User: West $9,223,765.26 … Online $21,886,208.83; Marcus and Dana $50,613,219.96 |
| 12 | [Capstone: Meridian Executive Analytics](module-12-capstone/) | Brief, rubric, build order, performance budget, pitfalls, presenting, the Certified Data Analyst exam | Dana, Marcus, Lena, Priya: five dashboards, a six-point story, ≥ 8 LODs, ≥ 6 table calcs, ≥ 6 advanced charts, map layers, forecast, cluster, actions, RLS, tuned, published, memo → `Meridian-L2-Capstone.twbx`; `practice-exam.md` (30 items) | Jan–Oct 2026 +13.18% on the same months of 2025; 134,219 units; 9,483 returners; 172 products at 80% |

Each module folder holds `README.md` (overview, objectives, file list), `deck.json` (the lecture spec) and its rendered `module-XX-<slug>-slides.pptx`, `lab.md` and `quiz.md`. Modules 02–11 add a `snippets/` folder (every formula, plus `category_managers.csv` and `store_month.sql` in Module 02, `trailhead_events.csv` and the custom geocoding folder in Module 08, `stats_check.py` in Module 09, the performance report template in Module 10 and `sample_admin_insights.csv` in Module 11). Module 12 replaces the lab and quiz with `project-brief.md`, `rubric.md`, `solution-walkthrough.md` and `practice-exam.md`. Decks are rendered with `node tools/build_all.js tableau/level-2` from the repository root; do not edit the `.pptx` files by hand.

## Prerequisites and the starter recipe

You need Level 1, or its equivalent: connecting to files, relationships on the Data Source page, dimensions and measures, the Marks card, filters and parameters, calculated fields, quick table calculations with Compute Using, dashboards and actions, and publishing. The quizzes assume the vocabulary of Level 1 Modules 4, 6, 7 and 8.

You also need the Level 1 end state, the packaged workbook `Meridian-L1-Capstone.twbx` with the data source **Meridian Sales** (Sales as a wildcard union of the 58 monthly files, related many-to-one to Products, Stores, Customers and Dates, fields renamed with spaces: `Order Date`, `Line Total`, `Store ID`, …) and the Level 1 calculated fields, at least **Gross Margin**, **Margin %** and **Average Order Value**.

**If you do not have that file**, or are joining Level 2 cold, follow [`starter/README.md`](starter/README.md): a 20-minute recipe that rebuilds the data source, the renames, the hierarchies and the three core calculations from `shared-data/data/L1-core/` and saves `Meridian-L1-Capstone.twbx`. It does not rebuild the Level 1 dashboards. Two labs reuse small pieces of them and tell you how to rebuild those in five minutes: Lab 07 needs the Level 1 **Store Map** sheet and a **Products** dashboard (its *Rejoining* steps 3–4), and Lab 11 subscribes to a dashboard (any one will do).

## Tools and licences per module

Level 2 is written for **Tableau Desktop 2025.x** (menu names are as of that release; multi-fact relationships need 2024.2 or later, dynamic zone visibility 2022.3 or later). The table says what each lab needs beyond Desktop and what Tableau Public users do instead. Every lab marks its own Public notes with **Tableau Public:** or **[Public]**.

| Module | Needs | Tableau Public | Notes |
|---|---|---|---|
| 01 | Desktop or Public | Everything works (Public auto-updates past 2024.2) | Save to your profile as *Meridian L2 M01*, hidden; no `.tdsx` |
| 02 | **Creator licence + Tableau Prep Builder** for Parts A–E; Tableau Cloud with **Data Management** for the optional Part E (scheduling, linked tasks) | No Prep. Take the Desktop-only path; its SQLite step is Desktop-only, so use the aggregated-extract alternative (step 12b) | Desktop users without Prep take the same Desktop-only path |
| 03–07 | Desktop or Public | Everything works | Lab 07's Drill-into-set dashboard is 1400 × 900, the Level 2 standard |
| 08 | Desktop or Public; spatial functions need an extract (the chain workbook is one) | Everything except the custom geocoding import (Part G steps G1–G3, optional); continue from G4 | `stores.geojson` and the events CSV ship with the course |
| 09 | Desktop or Public | Everything works; Explain Data needs Desktop or web authoring (the lab gives the expected reading) | Python 3 with pandas and numpy is optional, to run `stats_check.py` |
| 10 | **Desktop** for the Performance Recorder and the Workbook Optimizer | No recording: time with a stopwatch (median of three); the Optimizer may be absent, so use the rule list on the deck slide "Running the Workbook Optimizer" by hand. Extract tuning works | Checkpoints are row and mark counts, identical for everyone |
| 11 | **Tableau Cloud site** where you are Site Administrator Creator (trial, developer or student site) plus Desktop; **Data Management** optional (lineage, data quality warnings) | Public has no projects, users, published data sources, refresh, subscriptions, alerts or certification. Do Part F (the *Simulate User* parameter) and read Parts A–E with their *Offline alternative* lines | Tableau Server 2025.x works; differences are marked **Server:** |
| 12 | Desktop (Creator) + the Cloud dev site from Module 11; Prep optional | Everything except RLS testing, subscriptions and alerts; the documented `publishing-plan.md` and a *Test User* parameter earn the same points | The 30-item practice exam needs only this repository |

Students on a Tableau Desktop 14-day trial should plan Modules 10–12 inside the trial window or move to a Creator licence; Public cannot complete Modules 10 and 11 as written.

## Schedules

**12-week schedule (one module a week, about 2.5–3 hours of class time plus homework).**

| Week | Module | In class | Homework |
|---|---|---|---|
| 1 | 01 | Lecture; Lab 01 Parts A–C | Parts D–E and the wrap-up; quiz; install Prep Builder if you have a Creator licence |
| 2 | 02 | Lecture; Lab 02 Parts A–C (Prep) or the Desktop-only path | Part D (outputs added to the Module 1 workbook); Part E if you have Cloud; quiz |
| 3 | 03 | Lecture; Lab 03 Parts A–C | Parts D–E; quiz |
| 4 | 04 | Lecture; Lab 04 Parts A–D | Parts E–G; quiz |
| 5 | 05 | Lecture; Lab 05 Parts A–E | Parts F–H (Pareto, Running Max, padded average); quiz |
| 6 | 06 | Lecture; Lab 06 Parts A–D | Parts E–H; quiz. Check the eight sheet names before Module 07 |
| 7 | 07 | Lecture; Lab 07 Parts A–C | Parts D–F; quiz |
| 8 | 08 | Lecture; Lab 08 Parts A–D | Parts E–G; quiz |
| 9 | 09 | Lecture; Lab 09 Parts A–D | Parts E–G; quiz |
| 10 | 10 | Lecture; Lab 10 Parts A–B (record, then fixes 1–5) | Fixes 6–9, Parts C–D (Optimizer, report); quiz |
| 11 | 11 | Lecture; site preparation; Lab 11 Parts A–B | Parts C–F; quiz |
| 12 | 12 | Capstone launch deck; model check and calculations; pair review | Finish the capstone and the practice exam; submit within two weeks |

**6-week schedule (two modules a week, about 5 hours of class time plus 4–5 hours of homework).** Each session covers two lectures back to back (shortened to 45 minutes each by leaving the in-deck quizzes for homework) and the first half of each lab; students finish both labs and both quizzes before the next session.

| Week | Modules | Note |
|---|---|---|
| 1 | 01 + 02 | Prep Builder must be installed before class; students without it do the Desktop-only path at home. Lab 02 Part D opens the Lab 01 workbook, so finish Lab 01 first |
| 2 | 03 + 04 | Module 03's four field names (First Order Date, Cohort Year, Order Value, Order Value Band) feed Module 04 |
| 3 | 05 + 06 | Module 05's sheet names feed Module 06; Module 06's eight sheet names feed Module 07 |
| 4 | 07 + 08 | Lab 07 reuses the Level 1 Store Map and Products dashboard; starter users rebuild them first (five minutes) |
| 5 | 09 + 10 | Module 10 needs Desktop; Public users do the stopwatch version at home |
| 6 | 11 + 12 | Add the seven Meridian users to the Cloud site before class (Lab 11 site preparation); the capstone is launched in class and submitted two weeks later |

Self-paced learners: budget 3 hours per module and do the modules in order. The file chain does not allow skipping, but every lab has a *Rejoining* section that rebuilds the minimum it needs in 5–20 minutes if a file is lost.

## Grading

| Component | Weight | How it is scored |
|---|---|---|
| Quizzes (Modules 01–11) | 20% | 11 knowledge checks of 12–14 questions, each with an answer key and one-line explanations; average of the best 10 |
| Labs (Modules 01–11) | 40% | Each lab is pass / revise on its checkpoints: every checkpoint number matches `REFERENCE_NUMBERS.md` or the method stated beside it, the required sheet, field and parameter names exist, and the saved `Meridian-L2-MXX.twbx` opens. Instructors may spot-check two checkpoints per lab |
| Capstone (Module 12) | 30% | 100-point rubric in `module-12-capstone/rubric.md` (data model 15, LODs 20, table calcs and charts 20, interactivity and design 15, analytics 10, security and performance 10, publishing and memo 10). Pass 70, distinction 85; one resubmission allowed |
| Practice exam (Module 12) | 10% | 30 Certified Data Analyst-style items (26 knowledge items at 1 point, 4 lab tasks at 2 points: 34 points), self-marked with the key and submitted with the capstone self-check; instructors may spot-check two items |

Quiz questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam and mapped to its domains below.

## Tableau Certified Data Analyst exam mapping

The Certified Data Analyst exam has four domains (weights from the current exam guide; confirm before you book). Level 2 covers all four, building on Level 1.

| Domain | Weight | Modules | Where you practise it |
|---|---|---|---|
| 1. Connect to and transform data (connections, the data model: relationships, joins, unions, blends, multi-fact models; Tableau Prep; extracts and their options; data source filters) | 24% | 01, 02, 10, 11 | Lab 01 (multi-fact model, blend, verification), Lab 02 (Prep flow), Lab 10 fixes 3–4 and the aggregate extract, Lab 11 Part B (data source filter); quizzes 01, 02, 10 |
| 2. Explore and analyze data (LOD expressions, table calculations, sets and parameters, spatial calculations, analytics objects, forecasts, clusters, predictive functions) | 41% | 03, 04, 05, 07, 08, 09 | Labs 03–05 (every checkpoint), Lab 07 Parts A and F, Lab 08 Parts A–D, Lab 09; quizzes 03–05, 07–09 (the largest share of [TDA] questions) |
| 3. Create content (advanced chart types, map layers, dashboards and actions, dynamic zone visibility, formatting, performance of dashboards) | 23% | 06, 07, 08, 10, 12 | Lab 06 (eight charts), Lab 07 (actions and visibility), Lab 08 Parts E–G, Lab 10 Parts B–C, the capstone's five dashboards; quizzes 06, 07, 08 |
| 4. Publish and manage content (publishing workbooks and data sources, permissions, schedules and Bridge, row-level security, subscriptions and alerts, certification, Workbook Optimizer) | 12% | 10, 11, 12 | Lab 10 Part C (Optimizer), Lab 11 (all parts), capstone publishing and RLS test matrix; quiz 11 |

The Module 12 deck closes with an exam section (slides "Tableau Certified Data Analyst: the exam at a glance", "Exam domains and where Levels 1–2 covered them", "A two-week study plan"), and `practice-exam.md` tags every item with its domain (6 · 12 · 8 · 4 items, close to the weights). Students who complete all eleven labs and the capstone have met every objective on the exam guide; the practice exam plus a week of review with the quizzes and the stretch goals is the recommended preparation.

## The file chain

Labs are cumulative. Each lab opens the file saved by the previous one and saves a new packaged workbook (`.twbx`, which bundles the extracts). Tableau Public users save to their profile as "Meridian L2 MXX", hidden, instead.

```
Start   Meridian-L1-Capstone.twbx (or starter/): data source "Meridian Sales" = Sales (58-file union)
        related many-to-one to Products, Stores, Customers, Dates; spaced field names;
        calcs Gross Margin, Margin %, Average Order Value
Lab 01  + Returns (second base table on Products, Stores, Customers, Dates; NOT joined to Sales),
          Category (7-row category.csv) under Products, Targets (Stores, Category, Dates),
          Inventory (Stores, Products, Dates), Employees (Stores); blend source Store Budget 2026;
          calcs Return Rate, Attainment %, Budget Attainment % ─────────► Meridian-L2-M01.twbx + Meridian Sales.tdsx
Lab 02  Prep flow Meridian-L2-M02.tfl → meridian_clean_products / _customers / _store_month .hyper (+ CSVs),
          added to the M01 workbook as data sources Products Clean, Customers Clean, Store Month;
          Meridian Sales untouched ────────────────────────────────────► Meridian-L2-M02.twbx
Lab 03  calcs First Order Date, Cohort Year, Is New Customer, Order Value, Order Value (bin), Order Value Band,
          Store Revenue (INCLUDE), Region Total (EXCLUDE), % of Region, % of Total (fixed);
          sheets Cohorts, New vs Returning, Order Value Histogram, Order Value Bands,
          Avg Store per Region, % of Region, % of Total (fixed) ───────► Meridian-L2-M03.twbx
Lab 04  calcs Orders per Customer, Is Repeat Customer, Repeat Purchase Rate, Customer Status, Lines per Order,
          Customer Lifetime Revenue, CLV Band, High Value, Returns per Customer, Ever Returned;
          parameter CLV Threshold; sheets Repeat Rate, Orders Histogram, Customer Status by Year, Basket Size,
          Category Share, Top Product per Subcategory, CLV Bands, High Value Customers, Returners ──► Meridian-L2-M04.twbx
Lab 05  sheets Rolling 12M, YoY Monthly, Label Last Point, Bump Chart Ranks, Region Top N, Product Pareto,
          Running Max, Moving Avg (Padded); calcs Rolling 12M Revenue, Position, YoY % (12 marks back),
          Category Rank, In Top N, Share of Revenue, Running Share, Running Max, New Record;
          parameter Top N ─────────────────────────────────────────────► Meridian-L2-M05.twbx
Lab 06  sheets Bump: Category Rank by Year, Slope: Region 2024→2025, Waterfall: 2025 Monthly Change,
          Pareto: Products, Gantt: Promo Campaigns, Bullet: Store Revenue vs Target 2025,
          Calendar: 2025 Daily Revenue, KPI Tiles (+ KPI Tiles - Orders, KPI Tiles - Margin) ──► Meridian-L2-M06.twbx
Lab 07  set Selected Regions; parameters Selected KPI, View Mode; calcs Selected Revenue, Selected Share,
          Trend Measure, Show Map, Show Table; dashboard Drill-into-set (1400 × 900);
          sets Top 10 Products, High-Return Products, Top 10 & High Return ──► Meridian-L2-M07.twbx
Lab 08  calcs Store Point, Catchment 50 km, Km to HQ, HQ to Store, Route Length km, YoY % 2025 vs 2024;
          stores.geojson related to Stores; sheets Store Catchment, GeoJSON Points, Distance to HQ, HQ Routes,
          State Revenue, State YoY, State Revenue Bars, Revenue Density; second source Meridian Spatial
          (copy of Meridian Sales + trailhead events) for Trailhead Events, Catchment + Events ──► Meridian-L2-M08.twbx
Lab 09  sheets Revenue Forecast, Discount vs Margin, Store Clusters, Order Value Box Plot, Revenue vs Size,
          Water Sports Months, Category Band; group Store Cluster; parameter Revenue Target ──► Meridian-L2-M09.twbx
Lab 10  Slow Dashboard → Fast Dashboard (1400 × 900); sources Meridian Ops (2024+), Meridian Store Month;
          perf-before.twbx, perf-after.twbx, perf-report.md ─────────► Meridian-L2-M10.twbx
Lab 11  Stores physical layer × security_region_access.csv (join calculation 1 = 1; fields Email, Entitled Region);
          data source filter RLS Filter; published Meridian Sales (RLS) and Meridian Executive (Dev);
          parameter Simulate User ───────────────────────────────────► Meridian-L2-M11.twbx + published data source
Lab 12  dashboards Executive, Sales vs target, Products & returns, Inventory, Customers;
          story Meridian in six points; folders LOD, Table calcs; RLS; published ──► Meridian-L2-Capstone.twbx
```

Conventions that hold across the chain:

- **The data model.** Returns is a second base table related to Products, Stores, Customers and Dates and is never joined to Sales; Targets reaches Products only through the seven-row Category table; Inventory is semi-additive (latest snapshot, never SUM over time). Modules 2–12 build on this model without changing it. Sales (Count) is 169,502 and SUM(Line Total) is $50,613,219.96 in every lab; if either moves, a fact was joined where it should have been related.
- **Names.** Sheet, field, set and parameter names listed above are reused by name in later labs, so spell them exactly as the lab says. Cross-fact LODs fix on the shared dimension table's key (the Customers table's `Customer ID`, written `[Customer ID (Customers)]` when Tableau has to disambiguate), never on the Sales copy.
- **Products are counted by Product ID** (343). Two pairs of products share a name, so a Pareto built on Product Name shows 341 bars and crosses 80% at the 171st; the level's answer is 172 of 343.
- **Dashboards are fixed 1400 × 900** in Level 2 (Modules 7, 10 and 12), larger than Level 1's 1200 × 800, because they carry more objects and are read on a laptop or monitor rather than projected.
- **Row-level security** uses one design from Module 11 onward: `security_region_access.csv` cross-joined into the Stores physical layer on the join calculation `1 = 1`, its fields named `Email` and `Entitled Region`, and the Boolean `RLS Filter` (`[Email] = USERNAME() AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")`) applied as a data source filter.
- **Where the numbers come from.** Every checkpoint is either in `shared-data/REFERENCE_NUMBERS.md` or computed with pandas by the method stated beside it; the extra values are collected in that file's appendix "Values computed by Tableau Level 2 authors". Forecasts and clusters, which Tableau computes with its own algorithms, are checked by shape and membership, and the labs say so.

## How to use this course

**Instructors.** Read `docs/AUTHORING_GUIDE.md` for the conventions and `CURRICULUM.md` for the one-page plan, then each module's `README.md`. The speaker notes in each deck are the full lecture; render the decks once with `node tools/build_all.js tableau/level-2` and present from the `.pptx`. Run the demo slides live, then hand off with the deck's lab slide. During labs, walk the checkpoints: every one is a number students can verify. Collect the `.twbx` (or the Public link) after each lab, and use the capstone's `solution-walkthrough.md` Part 7 for a 20-minute grading pass. Before the course starts, decide the licensing route (see the tools table): Module 2 needs Prep Builder or the Desktop-only path, Module 10 needs Desktop, and Modules 11–12 need a Tableau Cloud site with the seven Meridian users added (Lab 11 site preparation, five minutes). Where your cohort uses Tableau Public, read the Public notes in Labs 02, 08, 10 and 11 before class.

**Self-paced learners.** Work through the modules in order. For each one: read the README, read the deck's speaker notes (they are written to be read, not just heard), do the lab with the checkpoints as your safety net, then take the quiz and mark it with the key. Keep one folder for the whole course with the data, the Prep outputs and every `Meridian-L2-MXX.twbx`; if you lose a file, use the next lab's *Rejoining* section. Stretch goals are optional but map closely to exam questions. Expect about 3 hours per module and 6–8 hours for the capstone, do the practice exam after the capstone, and do not open `solution-walkthrough.md` until you have submitted.

**Everyone.** We cannot run Tableau inside this repository, so screenshots are described rather than included, menus are named as of Tableau 2025.x, and any feature that is version- or licence-dependent is flagged in the text. If a menu label differs on your version, the lab describes where to look as well as what it is called.
