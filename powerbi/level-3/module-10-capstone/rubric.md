# Capstone rubric: Meridian Enterprise Analytics Platform (100 points)

**Course:** Power BI · Level 3 · Module 10 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 30% of the Level 3 grade (quizzes 20, labs 40, practice exam 10)

Six areas, 24 criteria, four performance levels each. Points per level are in each cell; graders award intermediate values only where a descriptor says "per …". Reference values come from `shared-data/REFERENCE_NUMBERS.md` (including its appendices) and the computed values in `solution-walkthrough.md`, which also contains the 30-minute grading walkthrough and the panel review scorecard used for the presentation.

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, and shows architectural judgement: trade-offs named, evidence attached |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, inconsistent, or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

The dataflow fallback (no Fabric capacity) is graded on the same scale; where a descriptor names a Fabric item, the fallback equivalent in brief section 2.2 counts fully **if** the architecture document's options table still assesses the Fabric option honestly.

---

## A. Architecture document (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. Context and options** (5) | 5: Context states sizes, growth, freshness per stakeholder, licences and author count with numbers; ≥3 options with every cell of the comparison table filled with evidence (timings, sizes), chosen option justified in two sentences that reference the evidence | 4: Three options, all cells filled; justification is reasonable but not tied to measurements | 2: Two options, or cells left as ticks/blank, or the chosen option contradicts the build | 0: No options section, or a single option presented as the only possibility |
| **A2. Diagram and data flow** (4) | 4: Mermaid or text diagram that a reader could rebuild from: sources, bronze/silver/gold (or dataflows), model, thin/paginated reports, Copilot, workspaces per stage, gateway, Git; data-flow table names tables, formats, transforms and owners per layer | 3: Diagram complete; data flow lists layers but not owners or formats | 2: Diagram omits a layer that the build has (e.g. no aggregation table, no workspaces) | 0: No diagram |
| **A3. Security model** (3) | 3: Workspace roles per stage, model roles and their members, RLS and OLS rules stated, viewer/member/admin behaviour explained (members bypass RLS), subscription-under-RLS behaviour explained | 2: Roles and rules stated; one of the two bypass/subscription behaviours missing | 1: RLS described, OLS or workspace roles absent | 0: No security section |
| **A4. Refresh and latency targets** (3) | 3: Table per object with schedule, expected duration, user-visible latency and first failure point; incremental partitions and the aggregation refresh order explicit; dependency between refresh and the 07:00 subscription stated | 2: Table present; one object missing or no failure points | 1: Prose only, no targets | 0: Absent |
| **A5. Cost estimate and risks** (5) | 5: F SKU chosen with arithmetic (CU-hours × rate, PAYG vs reserved, price date), licence count for authors and viewers, the F64 threshold explained; ≥6 risks with likelihood, impact, mitigation, each mitigation traceable to something in the build or runbook | 4: Arithmetic shown; 4–5 risks, or mitigations generic | 2: A SKU named without arithmetic, or fewer than 4 risks | 0: No cost section or no risks |

## B. Data platform and model (25 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Medallion (or fallback)** (5) | 5: Bronze/silver/gold present; silver cleans `products_export_raw` (343 rows after dedup); gold tables match source counts (169,502 / 12,937 / 16,800 / 147,320 / 300,000 / 343 / 40 / 24,000 / 255); notebooks or dataflow definitions in Git; model reads only gold | 4: All layers; one gold count off by a documented reason (e.g. dates to 2026-12-31) | 2: Two layers, or the model still reads CSVs directly for one table | 0: No lakehouse and no dataflows |
| **B2. Composite model and aggregation** (6) | 6: WebSessions DirectQuery, `WebSessions_Agg` Import (11,858 rows) registered under Manage aggregations, Dates/Device/Channel Dual; DAX Studio server timings show an aggregation hit for Sessions by device (300,000 total; Mobile 174,078) and a DirectQuery miss for a SessionID-level query; measures written against the detail table | 5: Everything present; evidence is a screenshot without the miss case, or one dimension left in Import causing a documented miss | 3: Aggregation table exists but not registered (every query is DirectQuery), or WebSessions imported with the aggregation as decoration | 0: No WebSessions, or no DirectQuery anywhere |
| **B3. Incremental refresh** (4) | 4: Policy 5 years / 1 month on Sales; `RangeStart`/`RangeEnd` fold (native query shown); partitions listed over XMLA and match Power BI's Year / YearQn / YearQnMM scheme for the run date (November 2026: yearly 2021–2025 with 2025 = 39,694 rows, quarterly 2026Q1–Q3 = 7,078 / 11,385 / 12,538, monthly 2026Q410 = 3,201, 2026Q411 = 0); refresh after publish succeeds; optional detect-data-changes documented | 3: Policy correct and partitions shown; folding evidence missing | 2: Policy configured but a full refresh still happens (parameters not used in the filter), or partitions never verified | 0: No policy |
| **B4. Calculation group and advanced patterns** (6) | 6: Time Calculations works on ≥3 measures with YoY % formatted; cohort matrix (2024-01 cohort 164, month 3 = 15 / 9.15%); ABC static column and dynamic measure agree (130/96/117; Water Sports-only dynamic 24/12/13); currency selector with daily rates (2025 EUR 11,309,440.71; GBP 10,097,207.28; CAD 15,101,308.74); Employees PATH hierarchy depth 5 with ragged levels hidden (Catherine King $9,223,765.26) | 5: All four patterns; one value off (typically average-rate currency 11,276,473.83, accepted if labelled) | 3: Two or three patterns present and correct | 0: Calculation group missing or none of the patterns |
| **B5. Verified totals** (4) | 4: Unfiltered Total Revenue $50,613,219.96; Net Revenue $47,785,084.45; Sessions 300,000; Conversion Rate 6.38%; Web Revenue Attributed $4,042,829.24; Units On Hand 134,219 all match | 3: Five of six | 1: Three or four | 0: Fewer than three |

