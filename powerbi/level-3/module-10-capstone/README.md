# Module 10: Level 3 capstone — Meridian Enterprise Analytics Platform

**Course:** Power BI · Level 3 · Module 10 (capstone)
**Format:** graded architecture-and-build project, done independently, defended in a 15-minute panel presentation
**Time:** self-paced 10–12 hours; in class 3 × 3-hour sessions plus the presentation
**Start from:** `Meridian-L3-M09.pbip` (composite model with the web-sessions aggregation, incremental refresh on Sales, the Module 4 patterns, the Module 5 time variants, OLS, BPA-clean, Copilot-prepared), the published **Meridian Enterprise Model**, **Meridian Executive** and **Meridian Store P&L** in **Meridian Analytics (Dev)**, and your Fabric items from Modules 2, 6, 7 and 8 (lakehouse `meridian_lh`, pipelines, `Meridian-Store-PnL.rdl`, `Meridian-L3-M07-scripts/`, `governance/`)
**Deliver:** the Git repository `Meridian-L3-Capstone/` (architecture document, working build, reports, automation, governance pack, runbook, self-check) and a 15-minute architecture presentation

## What this module is

Modules 1–9 each added one enterprise capability to the Meridian model. The capstone asks you to assemble them into a **platform** and to write down why it is shaped the way it is. Sam Kowalczyk (IT / Data Platform) wants one governed path for data, one certified model, thin reports, automated refresh with failure handling, and a cost he can defend to the finance committee. Dana Whitfield (CEO) wants the Monday numbers to agree, the store P&L in managers' inboxes on the 1st, and Copilot answers she can trust.

This is an **architecture capstone, not a report capstone.** The Level 1 and Level 2 capstones were graded mostly on pages and measures; here reports are 10 of 100 points. The other 90 are the architecture document, the data platform and model, security and governance, automation and lifecycle, and your ability to explain the trade-offs to a panel. Nothing in it is new; what is new is deciding, building and defending the whole thing at once.

## Learning objectives

By the end of this module you will be able to:

1. **Compare** at least three storage architectures (all Import, composite with aggregations, Direct Lake) against Meridian's freshness, size, feature, performance, cost and risk requirements, and **justify** a choice with measurements.
2. **Build** a lakehouse medallion (or dataflow fallback) feeding a certified composite semantic model with incremental refresh, a calculation group, the Module 4 patterns, dynamic RLS and OLS, zero BPA errors and Copilot preparation, and **verify** it against reference values.
3. **Automate** refresh, export and inventory with service-principal scripts that support dry runs, and **schedule** them with failure handling.
4. **Write** a governance pack (standards, certification checklist, tenant-settings review) and **operate** a Dev → Test → Prod deployment pipeline with rules.
5. **Estimate** the platform's cost in capacity units and licences, with the arithmetic and the break-even points, and **identify** its top risks with mitigations.
6. **Present** an architecture to a stakeholder panel in 15 minutes and **answer** cost, security, reliability, performance and maintainability questions with evidence; **write** a one-page runbook a newcomer could follow.

## Prerequisites

- Modules 1–9 completed, with `Meridian-L3-M09.pbip` saved and your Fabric items available. If you do not have them, `project-brief.md` section 6 rebuilds the minimum in about two hours from `powerbi/level-3/starter/README.md` and the module snippets.
- Power BI Desktop (latest monthly release), Tabular Editor 2, DAX Studio, Power BI Report Builder, PowerShell with `MicrosoftPowerBIMgmt` (or Python with `requests`), Git.
- A Fabric trial or capacity for the lakehouse, Direct Lake experiment, pipelines and certification. Without one, the dataflow fallback and the offline alternatives in the brief earn the same points when they are chosen and justified.
- Data: everything in `shared-data/data/` plus `meridian.db`. No external data.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | The launch deck spec (23 slide objects, 24 rendered; renders to `module-10-capstone-slides.pptx`): why an architecture capstone, Sam's and Dana's brief, the six deliverables, the rubric, build order, the architecture review protocol, how to present an architecture in 15 minutes, failure modes, what comes after |
| `project-brief.md` | Sam's and Dana's requests, the six deliverables in detail, constraints (no personal workspaces, everything in Git as PBIP/TMDL, no credentials in code), build order, the `Meridian-L3-Capstone/` folder structure, rejoining instructions, submission checklist |
| `rubric.md` | The 100-point rubric (architecture document 20, data platform & model 25, security & governance 15, automation & lifecycle 15, reports 10, presentation & runbook 15) with four levels per criterion, the panel review scorecard, and the self-check you submit as `Self-check.md` |
| `solution-walkthrough.md` | The reference architecture with a Mermaid diagram, storage-mode decisions, every pattern with expected values, the RLS/OLS matrix, BPA expectations, refresh design, cost sketch, panel model answers, the reference runbook and the 30-minute grading walkthrough. **Students: do not open this until you have submitted.** |
| `practice-exam.md` | 20 DP-600 / PL-300-style scenario questions on storage modes, Direct Lake fallback, incremental refresh, aggregations, pipelines, RLS/OLS, Fabric items and governance, with an answer key and explanations |

