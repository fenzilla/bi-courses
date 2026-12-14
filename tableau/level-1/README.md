# Tableau Level 1: Foundations (Desktop Specialist level)

**Audience:** Excel-literate business users with no Tableau experience.
**Outcome:** connect to data, shape it, analyze it, build an interactive dashboard, publish it, and sit the Tableau Desktop Specialist exam with confidence.
**Time:** 12 modules × (60 min lecture + 60–90 min lab + 15 min quiz) plus a 4–6 hour capstone, about 30 hours in all.
**Data:** `shared-data/data/L1-core/` (Meridian Outfitters, synthetic, identical for every student). Reference totals live in `shared-data/REFERENCE_NUMBERS.md`; the field definitions in `shared-data/DATA_DICTIONARY.md`.

Everything in this level tells one story. You are a new analyst at Meridian Outfitters, a US outdoor-gear retailer with 39 stores, an online shop and $50,613,219.96 of sales since January 2022. Each lab is a request from a named stakeholder (Dana Whitfield, CEO; Marcus Oyelaran, VP Retail Operations; Priya Natarajan, Head of E-commerce; Tomás Reyes, Merchandising Director; Lena Okafor, Finance Controller; Sam Kowalczyk, IT / Data Platform lead), and every lab opens the workbook the previous lab saved.

## Syllabus

| # | Module | Lecture (60 min) | Lab (stakeholder → deliverable) | Checkpoint you can verify |
|---|---|---|---|---|
| 01 | [The Tableau ecosystem](module-01-ecosystem/) | Product family, licences, workflow, Desktop UI tour | Dana: install, connect to `sales_all.csv`, first bar chart → `Meridian-L1-M01.twbx` | Total revenue $50,613,219.96 |
| 02 | [Connecting to data](module-02-connecting/) | Connectors, Data Source page, live vs extract, unions, joins, relationships | Sam: wildcard-union 58 monthly files, relate to Products / Stores / Customers / Dates, rename every field, extract → `Meridian-L1-M02.twbx` and `Meridian Sales.tdsx` | 169,502 rows from 58 files; Online $21,886,208.83 |
| 03 | [Data preparation in Desktop](module-03-data-prep-in-desktop/) | Types and roles, default properties, aliases, hierarchies, groups, bins, sets, Data Interpreter, split, pivot | Tomás and Lena: clean a raw product export, enrich Meridian Sales (Product and Location hierarchies, Brand Type group), pivot the budget file → `Meridian-L1-M03.twbx` | 361 rows → 343 products; 13 null Unit Cost rows (12 products); budget 480 rows |
| 04 | [The grammar of Tableau](module-04-grammar-of-tableau/) | Dimensions vs measures, discrete vs continuous, aggregation, level of detail, Marks card, Show Me, sorting, Measure Names/Values, dates | Dana: ten views, one rule each → `Meridian-L1-M04.twbx` | COUNTD(Customer ID) 22,726; AVG(Line Total) $298.60 |
| 05 | [Core chart types](module-05-core-charts/) | Choosing a chart, bars, lines, dual axis, scatter, highlight table, treemap, maps | Marcus: Revenue Trend, Revenue by Category, Category × Year, Units vs Margin, Store Map, Revenue & Margin %, Subcategory Treemap → `Meridian-L1-M05.twbx` | Jul 2025 $1,590,105.83; Margin % 46.02% |
| 06 | [Filters, sorting and parameters](module-06-filters-sorting-parameters/) | Filter types, order of operations, context filters, filter cards, parameters, nested sort | Priya: Region filter on every sheet, Top N Products with the `Top N` parameter, `Select Measure` → `Meridian-L1-M06.twbx` | Mountain top product in context: Storm Paddle 160 $83,201.40 |
| 07 | [Calculated fields I](module-07-calculated-fields/) | Editor, row-level vs aggregate, number / string / date / logical functions, type conversion, folders | Lena: 11 new calculations in a **Calculations** folder (14 in all) → `Meridian-L1-M07.twbx` | AOV $465.64; Discount Amount $3,982,066.65; FY2026 $12,961,664.15 |
| 08 | [Table calculations](module-08-table-calculations/) | Quick table calcs, Compute Using, partitioning vs addressing, nesting, LOOKUP filters | Marcus and Tomás: Running Total, YoY Growth, % of Total by Year, Store Rank in Region, 3-Month Moving Avg, Pareto Preview → `Meridian-L1-M08.twbx` | Water Sports 39.23% of 2025; 22 of 35 subcategories reach 80% |
| 09 | [Dashboards](module-09-dashboards/) | Size, containers, objects, filter cards, legends, actions, device layouts | Marcus: KPI tiles, **Sales Overview** and **Products** dashboards with filter, highlight and URL actions → `Meridian-L1-M09.twbx` | Water Sports selected → $19.8M; Mountain → $4,652,022.13 |
| 10 | [Formatting and visual best practices](module-10-formatting-best-practices/) | Format hierarchy, number formats, colour and `Preferences.tps`, tooltips, reference lines, annotations, axes, titles, anti-patterns, accessibility | Marcus: Meridian theme, Viz in Tooltip, target line, July 2025 annotation, critique and rebuild → `Meridian-L1-M10.twbx` | Average category line $7,230,460 |
| 11 | [Stories, publishing and sharing](module-11-stories-publishing/) | Stories, Tableau Public, Cloud vs Server, publishing, permissions, refresh and Bridge, subscriptions, alerts, exports | Dana, Sam and Lena: five-point Meridian Growth Story, publish, publish the data source, exports → `Meridian-L1-M11.twbx` + published viz | Online share 36.04% (2022) → 49.00% (2026) |
| 12 | [Capstone: Meridian Sales Performance](module-12-capstone/) | Brief, rubric, build order, presenting, Desktop Specialist exam prep | Dana: three dashboards, a story, ≥12 calculated fields (≥3 table calcs), parameters, actions, published, findings memo → `Meridian-L1-Capstone.twbx` | Online Revenue Share 43.24%; Revenue per Store $1,265,330.50 |

