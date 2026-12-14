# Module 01: The Tableau ecosystem

**Course:** Tableau · Level 1 · Module 01
**Format:** 60 min lecture + 60–75 min lab + 15 min quiz
**Start from:** nothing (first module)
**Deliver:** `Meridian-L1-M01.twbx` (or the Tableau Public viz "Meridian L1 M01", hidden from your profile)

## What this module is

You have just joined the analytics team at Meridian Outfitters, a US outdoor-gear retailer with 39 stores, an online shop and about $50.6 million of sales since 2022. The company has chosen Tableau for its reporting, and you will spend the next twelve modules learning it from a blank Start page to a published, interactive dashboard.

Module 1 is orientation. You learn what Tableau is, which products carry the Tableau name and what each one is for, how Creator, Explorer and Viewer licences differ, and how a Tableau project flows from connecting to data to sharing a dashboard. Then you take a tour of the Tableau Desktop (or Tableau Public) window: the Start page, the Data Source page and the worksheet with its Data pane, shelves, Marks card and Show Me. In the lab you install the software, connect to the full Meridian sales file and build your first chart for the CEO.

## Learning objectives

By the end of this module you will be able to:

1. **Describe** the seven Tableau products (Desktop, Public, Prep Builder, Cloud, Server, Pulse, Mobile) and **match** each to the job it does.
2. **Distinguish** the Creator, Explorer and Viewer roles and **state** what a user with each role can and cannot do.
3. **Explain** the trade-offs between Tableau Public and Tableau Desktop (data connections, saving, row limits, privacy) and **choose** the right one for a situation.
4. **Sequence** the Tableau analytics workflow (connect, prepare, explore, build, share) and **place** the Level 1 modules on it.
5. **Locate and name** the parts of the Tableau workspace: Start page, Data Source page, Data pane, Analytics pane, Columns and Rows shelves, Pages and Filters shelves, Marks card, Show Me, toolbar, sheet tabs and status bar.
6. **Connect** to a CSV file, **build** a text table and a yearly bar chart that reproduce the reference totals, and **save** a packaged workbook (`.twbx`).

## Prerequisites

- Comfortable with Excel: you know what a row, a column, a sum and a pivot table are.
- No Tableau experience is assumed.
- A Windows 10/11 or macOS computer on which you can install software, and an internet connection (Tableau Public needs a free account; the Desktop trial needs an email address).
- Data: `shared-data/data/L1-core/sales_all.csv` (169,502 rows).

## Estimated time

| Part | Time |
|---|---|
| Lecture (deck, 38 rendered slides) | 60 min |
| Lab 01 (install, connect, first chart, save) | 60–75 min |
| Knowledge check (12 questions) | 15 min |

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; renders with `node tools/build_deck.js tableau/level-1/module-01-ecosystem/deck.json` |
| `module-01-ecosystem-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 01: install Tableau, connect to `sales_all.csv`, build a text table and a yearly bar, save `Meridian-L1-M01.twbx` |
| `quiz.md` | 12-question knowledge check with answer key; three questions are in Tableau Desktop Specialist exam style |

## How it fits the Meridian story

Dana Whitfield, Meridian's CEO, has heard the analytics team is moving to Tableau and wants "a first look" before anyone builds anything elaborate: total revenue since 2022, and how it has moved year by year. That is exactly the right size for a first lab. You will see the grand total ($50,613,219.96) appear in a text table, turn it into five yearly bars (2022 to 2026), and learn the one idea that trips up every new Tableau user: the difference between a discrete (blue) and a continuous (green) date.

The workbook you save, `Meridian-L1-M01.twbx`, is the start of a chain. Module 2 (Connecting to data) opens it, replaces the single flat file with the 58 monthly extracts Sam Kowalczyk hands over, relates them to the Products, Stores, Customers and Dates tables, and renames the fields with spaces (`OrderDate` becomes `Order Date`). This module alone uses the raw CSV column names.

## Tableau Public or Tableau Desktop?

Both work for this module. The lab is written for Tableau Desktop (14-day trial or Creator licence) and marks every step where Tableau Public behaves differently. The short version: Public cannot save a file to your computer, so at the end of each lab you save to your Tableau Public profile as "Meridian L1 M01" and hide the viz from your public gallery. Everything you build in Level 1 fits inside Tableau Public's limits.
