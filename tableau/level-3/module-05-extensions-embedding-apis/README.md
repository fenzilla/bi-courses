# Module 05: Extensions, embedding and APIs

**Course:** Tableau · Level 3 · Module 05
**Estimated time:** 65 min lecture + 90 min lab + 15 min quiz
**Previous:** Module 04, Advanced calculations and data scaffolding (`Meridian-L3-M04.twbx`)
**Next:** Module 06, Tableau Pulse and AI (defines Pulse metrics on the same certified source; the capstone reuses this module's embed page and admin script)

## Why this module matters

Four modules of Level 3 have built governed data sources, production Prep flows, a design system and advanced calculations, all inside Tableau. Meridian's stakeholders now want the results outside it: Priya wants the Executive dashboard inside the e-commerce admin portal with no second login; Sam wants the Monday PDF, the extract refresh and new-hire onboarding scripted; Tomás wants to know what breaks before he renames a field; Lena wants revenue by region as numbers for the finance ledger, not as a chart. Each request maps to a developer surface on the Tableau platform, and this module is both a map of all nine and hands-on practice with the ones an analyst-developer actually uses: the Extensions API, Embedding API v3 with connected apps, the REST API through `tableauserverclient`, the Metadata API (GraphQL), the VizQL Data Service and webhooks. The Hyper API, the Connector SDK and tabcmd are placed on the map and compared.

## Learning objectives

By the end of this module you will be able to:

1. **Map** a stakeholder request to the right surface among Embedding API v3, Extensions API, REST API (tableauserverclient / tabcmd), Metadata API, VizQL Data Service, Hyper API, Webhooks and Connector SDK, and **justify** the choice against the alternatives.
2. **Build and load** a minimal dashboard extension (a `.trex` manifest, a page and a script) that reads selected marks with `getMarksAsync`, and **explain** sandboxed vs network extensions, the permission prompt and the site allowlist.
3. **Embed** a published dashboard with the `<tableau-viz>` web component, **apply** a filter from page controls with `applyFilterAsync`, **handle** `markselectionchanged` events, and **mint** a connected-app direct-trust JWT with the correct header and claims, stating the 10-minute and single-use limits.
4. **Automate** site chores in Python with `tableauserverclient`: PAT sign-in, listing a project's workbooks, exporting a view as PDF, refreshing an extract and waiting on the job, adding a user to a group, and reading permission rules.
5. **Query** lineage with the Metadata API: everything downstream of a published data source, and every calculated field that references a column; and **pull** governed aggregates from the VizQL Data Service, validating them against `REFERENCE_NUMBERS.md`.
6. **Register** a webhook for `DatasourceRefreshSucceeded`, **describe** a safe receiver, and **apply** the security rules for personal access tokens, connected-app secrets, least-privilege service accounts and domain allowlists.

## Prerequisites

- Level 3 Modules 01–04. In particular the published, certified data source **Meridian Sales (Certified)** and the **Meridian Analytics → Dev / Prod** project tree (Module 01), and the Level 2 capstone workbook published to Prod as **Meridian Executive Analytics** with its **Executive** dashboard (Level 2 published it to `Dev`; if it is not in `Prod` under that name, publish `Meridian-L2-Capstone.twbx` there before Part A or edit `VIEW` in the embed page). The lab's *Rejoining* section explains the offline path if any of these is missing.
- Python 3.10+ with `requests`. Optional for full mode: `PyJWT`, `tableauserverclient`. No package is needed for `--dry-run`.
- A Tableau Cloud site where you are a Site Administrator (trial or developer site) for the full-mode steps; every part of the lab also runs offline in `--dry-run` mode, and the embed page has a Tableau Public fallback.
- Tableau Desktop 2025.x for the extension part.
- Comfort reading short JavaScript, Python and JSON. No prior web-development experience is assumed; every file is provided.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 38 slide objects, 42 rendered slides, 4 quizzes; render with `node tools/build_deck.js tableau/level-3/module-05-extensions-embedding-apis/deck.json` |
| `module-05-extensions-embedding-apis-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | Lab 05 in six parts: A embed page and JWT; B tableauserverclient admin script; C Metadata API lineage; D VizQL Data Service; E dashboard extension; F webhook. Every script has `--dry-run`; checkpoints are stated for dry-run and full mode |
| `quiz.md` | 12-question knowledge check, 3 marked [TDA] |
| `snippets/embed/index.html` | Embeds the Executive dashboard with `<tableau-viz>` (Cloud with connected-app token, or Tableau Public fallback), a Region drop-down calling `applyFilterAsync` on every worksheet, an event log for `firstinteractive`, `markselectionchanged` and `filterchanged`, an Export PDF button |
| `snippets/embed/make_jwt.py` | Mints a connected-app direct-trust JWT with PyJWT; `--dry-run` prints header and claims and needs no secret or library |
| `snippets/tsc_admin.py` | tableauserverclient: list Prod workbooks, export the Executive view as PDF, refresh *Meridian Sales (Certified)* and wait, add a user to *Meridian Viewers*, print Prod permission rules; `--dry-run` prints each REST request and writes canned `out/workbooks.json`, `out/permissions.json`, placeholder `out/executive.pdf` |
| `snippets/metadata_query.graphql` | Two GraphQL operations: `DownstreamOfCertified` and `CalcsUsingLineTotal` |
| `snippets/metadata_query.py` | Runs both operations against `/api/metadata/graphql`; `--dry-run` parses a canned response in the API's shape (3 workbooks / 16 sheets; 7 calculations) |
| `snippets/vds_query.py` | VizQL Data Service query for SUM(Line Total) by Region; `--dry-run` prints the request body and the five reference values, total $50,613,219.96; full mode validates the live answer against them |
| `snippets/extension/manifest.trex` | Extension manifest (validates as XML; no `full data` permission needed) |
| `snippets/extension/index.html`, `app.js` | The Selection Summary extension: count and SUM(Line Total) of marks selected on the *Category bar* sheet; served with `python3 -m http.server 8765` |
| `snippets/webhook.py` | Registers a `DatasourceRefreshSucceeded` webhook via REST; `--dry-run` prints the create request and a sample payload; `--list` / `--delete` for cleanup |

Run any script offline with `python3 -I <script> --dry-run`. Full mode reads `TABLEAU_SERVER`, `TABLEAU_SITE`, `TABLEAU_PAT_NAME`, `TABLEAU_PAT_SECRET` (and `TABLEAU_CA_CLIENT_ID`, `TABLEAU_CA_SECRET_ID`, `TABLEAU_CA_SECRET` for the JWT) from the environment; no secret is ever written to a file.

## How it fits the Meridian story

Priya's portal gets the Executive dashboard through `embed/index.html`: a connected app named *Meridian portal* signs each manager in silently, so Catherine King's token shows West only ($9,223,765.26 all-years) while Dana's shows everything ($50,613,219.96). Sam's `tsc_admin.py` lists the three Prod workbooks, renders `executive.pdf`, refreshes the certified extract, adds Priya to *Meridian Viewers* and prints the Prod permission rules Level 2 Module 11 set up. Tomás's two GraphQL queries show every workbook downstream of *Meridian Sales (Certified)* and every calculation that touches `Line Total`. Lena's `vds_query.py` returns the five regional totals from `REFERENCE_NUMBERS.md` without a viz. The Selection Summary extension on the *Extension test* dashboard reads 27,315,569.76 when Water Sports and Camping are selected. A webhook on the certified refresh is the trigger for the Monday PDF. The Module 10 capstone reuses the embed page as its delivery component and the admin script as its automation component.

## Certification mapping

Tableau Certified Data Analyst domain *Publish and manage content*: publish and share content, schedule and manage extract refreshes, manage credentials and permissions, and consume governed published data sources. Quiz questions 4, 7 and 10 are written in that style. Extensions, embedding, the Metadata API and VDS are beyond the exam and are taught for the Level 3 outcome of running a Tableau platform.

## Honesty notes

- Nothing here was executed against a live Tableau site; every script's dry-run mode was run and its outputs validated (XML, JSON), and the full-mode code follows the current public documentation for tableauserverclient, the REST API (version 3.24 paths), the Metadata API schema and the VizQL Data Service request format. Field names in the VDS and Metadata examples (`fieldCaption`, `referencedByCalculations`, `downstreamWorkbooks`) are as documented at time of writing; the lab's troubleshooting table gives a fallback query if your server's schema differs.
- Dashboard extension UI labels (*Objects → Extension*, *Access Local Extensions*) and Cloud settings locations (*Settings → Connected Apps*, *Settings → Extensions*) are described as of Tableau 2025.x; where a label may vary, the lab describes the location.
- The VizQL Data Service requires Tableau Cloud or Tableau Server 2025.1 or later. Connected apps do not exist on Tableau Public, which is why the embed page has a token-free Public fallback. Publishing a `localhost` network extension to Tableau Cloud is not possible; the lab says what production hosting requires.
- The canned dry-run data (workbook names, LUIDs, permission rules, downstream sheets, calculation list) is illustrative sample data in the APIs' response shapes; the only values that must match the data are the revenue figures, which come from `REFERENCE_NUMBERS.md`.