Each module folder holds `README.md` (overview, objectives, file list), `deck.json` (the lecture spec) and its rendered `module-XX-<slug>-slides.pptx`, `lab.md` and `quiz.md`; Modules 07, 08 and 10 add a `snippets/` folder, and Module 12 replaces the lab and quiz with `project-brief.md`, `rubric.md` and `solution-walkthrough.md`. Decks are rendered with `node tools/build_all.js tableau/level-1` from the repository root; do not edit the `.pptx` files by hand.

## Setup: Tableau Public, Desktop trial or Creator licence

All three work for the whole level. Pick one at the start and stay with it; switching mid-course means re-saving the workbook chain.

| | Tableau Public (free) | Tableau Desktop 14-day trial | Tableau Desktop with a Creator licence |
|---|---|---|---|
| Cost | Free, needs a public.tableau.com account | Free for 14 days, needs an email | Paid, or provided by your employer or school |
| Connects to | Files (CSV, Excel, JSON) and a few web sources such as Google Sheets | Everything, including databases and Tableau Cloud | Everything |
| Saves to | Your Tableau Public profile only (extracts always; no local `.twbx` unless you download it from the browser) | Local `.twb` / `.twbx` | Local `.twb` / `.twbx` and Tableau Cloud / Server |
| Publishing | Tableau Public only (hide the viz from your profile) | Tableau Public, or Tableau Cloud if you also have a Cloud trial or site | Tableau Public and Tableau Cloud / Server |
| Best for | Self-paced learners with no budget | Cohorts that finish in under two weeks, or learners who then move to Public | Employees who will keep using Tableau |

**Installation** is Part A of Lab 01, with both routes written out step by step.

**Where the labs diverge for Tableau Public users.** Every lab marks the differences with a line starting **Tableau Public:** or **[Public]**. In short:

- **Saving (every lab).** "Save as `Meridian-L1-MXX.twbx`" means **File → Save to Tableau Public As…**, name it "Meridian L1 MXX", then turn off *Show Viz on Profile*. Download the `.twbx` from the browser if you want a local copy. Public converts every connection to an extract when you save, so the "create an extract" steps in Labs 02 and 03 happen on their own.
- **Lab 02.** The *Save Extract As* dialog does not appear, and **Add to Saved Data Sources** (`Meridian Sales.tdsx`) is not available; skip that step.
- **Lab 09.** The **Download** object (a stretch goal) is not available in Public.
- **Lab 11.** Part B has a Tableau Public path (publish, hide from profile, disable download, copy the embed code) and a Tableau Cloud path (project, Publish Workbook, web authoring, subscription, data-driven alert, Bridge). Public users take the first; Part C's "publish the data source" becomes saving a `.tdsx`. There is also an offline alternative for learners with neither account.
- **Capstone.** Publishing to Public (hidden) and to Cloud are graded identically; a `publishing-notes.md` plus PDF exports is the offline fallback.

Desktop trial users who run past 14 days can install Tableau Public and open their `.twbx` files there; everything in Level 1 fits inside Public's limits (15 million rows per data source, 10 GB per account).

## Schedules

**12-week schedule (one module a week, about 2.5 hours of class time plus homework).**

