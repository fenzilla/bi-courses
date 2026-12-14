# Module 11: Stories, publishing and sharing

**Course:** Tableau · Level 1 · Module 11
**Estimated time:** 60 min lecture + 75 min lab
**Previous:** Module 10, Formatting and visual best practices (`Meridian-L1-M10.twbx`)
**Next:** Module 12, Level 1 capstone (opens `Meridian-L1-M11.twbx`)

## Why this module matters

A dashboard that lives only on your laptop helps nobody. Modules 01–10 taught you to connect, shape, analyze, build and polish. This module is about the last mile: turning a set of views into a guided narrative (a *story*), getting the work in front of people (Tableau Public, Tableau Cloud or Tableau Server), keeping the data fresh once it is there (extracts, refresh schedules, Tableau Bridge), controlling who sees what (site roles and permissions), pushing insights to people instead of waiting for them to log in (subscriptions, data-driven alerts, Pulse) and handing over static copies when that is what the stakeholder actually wants (PDF, PowerPoint, Excel, images). *Sharing insights* is 25% of the Tableau Desktop Specialist exam, and almost every question in that domain comes from this module.

## Learning objectives

By the end of this module you will be able to:

1. **Build** a Tableau story with five story points, insight-style captions and a chosen navigator style, and **explain** when a story is a better choice than a dashboard.
2. **Publish** a workbook to Tableau Public (hidden from your profile, with download disabled) or to a Tableau Cloud project, choosing the right options (sheets as tabs, include external files, permissions).
3. **Distinguish** Tableau Cloud from Tableau Server and **describe** the content model (site → project → workbook / data source / flow → view) and how site roles combine with content permissions.
4. **Publish** a data source separately from a workbook, **explain** why (reuse, single source of truth, certification) and **state** what Tableau Bridge is for.
5. **Configure** a subscription and a data-driven alert on a published view, and **describe** Tableau Pulse and Tableau Mobile at a conceptual level.
6. **Export** a dashboard as PDF and PowerPoint and a crosstab to Excel, and **choose** between .twb, .twbx, .tds, .tdsx and .hyper for a given hand-off.

## Prerequisites

- Modules 01–10 completed, or the *Rejoining* steps in `lab.md`.
- Tableau Desktop 2025.x (or Tableau Public; differences are noted in the lab).
- For Lab Part B (Cloud path): a Tableau Cloud trial or student site where you have a Creator site role. Part B also has a Tableau Public path and an offline alternative, so nobody is blocked.
- `shared-data/data/L1-core/` on your machine.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (35 slide objects, 39 rendered slides; render with `node tools/build_deck.js tableau/level-1/module-11-stories-publishing/deck.json`) |
| `module-11-stories-publishing-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 11: the "Meridian Growth Story", publish to Public or Cloud, publish a data source, export; saved as `Meridian-L1-M11.twbx` plus a published viz |
| `quiz.md` | 12-question knowledge check with 4 Tableau Desktop Specialist style questions |

## How it fits the Meridian story

Dana Whitfield, CEO, is presenting Meridian's five-year results to the board and wants a guided walk-through, not a dashboard she has to click around in: total revenue of $50,613,219.96 across 2022–2026, roughly 12% growth a year, a strong summer season driven by Water Sports (39.20% of all revenue) and an online share that has risen from 36.04% in 2022 to 49.00% in 2026. Sam Kowalczyk (IT / Data Platform) wants the workbook published to a development project on Tableau Cloud with the **Meridian Sales** data source published separately so other analysts reuse one source of truth, and he reminds you that a local-file extract will only refresh through Tableau Bridge. Lena Okafor (Finance Controller) just wants the Sales Overview dashboard as a PDF and the Category × Year table in Excel for the board pack.

## Certification mapping

Tableau Desktop Specialist domain *Sharing insights* (stories, publishing, exporting, file types) and *Understanding Tableau concepts* (Cloud vs Server, site roles, extracts vs live).
