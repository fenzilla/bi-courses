# Module 07: Governance and administration

**Course:** Tableau · Level 3 · Module 07
**Estimated time:** 65 min lecture + 90 min lab + 15 min quiz
**Previous:** Module 06, Tableau Pulse and AI (`Meridian-L3-M06.twbx`)
**Next:** Module 08, Statistics and advanced analytics with TabPy (opens `Meridian-L3-M06.twbx`: this module's `Meridian-L3-M07.twbx` is the BI Health workbook on sample site data and is not a link in the Meridian workbook chain; the `governance/` folder is reused by the capstone)

## Why this module matters

Level 2 Module 11 taught you to behave well on a Tableau Cloud site: projects, permission templates, publishing, row-level security, certification. Six Level 3 modules later, Meridian's site has a certified data source, virtual connections, scheduled flows, a design system, embedded dashboards and Pulse metrics, and nobody has written down who owns any of it or what happens when it stops being used. This module changes your seat from author to platform co-owner. You learn the governance framework Tableau publishes as Blueprint (people, process, technology; data governance and content governance), the administration model on Cloud and Server (sites, site roles, groups, SAML, SCIM, licensing), what the Advanced Management add-on buys, how to analyse the Admin Insights data sources as you would any other data, and how to turn findings into procedures: a lifecycle policy, a permission redesign, certification criteria, a promotion plan and a standards document. The lab is a full governance audit that runs on provided sample data, so it needs no site, and its output is the governance pack the Level 3 capstone requires.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** the people → process → technology framing and Tableau Blueprint's data governance and content governance areas, and **diagnose** a site problem (for example a Default project full of unowned workbooks) as a gap in one of them.
2. **Contrast** the Tableau Cloud site administrator with the Tableau Server administrator (scope, identity options, upgrades, backups, scaling) and **describe** how SAML single sign-on, SCIM provisioning and login-based licence management combine to onboard and offboard users automatically.
3. **Summarise** role-based licensing and Tableau+ and **identify** the Advanced Management features (Resource Monitoring Tool, Content Migration Tool, activity log, extended Admin Insights retention, customer-managed encryption keys, Bridge pooling capacity) and which deployment each applies to.
4. **Build** custom admin views from Admin Insights-shaped data (TS Events, Site Content) that find the most-viewed content, content with no access in 90 days, Creator licences with no publishes, the largest extracts and failed refreshes, and **compute** five BI Health KPIs (active users, view rate, extract success rate, slow views, stale content %).
5. **Write** a content lifecycle policy with dated rules (stale → tag → notify → archive → delete, plus an owner-change procedure) and **run** a `tableauserverclient` script that lists and tags stale items, in dry-run mode on a CSV export.
6. **Design** a project hierarchy with locked templates on groups (Certified / Sandbox / Archive, domain sub-projects), **apply** a 12-plus-criterion certification checklist to a published data source, **plan** a Dev → Prod migration with the Content Migration Tool and its REST alternative, and **document** all of it in a BI standards document with a weekly / monthly / quarterly operating rhythm.

## Prerequisites

- Level 2 Module 11 (projects, permissions, RLS, certification, Admin Insights basics) and Level 3 Modules 01–06; in particular the published **Meridian Sales (Certified)** data source from Module 01 (Part D of the lab applies the certification checklist to it; the lab gives a fallback) and the design-system workbook from Module 03 (referenced by the standards document).
- Tableau Desktop 2025.x. A Tableau Cloud site is **optional** for this lab: every part states what to do with and without one, and all checkpoint numbers come from the sample CSVs.
- Python 3 for the stale-content script. Dry-run mode needs no packages; a real run needs `pip install tableauserverclient` and a Personal Access Token.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 36 slide objects, 40 rendered slides, 4 quizzes (render with `node tools/build_deck.js tableau/level-3/module-07-governance-administration/deck.json`) |
| `module-07-governance-administration-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 7, the governance audit: usage audit and BI Health dashboard (A), lifecycle policy and `stale_content.py` (B), project and permission redesign (C), certification checklist (D), Dev → Prod migration plan (E), `Meridian-BI-Standards.md` (F); deliverables under `governance/` plus `Meridian-L3-M07.twbx` |
| `quiz.md` | 12-question knowledge check; 3 questions tagged **[TDA]** (Tableau Certified Data Analyst, *Publish and manage content*) |
| `snippets/sample_ts_events.csv` | 321 site events over 180 days (2026-05-20 to 2026-11-15): event time, user, site role, event type (view / publish / download / delete), content name, project, view duration in seconds. Shaped like the Admin Insights **TS Events** source |
| `snippets/sample_site_content.csv` | 40 content items: id, name, type (workbook / data source / flow), project, owner and site role, created, last viewed, size in MB, certified flag, extract refresh status. Shaped like **Site Content** |
| `snippets/stale_content.py` | Lists content with no views in 180 days and tags it `stale` with `tableauserverclient`; `--dry-run` works on the sample CSV with no site. Run from the module folder: `python3 -I snippets/stale_content.py --dry-run` → 4 items, 412.4 MB (7 items, 484.8 MB with `--exclude-project None`) |

## How it fits the Meridian story

Sam Kowalczyk is about to renew Meridian's Tableau contract and wants evidence. The sample export is Meridian's site as of 2026-11-16: 24 users (8 Creator-type, 3 Explorers, 13 Viewers), 40 items across Meridian Analytics/Prod and /Dev, Finance, Default and Archive. The audit finds that **Meridian Executive** is the most-viewed workbook (40 views in 90 days), that **12** items have not been opened in 90 days and **7** not in 180, that three Creator seats never published (one belongs to Chen Wei, who has left and still owns four items), that **Web Sessions** is a 1.8 GB extract, and that three scheduled refreshes failed last run, including **Targets** in Prod. The BI Health dashboard reports active users 20, view rate 63.0%, extract success 76.9%, slow views 10.0% and stale content 17.5%, against the targets the standards document sets. The lifecycle policy, the Certified / Sandbox / Archive design with group templates, the certification checklist applied to Meridian Sales (Certified), the migration plan and `Meridian-BI-Standards.md` are the governance pack the capstone requires, and Module 9's platform-strategy memo quotes the KPIs.

## Certification mapping

Tableau Certified Data Analyst domain *Publish and manage content*: permissions and ownership, certification, scheduling and refresh management, site roles and content lifecycle. Tableau Server/Cloud administration (sites, site roles, groups, identity, Advanced Management, Admin Insights) is covered by the Tableau Server Certified Associate and Tableau Cloud administrator learning paths rather than the Data Analyst exam; quiz questions 1, 5 and 9 are written in the Data Analyst style.

## Honesty notes

Tableau Cloud and the Advanced Management feature list change several times a year. The deck names the features Tableau has documented for years and avoids quoting limits that move: in particular, Tableau Bridge pooling is available on Tableau Cloud without the add-on and the deck says only that Advanced Management raises its capacity; confirm the current gating on the Advanced Management overview page. The Admin Insights data source and field names in the lab are the sample file's; real sources use slightly different names (for example `Last Accessed At`), and newer sources (Permissions, Job Performance, TS Web Requests) exist on some sites. The REST API does not expose a last-viewed date, and the script's docstring says so; on a real site it works from an Admin Insights export or treats REST results as candidates. Where an exact menu label is uncertain the lab describes the location ("the asset permissions setting at the top of the Permissions dialog"). Content Migration Tool steps follow its documented plan → selection → mappings → transformations → run structure without quoting dialog text. Licence prices in stretch goal 3 are illustrative units, not Tableau's list prices.