| Week | Module | In class | Homework |
|---|---|---|---|
| 1 | 01 | Lecture; Lab 01 Parts A–D | Lab 01 Parts E–F; quiz |
| 2 | 02 | Lecture; Lab 02 Parts A–C | Lab 02 Parts D–E (rename table, extract); quiz |
| 3 | 03 | Lecture; Lab 03 Part A | Lab 03 Parts B–C; quiz |
| 4 | 04 | Lecture; Lab 04 views 1–6 | Views 7–10; quiz |
| 5 | 05 | Lecture; Lab 05 Part A | Lab 05 Part B; quiz |
| 6 | 06 | Lecture; Lab 06 Parts A–C | Parts D–F; quiz |
| 7 | 07 | Lecture; Lab 07 Parts A–C | Part D; quiz |
| 8 | 08 | Lecture; Lab 08 Parts A–E | Parts F–G; quiz |
| 9 | 09 | Lecture; Lab 09 Parts A–C | Parts D–E; quiz |
| 10 | 10 | Lecture; Lab 10 Parts A–G | Part H (critique); quiz |
| 11 | 11 | Lecture; Lab 11 Parts A and D | Parts B–C (publishing); quiz |
| 12 | 12 | Capstone launch deck; data source check and calculations; pair review | Finish the capstone; submit within two weeks |

**6-week schedule (two modules a week, about 5 hours of class time plus 3–4 hours of homework).** Each session covers two lectures back to back (shortened to 45 minutes each by skipping the in-deck quizzes, which students do at home) and the first half of each lab; students finish both labs and both quizzes before the next session.

| Week | Modules | Note |
|---|---|---|
| 1 | 01 + 02 | Install before class if possible (Lab 01 Part A). The Module 02 rename table is homework |
| 2 | 03 + 04 | Module 03 Part C (pivot) can be skipped in class and done at home |
| 3 | 05 + 06 | The seven Module 05 sheets must be named exactly; check them before starting Module 06 |
| 4 | 07 + 08 | Module 08's five sheet names feed the Module 09 dashboard |
| 5 | 09 + 10 | Module 10 Part H (critique) works well as a group discussion |
| 6 | 11 + 12 | Module 11 Parts B–C at home; the capstone is launched in class and submitted two weeks later |

Self-paced learners: budget 2.5 hours per module and do the modules in order; the file chain does not allow skipping, but every lab has a *Rejoining* section that rebuilds the minimum you need in 5–15 minutes if a file is lost.

## Grading

| Component | Weight | How it is scored |
|---|---|---|
| Quizzes (Modules 01–11) | 20% | 11 knowledge checks of 12–13 questions, each with an answer key and one-line explanations; average of the best 10 |
| Labs (Modules 01–11) | 40% | Each lab is pass / revise on its checkpoints: every checkpoint number matches `REFERENCE_NUMBERS.md` (or the method stated beside it) and the saved `Meridian-L1-MXX.twbx` opens. Instructors may spot-check two checkpoints per lab |
| Capstone (Module 12) | 40% | 100-point rubric in `module-12-capstone/rubric.md` (data source 15, calculations 20, charts and table calcs 20, dashboards 20, design 15, publishing and memo 10). Pass 70, distinction 85; one resubmission allowed |

Quiz questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam and mapped to its domains below.

## Tableau Desktop Specialist exam mapping

The Desktop Specialist exam has four domains. Level 1 covers all four; the table shows where each is taught and which quiz questions rehearse it.

| Domain | Weight | Modules | Where you practise it |
|---|---|---|---|
| 1. Connecting to and preparing data (connections and extracts, data model: relationships and joins, unions, data properties: rename, hide, change type, default properties) | 25% | 02, 03 | Lab 02 (union, relationships, extract, renames), Lab 03 (types, roles, aliases, hierarchies, groups, bins, sets, Data Interpreter, split, pivot); quizzes 02 and 03 |
| 2. Exploring and analyzing data (charts, dates, filters, sorting, parameters, calculated fields, table calculations, maps, Show Me) | 35% | 04, 05, 06, 07, 08 | Labs 04–08; quizzes 04–08 (the largest share of [TDS] questions) |
| 3. Sharing insights (dashboards, objects, actions, device layouts, stories, publishing, exporting, file types) | 25% | 09, 10, 11 | Labs 09–11; quizzes 09–11 |
| 4. Understanding Tableau concepts (dimensions vs measures, discrete vs continuous, aggregation, order of operations, worksheet vs dashboard vs story, Cloud vs Server, licences, file types) | 15% | 01, 04, 06, 08 | Quiz 01 (products, licences, `.twb` vs `.twbx`), Lab 04 (grammar), Lab 06 (order of operations), Lab 08 (table calcs run last) |

The Module 12 deck closes with an exam summary (slides "Tableau Desktop Specialist: the exam at a glance", "Exam domains, weights and where this level covered them", "Study tips for the Specialist exam"). Students who complete all twelve labs have met every objective on the exam guide; a week of review with the quizzes and the stretch goals is the recommended preparation.

## The file chain