## C. Security and governance (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Dynamic RLS and OLS** (5) | 5: *Region Manager* dynamic on Stores from 'Security Region Access'[Email] (propagates to Sales, Returns, Targets, Inventory, Employees, WebSessions via the Dual dims or a documented limitation); *Executive* handles `All`; OLS `Customers[Email] = none` for Region Manager in TMDL; a visual with Email errors for a manager and renders for an executive; limitations noted (members bypass; aggregation table hidden) | 4: Both roles and OLS work; WebSessions not secured and the gap not documented | 2: RLS works, OLS missing; or OLS applied to the Executive role too | 0: Static roles or no RLS; or a leaked secret anywhere in the repo caps this area at Developing |
| **C2. Test matrix** (3) | 3: Eight users × Total Revenue, Net Revenue, Sessions, Email visible?; values match (West $9,223,765.26 / $8,701,545.47; Mountain $4,652,022.13 / $4,403,965.18; Central $6,130,369.16 / $5,783,434.91; East $8,720,854.58 / $8,237,753.21; Online $21,886,208.83 / $20,658,385.68; executives full; unknown blank); grader's three re-tests agree | 2: Eight tested, one value off | 1: Fewer than six users or only Total Revenue | 0: No matrix |
| **C3. BPA, descriptions, Copilot readiness** (4) | 4: BPA 0 errors with Microsoft + Meridian rules (report attached); remaining warnings each justified in one line; description on every visible object; synonyms on ≥10 fields; 5 verified answers that return the brief's values; Certified in Prod (or Promoted + reason) | 3: 0 errors; descriptions complete; synonyms or verified answers partial | 2: 1–3 BPA errors, or descriptions missing on >10 objects | 0: BPA not run, or >3 errors |
| **C4. Governance pack** (3) | 3: `standards.md`, `certification-checklist.md` and `tenant-settings-review.md` all present; tenant table has 10–12 settings with recommended state and reason; standards match what the build actually does (naming, folders, Git rules) | 2: All three present; one is generic (could apply to any company) | 1: Two of three | 0: Fewer than two |

## D. Automation and lifecycle (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Refresh and export scripts** (4) | 4: Both scripts authenticate as a service principal from environment/Key Vault, poll to completion, exit non-zero on failure, log; dry-run prints the exact calls; a real or dry-run log for each in `automation/logs/` | 3: Both work; dry-run on one only, or no non-zero exit | 2: One script, or interactive login hard-wired | 0: No scripts, or a secret in a script (also caps C1) |
| **D2. Nightly schedule** (3) | 3: Fabric pipeline (notebook/dataflow → semantic model refresh → on-failure notification) or GitHub Actions workflow (cron, secrets from repository secrets) in the repo; one run's log; failure path tested or described | 2: Schedule exists; no failure handling | 1: Schedule described but not built | 0: None |
| **D3. Scan-based inventory** (3) | 3: Scanner API script (getInfo → scanStatus → scanResult) with dry-run and offline mode; `inventory.csv` with workspace, type, name, endorsement, label, owner, last refresh; inventory used in the governance pack (e.g. "4 uncertified models") | 2: Script and CSV; columns incomplete | 1: CSV built by hand from the portal | 0: None |
| **D4. Deployment pipeline** (3) | 3: Dev → Test → Prod with data-source rule(s) on Test and Prod (and parameter rules if used), Prod publish restricted; evidence; **or** offline `pipeline.md` with exact paths and rule values | 3: Same | 1: Pipeline without rules, or notes without values | 0: Neither |
| **D5. Git and submission completeness** (2) | 2: PBIP/TMDL, `.rdl`, notebooks, scripts, docs all in Git; ≥10 descriptive commits that follow the build order; `.gitignore` excludes cache; `git-log.txt`; folder structure as in the brief; `Self-check.md` present | 1: One item missing or misnamed (self-check missing = this level); or fewer than 10 commits | 1: Same | 0: No repository, or a `.pbix` instead of PBIP |

