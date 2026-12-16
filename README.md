# Meridian Outfitters Analytics Academy

**Want to take the course? You don't need anything on this page.**

| | |
|---|---|
| 🌐 **Take it online** | **[Open the course website](https://fenzilla.github.io/bi-courses/)**: start page, every module, lab and quiz, readable on a phone or laptop |
| ⬇️ **Take it offline** | **[Download a level as one zip](https://fenzilla.github.io/bi-courses/downloads/)**: slides, labs, quizzes and data; unzip and open `START-HERE.html` |

You need no GitHub account and no programming. Install the free [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop) (Windows) or [Tableau Public](https://www.tableau.com/products/public/download) (Windows and Mac), then follow the website's *Start here* page.

---

## About the course

Two exhaustive, lab-driven course series built around one fictional company, **Meridian Outfitters** (an outdoor-gear retailer with 39 stores, an online channel and five years of sales data):

| Course | Levels | Modules | What you leave with |
|---|---|---|---|
| [Power BI](powerbi/) | 1 Foundations · 2 Analyst (PL-300) · 3 Advanced & Enterprise | 34 | published reports, robust DAX models, Fabric/enterprise architecture |
| [Tableau](tableau/) | 1 Foundations (Desktop Specialist) · 2 Analyst (Certified Data Analyst) · 3 Advanced & Enterprise | 34 | published dashboards, LOD/table-calc mastery, governed platform |

**Scale:** 68 modules, 2,650 rendered slides (Power BI 1,331 · Tableau 1,319), 62 labs, 6 capstones, 4 practice exams.

Every module ships the same four things so the course works **instructor-led or self-paced**:

- a **lecture deck** (`*-slides.pptx`, 25–45 slides, full speaker notes = the lecture for self-paced learners), generated from `deck.json`;
- a **hands-on lab** (`lab.md`) with numbered steps, checkpoints with real numbers, troubleshooting, stretch goals and a full answer key;
- a **knowledge check** (`quiz.md`) with answer key and certification-style questions;
- a `README.md` with objectives and prerequisites. Capstone modules add a project brief, rubric and solution walkthrough (and, at Level 2, a practice exam).

Labs are cumulative: each lab opens the file saved by the previous one and every level ends in a graded capstone. Each lab also explains how to rejoin cold.

## For instructors and contributors

- The website and the zip bundles are generated from this repository by `tools/site/build.py`; the GitHub Action in `.github/workflows/pages.yml` rebuilds and republishes them on every push, so editing a `lab.md` or `deck.json` here is all it takes to update the course.
- A level's `README.md` is its syllabus (schedules, grading, exam mapping); `CURRICULUM.md` is the design document.
- Data: `shared-data/DATA_DICTIONARY.md` describes every file; `shared-data/REFERENCE_NUMBERS.md` holds the answer-key values; `shared-data/generator/` regenerates everything.

## Repository layout

```
shared-data/          data generator, CSV/XLSX/SQLite/GeoJSON files, data dictionary, reference numbers
powerbi/level-{1,2,3}/module-XX-slug/   README.md, deck.json, *-slides.pptx, lab.md, quiz.md, snippets/
tableau/level-{1,2,3}/module-XX-slug/   same
tools/                deck renderer (build_deck.js, build_all.js); tools/site/ website and bundle builder
docs/                 authoring guide, deck spec, source credits
templates/            lab and quiz templates
```

## Building the decks and the website

```bash
pip install markdown pymdown-extensions
python3 tools/site/build.py              # writes _site/ (website + zip bundles)
python3 -m http.server -d _site 8000     # preview at http://localhost:8000

cd tools && npm install
node build_all.js            # renders every deck.json to <module>-slides.pptx
python3 check_repo.py        # inventory and structure check (run from tools/ or repo root)
```

## Honest limitations

The course was authored without running Power BI Desktop or Tableau interactively. Every lab gives exact steps and every formula, and all checkpoint numbers were computed from the data, but:

- there are **no screenshots**; labs mark where one belongs (`📷`) so you can add them after one pass through each lab;
- there are **no finished .pbix/.twbx solution files**; the answer keys are complete enough to rebuild them in an hour per module;
- product UI labels change monthly; where an author was unsure, the lab describes the location rather than asserting a label.

See `docs/SOURCES.md` for the open courses and documentation this material was informed by.