Labs are cumulative. Each lab opens the file saved by the previous one and saves a new packaged workbook (`.twbx`, which bundles the extract). Tableau Public users save to their profile as "Meridian L1 MXX" instead.

```
Lab 01  sales_all.csv ─────────────► Meridian-L1-M01.twbx   (raw CSV field names: OrderDate, LineTotal)
Lab 02  + sales_monthly/ (58 files), products, stores, customers, dates
        → data source "Meridian Sales", fields renamed with spaces,
          Module 1 sheets and source removed ──► Meridian-L1-M02.twbx + Meridian Sales.tdsx
Lab 03  + Products Raw, Store Budget 2026 sources; Product and Location hierarchies,
          Brand Type group, Unit Price (bin), Top 10 set ─────────────► Meridian-L1-M03.twbx
Lab 04  ten grammar sheets ─────────────────────────────────────────► Meridian-L1-M04.twbx
Lab 05  Revenue Trend, Revenue by Category, Category × Year, Units vs Margin, Store Map,
          Revenue & Margin %, Subcategory Treemap; calcs Gross Margin, Margin % ──► Meridian-L1-M05.twbx
Lab 06  Region filter (context), Top N Products, parameters Top N and Select Measure,
          calc Selected Measure, Subcategory Ranking ───────────────► Meridian-L1-M06.twbx
Lab 07  Calculations folder (14 fields) ────────────────────────────► Meridian-L1-M07.twbx
Lab 08  Running Total, YoY Growth, % of Total by Year, Store Rank in Region,
          3-Month Moving Avg, Pareto Preview, % of Total (no Accessories) ──► Meridian-L1-M08.twbx
Lab 09  KPI Revenue / KPI Margin % / KPI Orders / KPI AOV; dashboards Sales Overview, Products ──► Meridian-L1-M09.twbx
Lab 10  Meridian theme, Store Monthly Trend (tooltip), Monthly Target parameter,
          Region Title, Finance Sales View (clean) ─────────────────► Meridian-L1-M10.twbx
Lab 11  Revenue by Year, Seasonality by Category, Online Share by Year, KPI Revenue (alert),
          story Meridian Growth Story; published ───────────────────► Meridian-L1-M11.twbx + viz URL
Lab 12  Executive summary, Products & brands, Stores & customers; story Meridian in five points ──► Meridian-L1-Capstone.twbx
```

Three conventions hold across the chain:

- **Field names.** Module 01 uses the raw CSV headers. Lab 02 Part D renames every field with spaces (`Order Date`, `Line Total`, `Store ID`, `Product Name`, `Birth Date`, …; the full table is in that step) and converts `Product ID` to a dimension. Modules 03–12 use the spaced names everywhere. The two extra sources Module 03 adds (Products Raw, Store Budget 2026) keep their own files' headers.
- **The data source** is called **Meridian Sales** from Lab 02 onward: one logical table *Sales* (a wildcard union of `sales_monthly/sales_*.csv`) related many-to-one to *Products*, *Stores*, *Customers* and *Dates*, stored as an extract. No later module adds a connection to it, and the capstone forbids new data sources.
- **Sheet, field and parameter names** are reused by name in later labs, so spell them exactly as the lab says. If a file is lost, the *Rejoining* section of the next lab rebuilds what that lab needs.

## How to use this course

**Instructors.** Read `docs/AUTHORING_GUIDE.md` for the conventions, then each module's `README.md`. The speaker notes in each deck are the full lecture; render the decks once with `node tools/build_all.js tableau/level-1` and present from the `.pptx`. Run the demo slides live, then hand off to the lab with the deck's lab slide. During labs, walk the checkpoints: every one is a number students can verify against `shared-data/REFERENCE_NUMBERS.md` (the appendix "Values computed by Tableau Level 1 authors" holds the extra ones). Collect the `.twbx` (or the Public link) after each lab, and use the capstone's `solution-walkthrough.md` for a 15-minute grading pass. Where your cohort uses Tableau Public, read the Public notes in Labs 02, 09 and 11 before class.

**Self-paced learners.** Work through the modules in order. For each one: read the README, read the deck's speaker notes (they are written to be read, not just heard), do the lab with the checkpoints as your safety net, then take the quiz and mark it with the key. Keep one folder for the whole course with the data and every `Meridian-L1-MXX.twbx`; if you lose a file, use the next lab's *Rejoining* section. Stretch goals are optional but map closely to exam questions. Expect about 2.5 hours per module and 5 hours for the capstone, and do not open `solution-walkthrough.md` until you have submitted.

**Everyone.** We cannot run Tableau inside this repository, so screenshots are described rather than included, menus are named as of Tableau 2025.x, and any feature that is version- or licence-dependent is flagged in the text. If a menu label differs on your version, the lab describes where to look as well as what it is called.
