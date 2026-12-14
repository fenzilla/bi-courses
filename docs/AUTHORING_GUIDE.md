# Authoring guide for module writers

Read this fully before writing a module. Also read `docs/DECK_SPEC.md`, `shared-data/DATA_DICTIONARY.md` and `shared-data/REFERENCE_NUMBERS.md`.

## What a module is

A folder `<course>/level-N/module-MM-<slug>/` containing exactly:

| File | Purpose |
|---|---|
| `README.md` | Module overview: learning objectives (4–6, measurable verbs), prerequisites, estimated time (lecture + lab), file list, how it fits the Meridian story |
| `deck.json` | Lecture deck spec (renders to `module-MM-<slug>-slides.pptx`) |
| `lab.md` | Hands-on lab (see template) |
| `quiz.md` | 10–15 question knowledge check with answer key and one-line explanations |
| `snippets/` (optional) | `.dax`, `.m`, `.sql`, `.py`, `.tds`, `.twb`, `.tmdl`, `.json` files students copy from, when the lab has more than ~5 formulas |

Capstone modules replace `lab.md` with `project-brief.md`, `rubric.md` and `solution-walkthrough.md`.

## Audience and tone

- Level 1 assumes an Excel-literate business user with zero exposure to the tool. Level 2 assumes Level 1. Level 3 assumes Level 2.
- Write to the student in second person, plain English, short sentences. Define every term the first time. No jargon without a one-line explanation.
- Instructor-led AND self-paced: speaker notes carry the full lecture narrative. A student who never hears the lecture must be able to read notes + lab and succeed.
- Be concrete and correct about the actual product UI as of 2026 (Power BI Desktop monthly releases, Fabric; Tableau 2025.x). Name menus and panes exactly. When a feature is in preview or license-gated, say so.

## The Meridian story

Everything uses Meridian Outfitters data. Reuse the narrative: the student is a new analyst on Meridian's analytics team. Each module's lab is a request from a named stakeholder (keep these consistent):

- **Dana Whitfield**, CEO: wants the executive view
- **Marcus Oyelaran**, VP Retail Operations: store performance, targets, inventory
- **Priya Natarajan**, Head of E-commerce: online channel, web sessions, promo codes
- **Tomás Reyes**, Merchandising Director: products, categories, brands, returns
- **Lena Okafor**, Finance Controller: margin, fiscal year, targets, currency
- **Sam Kowalczyk**, IT / Data Platform lead: refresh, gateways, security, governance

Labs are cumulative: Lab N opens the file saved at the end of Lab N−1 (name files `Meridian-L1-M05.pbix`, `Meridian-L1-M05.twbx`, etc.). Every lab also states how to rejoin if the previous file is missing (which files to load fresh).

## Lab rules

Use `templates/lab_template.md`. Non-negotiables:

1. Numbered steps, one action per step, exact UI path in bold (**Home → Transform data**).
2. A **Checkpoint** box after every major section with a number students can verify, taken from `REFERENCE_NUMBERS.md` or computed by the same method (state the method, e.g. "SUM of LineTotal for 2025 = $11,815,659.61").
3. Every formula (DAX, M, calculated field, LOD, SQL) given in full in a fenced code block, both inline in the step and again in the Answer key section.
4. Screenshot placeholders as `> 📷 _Screenshot: what it should show_` where a picture would help. Never rely on a screenshot to convey a step.
5. A **Troubleshooting** table for the 3–6 most likely errors.
6. **Stretch goals** (2–3) for fast finishers, with answers.
7. 45–90 minutes. If longer, split into Part A / Part B.
8. The lab must exercise what the deck taught, in the same order, and nothing the deck didn't teach (except explicitly labelled stretch goals).

## Deck rules

- 25–45 rendered slides (a quiz counts as 2). Target ~60 minutes of lecture.
- Every slide has speaker notes (60–200 words). Notes are the lecture: explain, give the Meridian example, anticipate the question.
- Vary slide types. Never three `bullets` slides in a row. Each topic section includes at least one of: diagram, compare, cards, steps, code, demo.
- Numbers on slides must match `REFERENCE_NUMBERS.md`.
- Use `demo` slides for live demonstrations the instructor performs; the lab then has students repeat it themselves.
- One `quiz` per section (3–6 per deck) with an explanation.

## Quiz rules

10–15 questions, mix of multiple choice (4 options), true/false, and 2–3 short scenario questions ("Marcus asks for X; which approach?"). Answer key at the bottom with one-line explanations. Mark 2–3 questions as "exam-style" mapped to the relevant certification objective (PL-300, Tableau Desktop Specialist / Certified Data Analyst).

## Honesty

We cannot run the tools here. Do not claim a screenshot exists. Do not invent product features. If uncertain whether a menu name is exact, describe the location ("the ribbon's Modeling tab") rather than guessing a label. Prefer features that have been stable for years; flag preview features.
