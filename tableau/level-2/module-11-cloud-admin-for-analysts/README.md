# Module 11: Tableau Cloud/Server for analysts

**Course:** Tableau · Level 2 · Module 11
**Estimated time:** 65 min lecture + 80–90 min lab + 15 min quiz
**Previous:** Module 10, Performance (`Meridian-L2-M10.twbx`, data source **Meridian Sales**)
**Next:** Module 12, Level 2 capstone (opens `Meridian-L2-M11.twbx` and expects the published, certified data source **Meridian Sales (RLS)** and the project tree **Meridian Analytics → Dev, Prod**)

## Why this module matters

Ten modules of Tableau Desktop produce a workbook on a laptop. Meridian's stakeholders consume it on Tableau Cloud, and the moment content is published a different set of questions decides whether it is useful: who can see it, who can change it, which of the many "Sales" data sources is the trusted one, how it stays fresh, and how Catherine King in the West is prevented from seeing Luis Brown's East numbers. Site administration is Sam Kowalczyk's job, but an analyst who understands projects, permission templates, site roles, published data sources and row-level security publishes content that does not need rescuing, and can answer Marcus's "can I get this emailed on Mondays?" in one sentence. The Tableau Certified Data Analyst exam calls this domain *Publish and manage content* (12% of the exam).

## Learning objectives

By the end of this module you will be able to:

1. **Describe** the Tableau Cloud/Server object model (site → projects → content → views) and **build** a nested project tree with locked and customizable permissions, project leaders and group-based permission rules using the View, Explore, Publish and Administer templates.
2. **Distinguish** site roles (Creator, Explorer (can publish), Explorer, Viewer, Unlicensed) from capabilities, and **predict** a user's effective permission from the combination of site role, group rules, Denied and ownership.
3. **Publish** a data source with the right authentication (embedded vs prompted credentials), **schedule** an extract refresh, and **explain** when Tableau Bridge is required for Tableau Cloud.
4. **Compare** four row-level security options (manual user filter, entitlement table with `USERNAME()`/`ISMEMBEROF()`, data source filter enforcement, virtual connections with data policies) and **implement** an entitlement-table filter whose `All` rows work, enforced as a data source filter, then **test** it with Filter as User.
5. **Use and explain** subscriptions, data-driven alerts, custom views, comments, Pulse metrics, web authoring and Tableau Agent availability by site role, and **state** that none of them, nor RLS, exist on Tableau Public or are enforced in Desktop.
6. **Certify** a data source, **read** lineage and Connected Workbooks for impact analysis, **set** a data quality warning, and **find** the most-viewed and stale content from Admin Insights (or a sample extract), applying the content lifecycle actions.

## Prerequisites

- Modules 01–10 completed; in particular the **Meridian Sales** data source with Stores related to Sales on `Store ID`, and the dashboards inside `Meridian-L2-M10.twbx` (Level 1's **Sales Overview**, Module 7's **Drill-into-set**, Module 10's **Fast Dashboard**). `lab.md` has a *Rejoining* section that rebuilds a minimal version in ten minutes.
- A **Tableau Cloud** site where you are a Site Administrator Creator (trial, developer or student site), or Tableau Server 2025.x. Parts A–E of the lab need it; Part F is the Desktop / Tableau Public path and the lab marks an offline alternative for every part.
- Tableau Desktop 2025.x (Creator trial is fine). Data Management (Catalog, virtual connections) is optional; the lab says what to do without it.
- `shared-data/data/L2-analyst/security_region_access.csv` (the entitlement table: five regional managers plus Marcus and Dana with `All`).

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 slide objects, 41 rendered slides, 4 quizzes; render with `node tools/build_deck.js tableau/level-2/module-11-cloud-admin-for-analysts/deck.json`) |
| `module-11-cloud-admin-for-analysts-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-11-cloud-admin-for-analysts-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | Lab 11: project tree and groups (A), entitlement-table RLS published as **Meridian Sales (RLS)** and tested as each manager (B), workbook publish, refresh, subscription and alert (C), certification, lineage, impact analysis (D), Admin Insights or sample usage data (E), Desktop/Public *Simulate User* alternative (F); saves `Meridian-L2-M11.twbx` |
| `quiz.md` | 12-question knowledge check with 4 Certified Data Analyst style questions (Publish and manage domain) |
| `snippets/formulas.txt` | Every formula in the lab: join calculation, `RLS Filter`, the simulated-user variant, the `ISMEMBEROF()` alternative, and the physical-join fallback |
| `snippets/sample_admin_insights.csv` | 30 rows of view-usage data (view, workbook, project, owner, views and unique viewers in 90 days, last viewed, last published) for Part E when Admin Insights is unavailable |

## How it fits the Meridian story

Sam Kowalczyk wants the analytics team to run its own corner of the Tableau Cloud site: a **Meridian Analytics** project with a customizable **Dev** sandbox and a locked **Prod**, a **Meridian Viewers** group with the View template and a **Meridian Analysts** group that can publish to Dev only. The single trusted data source, **Meridian Sales (RLS)**, carries a data source filter built from `security_region_access.csv` so that, with Filter as User, Catherine King sees West ($9,223,765.26), Kari Anderson Mountain ($4,652,022.13), Stacie Ross Central ($6,130,369.16), Luis Brown East ($8,720,854.58), Benjamin Garcia Online ($21,886,208.83), and Marcus and Dana everything ($50,613,219.96). The Module 10 workbook is republished against it with a weekly subscription and a revenue alert, the data source is certified and documented, and a usage review finds the most-viewed view and seven stale items to archive. The capstone promotes this to Prod.

## Certification mapping

Tableau Certified Data Analyst domain *Publish and manage content*: publish workbooks and data sources, set permissions and ownership, schedule extract refreshes, manage data source credentials, implement row-level security with user filters and user functions, use subscriptions, alerts and custom views, certify and describe data sources. Quiz questions 1, 4, 7 and 10 are written in that style.

## Honesty notes

Tableau Cloud's interface changes several times a year. Where this module is not certain of an exact label it describes the location (for example "the data source's actions menu has a certification item" rather than quoting the menu text). Features that depend on licensing are flagged: Data Management (lineage, data quality warnings, virtual connections), Tableau Agent (Tableau+ / Agentforce), Pulse (Tableau Cloud only), Advanced Management (longer Admin Insights retention). Impersonation is Tableau Server only. The Part B step that checks a Sales-only sheet is filtered exists because data source filter propagation in relationship models should be verified on your version; the lab gives a physical-join fallback if it is not.
