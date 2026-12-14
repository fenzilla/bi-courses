# Module 12: Level 1 capstone — Meridian Sales Performance report

**Course:** Power BI · Level 1 · Module 12 (capstone)
**Format:** graded project, done mostly independently
**Time:** self-paced 4–6 hours; in class a 3-hour working session plus homework to finish and submit
**Start from:** `Meridian-L1-M11.pbix` (star schema; DAX `Dates` table with the `Calendar` hierarchy; 17 measures: the 12 from Module 7 plus `Selected Store`, `Online Revenue`, `Online Share`, `Overview Title` and `Channel Title` from Modules 9–10; Overview, Products, Executive and Executive critique pages plus the hidden Store detail and Product tooltip pages; Meridian theme; published to the Dev workspace)
**Deliver:** `Meridian-L1-Capstone.pbix`, a published report + dashboard + app (or the offline alternative), and a one-page Findings memo

## What this module is

Modules 1–11 each taught one skill and had you practise it on a small, guided lab. The capstone removes the guide rails. Dana Whitfield, Meridian's CEO, has asked for a single **Meridian Sales Performance** report she can open on Monday morning, and you build it end to end: model check, 15+ measures, four report pages, interactivity, design, accessibility, publishing, and a written summary of what the numbers say.

Nothing in the capstone is new. Every technique comes from a module you have already completed. What is new is doing all of it at once, making your own decisions, and defending them in a five-minute walkthrough.

## Learning objectives

By the end of this module you will be able to:

1. **Translate** a stakeholder's business questions into a page structure, a measure list and a set of visuals.
2. **Write** at least three new DAX measures from scratch (ratio, per-entity average, filtered share with single-filter `CALCULATE`) and verify them against known numbers.
3. **Assemble** a four-page report that uses drill-through, bookmarks with buttons, a tooltip page and a mobile layout correctly.
4. **Apply** report-design and accessibility rules (theme, insight titles, alt text, consistent formats) without being told where.
5. **Publish** the report, pin a dashboard, package an app and verify the result in the Service (or document the steps if you have no Service access).
6. **Present** a report in five minutes and **review** a peer's report against a rubric.

## Prerequisites

- Modules 1–11 completed, with `Meridian-L1-M11.pbix` saved. If you do not have it, `project-brief.md` tells you how to rebuild the minimum in about 45 minutes.
- Power BI Desktop (latest monthly release). A Fabric trial or Pro licence is needed for the publishing criteria; an offline alternative is provided and is worth the same points.
- Data: `shared-data/data/L1-core/` only. No new data sources are allowed.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | The short launch deck (≈20 slides): the brief, the deliverables, the rubric, a build order, pitfalls, how to present, peer review, what Level 2 adds |
| `project-brief.md` | Dana's request, the business questions, the required deliverables, constraints, the submission checklist |
| `rubric.md` | The 100-point rubric with four performance levels per criterion, plus a self-check version you fill in before you submit |
| `solution-walkthrough.md` | The reference solution: page-by-page visuals and fields, every DAX measure with expected values, the five findings, and a 15-minute grading walkthrough. **Students: do not open this until you have submitted.** |

There is no `lab.md` or `quiz.md` in a capstone module; the brief and the rubric replace them.

## How it is assessed

The capstone is worth **40% of the Level 1 grade** (quizzes 20%, labs 40%). It is scored out of 100 points using `rubric.md`:

| Area | Points |
|---|---|
| Data & model | 20 |
| Measures | 20 |
| Visuals & interactivity | 25 |
| Design & accessibility | 15 |
| Publishing (or offline alternative) | 10 |
| Findings memo | 10 |

Each criterion has four performance levels (Exemplary / Proficient / Developing / Missing) with concrete descriptors, so you can predict your score before you submit. A grader can check a submission in about 15 minutes by following the walkthrough in `solution-walkthrough.md`. Passing is 70/100; 85+ is distinction.

In an instructor-led cohort, the five-minute presentation and the peer review are required but not scored; they are how you get feedback before the final deadline.

## Suggested schedule

| Setting | Plan |
|---|---|
| Self-paced | Session 1 (1.5 h): read the brief, check the model, write the new measures, verify. Session 2 (2 h): build the four pages and interactivity. Session 3 (1–2 h): design pass, publish, memo, self-check, submit. |
| In class (3 h) | 0:00 deck and Q&A (30 min) · 0:30 model check and measures (45 min) · 1:15 pages (75 min) · 2:30 pair review against the rubric (30 min). Homework: finish, design pass, publish, memo, submit. |

## How it fits the Meridian story

You joined Meridian's analytics team in Module 1 with a single CSV and a card showing $50,613,219.96. Since then Sam handed you the raw extracts, Tomás and Priya made you clean and conform them, Lena made you build a fiscal calendar, Marcus got his Sales Overview, and in Module 11 the report reached the Service. Now Dana wants the whole picture in one place, and she wants you to tell her what it means. That is the capstone.
