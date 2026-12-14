# Module 12: Level 2 capstone — Meridian Executive Analytics

**Course:** Power BI · Level 2 · Module 12 (capstone)
**Format:** graded project, done independently, with a 10-minute presentation
**Time:** self-paced 6–8 hours; in class 2 × 3-hour working sessions plus homework to finish and submit
**Start from:** `Meridian-L2-M11.pbip` (multi-fact model with Sales, Returns, Targets, Inventory snapshots, Employees, Category and Security Region Access tables; DAX date table; ~40 measures including time intelligence; calculation group *Time Calculations*; field parameters; visual calculations; analytics page; tuned measures; dynamic RLS roles; saved as a Power BI Project with a Dev → Test → Prod deployment pipeline)
**Deliver:** `Meridian-L2-Capstone.pbip` in Git with a Dev → Test pipeline, a 5-page executive report, a findings memo, a one-page model document, and your self-check

## What this module is

Modules 1–11 of Level 2 each added one layer to the Meridian model: a second and third fact table, production Power Query, evaluation context, CALCULATE, iterators, time intelligence, calculation groups and field parameters, visual calculations, performance tuning, security and lifecycle management. The capstone asks you to put every layer to work at once on a brief from the leadership team: Dana Whitfield (CEO), Marcus Oyelaran (VP Retail Operations), Lena Okafor (Finance Controller) and Priya Natarajan (Head of E-commerce) each have questions, and you have one semantic model and one report to answer them with.

Nothing in the capstone is new. What is new is the standard: the model must be correct on four fact tables at three grains, the DAX must be right *and* fast, the report must be secured for five regional managers and two executives, and the whole thing must live in Git and deploy through a pipeline. That is the job of a Power BI analyst, and it is what the PL-300 exam certifies. The deck closes with the exam itself: format, domains, how the two levels of this course map to them, and a study plan. `practice-exam.md` gives you 30 questions in the exam's style.

## Learning objectives

By the end of this module you will be able to:

1. **Design** a multi-fact semantic model (Sales, Returns, Targets, Inventory, Employees) with conformed dimensions, correct grain handling and no bidirectional relationships, and **document** it on one page.
2. **Write and verify** at least 25 explicit measures covering time intelligence (fiscal and calendar), a semi-additive closing balance, % of total and ranking, an iterator-based average, a what-if parameter and a calculation group applied to several base measures, each checked against a known value.
3. **Build** a five-page executive report that uses visual calculations, a field parameter and the analytics features from Module 8 to answer stated business questions, with every visual inside a performance budget you can measure with Performance Analyzer.
4. **Secure** the model with dynamic row-level security for regional managers and executives, and **prove** it with a View-as test matrix.
5. **Manage** the solution as a Power BI Project in Git (≥5 meaningful commits) and deploy it through a Dev → Test pipeline, or document the equivalent offline.
6. **Communicate** six quantified findings in a one-page memo and **present** the solution to a non-technical audience in ten minutes.
7. **Map** your skills to the four PL-300 skill domains and **plan** your remaining study.

## Prerequisites

- Modules 1–11 of Level 2 completed, with `Meridian-L2-M11.pbip` saved and (ideally) in a local Git repository. If you do not have it, `project-brief.md` section 5 tells you how to rebuild the minimum in about 90 minutes.
- Power BI Desktop (latest monthly release) with **Power BI Project (.pbip) save** enabled (**File → Options and settings → Options → Preview features**, if your release still lists it there). Git (command line or any client). Optional: DAX Studio for the performance criteria; Tabular Editor 2 is not required.
- A Fabric trial or Pro/PPU workspace for the deployment pipeline criteria. An offline alternative is provided and is worth the same points.
- Data: `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/` only. No Level 3 files, no new sources.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | The launch deck (≈22 slides): purpose, the briefs, deliverables, rubric, build order, performance budget, pitfalls, presenting, the PL-300 exam and a study plan, what Level 3 adds. Render with `node tools/build_deck.js powerbi/level-2/module-12-capstone/deck.json` |
| `module-12-capstone-slides.pptx` | Rendered launch deck |
| `project-brief.md` | The four stakeholders' questions, what Modules 01–11 already built (section 2.2a), the required deliverables, constraints, how to rejoin without M11, the submission checklist |
| `rubric.md` | The 100-point rubric with four performance levels per criterion, plus the self-check you fill in before you submit |
| `solution-walkthrough.md` | The reference solution: model diagram, every required measure with DAX and expected values, page-by-page visuals, the RLS test matrix, performance checks, the six findings and a 20-minute grading walkthrough. **Students: do not open this until you have submitted.** |
| `practice-exam.md` | 30 PL-300-style questions (single answer, multi-select, ordering, two Meridian case-study questions), tagged by exam domain, with an answer key and explanations |

There is no `lab.md` or `quiz.md` in a capstone module; the brief, the rubric and the practice exam replace them.

## How it is assessed

The capstone is worth **30% of the Level 2 grade** (quizzes 20%, labs 40%, practice exam 10%). It is scored out of 100 using `rubric.md`:

| Area | Points |
|---|---|
| Model | 20 |
| DAX measures | 25 |
| Time intelligence & semi-additive | 10 |
| Visuals & analytics | 15 |
| Security | 10 |
| Performance & lifecycle | 10 |
| Memo & documentation | 10 |

Passing is 70/100; 85+ is distinction. A grader follows the 20-minute walkthrough in `solution-walkthrough.md`. In an instructor-led cohort the 10-minute presentation is required but not scored; it is where you get feedback before the deadline. The practice exam is the remaining 10% of the level grade: sit it once, timed, self-mark from its answer key and submit your score sheet with the capstone; it is marked on completion and honesty, not on the score, because its job is to tell *you* whether to book the PL-300.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Session 1 (2 h): read the brief, audit the model against the rubric, write and verify the measures, commit. Session 2 (2–3 h): the five pages, visual calcs, field parameter, what-if, RLS test matrix, commit. Session 3 (2 h): Performance Analyzer pass, pipeline, memo, model document, self-check, final commit, submit. Then sit the practice exam. |
| In class, session 1 (3 h) | 0:00 deck and Q&A (40 min) · 0:40 model audit and measure plan (30 min) · 1:10 measures with verification (90 min) · 2:40 commit and pair check of values (20 min) |
| In class, session 2 (3 h) | 0:00 pages 1–3 (80 min) · 1:20 pages 4–5 and RLS test (60 min) · 2:20 performance pass and pipeline (40 min). Homework: memo, model document, self-check, submit; practice exam before the final class |

## How it fits the Meridian story

In Level 1 you built Dana's Sales Performance report from a single fact table. Level 2 started when Marcus handed you returns and targets, Sam asked for reusable Power Query, Lena wanted a fiscal calendar that actually worked, Tomás needed returns by category, Priya wanted the online story, and Sam again insisted the whole thing be secured, fast and under version control. The Level 2 capstone is the leadership team's first real executive analytics pack: one secured semantic model, one report with five pages, and a memo that tells Dana what to ask about on Monday. It is also the last stop before the PL-300 exam, and before Level 3 takes the same model into DirectQuery, composite models, aggregations and Fabric.
