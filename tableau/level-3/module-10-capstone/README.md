# Module 10: Level 3 capstone — Meridian Enterprise Analytics

**Course:** Tableau · Level 3 · Module 10 (capstone)
**Format:** graded architecture project, done independently or in pairs, with an architecture review, a 15-minute presentation and a practice exam on enterprise topics
**Time:** self-paced 10–12 hours; in class 3 × 3-hour working sessions plus a presentation session
**Start from:** everything you built in Modules 01–09: the certified *Meridian Sales (Certified)* published source with its incremental extract and data policy (M01), the scheduled Prep flow with the `rfm_score.py` script step and the `build_hyper.py` / `publish_datasource.py` scripts (M02), `Meridian-Design-System.twbx` and the *Meridian Template* with dynamic zones (M03), the scaffold calcs in `calcs.txt` (M04), the embed page, REST / Metadata / VizQL Data Service scripts and the `.trex` extension (M05), the Pulse metrics spec (M06), the governance pack (M07), the TabPy churn model (M08) and the Tableau-vs-Power BI cheat sheet and platform memo (M09)
**Deliver:** the folder `Meridian-L3-Capstone/`: an architecture document, a working build on your Tableau Cloud site (or the documented fallbacks), five Pulse metrics, an embedded delivery page with automation scripts, a governance pack, a 15-minute presentation and a one-page runbook

## What this module is

Modules 01–09 each built one piece of an enterprise Tableau platform for Meridian Outfitters under guidance. The capstone asks you to assemble the pieces into **one architecture** and defend it. Sam Kowalczyk (IT / Data Platform lead) and Dana Whitfield (CEO) have written the brief together: Sam wants a platform that refreshes itself, enforces one security rule in one place, and can be run by someone who is not you; Dana wants the executive and regional views, the Pulse digest on her phone, and an embedded page for the board portal.

Nothing in the capstone is new. Every requirement names the module that taught it. What is new is the whole: a data flow that runs on a schedule and proves its incremental refresh with a known file; a certified source whose row-level security is tested as seven users and whose numbers match `REFERENCE_NUMBERS.md`; dashboards built from the design-system template rather than from scratch; calculations that survive a scaffold; a churn score that is operationalised and interpreted honestly; metrics people follow; a delivery page and scripts that someone else can run with `--dry-run` first; and a governance pack that says who may publish, certify and delete. On top of all of it sits an **architecture document** with a diagram, the options you rejected, the security model, refresh and latency targets, a licensing sketch and the risks.

The module also closes Level 3's certification thread: the deck recaps the **Tableau Certified Data Analyst** exam from Level 2 and maps what comes next (Server / Cloud administration certification, Tableau Blueprint, the community). `practice-exam.md` has 20 scenario questions on enterprise topics.

## Learning objectives

By the end of this module you will be able to:

1. **Design and document** an end-to-end Tableau architecture for Meridian (sources → Prep → certified published sources → templates → Pulse, embedded and API consumers) with a Mermaid diagram, the options considered, the security model, refresh and latency targets, a licensing sketch and a risk register.
2. **Build and prove** the data platform: a parameterized, incremental Prep flow with a script step on a Conductor schedule that feeds a certified published source with an incremental extract and a data policy or data source RLS, verified against reference numbers and tested as seven users.
3. **Assemble** template-based dashboards from the design system with dynamic zones and an accessibility pass, including scaffold, dynamic-range and regex calculations and a TabPy-powered churn-risk view, and **interpret** the model's output responsibly.
4. **Deliver** the platform beyond the browser: five Pulse metrics with a spec and digest, an embedded page authenticated with a connected-app JWT, a dry-run-capable REST automation script and a Metadata API lineage query.
5. **Govern** it: a standards document, the certification checklist applied to your own source, a project and permission design, a content lifecycle policy and a Dev → Prod migration plan.
6. **Present** the architecture to a review panel in 15 minutes and **hand it over** with a one-page runbook covering the four incidents an operator will meet first.

## Prerequisites

