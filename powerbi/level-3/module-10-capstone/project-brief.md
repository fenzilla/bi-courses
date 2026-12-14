# Capstone project brief: Meridian Enterprise Analytics Platform

**Course:** Power BI · Level 3 · Module 10 (capstone)
**Time:** self-paced 10–12 hours; in class 3 × 3-hour sessions plus a 15-minute presentation
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Design and build the platform, not another report: one governed place where Meridian's data lands, one certified model everyone reports from, automated and documented well enough that someone who is not you can run it."
**You will build:** an architecture document, a working Fabric (or dataflow-fallback) build feeding a certified composite semantic model with incremental refresh, advanced DAX patterns, RLS + OLS and a clean BPA run, a thin executive report and a paginated store P&L, automation scripts with a nightly schedule and a scan-based inventory, a governance pack, a 15-minute architecture presentation and a one-page runbook
**Start from:** `Meridian-L3-M09.pbip` and the Fabric items from Modules 2, 3, 6 and 7 (or see *Rejoining* in section 6)
**Deliver:** the folder `Meridian-L3-Capstone/` (structure in section 5), in Git

---

## 1. The request

Two people have asked for this, from opposite ends of the organisation. Every deliverable should answer one of them.

> **From:** Sam Kowalczyk, IT / Data Platform lead
> **Subject:** The platform, properly this time
>
> We have thirty-odd pbix files in personal workspaces, four copies of the sales model that disagree with each other, a refresh that fails on the first Monday of every month, and a regional manager who saw another region's numbers last quarter because somebody published a copy without roles. Dana has approved a Fabric capacity. I want one platform: data lands in a lakehouse, one certified model is the source of truth, every report is thin, security lives in the model, refresh runs itself and tells us when it fails, and everything is in Git so I can see who changed what. Write it down as an architecture I can defend to the finance committee: what it costs, what breaks, what we do when it breaks. Then build it.
>
> Constraints from my side: no personal workspaces, no credentials in code, nothing I cannot redeploy from the repository. Assume the Pro licences we have today and the smallest Fabric SKU that works; tell me when we would need a bigger one.

> **From:** Dana Whitfield, CEO
>
> Three things. First, the Monday numbers have to be the same whoever opens them: revenue, revenue after returns, attainment, online share. Second, Lena needs the store P&L delivered to each store manager's inbox on the first of the month as a PDF, without anyone clicking anything. Third, I want to be able to ask the model a question in plain English in Copilot and trust the answer, which Sam tells me means the model has to be prepared for it. Fifteen minutes in front of me and Sam at the end: what you built, what it costs, what the risks are. No demo of clicking around a report.

Lena, Marcus, Priya and Tomás are consulted, not driving: their Level 2 and Level 3 lab requests (net revenue, attainment to date, online share, cohorts, ABC, EUR reporting, the store hierarchy) are the measures the certified model must carry.

## 2. Required deliverables

### 2.1 Architecture document (`docs/architecture.md`, 4–8 pages)

Written for Sam and the finance committee: plain English first, detail in appendices. Required sections, in this order:

