# Module 07: Automation, APIs and embedding

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 07 of 10
**Previous:** Module 06, Paginated reports (the Meridian Analytics (Dev) workspace holds the **Meridian Enterprise Model** and **Meridian Executive** from Module 05 Part H and the paginated **Meridian Store P&L** from Module 06) · **Next:** Module 08, Governance and adoption (reads this lab's `Meridian-L3-M07-scripts/inventory.json`)
**Estimated time:** 60–70 min lecture + 90 min lab

Every click in the Fabric portal is backed by a REST API. This module teaches you to call it: how an Entra app registration and a service principal get a token, which endpoints cover refresh, export, import, admin scans and activity events, and how the same calls look in PowerShell (`MicrosoftPowerBIMgmt`), Python (`requests` + MSAL), the Fabric REST API and `fab` CLI, and Power Automate. The second half covers embedding, from publish to web (public, dangerous) through secure embed and SharePoint to Embed for your organisation and Embed for your customers with embed tokens and the JavaScript SDK, service principal profiles for multitenancy, XMLA and TOM, throttling, and security hygiene.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** how a service principal authenticates to the Power BI and Fabric REST APIs (app registration, client secret, the `.default` scope, the tenant setting, the security group, the workspace role) and **diagnose** a 401 by locating which of those is missing.
2. **Call** the refresh, refresh-history, enhanced-refresh, export-to-file and admin-scan endpoints from PowerShell and Python, **implementing** the 202-then-poll pattern and honouring `429 Retry-After`.
3. **Build** a Power Automate flow that reacts to a data-driven alert, refreshes a semantic model, exports a filtered PDF and emails it.
4. **Choose** the correct embedding model for a scenario (publish to web, secure embed, SharePoint/Teams, user owns data, app owns data, Fabric embedded) and **justify** it on security, licensing and effort.
5. **Generate** an embed token with an effective identity for RLS and **embed** a report with `powerbi-client`, including token renewal before expiry.
6. **Apply** security hygiene to automation: secrets in Key Vault or environment variables, least privilege per principal and environment, rotation and audit via activity events.

## Prerequisites

- Modules 1–6 of this level; in particular the published workspace from Lab 6 (or the *Rejoining* steps in `lab.md`), the incremental refresh partitions on `Sales` from Module 3 (used by the enhanced refresh body), and the RLS roles from Level 2 Module 10 (used by the embed token's effective identity).
- Level 1 Module 11 concepts (workspaces, publishing, data alerts) and Level 2 Module 11 (deployment pipelines, XMLA endpoint).
- Software: PowerShell 7 (or 5.1) with `MicrosoftPowerBIMgmt`; Python 3.10+ (`pip install msal requests` for live mode only); a browser. Optional: `pip install ms-fabric-cli` for the stretch goal.
- Accounts: **none** for dry-run mode. A Power BI account for interactive parts; an **Entra app registration approved by a Fabric administrator** for service-principal parts; a **Fabric trial/Fabric/Premium/PPU capacity** for export to file, enhanced refresh and production embed tokens. The lab states, part by part, which it needs and what to do without it.

## Estimated time

| Part | Time |
|---|---|
| Lecture (deck, 38 spec slides / 42 rendered, 4 quizzes) | ~65 min |
| Lab 7 (Parts A–F, all with dry-run paths) | 90 min |
| Quiz (12 questions) | ~15 min |

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; render with `node tools/build_deck.js powerbi/level-3/module-07-automation-apis/deck.json` |
| `module-07-automation-apis-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 7: app registration (with an "if you cannot" path), PowerShell refresh, Python export and enhanced refresh, Power Automate flow, embedding pages and embed token, admin scan inventory; stretch goals, troubleshooting, answer key |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300]/[DP-600] |
| `snippets/list_and_refresh.ps1` | Part B: connect (interactive or service principal), list workspaces, find Meridian Analytics (Dev), refresh, poll, print duration; `-WhatIf` dry run |
| `snippets/export_report.py` | Part C: MSAL client-credentials token, export Meridian Executive to PDF filtered to `Stores/Region eq 'West'`, poll, download `Meridian-West.pdf`; `--refresh-partitions` enhanced refresh of the 2026 `Sales` partitions; `--dry-run` |
| `snippets/enhanced_refresh_body.json` | The enhanced refresh body as a standalone file (Postman, `Invoke-PowerBIRestMethod -Body`) |
| `snippets/embed.html` | Part E: secure embed page (File → Embed report → Website or portal iframe) |
| `snippets/embed_token.py` | Part E: `GenerateToken` request for Embed for your customers, with optional effective identity; `--dry-run` prints the request and a placeholder token |
| `snippets/embed-app-owns-data.html` | Part E: `powerbi-client` 2.23.1 embed with token renewal; with the placeholder token it prints the config instead of calling Power BI |
| `snippets/admin_scan.py` | Part F: workspace GetInfo scan → status → result → `inventory.json`; `--dry-run` uses the sample scan result |
| `snippets/github-action-nightly-refresh.yml` | Stretch 2: GitHub Actions workflow that runs the refresh script nightly with secrets from the repository |
| `snippets/samples/` | Expected dry-run outputs for Parts B/C/E/F: `export_report.dry-run.txt`, `export_report_refresh.dry-run.txt`, `embed_token.dry-run.txt` (request, stderr), `embed-config.dry-run.json` (browser config, stdout), `admin_scan.dry-run.txt`, `scan_result_sample.json` (stands in for the scan API response), `inventory_expected.json` |

Snippet extensions outside the authoring guide's list: `.ps1` (PowerShell), `.html` (embed pages), `.yml` (GitHub Actions) and the `.txt`/`.json` dry-run samples.

Every script prints the exact HTTP requests it would make before (or instead of) sending them, so a student without an app registration completes the whole lab and checks their output against `snippets/samples/`. `msal` and `requests` are imported lazily; dry runs work with plain Python (`python3 -I snippets/export_report.py --dry-run`).

## How it fits the Meridian story

Sam Kowalczyk (IT / Data Platform lead) is tired of chores that only work while someone is at a browser: the Meridian model refreshes at 06:00 whether or not the warehouse load has finished, Marcus's West region PDF is exported by hand, and nobody has an inventory of what is in the workspaces. He wants an identity for automation (`Meridian-BI-Automation`), a refresh that a job can trigger and watch, the export scripted, and a workspace inventory he can hand to Module 8's governance audit. Marcus Oyelaran (VP Retail Operations) wants the West PDF in his inbox when the revenue alert on the Meridian Executive dashboard fires; the filtered PDF's Total Revenue card reads **$9,223,765.26** (West, all years) with **19,901** orders. The intranet gets the executive report through secure embed, and a hypothetical partner portal shows how app-owns-data embedding would give a regional manager such as Catherine King her West-only view through an embed token with an effective identity. Module 8 reads the `inventory.json` this lab produces.

## Honesty notes for instructors

- We cannot run PowerShell, Power Automate, Entra or the Fabric portal here. The Python scripts were executed in dry-run mode (no network) and their outputs are the files in `snippets/samples/`; the PowerShell script was reviewed but not executed. Verify `-WhatIf` output on your machine before class and update Checkpoint B if a line differs.
- Tenant setting names move. The deck and lab use the 2026 wording (*Service principals can use Fabric APIs*, *Service principals can access read-only admin APIs*) and mention the older *Allow service principals to use Power BI APIs*. Describe the function to your admin if the label differs.
- Limits in the throttling slide (8 refreshes/day on shared capacity, 200 admin API calls/hour, 500 GetInfo calls/hour with 100 workspaces each, activity events one day per call and 30-day retention) are current as written but change; the per-endpoint Microsoft Learn page is authoritative.
- Incremental refresh partition names (`2022`, `2026Q1`, `2026Q410`, …) follow Power BI's Year / YearQn / YearQnMM convention, the same scheme Module 3 and the capstone quote, and depend on when the policy last ran; the lab tells students to check theirs in Tabular Editor before a live enhanced refresh.
- The Fabric REST API's semantic model refresh endpoint and parts of the `fab` CLI are evolving (some verbs are preview). They appear only in the two-column slide and a stretch goal, with that caveat.
- The Power Automate *Export To File for Power BI Reports* action's report-level filter field is described by function ("the report-level filter field under Show advanced options") because its label has changed between connector versions.
- Embed tokens can be generated without a capacity in development mode with limits; production app-owns-data embedding requires an F, A or P SKU. `powerbi-client` is pinned to 2.23.1 on jsDelivr.