There is no `lab.md` or `quiz.md` in a capstone module; the brief, the rubric and the practice exam replace them.

## How it is assessed

The capstone is worth **30% of the Level 3 grade** (quizzes 20%, labs 40%, practice exam 10%; see `powerbi/level-3/README.md`). It is scored out of 100 using `rubric.md`:

| Area | Points | What it covers |
|---|---|---|
| Architecture document | 20 | Context, options compared with evidence, diagram, data flow, security model, refresh targets, cost arithmetic, risks |
| Data platform & model | 25 | Medallion or fallback, composite model with a verified aggregation hit, incremental partitions, calculation group and the four Module 4 patterns, verified totals |
| Security & governance | 15 | Dynamic RLS + OLS with an 8-user test matrix, BPA zero errors, descriptions and Copilot prep, the governance pack |
| Automation & lifecycle | 15 | Refresh/export scripts with dry run, nightly schedule with failure handling, scanner inventory, deployment pipeline with rules, Git hygiene |
| Reports | 10 | Thin executive report, paginated P&L with cascading parameters and subscriptions, design and RLS carry-over |
| Presentation & runbook | 15 | 15-minute structure, architectural reasoning under panel questions, cost and risk fluency, a one-page runbook |

Passing is 70; 85+ is distinction. The presentation is scored by a panel (instructor plus peers in cohorts; the instructor from a recording for self-paced students) using the scorecard in `rubric.md`. A grader can check the repository in 30 minutes by following `solution-walkthrough.md` Part 12.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Session 1 (3 h): brief and rubric; architecture context and options; lakehouse or dataflows; repoint the model. Session 2 (3 h): composite + aggregation, incremental refresh, patterns, OLS, BPA, Copilot prep, test files. Session 3 (3 h): thin report, paginated P&L, scripts, schedule, pipeline, governance pack. Session 4 (1–3 h): architecture document, runbook, slides, rehearse, self-check, submit, record the presentation. |
| In class (3 × 3 h) | **Day 1:** 0:00 deck and Q&A (40 min) · 0:40 architecture options workshop in pairs (40 min) · 1:20 land data, repoint model (100 min). **Day 2:** model work with instructor floor support; 2:30 peer check of `tests/expected-values.md` (30 min). **Day 3:** reports, automation, governance; 2:15 dry-run presentations in pairs with the panel scorecard (45 min). **Presentation day:** 15 min + 5 min questions each, panel of three. Homework between days: the architecture document and runbook. |

## How it fits the Meridian story

In Module 1 Sam handed you a composite model problem: 300,000 web sessions that could not live in Import forever. In Module 2 Dana approved a Fabric capacity and you built the first lakehouse. Lena's fiscal patterns, Tomás's ABC classes, Priya's cohorts and currency views, Marcus's store P&L and the regional managers' security all followed, one module at a time, and in Module 9 you taught the model to answer Copilot. Now Sam wants it to be a platform: one place data lands, one certified model, thin reports, automation that tells him when it breaks, and a document he can take to the finance committee. That is the capstone, and it is the last thing you build in this course.

## What comes after

- **DP-600: Fabric Analytics Engineer Associate** covers most of what Modules 1–3, 5, 7, 8 and this capstone exercised: lakehouses, Direct Lake, semantic model optimisation, XMLA, deployment pipelines, security. `practice-exam.md` is a warm-up; the deck's last section maps the objectives.
- **PL-300 recap:** Levels 1–2 plus Modules 4–6 and 9 cover PL-300 completely; if you have not sat it, do it before DP-600.
- **Community:** the Fabric Community forums, SQLBI's articles and the monthly Power BI release notes are the three sources this course leaned on; the deck's closing section says how to keep up.