1. **Context.** Who uses the platform, the tables and their sizes (Sales 169,502 lines growing ~3,200–4,300 a month; WebSessions 300,000 sessions over 22 months growing ~11,000–18,000 a month; dimensions), freshness required per stakeholder, licences and capacity available, number of report authors.
2. **Options considered.** At least three storage architectures compared in a table with the columns of the Module 1 ADR template (freshness, model size, DAX/feature fit, performance, cost/licence, operational risk): at minimum *all Import*, *Import + DirectQuery web sessions with an aggregation* (composite), and *Direct Lake on the lakehouse gold layer*. State which you chose and why in two sentences. If you took the dataflow fallback, the option table still has to include Direct Lake with an honest assessment.
3. **Chosen architecture diagram**, as a Mermaid diagram or a numbered text description: sources → bronze → silver → gold (or Dataflows Gen1 → Import) → certified semantic model → thin report / paginated report / Copilot → consumers; workspaces per stage; where the gateway sits (if any); where Git sits.
4. **Data flow.** For each layer: what lands, in what format (CSV, Delta), what transforms run (notebook, Dataflow Gen2), what the output tables are, who owns it.
5. **Security model.** Workspace roles per stage; who is in which semantic-model role; the RLS rules (dynamic, from `security_region_access.csv`) and the OLS rule (`Customers[Email]`); what viewers, members and admins can and cannot see; how the paginated report respects RLS when it is sent as a subscription.
6. **Refresh and latency targets.** A table: object, schedule, expected duration, latency a user sees, what fails first. Sales incremental (archive 5 years, refresh 1 month); web aggregation; dimensions; Direct Lake framing or dataflow refresh; the paginated subscription time.
7. **Cost estimate.** Capacity units and licences: which F SKU (and why that size), pay-as-you-go versus reserved, Pro/PPU licences for authors and viewers, what changes at F64. Give the arithmetic, not just a number, and state the price date you used (prices change; the rubric grades the method).
8. **Risks.** At least six, each with likelihood, impact and the mitigation you built or recommend (examples: DirectQuery source unavailable; Direct Lake falls back to DirectQuery and gets slow; incremental refresh policy breaks when the source stops folding; refresh overlaps the subscription; a measure change breaks the paginated report; the service principal secret expires).

### 2.2 Working build: data platform and certified model

