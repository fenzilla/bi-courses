# Module 06: Date tables and time basics

**Course:** Power BI · Level 1 · Module 06 of 12
**Estimated time:** 60 min lecture + 75 min lab (+ 15 min quiz)

Lena Okafor, Meridian's Finance Controller, needs revenue by fiscal year and fiscal quarter, and Meridian's fiscal year starts on 1 October. The ready-made `dates.csv` you loaded in Module 5 got you started, but nobody on the team can maintain it. This module replaces it with a date table you build yourself, explains the hidden date tables Power BI creates behind your back, and sets up the model so Module 7's measures and Level 2's time intelligence work correctly.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** why a dedicated date table is needed and list the four jobs it does (shared axis, grouping, time intelligence, completeness).
2. **Disable** auto date/time for the current file and globally, and **describe** what the hidden `LocalDateTable` tables cost.
3. **Build** a date table three ways: from a CSV, in Power Query with `List.Dates` and `Table.AddColumn`, and in DAX with `CALENDAR` and `ADDCOLUMNS`, and **choose** between `CALENDAR` and `CALENDARAUTO`.
4. **Configure** the table: mark it as a date table, sort month and day names by their numbers, and create a Year > Quarter > Month hierarchy.
5. **Compute** Meridian's fiscal year and fiscal quarter (FY starts 1 October) as date-table columns, and **state** why week numbers need an agreed definition.
6. **Create** an inactive relationship for a second date column (`ShipDate`) and **explain** what `USERELATIONSHIP` will do with it in Level 2 (previewed in stretch goal 3).

## Prerequisites

- Modules 1–5 of this course, in particular Module 5 (star schema, relationships, sort by column).
- `Meridian-L1-M05.pbix` saved at the end of Lab 5 (the lab explains how to rebuild it if missing).
- Power BI Desktop, current monthly release. No Service or Fabric access needed.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 39 spec slides (45 rendered, including 6 quiz questions); build with `node tools/build_deck.js powerbi/level-1/module-06-date-tables/deck.json` |
| `lab.md` | Lab 6: Lena's fiscal-year request (Parts A–D plus three stretch goals) |
| `quiz.md` | 12-question knowledge check with answer key; three questions in PL-300 style |
| `snippets/dates.dax` | Full DAX calculated `Dates` table (14 columns) and the preview `Revenue by Ship Date` measure |
| `snippets/dates.m` | The same table in Power Query M (stretch goal) |

Data: no new files. The lab starts from `Meridian-L1-M05.pbix`; the rejoin path uses `shared-data/data/L1-core/` (`products.csv`, `stores.csv`, `customers.csv`, `sales_all.csv`, `dates.csv`).

## Lecture outline (deck sections)

1. Why dates deserve their own table
2. The auto date/time trap (hidden tables, file bloat, Options → Current file → Data load)
3. Three ways to get a date table: CSV, Power Query M, DAX (with `compare` and `code` slides)
4. Mark it, sort it, build the hierarchy
5. Fiscal calendars and week numbers (FY2026 = 1 Oct 2025 – 30 Sep 2026)
6. Role-playing dates: OrderDate vs ShipDate, active vs inactive relationships, `USERELATIONSHIP` preview
7. The "good date table" checklist, then the lab hand-off

## How it fits the Meridian story

| | |
|---|---|
| Opens | `Meridian-L1-M05.pbix` — the star schema with `Dates` loaded from `dates.csv` and related on `OrderDate` |
| Saves | `Meridian-L1-M06.pbix` — auto date/time off; DAX calculated table `Dates` (2022-01-01 to 2026-12-31, marked as date table, `Calendar` hierarchy Year > Quarter > MonthName, MonthName sorted by MonthNumber); active `Sales[OrderDate]` → `Dates[Date]` and inactive `Sales[ShipDate]` → `Dates[Date]` relationships; CSV query renamed `Dates_csv` with load disabled |
| Checkpoints | FY2026 revenue $12,961,664.15 · calendar 2025 revenue $11,815,659.61 · Q4 2025 revenue $2,990,922.43 (equals FY2026 × Q4) · FY2027 (October 2026 only) $786,398.48 · `Dates` has 1,826 rows, 522 weekend days |
| Next | Module 7 (DAX I) opens `Meridian-L1-M06.pbix` and expects exactly this table name, marking, hierarchy and inactive relationship |

## Stakeholder

**Lena Okafor**, Finance Controller: margin, fiscal year, targets, currency. Her request drives the lab; Marcus (calendar trends), Priya (weekend vs weekday) and Dana (FY2026 card) appear in the lecture as other consumers of the same date table.