## E. Reports (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Thin executive report** (4) | 4: Live connection, no local tables; three pages as briefed; the six Monday numbers correct; calculation-group matrix; Web page hits the aggregation (Mobile 174,078 sessions, 6.45%); currency selector and hierarchy work; insight titles and alt text; paginated report embedded or linked | 3: All pages; one visual missing or alt text incomplete | 2: Report has local measures/tables beyond a title measure, or one page missing | 0: No thin report, or a full copy of the model inside the report |
| **E2. Paginated P&L** (4) | 4: Cascading Store → Month parameters from the semantic model; matrix on `Category[Category]` (bridge) × Revenue, Cost, Margin, Target, Attainment %; conditional formatting (95/85 bands as in Module 6); page per store; header/footer; Denver 2025 $182,726.87 / 90.49%; published; two subscriptions (Marcus all stores; one manager one store) | 3: All present; subscriptions described not configured (no Prod access) | 2: Parameters not cascading, or totals wrong (e.g. target not restricted to the month) | 0: No `.rdl` |
| **E3. Design carry-over and RLS in reports** (2) | 2: Meridian theme, consistent formats, synced slicers; thin report tested with View as in the Service; paginated report respects RLS for a manager subscription (or the limitation that subscriptions run as the owner is documented) | 1: Theme and formats; RLS behaviour in reports not tested | 1: Same | 0: Default theme, untested |

## F. Presentation and runbook (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. Structure and timing** (4) | 4: 14–16 minutes; opens with the problem in Sam's and Dana's words; options → choice → diagram → security → cost → risks → when it breaks; closes with a decision the committee must make; ≤12 slides; no report demo | 3: Within 13–17 minutes; one section thin | 2: Over 18 minutes or under 11; or two minutes spent demonstrating a report | 0: No presentation |
| **F2. Architectural reasoning** (5) | 5: Every choice stated as a trade-off with the rejected alternative and the evidence (measurement, count, price); answers the panel's cost, security, reliability, performance and maintainability questions (walkthrough Part 9) with specifics; says "I don't know, I would find out by…" when true | 4: Trade-offs stated; one panel question answered generically | 2: Choices stated as facts without alternatives | 0: Describes the build, no reasoning |
| **F3. Cost and risk fluency** (3) | 3: States the monthly cost, the price date, the F64 break-even in viewers, the top three risks and what has been built to mitigate each, without reading | 2: Cost and risks stated; break-even missing | 1: Vague ("a small SKU") | 0: Not covered |
| **F4. Runbook** (3) | 3: One page; three scenarios as symptom → first check → fix → who to tell; refers to actual objects (partition names, role names, `tests/expected-values.md`, the pipeline run URL); contacts and URLs; a newcomer could follow it | 2: Three scenarios; one is generic | 1: One or two scenarios, or over two pages | 0: Missing |

---

## Score sheet

| Area | Max | Score |
|---|---|---|
| A. Architecture document | 20 | |
| B. Data platform and model | 25 | |
| C. Security and governance | 15 | |
| D. Automation and lifecycle | 15 | |
| E. Reports | 10 | |
| F. Presentation and runbook | 15 | |
| **Total** | **100** | |

Grader comments (three specific fixes, ranked by points gained):

1.
2.
3.

---

## Panel review scorecard (for the 15-minute presentation)

Used by the two or three reviewers on the panel (instructor plus peers in cohorts; the instructor alone for self-paced recordings). Each reviewer fills one card during the talk and the five-minute question round; the instructor reconciles them into F1–F3. Score each line 0–3 (0 not addressed · 1 mentioned · 2 explained · 3 explained with evidence and the alternative rejected).