| Component | Requirement | Verified by |
|---|---|---|
| Lakehouse medallion **or** dataflow fallback | Fabric lakehouse with `bronze` (raw CSVs as files or tables), `silver` (cleaned, typed Delta tables; `products_export_raw` cleaned here), `gold` (`fact_sales`, `fact_returns`, `fact_targets`, `fact_inventory`, `fact_web_sessions`, `dim_*`, `dim_date`). **Fallback:** Dataflows Gen1 (one per silver table) consumed by Import. | Row counts in gold = source counts: 169,502 / 12,937 / 16,800 / 147,320 / 300,000 / 343 / 40 / 24,000 / 255 |
| Composite semantic model | Core star in **Import** from gold (or dataflows); `WebSessions` in **DirectQuery** (SQL analytics endpoint of the lakehouse, or a free SQL Server Express/LocalDB loaded with Module 1's `web_sessions_sqlserver.sql` in the fallback; the built-in ODBC connector is Import-only, so `meridian.db` cannot be the DirectQuery source, as Module 1 explained) with the Import aggregation table `WebSessions_Agg` (Date × Device × Channel, 11,858 rows) registered under **Manage aggregations**; `Dates`, `Device`/`Channel` dimensions in **Dual**. A Direct Lake model for the gold layer is a welcome *additional* deliverable, documented in the options table, but the certified model graded here is the composite one. | Sessions = 300,000 in under a second (aggregation hit in DAX Studio server timings); a SessionID-level visual shows a DirectQuery event |
| Incremental refresh on Sales | `RangeStart`/`RangeEnd` parameters, policy archive **5 years**, refresh **1 month**, source folds; optional *detect data changes* on ShipDate | Partitions visible over XMLA (Tabular Editor or SSMS). Names follow Power BI's Year / YearQn / YearQnMM scheme (Module 3) and depend on the refresh date: with a refresh run in November 2026 expect yearly `2021`–`2025` (2025 = **39,694** rows), quarterly `2026Q1`–`2026Q3` (**7,078 / 11,385 / 12,538**), monthly `2026Q410` = **3,201** and `2026Q411` = 0 (the refresh partition; the data ends 31 Oct 2026) |
| Calculation group | *Time Calculations* (Current, PY, YoY %, YTD, Rolling 12M) with a dynamic format string on YoY % | 2026 → PY $11,815,659.61, YoY −9.0% |
| Advanced patterns (Module 4) | Cohort retention matrix (first-purchase month × months since), ABC class (static column **and** dynamic measure), currency selector with daily rates (USD/EUR/GBP/CAD), Employees parent-child hierarchy with PATH functions | 2024-01 cohort 164 customers, 15 retained at month 3 (9.15%); A/B/C = 130/96/117; 2025 revenue in EUR $11,309,440.71; Catherine King's subtree $9,223,765.26 |
| Security | Dynamic RLS (*Region Manager*: region(s) from `'Security Region Access'[Email]`; *Executive*: `All`) on `Stores`, propagating to every fact; **OLS** hiding `Customers[Email]` from *Region Manager* (Tabular Editor) | Test matrix in section 2.6; a visual using Email errors for a regional manager and works for an executive |
| BPA clean | Microsoft's Best Practice Analyzer rules plus the Meridian rule file from Module 5: **zero errors**; warnings either fixed or listed with a one-line justification each | BPA report exported (`tests/bpa-report.txt`) |
| Descriptions | A description on every visible table, column and measure (the Module 5 script drafts them; you refine the ones Copilot will read) | Tabular Editor: no visible object with an empty Description |
| Copilot-prepared | Synonyms on the ten most-asked fields, five verified answers (Total Revenue, Net Revenue, Attainment % To Date, Online Revenue %, Units On Hand), *Prep data for AI* settings reviewed; **Certified** endorsement applied in Prod (or Promoted + a note if you cannot certify) | Screenshot or TMDL diff of the linguistic schema; endorsement visible on the model |

### 2.3 Reports

1. **Thin executive report** (`reports/Meridian-Exec.pbip`): a live connection to the certified model, **no local tables or measures** except, at most, a report-level measure for a title. Three pages: *Executive summary* (the six Monday numbers: Total Revenue, Net Revenue, Margin %, Attainment % To Date, Online Revenue %, Units On Hand, plus the calculation-group matrix), *Web* (sessions, conversion rate, attributed revenue by device and channel from the aggregation), *Currency & hierarchy* (the currency selector and the Employees hierarchy). Insight titles and alt text as in Levels 1–2. Embed the paginated report as a visual on a fourth page or as a button.
2. **Paginated store P&L** (`reports/Store-PnL.rdl`): parameters **Store** and **Month** cascading from the semantic model; a matrix of Category × (Revenue, Cost, Margin, Target, Attainment %) grouped on `Category[Category]`, the bridge table, as in Module 6 (grouping on `Products[Category]` repeats the store-month target on every row), with conditional formatting on attainment (Module 6's bands: green ≥ 95%, amber 85–95%, red < 85%); page per store when *All* is chosen; header with store name and month, footer with page number and refresh timestamp. Published to the Prod workspace with **subscriptions**: Marcus gets every store on the 1st at 07:00; at least one store manager gets only their store (parameter value fixed in the subscription). Expected values: Meridian Denver (S013), 2025: Revenue **$182,726.87**, Cost $98,586.71, Margin $84,140.16, Target $201,923.00, Attainment **90.49%**; October 2026: $10,069.36 against $10,707.00 (94.04%).

### 2.4 Automation (`automation/`)

| Script | Must do | Must have |
|---|---|---|
| `refresh.ps1` (or `.py`) | Authenticate as a service principal (tenant, app id from environment variables or a Key Vault reference; **never** a secret in the file), trigger an enhanced refresh of the certified model, poll until complete, exit non-zero on failure, write a log line | `-WhatIf` / `--dry-run` that prints the calls it would make without making them |
| `export.ps1` (or `.py`) | Export the executive report to PDF (export-to-file API), poll, save with a dated file name | dry-run; parameter for the page set |
| `scan.ps1` (or `.py`) | Admin scanner API (`workspaces/getInfo` → `scanStatus` → `scanResult`) over the Meridian workspaces; write `inventory.csv`: workspace, item type, item name, endorsement, sensitivity label, owner, last refresh | dry-run; offline mode that parses the sample scan output from Module 8 |
| Nightly schedule | A Fabric Data pipeline (copy/notebook → semantic model refresh activity → on-failure email/Teams) **or** a GitHub Actions workflow (`.github/workflows/nightly.yml`, cron 02:30 UTC, secrets from repository secrets) that runs `refresh` then `export` and fails loudly | The pipeline JSON export or the workflow file in the repo; one successful run's log (or the dry-run log if you have no tenant) |

Offline alternative (same points): if you cannot register an app, submit the scripts with dry-run logs and a half-page `automation/README.md` saying exactly what a tenant admin must grant (API permissions, tenant setting *Allow service principals to use Power BI APIs*, workspace role) for them to run.

### 2.5 Governance pack (`governance/`)

1. `standards.md` (1–2 pages): workspace naming and topology (per domain, per stage), item naming, measure naming and display-folder conventions, description rules, PBIP/TMDL in Git with branch rules, who may publish to Prod.
2. `certification-checklist.md`: the checks a model must pass to be Certified at Meridian (BPA zero errors, descriptions complete, RLS/OLS tested with the matrix, refresh green for 14 days, owner named, lineage clean, sensitivity label set) with who signs off.
3. `tenant-settings-review.md`: the 10–12 tenant settings that matter (export to Excel/CSV, publish to web, external sharing, certification, sensitivity labels, service principal API access, Copilot, XMLA endpoint, Git integration, deployment pipelines) with the recommended state for Meridian and why, in a table.
4. **Deployment pipeline** *Dev → Test → Prod* with: a deployment rule on Test and Prod for the data source (lakehouse/SQL endpoint or `DataFolder`), a rule for the `RangeStart`/`RangeEnd` parameters if you use them for Dev sampling, and the Prod stage restricted to the pipeline (no direct publish). Evidence: screenshot or pipeline JSON plus `governance/pipeline.md` with the rules. Offline alternative: `pipeline.md` with exact paths and rule values.

### 2.6 Presentation and runbook

1. **15-minute architecture presentation** (`docs/presentation.pdf`, ≤12 slides) to Dana and Sam: the problem, the options and the choice, the diagram, security, cost, risks, what happens when it breaks. No report demo. Delivered live in cohorts; self-paced students record it (audio over slides is fine) and submit the link or file.
2. **One-page runbook** (`docs/runbook.md`): three scenarios, each as *symptom → first check → fix → who to tell*: **refresh fails** (incremental partition, DirectQuery source, credential expiry, capacity throttling), **a measure is wrong** (compare against `tests/expected-values.md`, check the calculation group, check the aggregation hit, roll back via Git), **a user cannot see data** (role membership, Security table row, workspace role overriding RLS, OLS error text, app audience). Plus the three contacts and the three URLs someone on call needs.

### 2.7 Tests and the self-check

- `tests/expected-values.md`: the numbers you verified, with the filter context for each (section 7 is the minimum list; the walkthrough has more).
- `tests/rls-ols-matrix.md`: eight users × (Total Revenue, Net Revenue, Sessions, Email visible?) as in the walkthrough.
- `tests/bpa-report.txt`: the BPA output after your fixes.
- `Self-check.md`: the self-check at the bottom of `rubric.md`, filled in. Omitting it costs 2 points under Automation & lifecycle (submission completeness).

## 3. Constraints

1. **No personal workspaces.** Everything lives in *Meridian Analytics (Dev)*, *(Test)* and *(Prod)* (or your cohort's equivalents) on a Fabric capacity or trial; the Module 2 lakehouse `meridian_lh` in *Meridian Fabric (Dev)* may stay where it is as the Dev source, or be rebuilt in the Prod workspace. If you lack capacity, use the dataflow fallback in one Pro workspace per stage and say so in the architecture document; the rubric does not deduct for the fallback when it is chosen and justified.
2. **Everything in Git as PBIP/TMDL.** The semantic model as TMDL (`.SemanticModel/definition/`), the thin report as PBIR or the legacy report JSON, the `.rdl`, the notebooks (`.py` or `.ipynb`), the pipeline/workflow JSON or YAML, the scripts and all documents. `.gitignore` excludes `.pbi/cache.abf`, `.pbi/localSettings.json` and any exported PDF over 5 MB. At least **10 commits** that follow the build order; `git log --oneline` submitted as `git-log.txt`.
3. **No credentials in code.** No secrets, tokens, connection strings with passwords or personal access tokens in any file, including notebooks and the pipeline export. A grader runs `git grep -i -E "secret|password|client_secret" ` and expects only variable names and comments. A leaked secret caps Security & governance at Developing.
4. **Sources:** `shared-data/data/` (all three levels), `meridian.db`, and the Fabric items you build from them. No external data.
5. **Techniques:** anything from Levels 1–3. Preview features are allowed if labelled as preview in the architecture document with the fallback you would use.
6. **Correctness first.** Every number the grader checks must match `shared-data/REFERENCE_NUMBERS.md` or the walkthrough's computed values within rounding.
7. **Your own work.** All course files, Microsoft Learn, SQLBI and your notes are allowed; another student's repository is not. Copilot and other AI assistants may draft DAX, scripts and prose; you must review and verify, and the architecture document states where you used them.

## 4. Build order (recommended)

| Session | Steps | Commit |
|---|---|---|
| **1 (3 h): decide and land** | 1. Read this brief and `rubric.md`; create `Meridian-L3-Capstone/` and `git init`. 2. Write the architecture document's *Context* and *Options* sections first (you decide before you build). 3. Lakehouse: land CSVs in bronze, build silver with the Module 2 Dataflow Gen2 / notebook, build gold; verify row counts. **Fallback:** create the dataflows. 4. Open `Meridian-L3-M09.pbip`, **Save as** `Meridian-L3-Capstone.pbip`, repoint sources to gold (or the dataflows). | 1–3 |
| **2 (3 h): the model** | 5. Composite: WebSessions DirectQuery + `WebSessions_Agg` Import, Manage aggregations, Dual dimensions; verify a hit in DAX Studio. 6. Incremental refresh on Sales; publish to Dev; verify partitions over XMLA. 7. Confirm the Module 4 patterns and the calculation group return the section 7 values. 8. Tabular Editor: OLS on `Customers[Email]`, run the description script, run BPA, fix to zero errors. 9. Copilot prep: synonyms, verified answers. Fill `tests/expected-values.md` and `tests/rls-ols-matrix.md`. | 4–6 |
| **3 (3 h): reports, automation, governance** | 10. Thin executive report (3 pages) and the paginated P&L; publish; subscriptions. 11. Scripts with dry-run; nightly pipeline or workflow; run once; `inventory.csv`. 12. Deployment pipeline Dev → Test → Prod with rules; deploy; certify in Prod. 13. Governance pack. | 7–9 |
| **Homework / session 4** | 14. Finish the architecture document (diagram, security, refresh, cost, risks). 15. Runbook. 16. Presentation slides; rehearse to 15 minutes. 17. `Self-check.md`, `git-log.txt`, final commit, submit. Present. | 10+ |

## 5. Folder structure

```
Meridian-L3-Capstone/
├── README.md                      # what is here, how to deploy it from scratch (10 lines)
├── .gitignore
├── git-log.txt
├── Self-check.md
├── docs/
│   ├── architecture.md            # 2.1
│   ├── runbook.md                 # 2.6
│   └── presentation.pdf           # 2.6 (+ recording link for self-paced)
├── model/
│   └── Meridian-L3-Capstone.pbip  # + .SemanticModel/ (TMDL) + .Report/ (dev scratch report)
├── reports/
│   ├── Meridian-Exec.pbip         # thin report, live connection
│   └── Store-PnL.rdl
├── fabric/
│   ├── notebooks/                 # silver/gold builds (.py or .ipynb)
│   ├── dataflows/                 # Gen2 (or Gen1 fallback) exports / M
│   └── pipeline-nightly.json      # or ../.github/workflows/nightly.yml
├── automation/
│   ├── refresh.ps1  export.ps1  scan.ps1   (or .py)
│   ├── inventory.csv
│   ├── logs/                      # one real or dry run each
│   └── README.md                  # offline alternative notes if needed
├── governance/
│   ├── standards.md
│   ├── certification-checklist.md
│   ├── tenant-settings-review.md
│   └── pipeline.md                # + screenshot or pipeline JSON
└── tests/
    ├── expected-values.md
    ├── rls-ols-matrix.md
    └── bpa-report.txt
```

## 6. Rejoining if you do not have `Meridian-L3-M09.pbip`

Budget 2 hours; you will have a thinner model than M09 but everything the rubric checks.

1. Follow `powerbi/level-3/starter/README.md` to reach the Level 2 end state (star schema, Level 2 facts, Category bridge, Time Calculations, two RLS roles). ≈30 min.
2. Module 1: add `WebSessions` in DirectQuery from SQL Server (`web_sessions_sqlserver.sql`) or the Lakehouse SQL endpoint (never ODBC, which is Import-only; the Import-CSV fallback with a simulated aggregation is acceptable if you have neither), the `WebSessions_Agg` query from `module-01-enterprise-architecture/snippets/web_sessions_agg.m` in Import, `Device` and `Channel` dimensions (`dim_device_channel.m`) in Dual, **Manage aggregations**, and the measures in `web_measures.dax`. ≈30 min.
3. Module 3: `RangeStart`/`RangeEnd` on Sales, incremental refresh policy 5 years / 1 month. ≈15 min.
4. Module 4: the cohort, ABC, currency and PATH patterns from that lab's answer key (`expected_values.py` prints every checkpoint). ≈30 min.
5. Module 5: open in Tabular Editor 2; run `create_time_variants.csx` and `set_descriptions_and_formats.csx`; load `bpa_rules_meridian.json`; add the OLS rule from `ols_customers_email.tmdl`. ≈15 min.
6. **File → Save as** PBIP, name `Meridian-L3-Capstone`. Check: Total Revenue **$50,613,219.96**; Sessions **300,000**. Continue from build-order step 1.

If you have no Fabric capacity: skip the lakehouse, take the dataflow fallback (Dataflows Gen1 in a Pro workspace, one per silver table; Import from them), keep WebSessions in DirectQuery over a local SQL Server Express through a personal-mode gateway on your machine (or in Import from the CSV, documented as a limitation), and document the Direct Lake option you would have chosen.

## 7. Submission checklist

- [ ] `docs/architecture.md` has all eight sections; the options table has ≥3 options with every cell filled; the cost section shows arithmetic and a price date.
- [ ] Lakehouse bronze/silver/gold (or dataflows) with gold row counts matching the source; notebooks/dataflow definitions in `fabric/`.
- [ ] Composite model: WebSessions DirectQuery + `WebSessions_Agg` (11,858 rows) Import, aggregation registered, Dual dimensions; DAX Studio evidence of an aggregation hit.
- [ ] Incremental refresh on Sales (5 years / 1 month); partition list with `2026Q410` = 3,201 rows and `2026Q3` = 12,538 (names as of a November 2026 refresh).
- [ ] *Time Calculations* calculation group; cohort, ABC, currency selector, parent-child all present and returning the section 2.2 values.
- [ ] Roles *Region Manager* (dynamic, with OLS on `Customers[Email]`) and *Executive*; `tests/rls-ols-matrix.md` for 8 users.
- [ ] BPA: 0 errors (`tests/bpa-report.txt`); descriptions on every visible object; synonyms and 5 verified answers; model Certified (or Promoted + note) in Prod.
- [ ] Thin report (3 pages, no local model); `Store-PnL.rdl` with cascading parameters, published, 2 subscriptions configured.
- [ ] `refresh`, `export`, `scan` scripts with dry-run; nightly pipeline or workflow; `inventory.csv`; logs.
- [ ] Deployment pipeline Dev → Test → Prod with rules (evidence) or `governance/pipeline.md`.
- [ ] `standards.md`, `certification-checklist.md`, `tenant-settings-review.md`.
- [ ] `docs/runbook.md` (one page, three scenarios); `docs/presentation.pdf` (≤12 slides) and recording link if self-paced.
- [ ] Git: ≥10 commits, `.gitignore`, `git-log.txt`; `git grep` for secrets returns nothing real.
- [ ] `tests/expected-values.md` and `Self-check.md`.
- [ ] Unfiltered checks pass: Total Revenue $50,613,219.96 · Net Revenue $47,785,084.45 · Sessions 300,000 · Conversion Rate 6.38% · Web Revenue Attributed $4,042,829.24 · Units On Hand 134,219 · 2025 Revenue (EUR, daily rates) 11,309,440.71 · ABC A/B/C 130/96/117.

Push the repository to the remote your instructor named, or zip it (without `cache.abf`) as `Meridian-L3-Capstone-<YourName>.zip`.
