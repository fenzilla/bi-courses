# Module 12: Level 2 capstone — Meridian Executive Analytics

**Course:** Tableau · Level 2 · Module 12 (capstone)
**Format:** graded project, done mostly independently, with a practice certification exam
**Time:** self-paced 6–8 hours; in class 2 × 3-hour working sessions plus homework to finish and submit
**Start from:** `Meridian-L2-M11.twbx` (the multi-fact *Meridian Sales* data source: Sales, Returns, Targets, Inventory, Employees, Category bridge and the security table; the optional Module 2 Prep flow; about ten LODs; the Module 5 table-calc sheets; the eight Module 6 charts; the Module 8 map sheets; the Module 9 forecast and clusters; the Module 7 set and parameter actions with dynamic zone visibility; performance-tuned in Module 10; published with an RLS entitlement filter in Module 11)
**Deliver:** `Meridian-L2-Capstone.twbx`, a published Tableau Cloud workbook with a subscription and an alert (or Tableau Public plus a documented plan), a one-page findings memo, a one-page data source document, and a self-check

## What this module is

Modules 1–11 each added one Level 2 capability to the Meridian workbook under guidance. The capstone removes the guidance. Dana Whitfield (CEO), Marcus Oyelaran (VP Retail Operations), Lena Okafor (Finance Controller) and Priya Natarajan (Head of E-commerce) have each written a request, and Dana wants them answered in **one secured workbook**: five dashboards (Executive; Sales vs target; Products & returns; Inventory; Customers), a six-point story, row-level security by region, a performance budget, and a memo that says what the numbers mean.

Nothing in the capstone is new. Every requirement names the module that taught it. What is new is the whole: a multi-fact model where grain errors show up as wrong numbers, LODs and table calculations chosen for a reason, advanced charts that fit their question, analytics that are read rather than decorated, security that is tested, and a workbook that opens in under five seconds.

The module also closes Level 2's certification thread. The deck maps Levels 1–2 to the **Tableau Certified Data Analyst** exam domains, and `practice-exam.md` has 30 exam-style questions, including four hands-on lab tasks on the Meridian data.

## Learning objectives

By the end of this module you will be able to:

1. **Translate** four stakeholders' questions into a dashboard plan, a calculation inventory and a data model, and **defend** the grain decisions (ratio of sums for attainment; latest snapshot for inventory).
2. **Write and verify** at least eight LOD expressions (cohort, order value, repeat rate, basket, lifetime value, nested top product, cross-fact returns, latest snapshot) against reference values.
3. **Build** at least six advanced table calculations and six advanced chart types with deliberate Compute Using, and **show** they survive the dashboard's filters.
4. **Assemble** five fixed-size dashboards with a layered map, a seasonal forecast, a saved cluster, a set action with proportional brushing, a parameter action and dynamic zone visibility.
5. **Secure and tune** the workbook: an entitlement-table data source filter tested for every user, a clean Workbook Optimizer report and a Performance Recorder before/after.
6. **Publish** to Tableau Cloud with a subscription and a data-driven alert, **write** a six-insight memo and a one-page data source document, and **present** the workbook in eight minutes.

## Prerequisites

- Modules 1–11 completed with `Meridian-L2-M11.twbx` saved. If you do not have it, `project-brief.md` section 4 rebuilds the minimum in about 90 minutes.
- Tableau Desktop 2025.x (Creator) and a Tableau Cloud dev site (Module 11). **Tableau Public** works for everything except RLS testing, subscriptions and alerts; the brief gives a documented-plan alternative worth the same points. Tableau Prep is optional.
- Data: `shared-data/data/L1-core/` and `L2-analyst/`; `L3-enterprise/stores.geojson` optional for spatial points. No other Level 3 data.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `module-12-capstone-slides.pptx` | The rendered launch deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `deck.json` | The launch deck spec (22 slides, 23 rendered): purpose, the four briefs, deliverables, rubric, build order, performance budget, pitfalls, presenting, the Certified Data Analyst exam (format, domain mapping, study plan), what Level 3 adds |
| `project-brief.md` | The four stakeholder requests, the required deliverables with expected values, constraints, how to rejoin, the submission checklist |
| `rubric.md` | The 100-point rubric (7 areas, 26 criteria, four levels each) and the self-check version |
| `solution-walkthrough.md` | Reference solution: data source design, every calculation with expected values, dashboards sheet by sheet with actions, the RLS test matrix, performance checks, the six memo findings, a 20-minute grading walkthrough. **Students: do not open until you have submitted.** |
| `practice-exam.md` | 30 Tableau Certified Data Analyst–style questions (26 knowledge items and 4 hands-on lab tasks on Meridian data), tagged by domain, with an answer key and explanations |

There is no `lab.md` or `quiz.md`; the brief, the rubric and the practice exam replace them.

## How it is assessed

The capstone is worth **30% of the Level 2 grade** (quizzes 20%, labs 40%, practice exam 10%), scored out of 100 with `rubric.md`:

| Area | Points |
|---|---|
| Data model | 15 |
| LOD expressions | 20 |
| Table calculations & advanced charts | 20 |
| Interactivity & design | 15 |
| Analytics (forecast, cluster, judgement) | 10 |
| Security & performance | 10 |
| Publishing, memo & documentation | 10 |

Passing is 70; 85+ is distinction. A grader checks a submission in about 20 minutes with Part 7 of the walkthrough. In a cohort the eight-minute presentation and the peer review are required but not scored. The practice exam is the remaining 10%: score it with its key (34 points) and submit the score with your self-check; instructors may spot-check two items.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Sitting 1 (2 h): read the brief and rubric; verify the data model on one totals sheet; write and check the LODs and table calcs. Sitting 2 (2 h): the six advanced charts, the map, forecast and cluster; Executive and Sales vs target dashboards with the parameter and set actions. Sitting 3 (2 h): the other three dashboards, dynamic zone visibility, story; RLS filter and test matrix; Optimizer and Performance Recorder. Sitting 4 (1–2 h): publish, subscription, alert; memo, data source document, self-check; practice exam. |
| In class, session 1 (3 h) | 0:00 deck and Q&A (40 min) · 0:40 model check and calculations (60 min) · 1:40 charts, map, analytics (80 min). Homework: finish the sheets. |
| In class, session 2 (3 h) | 0:00 dashboards and actions (80 min) · 1:20 RLS, performance, publish (60 min) · 2:20 pair review against the rubric (40 min). Homework: memo, documentation, self-check, submit; practice exam before the next session. |

## How it fits the Meridian story

In Level 1 Dana got a sales workbook and asked, at the end, for the things it could not do: true per-customer metrics, target attainment, returns. Level 2 answered those one module at a time: Marcus's four new tables in Module 1, Tomás's cleaned product export in Module 2, the LODs Priya's customer questions needed in Modules 3–4, Marcus's rolling and ranked views in Module 5, the eight charts in Module 6, the drill-into-set dashboard in Module 7, the store map in Module 8, the forecast and clusters in Module 9, a workbook that loads fast in Module 10, and Sam's published, secured data source in Module 11. Now the four stakeholders want it all in one place, and each regional manager wants to see only their region. That is the capstone, and it is the shape of the Certified Data Analyst's job.

## What comes next

Level 3 (Enterprise) adds the 300,000-row web sessions table, currency conversion with exchange rates and a what-if parameter, Hyper API and incremental extracts, virtual connections and data policies, TabPy and the SCRIPT_ functions, embedding and the REST API, and Tableau Pulse and Agent. The performance and security habits you built here are its prerequisites.
