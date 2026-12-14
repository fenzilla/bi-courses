# Module 01: Modeling II — multiple facts and tricky relationships

**Course:** Power BI · Level 2 · Module 01
**Estimated time:** 65 min lecture + 90 min lab (≈ 2 h 35 min)
**Previous:** Level 1 capstone → `Meridian-L1-Capstone.pbix` (or rebuild it in 20 minutes with `powerbi/level-2/starter/README.md`)
**Next:** Module 02 (Power Query advanced) opens `Meridian-L2-M01.pbix`

## What this module covers

Level 1 ended with one clean star: Sales surrounded by Products, Stores, Customers and Dates. Real models have several fact tables, and every new one in Meridian's data breaks a Level 1 rule in a different way. **Returns** is a second fact that refers to Sales rows. **Targets** is a fact at store × category × month grain with no Category table to relate to. **Employees** refers to itself through ManagerID. **Inventory** is a monthly snapshot that must never be summed over time. This module teaches the shapes behind those problems and the standard answer to each: conformed dimensions (facts never relate to facts), grain and the three ways to fix a grain mismatch, bridge tables versus native many-to-many, the risks of bidirectional filtering and its one common legitimate use, and the dimensional-modeling vocabulary the PL-300 exam expects (snowflake vs star, degenerate and junk dimensions, slowly changing dimensions, surrogate vs natural keys, the blank row). It previews two DAX topics completed later: USERELATIONSHIP for role-playing dates (Module 04) and the PATH family for parent-child hierarchies (Module 10), and the semi-additive inventory measure (Module 06).

## Learning objectives

By the end of this module you can:

1. **Design** a multi-fact star schema in which every fact relates only to shared (conformed) dimensions, and **explain** why facts never relate to facts.
2. **State** the grain of a fact table and **choose** among relating at a shared dimension, a bridge table, or aggregating the fact when two grains differ.
3. **Compare** a native many-to-many relationship with a bridge table on referential integrity, blank-row behaviour, filter paths and performance, and **build** a one-column dimension with `DISTINCT`.
4. **Identify** the risks of bidirectional cross-filtering (ambiguity, performance, RLS leakage) and **apply** a measure-scoped alternative with a visual filter or `CROSSFILTER`.
5. **Define** snowflake vs star, degenerate, junk, role-playing and conformed dimensions, SCD type 1 vs 2, surrogate vs natural keys, and **diagnose** a (Blank) row in a visual.
6. **Flatten** a parent-child hierarchy with `PATH` and `PATHLENGTH`, and **recognise** a semi-additive measure from its wrong totals.

## Prerequisites

- Level 1 completed (or equivalent): can load CSVs, create and edit relationships in Model view, mark a date table, write SUM / COUNTROWS / DISTINCTCOUNT / DIVIDE measures in a `_Measures` table.
- `Meridian-L1-Capstone.pbix`, or 20 minutes with `powerbi/level-2/starter/README.md`.
- Power BI Desktop, current monthly release. No Service access needed.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (38 slide objects, 43 rendered; 5 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-01-modeling-advanced/deck.json` |
| `module-01-modeling-advanced-slides.pptx` | Rendered deck (instructors use this file; the speaker notes are the lecture) |
| `lab.md` | Lab 1 in four parts: Returns, Targets + Category bridge, Employees hierarchy, Inventory naive measure; documentation; stretch goals |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/measures.dax` | Every formula from the lab plus the deck previews, with expected values |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## The Meridian story

**Marcus Oyelaran**, VP Retail Operations, wants returns, monthly targets, stock on hand and the store organisation next to revenue, with one Region slicer driving all of it, and he wants Finance's claim that 2025 target attainment was "about 94%" checked. You grow the Level 1 star into a four-fact model:

| Table | Grain | Relates to | Checkpoint |
|---|---|---|---|
| Returns (12,937) | one return event | Products, Stores, Customers, Dates (ReturnDate) | Return Count 12,937; Refund Amount $2,828,135.51; Return Rate 7.63% |
| Category (7) | one category | ← Products, ← Targets | Target Revenue slices by Category[Category] but not by Products[Category] |
| Targets (16,800) | store × category × month | Category, Stores, Dates (TargetDate) | Attainment % 2025 = 93.93%; total target $57,267,737 |
| Employees (255) | one employee | Stores (StoreID; 7 head-office rows → (Blank)) | MAX(Level) = 5; levels 1 / 1 / 5 / 40 / 208 |
| Inventory (147,320) | store × product × month-end | Stores, Products, Dates (SnapshotDate) | Oct 2026 = 134,219; naive grand total 9,892,629 (wrong on purpose) |

Module 02 (Sam's Power Query functions) opens the saved file and expects these tables and relationships in place. Module 06 replaces the naive inventory measure with `Units On Hand`; Module 08 looks returns up from Sales with `LOOKUPVALUE` on `OrderLineID` (which is why Returns is deliberately not related to Sales); Module 10 reuses `Employees[Path]` for hierarchy-based row-level security; Module 11 adds `Net Revenue` (`[Total Revenue] - [Refund Amount]`) on a Git branch.

## Certification mapping

PL-300 · *Model the data*: "Design and implement a data model" (star schema, fact and dimension tables, cardinality, cross-filter direction, role-playing dimensions, many-to-many relationships, bridge tables), "Create calculated tables", "Create calculated columns" (PATH), "Create hierarchies", and the modeling half of "Implement row-level security" (why bidirectional filtering is dangerous for RLS). Four quiz questions are written in exam style.
