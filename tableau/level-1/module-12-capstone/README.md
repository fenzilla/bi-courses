# Module 12: Level 1 capstone — Meridian Sales Performance dashboard

**Course:** Tableau · Level 1 · Module 12 (capstone)
**Format:** graded project, done mostly independently
**Time:** self-paced 4–6 hours; in class a 3-hour working session plus homework to finish and submit
**Start from:** `Meridian-L1-M11.twbx` (the **Meridian Sales** data source with relationships, the *Product* and *Location* hierarchies and *Brand Type* group, the 14-field *Calculations* folder from Module 7, the table-calc sheets from Module 8, the parameters *Top N* and *Select Measure*, the dashboards *Sales Overview* and *Products*, a 5-point story, published to Tableau Public or Tableau Cloud)
**Deliver:** `Meridian-L1-Capstone.twbx`, a published workbook (Tableau Public hidden from your profile, or a Tableau Cloud project), and a one-page Findings memo

## What this module is

Modules 1–11 each taught one skill and had you practise it in a guided lab. The capstone removes the guide rails. Dana Whitfield, Meridian's CEO, has asked for a **Meridian Sales Performance** workbook she can open before the Monday leadership meeting: three dashboards, a story that walks through the year, and a one-page memo that says what the numbers mean. You build it end to end: data source check, calculated fields, table calculations, parameters, three dashboards with actions and a phone layout, formatting, publishing, and the memo.

Nothing in the capstone is new. Every technique comes from a module you have already completed (the brief tells you which). What is new is doing all of it at once, making your own design decisions, and defending them in a five-minute walkthrough.

## Learning objectives

By the end of this module you will be able to:

1. **Translate** a stakeholder's business questions into a dashboard structure, a list of calculated fields and a set of worksheets.
2. **Write** at least three new calculated fields from scratch (a filtered share, a per-entity ratio using COUNTD, a per-order average) and **verify** them against known numbers.
3. **Assemble** three fixed-size dashboards that use filter, highlight and parameter or navigation actions, a Viz in Tooltip, and a phone layout.
4. **Apply** the Meridian formatting rules (palette, fonts, number formats, titles, accessibility) consistently across every sheet without being told where.
5. **Publish** the workbook, confirm it works in a browser, and **write** a one-page memo with five insights backed by numbers.
6. **Present** a dashboard in five minutes and **review** a peer's workbook against a rubric.

## Prerequisites

- Modules 1–11 completed, with `Meridian-L1-M11.twbx` saved. If you do not have it, `project-brief.md` section 4 tells you how to rebuild the minimum in about 45 minutes.
- Tableau Desktop 2025.x (trial or Creator) **or** Tableau Public. Public users: everything in the brief works, with two differences: you publish to your Public profile and hide the viz, and "Save" means publishing (Public cannot save a local `.twbx` unless you use **File → Save to Tableau Public As** and then download it). The rubric treats the two routes as equal.
- Data: `shared-data/data/L1-core/` only. No new data sources are allowed.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | The short launch deck (22 slide objects, 23 rendered): the brief, the deliverables, the rubric, a build order, pitfalls, how to present, peer review, Desktop Specialist exam prep, what Level 2 adds. Render with `node tools/build_deck.js tableau/level-1/module-12-capstone/deck.json` |
| `module-12-capstone-slides.pptx` | The rendered launch deck (build output of `deck.json`; do not edit by hand) |
| `project-brief.md` | Dana's request, the business questions, the required deliverables, constraints, how to rejoin, the submission checklist |
| `rubric.md` | The 100-point rubric with four performance levels per criterion, plus a self-check version you fill in before you submit |
| `solution-walkthrough.md` | The reference solution: every dashboard sheet by sheet with fields and mark settings, every calculated field in full with expected values, the five findings, and a 15-minute grading walkthrough. **Students: do not open this until you have submitted.** |

There is no `lab.md` or `quiz.md` in a capstone module; the brief and the rubric replace them. The deck has one knowledge-check question on the exam material.

## How it is assessed

The capstone is worth **40% of the Level 1 grade** (quizzes 20%, labs 40%). It is scored out of 100 points using `rubric.md`:

| Area | Points |
|---|---|
| Data source & model | 15 |
| Calculations (calculated fields and parameters) | 20 |
| Charts & table calculations | 20 |
| Dashboards & interactivity | 20 |
| Design & accessibility | 15 |
| Publishing & findings memo | 10 |

Each criterion has four performance levels (Exemplary / Proficient / Developing / Missing) with concrete descriptors, so you can predict your score before you submit. A grader can check a submission in about 15 minutes by following the walkthrough in `solution-walkthrough.md`. Passing is 70/100; 85+ is distinction.

In an instructor-led cohort, the five-minute presentation and the peer review are required but not scored; they are how you get feedback before the final deadline.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Session 1 (1.5 h): read the brief, check the data source, write and verify the new calculated fields, build the missing worksheets. Session 2 (2 h): assemble the three dashboards, actions, Viz in Tooltip, phone layout. Session 3 (1–2 h): formatting pass, story, publish, memo, self-check, submit. |
| In class (3 h) | 0:00 deck and Q&A (30 min) · 0:30 data source check and calculated fields (45 min) · 1:15 dashboards (75 min) · 2:30 pair review against the rubric (30 min). Homework: finish, formatting pass, story, publish, memo, submit. |

## How it fits the Meridian story

You joined Meridian's analytics team in Module 1 with a single CSV and a bar chart whose total read $50,613,219.96. Since then Sam handed you 58 monthly files to union, Tomás made you clean a messy product export, Marcus got his Sales Overview sheets and dashboard, Priya got her Top N parameter, Lena's fiscal year became a calculated field, and in Module 11 the workbook reached Tableau Public or Cloud. Now Dana wants the whole picture in one workbook, and she wants you to tell her what it means. That is the capstone, and it is also the shape of the real job.

## What comes next

Level 2 (Tableau Certified Data Analyst level) starts by relaxing the two constraints this brief imposes: it adds the Level 2 tables (returns, targets, inventory, employees) and teaches Level of Detail expressions, Tableau Prep, advanced chart types and map layers. Several of the questions you will have to answer "approximately" here (true per-customer metrics inside a filtered view, target attainment) are exactly what LOD expressions and the targets table solve.
