# Capstone rubric: Meridian Enterprise Analytics (100 points)

**Course:** Tableau · Level 3 · Module 10 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 30% of the Level 3 grade (quizzes 20%, labs 40%, practice exam 10%; see the level guide `tableau/level-3/README.md`)

Seven areas, 24 criteria. Every criterion has four performance levels with the points for each level inside the cell. Reference values come from `shared-data/REFERENCE_NUMBERS.md` and section 2 of `project-brief.md`; Part 9 of `solution-walkthrough.md` shows how to check each line in about 30 minutes. The presentation (area G) is scored live by a panel of two with the scorecard at the end of this file.

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, proven with evidence, and shows judgement beyond the minimum |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, unproven, or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

Documented fallbacks (data source filter instead of a data policy, external schedule instead of Conductor, pre-scored CSV instead of TabPy, Public embed instead of a connected app, a *Metrics* sheet instead of Pulse) are graded identically to the primary route **when the options table says which was used and why**. An undocumented fallback is graded one level lower.

---

## A. Architecture document (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. Options and trade-offs** (6) | 6: ≥ 4 decisions (policy vs filter vs workbook filter; Conductor vs Python vs manual; live TabPy vs batch vs CSV; incremental vs full extract), each with ≥ 2 options, the choice and the trade-off accepted in the student's own words; at least one option rejected for a cost or operational reason, not a technical one | 5: The three required decisions, complete | 3: Decisions listed without trade-offs, or options that are not real alternatives ("do nothing") | 0: No options table |
| **A2. Diagram and data flow** (5) | 5: Mermaid diagram renders; every node from the brief present; each layer labelled with its owner; data-flow table gives grain and row counts at each hop (169,502 lines; 22,726 customers; 300,000 → 11,858 sessions rows) and matches the build | 4: Diagram and owners complete; one hop's grain missing | 2: Diagram present but a layer missing (e.g. no Pulse or no APIs), or counts contradict the build | 0: No diagram |
| **A3. Security model** (4) | 4: Site roles, groups and projects; the 7-row entitlement table; enforcement point and why; test method; what is **not** protected (Pulse source, PDFs, embedded page's service account) and how each is handled | 3: Complete except the unprotected list | 2: Enforcement described but testing or the All rows not addressed | 0: Absent, or security described as a dashboard filter |
| **A4. Targets, cost and risks** (5) | 5: Schedule table with time, dependency and consumer latency per hop; licensing sketch with seat counts, add-ons, a dated source and a yearly total; ≥ 6 risks with likelihood, impact, mitigation and owner, including a silent Conductor failure and credential expiry | 4: All three present; cost undated or one risk column missing | 2: One of the three sections missing | 0: Two or more missing |

## B. Data platform (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Prep flow: parameters, incremental, script step** (6) | 6: `Input Folder` and `As Of Date` parameters used by the input and the clean step; incremental refresh on OrderDate with Append output; `rfm_score.py` step after the *Customer RFM Input* aggregate; segment counts match (Champions 3,404 · Loyal 5,687 · Big Spenders 2,644 · Recent 3,493 · Needs Attention 2,026 · At Risk 1,899 · Lost 3,573 = 22,726); `get_output_schema` matches the output | 5: All present; one parameter unused or one segment count off by a tie-handling difference and explained | 3: Script step or incremental missing | 0: No flow, or the Module 2 flow unchanged |
| **B2. Incremental proof and schedule** (4) | 4: `incremental-proof.md` shows 169,502 → 169,542 lines and $50,613,219.96 → $50,626,243.10 (or the M01 file's 169,522 / $50,625,822.63, stated), a second run adding 0 rows, the Jobs page entry; Conductor schedule with a linked task to the extract refresh (or the documented external schedule with its log) | 3: Proof complete; schedule described but not linked to the refresh | 2: Before/after shown without the second-run check, or schedule missing | 0: No proof ("it is incremental") |
| **B3. Certified source quality and totals** (5) | 5: In Prod, certified with a note stating criteria and date; description; ≥ 15 field comments; folders; hidden technical fields; incremental extract on Order Date; *00 Totals* sheet reads $50,613,219.96 · 108,695 · 46.02% · 12,937 · $57,267,737 · 134,219; quality warning on partial November; Web Sessions source present (300,000 / 6.38% / $4,042,829.24) | 4: All totals match; one curation item missing (e.g. no warning) | 2: A total is inflated (a fact joined instead of related) or the extract is full | 0: Not published or not certified |
| **B4. RLS tested for seven users** (5) | 5: Data policy on the virtual connection (or data source filter) with the OR "All" clause; `rls-test-matrix.md` has observed = expected for all 7 rows (Catherine $9,223,765.26 · Kari $4,652,022.13 · Stacie $6,130,369.16 · Luis $8,720,854.58 · Benjamin $21,886,208.83 · Dana and Marcus $50,613,219.96); 2026 column also checked; the student can say why Returns and Inventory are covered | 4: Seven rows tested; 2026 column missing | 2: Five regional rows tested, All rows untested or wrong (Dana sees one region) | 0: No row-level security, or RLS as a hidden filter |

## C. Dashboards & calculations (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Template use and dynamic zones** (5) | 5: Workbook demonstrably derived from the Module 3 template (Tokens sheet, palette family, 8 px grid, 1400 × 900); Overview / Products / Stores tabs via `Active Tab`; collapsible filter pane; analyst zone hidden when `Preview Role` ≠ Analyst and `ISMEMBEROF` false; empty state triggers; KPI row reads $10,757,140.20 vs $9,504,432.82 (+13.18%), online share 49.00%; sessions 300,000 / 6.38% | 4: All present; one zone overlaps or one KPI compares to full-year 2025 (▼ −8.96%) | 2: Built from scratch in the palette, or tabs without the role zone and empty state | 0: Default formatting; no dynamic zones |
| **C2. Scaffold and dynamic-range calculations** (5) | 5: Dates scaffold shows Portland S038 Camping Apr 2026 = 0 between $2,123.68 and $2,385.39 without inflating revenue (grand total still $50,613,219.96); aging via Dates × Products × Stores at `Anchor Date` shows 134,219 units and 69 of 2,540 pairs below reorder; `Months Back` / `Anchor Date` give $13,068,366.99 vs $11,543,712.01 (+13.21%) and FYTD $786,398.48 | 4: All values correct; one calc not in its folder or uncommented | 2: Scaffold joined so revenue inflates, or aging SUMs snapshots (9,892,629) | 0: No scaffold |
| **C3. Regex and calculation hygiene** (2) | 2: SKU Category Code, Promo Pct and Promo Family from REGEXP_EXTRACT / REGEXP_REPLACE; counts match (ACC 24,886 … WAT 21,808; promo lines 50.09%); folders *Scaffold*, *Dynamic range*, *Regex*, *Churn*, *KPI*; every calc commented | 2: Same | 1: Regex works but SPLIT used where the brief asked for regex, or folders missing | 0: No regex fields |
| **C4. Accessibility pass** (3) | 3: `accessibility.md` with measured contrast ratios for the colours used (text #333333 ≈ 12.6:1; any failing palette use fixed), no font < 9 pt, alt text on every object, keyboard path through tabs and filter pane, colour never the only encoding, and one change made because of the pass | 2: Checklist complete; no change resulted or no measurements | 1: Checklist ticked without evidence | 0: Absent |

## D. Analytics & AI (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Pulse metrics with goals and digest** (5) | 5: Five definitions with the Module 6 names (Revenue, Margin %, Orders, Online Share %, Return Rate) and correct measures; goals from targets (Oct 2026 $823,556 → 95.49%), 46%, 50%, ≤ 8%; October 2026 values match ($786,398.48 · 45.61% · 2,094 · 48.38% · 9.31%); adjustable filters Region and Category; digest configured for Dana; spec notes the RLS decision for the Pulse source and both Return Rate bases (Order Date 3.09%, Return Date 9.31%); validation table | 4: Five metrics and goals; digest or validation missing | 2: Metrics without goals, or Return rate computed as refunds ÷ revenue | 0: None, and no *Metrics* fallback |
| **D2. Churn view and interpretation** (5) | 5: 22,726 customers scored via `SCRIPT_REAL` + the M08 deployed `churn_score` (Compute Using Customer ID so one call carries all customers) or via the pre-scored CSV; RFM Segment on the same row; top decile (≥ 0.5373, 2,281 customers) filtered to Monetary ≥ $5,000 gives 35; caveat zone quotes AUC 0.4992 / accuracy 0.505 and says the score is a recency ranking, not a prediction, with no risk bands presented as action tiers; mean 0.5222 and range 0.4851–0.5756 shown | 4: Correct view; caveat present but numbers not quoted | 2: Scores shown as "likely to churn" with no caveat, or TabPy calc addressed wrongly so scores repeat | 0: No churn view |

## E. Delivery & automation (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Embedded page with connected-app JWT** (5) | 5: `<tableau-viz>` loads the Overview with a JWT from `make_jwt.py` (claims `iss`, `sub`, `aud: tableau`, `jti`, `exp` ≤ 10 min, `scp: ["tableau:views:embed"]`; secrets from the environment); Region filter control; event listener logs mark selection; `--print-claims` output in the README (no signature); RLS verified as the embedded user | 4: Works; one claim wrong but accepted, or event listener missing | 2: Public embed fallback **without** the JWT claims and explanation, or JWT built but page not working | 0: No embed, or a secret in the folder (also zeros E2, E3, F4) |
| **E2. REST script: refresh and PDF** (3) | 3: `tableauserverclient` with PAT from the environment; refresh of the certified source waits for the job and exits non-zero on failure; PDF of the Executive view saved with the date; `run.txt` shows a real run against Dev | 2: Both jobs work; no job wait or no exit code | 1: One of the two jobs | 0: Neither |
| **E3. REST script: stale tagging and dry run** (3) | 3: Workbooks not updated or viewed in 90 days tagged `stale` (never deleted); `--dry-run` prints every call and makes none (the grader runs it first); `dry-run.txt` submitted; one flag per job so a single job can run alone | 2: Tagging and dry run work; no transcript | 1: Dry run prints but tagging deletes or is missing | 0: No dry run |
| **E4. Metadata API lineage** (4) | 4: GraphQL query returns downstream workbooks, sheets, dashboards and metrics with owners **and** upstream tables and columns for Line Total; `lineage_result.json` submitted; architecture.md says what to check before renaming Line Total (and names the quality-warning and impact-analysis steps) | 3: Downstream only, with the result | 2: Query written, not run (no result file) | 0: Absent |

## F. Governance & security (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. Standards and checklist applied** (3) | 3: `standards.md` covers naming, folders, formats, palette, sizes, comments, publishing, dry-run and no-secrets rules; `certification-checklist.md` is the M01 six steps ticked **against the student's own source** with evidence (row count, totals, RLS matrix, schedule, owner, note text) | 2: Both present; checklist generic (not applied) | 1: One of the two | 0: Neither |
| **F2. Permissions design** (3) | 3: Project tree with locked permissions; groups (Meridian Viewers, Meridian Analysts, Meridian Stewards from Module 7; Executives from Module 6; the board-portal service account as a Viewer); site roles; a capability table per project; publish / certify / delete authority named; the embedded service account has the least privilege that works | 2: Tree and groups; no capability table | 1: Prose only | 0: Absent |
| **F3. Lifecycle and migration** (2) | 2: Lifecycle thresholds (warn 60 d, tag 90 d, archive 180 d, delete 365 d with owner confirmation; certified exceptions) with the sample-site numbers (40 items; 12 stale; 10 certified; 3 failed refreshes; 6 over 100 MB); migration plan Dev → Prod with CMT or manual steps, rollback and approver | 2: Same | 1: One of the two, or no rollback | 0: Neither |
| **F4. Security hygiene** (2) | 2: No secret anywhere in the folder (grader greps); PAT and connected-app secrets in environment variables named in each script header; token expiry noted in the risk register; the entitlement table's maintenance owner named | 2: Same | 1: Clean, but token handling undocumented | 0: A secret in any file |

## G. Presentation & runbook (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **G1. The 15-minute presentation** (6) | 6: Within 15 minutes, ≤ 8 slides, in the deck's order; the ask restated with a one-sentence answer; diagram walked with owners; three decisions with options and trade-offs; live or recorded proof (incremental run, Filter as User as Catherine and Dana, dry-run output); risks and cost; handover; panel questions answered from the document, including one the student could not answer and said so | 5: Complete and on time; one section thin (e.g. proof as screenshots only) | 3: Over 17 minutes, or decisions described as features without trade-offs | 0: No presentation |
| **G2. The runbook** (4) | 4: One page; four incidents (refresh failed, wrong number, user cannot see data, slow dashboard) each with symptom, first check (exact page or menu: Jobs page, Catalog lineage, Filter as User, Performance Recorder, Admin Insights), diagnosis steps, fix, who to tell, prevention; an operator who is not the author could follow it | 3: Four incidents; one lacks an exact first check | 2: Two or three incidents, or advice ("check the logs") instead of steps | 0: Absent |

---

## Score sheet

| Area | Criteria | Points available | Awarded |
|---|---|---|---|
| A. Architecture document | A1–A4 | 20 | |
| B. Data platform | B1–B4 | 20 | |
| C. Dashboards & calculations | C1–C4 | 15 | |
| D. Analytics & AI | D1–D2 | 10 | |
| E. Delivery & automation | E1–E4 | 15 | |
| F. Governance & security | F1–F4 | 10 | |
| G. Presentation & runbook | G1–G2 | 10 | |
| **Total** | | **100** | |

Grade bands: 85–100 distinction · 70–84 pass · 55–69 resubmit (one resubmission within two weeks; the presentation is not repeated) · below 55 repeat the capstone after reviewing Modules 01, 02, 05 and 07.

Automatic adjustments: a secret in the folder zeros E1, E2, E3 and F4 (−13). An undocumented fallback is graded one level lower on the criterion it affects. Missing `architecture.md` caps the total at 60 regardless of the build.

---

## Self-check version (fill in before you submit; save as `Self-check.md`)

Tick the level you believe you have reached and give one line of evidence a grader can verify in under a minute.

```markdown
# Self-check: Meridian-L3-Capstone — <your name(s)>, <date>

| # | Criterion | My level (E/P/D/M) | Evidence |
|---|---|---|---|
| A1 | Options and trade-offs | | e.g. "4 decisions; rejected live TabPy for ops cost" |
| A2 | Diagram and data flow | | e.g. "Mermaid renders; 12 nodes; 169,502 / 22,726 / 11,858" |
| A3 | Security model | | e.g. "policy on VC; Pulse source unprotected, exec-only project" |
| A4 | Targets, cost and risks | | e.g. "6 hops; cost dated 2026-11; 7 risks" |
| B1 | Flow: parameters, incremental, script | | e.g. "Champions 3,404 … Lost 3,573" |
| B2 | Incremental proof and schedule | | e.g. "169,502 → 169,542; 2nd run +0; linked task" |
| B3 | Certified source quality and totals | | e.g. "00 Totals all six match; 17 comments" |
| B4 | RLS tested for seven users | | e.g. "matrix 7/7; kari → $4,652,022.13" |
| C1 | Template use and dynamic zones | | e.g. "tabs + analyst zone + empty state; KPI +13.18%" |
| C2 | Scaffold and dynamic range | | e.g. "Portland Apr 2026 = 0; 134,219; +13.21%" |
| C3 | Regex and hygiene | | e.g. "ACC 24,886; 5 folders" |
| C4 | Accessibility pass | | e.g. "moss text replaced; 12.6:1" |
| D1 | Pulse metrics | | e.g. "5 metrics; Oct revenue 95.49% of goal" |
| D2 | Churn view | | e.g. "2,281 top decile; 35 ≥ $5k; AUC 0.4992 quoted" |
| E1 | Embed with JWT | | e.g. "claims printed; RLS as board account" |
| E2 | REST refresh and PDF | | e.g. "run.txt: job succeeded; Executive_2026-11-19.pdf" |
| E3 | Stale tagging and dry run | | e.g. "dry-run.txt 7 lines; 3 tagged" |
| E4 | Metadata lineage | | e.g. "4 workbooks, 5 metrics downstream" |
| F1 | Standards and checklist applied | | |
| F2 | Permissions design | | |
| F3 | Lifecycle and migration | | e.g. "12 stale of 40; rollback step" |
| F4 | Security hygiene | | e.g. "grep -ri secret → 0 hits" |
| G1 | Presentation | | e.g. "rehearsed 14:20; 7 slides" |
| G2 | Runbook | | e.g. "4 incidents; first checks named" |

Predicted score: ___ / 100
Three things I would fix with one more week:
1.
2.
3.
```

A self-check within 10 points of the graded score, in either direction, shows you can evaluate your own work; instructors may note it in feedback.

---

## Panel scorecard (area G, filled in live; one per panellist, averaged)

```markdown
# Panel scorecard — <student> — <date> — panellist: <instructor | peer as Sam>

Timing: started __:__  ended __:__  (target 15:00; 17:00+ caps G1 at 3)
Slides: ___ (≤ 8)

| Segment (target) | Present? | Notes |
|---|---|---|
| The ask + one-sentence answer (2 min) | | |
| Diagram walked with owners (3 min) | | |
| Decision 1: options / choice / trade-off | | |
| Decision 2 | | |
| Decision 3 | | |
| Proof: incremental run | | rows: |
| Proof: Filter as User (Catherine, Dana) | | values: |
| Proof: dry-run output | | |
| Risks (top 3) and cost table | | |
| Handover: runbook in one slide | | |

Panel questions (3) and quality of answers:
1.
2.
3.

G1 score (0 / 3 / 5 / 6): ___
G2 runbook (read before the session; 0 / 2 / 3 / 4): ___
One thing done well:
One thing to change before this goes to a real architecture board:
```