| # | Panel question (ask it if the presenter does not cover it) | Dimension | 0–3 | Note |
|---|---|---|---|---|
| 1 | What does this cost per month, how did you get that number, and when does the SKU have to change? | Cost | | |
| 2 | How many Pro licences does Meridian still need, and who are they for? | Cost | | |
| 3 | Who can see another region's revenue, and how do you know? What about a workspace Member? | Security | | |
| 4 | Where is the service principal secret, and when does it expire? | Security | | |
| 5 | It is 06:45 on the 1st and the refresh failed. What happens to Lena's 07:00 PDF? | Reliability | | |
| 6 | The lakehouse SQL endpoint is down. Which visuals still work? | Reliability | | |
| 7 | Why not Direct Lake for everything? (or: why Direct Lake?) Show me the measurement that decided it. | Performance | | |
| 8 | Which query is the slowest in the executive report, and why is it acceptable? | Performance | | |
| 9 | A new analyst changes `Net Revenue`. How does that reach Prod, and how would you roll it back? | Maintainability | | |
| 10 | If you left tomorrow, what in this repository would the next person not understand? | Maintainability | | |
| 11 | Timing (14–16 min) and structure (problem → options → choice → diagram → security → cost → risks → breaks → decision) | Structure | | |
| 12 | Said "I don't know" honestly at least once, or demonstrated that nothing was unknown | Honesty | | |

**Reviewer total:** ___ / 36 · **Strongest answer:** ___ · **The question they should prepare for next time:** ___

Mapping for the instructor: lines 1, 2, 11 → F1 and F3; lines 3–10 → F2; line 12 is a tie-breaker.

---

# Self-check (students: fill this in and submit it as `Self-check.md`)

Be honest; the self-check is not graded for accuracy, but it is required. For each line, tick the level you believe you reached and write the evidence a grader would use. No evidence usually means Developing.

| Line | What I checked | My level (E / P / D / M) | Evidence (file, number, screenshot, commit) |
|---|---|---|---|
| A1 | Options table: ___ options, every cell filled; chosen option: ___ because ___ | | |
| A2 | Diagram shows sources, layers, model, reports, Copilot, workspaces, gateway, Git; data-flow table has owners | | |
| A3 | Workspace roles, model roles, RLS + OLS rules, member bypass, subscription behaviour | | |
| A4 | Refresh table: objects ___; Sales partitions; aggregation refresh order; 07:00 dependency | | |
| A5 | SKU ___ at $___/month (price date ___); licences ___; F64 threshold explained; risks: ___ | | |
| B1 | Gold counts 169,502 / 12,937 / 16,800 / 147,320 / 300,000 / 343 / 40 / 24,000 / 255 (or dataflows) | | |
| B2 | WebSessions DQ; `WebSessions_Agg` 11,858 rows registered; Dual dims; DAX Studio hit for Sessions, miss for SessionID | | |
| B3 | Policy 5 y / 1 m; native query folds; partitions: 2026Q410 = 3,201 rows, 2026Q3 = 12,538 | | |
| B4 | Calc group on ___ measures; cohort 2024-01 = 164 / 15 at month 3; ABC 130/96/117; EUR 2025 11,309,440.71; Catherine King $9,223,765.26 | | |
| B5 | $50,613,219.96 · $47,785,084.45 · 300,000 · 6.38% · $4,042,829.24 · 134,219 | | |
| C1 | Region Manager dynamic + OLS on Customers[Email]; Executive `All`; WebSessions secured or gap documented | | |
| C2 | Eight users tested; four values each | | |
| C3 | BPA errors 0, warnings ___ justified; descriptions ___ / ___ objects; synonyms ___; verified answers 5; endorsement ___ | | |
| C4 | standards / certification checklist / tenant review (___ settings) | | |
| D1 | refresh + export: service principal from env, poll, exit code, dry-run logs | | |
| D2 | Nightly: pipeline / workflow; run log; failure path | | |
| D3 | scan script; `inventory.csv` columns ___; used in governance pack | | |
| D4 | Pipeline Dev → Test → Prod; rules ___; Prod restricted / `pipeline.md` | | |
| D5 | Commits ___; `.gitignore`; `git-log.txt`; folder structure; `git grep` for secrets clean | | |
| E1 | Thin report: live connection, 3 pages, six numbers, calc-group matrix, Web page agg hit, alt text | | |
| E2 | `Store-PnL.rdl`: cascading parameters; Denver 2025 $182,726.87 / 90.49%; subscriptions ___ | | |
| E3 | Theme; View as tested in Service; subscription-under-RLS behaviour | | |
| F1 | Rehearsed length ___ min; ___ slides; no demo | | |
| F2 | For each choice I can name the rejected alternative and the evidence | | |
| F3 | Monthly cost, price date, F64 break-even, top three risks: from memory | | |
| F4 | Runbook: one page, three scenarios, real object names, contacts, URLs | | |

**My predicted score:** ___ / 100
**The one thing I would fix with another day:** ___
**The panel question I am least ready for:** ___
**The DP-600 domain I am least confident in:** ___