- Modules 01–09 completed with their deliverables saved. If one is missing, `project-brief.md` section 4 says how to rebuild the minimum for each.
- Tableau Desktop 2025.x (Creator), Tableau Prep Builder, a Tableau Cloud site with a Creator seat. **Data Management** (virtual connections, data policies, Prep Conductor) and a reachable **TabPy** server are used where available; the brief names a documented fallback for each that earns the same points. Tableau Public cannot host most of this capstone; students without a Cloud site should ask for a trial site before starting.
- Python 3 with `pandas`, `tableauserverclient`, `pantab` (optional), `PyJWT` for the connected app; a code editor.
- Data: all of `shared-data/data/` (`L1-core/`, `L2-analyst/`, `L3-enterprise/`, `database/meridian.db`) plus the Module 01, 02, 04, 07 and 08 `snippets/`.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | The launch deck (20 spec slides, 21 rendered): purpose, the brief from Sam and Dana, deliverables, rubric, build order, reference architecture, architecture review protocol, presenting in 15 minutes, failure modes, what comes after |
| `project-brief.md` | The stakeholder brief, the six deliverables with expected values, constraints, how to rejoin per module, the submission checklist and folder layout |
| `rubric.md` | The 100-point rubric (7 areas, 24 criteria, four levels each), the self-check and the panel scorecard |
| `solution-walkthrough.md` | Reference architecture with Mermaid diagram, decisions and why, every artifact with expected values, the RLS test matrix, refresh and Conductor schedule design, cost and licensing sketch, the runbook, a 30-minute grading walkthrough. **Students: do not open until you have submitted.** |
| `practice-exam.md` | 20 scenario questions on enterprise Tableau topics with an answer key and explanations |

There is no `lab.md` or `quiz.md`; the brief, the rubric and the practice exam replace them.

## How it is assessed

The capstone is worth **30% of the Level 3 grade** (quizzes 20%, labs 40%, the practice exam 10%; see the level guide `tableau/level-3/README.md`), scored out of 100 with `rubric.md`:

| Area | Points |
|---|---|
| Architecture document | 20 |
| Data platform (flow, certified source, RLS, incremental) | 20 |
| Dashboards & calculations | 15 |
| Analytics & AI (Pulse, TabPy) | 10 |
| Delivery & automation (embed, REST, Metadata) | 15 |
| Governance & security | 10 |
| Presentation & runbook | 10 |

Passing is 70; 85+ is distinction. A grader checks a submission in about 30 minutes with Part 9 of the walkthrough. The 15-minute presentation **is** scored (area G) and is given to a panel of two: an instructor and a peer who plays Sam. The practice exam carries the remaining 10%: take it once under time (40 minutes) and mark it with its key; instructors may collect the score sheet.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Sitting 1 (3 h): read the brief and rubric; draft the architecture document (context, options, diagram); verify the certified source and the Prep flow; run the incremental test. Sitting 2 (3 h): template dashboards from the design system, scaffold calcs, churn view; Pulse metrics and spec. Sitting 3 (3 h): embed page with JWT, REST script with dry run, Metadata query; governance pack. Sitting 4 (1–3 h): runbook, presentation, self-check; rehearse to 15 minutes; practice exam. |
| In class, session 1 (3 h) | 0:00 deck and Q&A (45 min) · 0:45 architecture document workshop in pairs: options table and diagram (60 min) · 1:45 data platform: flow, certified source, RLS test matrix (75 min). Homework: finish the platform and the incremental proof. |
| In class, session 2 (3 h) | 0:00 template dashboards and calcs (80 min) · 1:20 churn view and Pulse metrics (60 min) · 2:20 architecture review round 1 in triads (40 min). Homework: delivery layer. |
| In class, session 3 (3 h) | 0:00 embed, REST, Metadata clinic (70 min) · 1:10 governance pack and runbook (60 min) · 2:10 architecture review round 2 against the rubric (50 min). Homework: presentation, self-check, submit. |
| Presentation session | 15 minutes per student or pair plus 5 minutes of panel questions; the panel scores area G live with the scorecard in `rubric.md`. |

## How it fits the Meridian story

Level 1 gave Dana a dashboard. Level 2 gave the leadership team one secured, multi-fact workbook. Level 3 moved the work off one analyst's laptop: Sam's team now owns a virtual connection and a data policy (M01), the flow runs on Conductor and scores customers with Python (M02), every dashboard looks like one team built it (M03), the calculations handle months with no sales and promotions in progress (M04), the board portal embeds the dashboard and scripts refresh and export it (M05), Dana follows metrics in Pulse (M06), a governance pack says who may do what (M07), a churn model runs in TabPy (M08), and the platform choice has been argued honestly against Power BI (M09). The capstone is the moment Sam asks: "Draw me the whole thing, prove it works, and write down how to run it when you are on holiday." That is the architect's job, and it is what the review panel will grade.

## What comes after

The deck's final table maps the routes from here: the Tableau Certified Data Analyst exam (recapped from Level 2) if you have not sat it; the Tableau Server Certified Associate or Cloud administration path for the operations side; Tableau Blueprint as the governance framework to adopt at work; and the community (Tableau Public, user groups, DataFam forums, the Developer Program) for the parts no course covers.
