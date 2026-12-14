# Capstone project brief: Meridian Enterprise Analytics

**Course:** Tableau · Level 3 · Module 10 (capstone)
**Time:** self-paced 10–12 hours; in class 3 × 3-hour working sessions plus a presentation session
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, and Dana Whitfield, CEO, ask together: "Draw the whole platform, prove it works, and write down how to run it when you are on holiday."
**You will build:** an architecture document and the platform it describes: a scheduled, parameterized, incremental Prep flow with a script step feeding a certified published data source with an incremental extract and a data policy (or data source RLS); template-based dashboards with dynamic zones, scaffold, dynamic-range and regex calculations and a TabPy churn-risk view; five Pulse metrics; an embedded delivery page, a REST automation script and a Metadata lineage query; a governance pack; a 15-minute presentation and a one-page runbook
**Start from:** your Module 01–09 deliverables (see *Rejoining* in section 4 for any you are missing)
**Save as:** the folder `Meridian-L3-Capstone/` (layout in section 5)

---

## 1. The request

Sam and Dana wrote the brief together after the Module 9 platform memo. Sam's part is about running the platform; Dana's is about using it. Three shorter notes from Priya, Lena and Marcus set the detail.

### 1.1 Sam Kowalczyk, IT / Data Platform lead

> You have built every piece of this over the last nine modules, and each one works on its own. Now I need the whole thing, drawn, so I can show it to the architecture board and so the person who replaces you can understand it in an afternoon. **One security rule**: the regional entitlements live in one place, are enforced once for every source that comes from the database, and are tested as all five regional managers and as Dana and Marcus before anything is certified. **Refresh runs itself**: the Prep flow is on a Conductor schedule, it only processes new months, and the published source only loads new rows. When Lena says a number is wrong I want to trace it from the tile to the file in minutes, with lineage, not with guesswork. **Nothing secret in code.** Tokens and connected-app secrets go in environment variables; every script that touches the site prints what it is going to do before it does it. Give me a project and permission design I can lock, a lifecycle policy for the content nobody opens, and a plan for moving things from Dev to Prod that does not involve "I'll just republish it". And a one-page runbook for the four things that will actually go wrong: the refresh fails, a number is wrong, a user cannot see their data, a dashboard is slow. Write down what it costs us per year in licences. I would rather hear the number from you than from the vendor.

### 1.2 Dana Whitfield, CEO

> Sam's list is right and I will not repeat it. Mine is shorter. The Monday view should come from the design-system template so it looks like the rest of what the team publishes, with the Overview, Products and Stores tabs and the analyst detail only the analysts see. Priya wants the churn-risk list next to it. I want **five metrics in my Pulse digest**: revenue, margin, orders, online share and the return rate, with goals from Lena's targets so the digest tells me whether we are on track and not just what the number is. And the board portal should show the executive dashboard **embedded**, signed in without a second login, with a PDF exported the morning of the meeting. Fifteen minutes in front of Sam's board to explain the whole thing. If you cannot explain it in fifteen minutes, it is too complicated.

### 1.3 Notes from Priya, Lena and Marcus

- **Priya Natarajan, E-commerce:** "The RFM segments from the flow and the churn score from the model should be on the same customer. Show me the top decile by risk, filtered to customers worth more than $5,000, and tell me honestly how much to trust the score. Web sessions belong on the Overview: 300,000 sessions, 6.38% conversion."
- **Lena Okafor, Finance:** "Goals for the metrics come from `targets_monthly.csv`, not from someone's opinion. October 2026 revenue was $786,398.48 against a target of $823,556; the digest should say 95.5%. Return rate is returns divided by order lines. Fiscal year still starts 1 October."
- **Marcus Oyelaran, Retail Operations:** "Inventory aging by store, with the months that had no stock movement shown as zero, not missing. Portland Maine sold no Camping in April 2026 and I want to see that gap on the chart."

## 2. Required deliverables

### 2.1 Architecture document: `architecture.md`

Six to ten pages in Markdown, with a **Mermaid diagram**. Sections, in this order:

| Section | Must contain | Reference |
|---|---|---|
| Context | Who uses the platform (Dana, 5 regional managers, Priya's team, board portal, analysts), the data (`sales_monthly/` 58 files + new months, L2 CSVs, `meridian.db`, `web_sessions.csv` 300,000 rows), the constraints (Cloud site, Data Management availability, TabPy availability) | M01 |
| Options considered | A table of at least **three decisions**, each with two or more options, the choice and the trade-off accepted. Required: (1) data policy on a virtual connection vs data source filter vs workbook filter; (2) Prep Conductor vs scheduled Python (`pantab` + `tableauserverclient`) vs manual; (3) live TabPy scoring (`SCRIPT_REAL`) vs batch scoring in the flow vs pre-scored CSV. Recommended fourth: incremental vs full extract for Sales and Web Sessions | M01, M02, M08 |
| Chosen architecture | Mermaid `flowchart LR` with at least these nodes: source files, `meridian.db`, Prep Conductor flow (script step), TabPy, virtual connection + data policy, certified published sources (Sales, Web Sessions, RFM/Churn), design-system template workbook, Executive workbook, Pulse, embedded portal, REST/Metadata scripts, Admin Insights. Each layer labelled with its **owner** (IT, Analytics, Business) | M01 deck, slide "Meridian reference architecture, left to right" |
| Data flow | Grain and row counts at each hop: 169,502 order lines → certified source; 22,726 customers → RFM/churn output; 300,000 sessions → aggregated 11,858 rows at SessionDate × Device × Channel for the Overview | REF |
| Security model | Site roles and groups; projects and locked permissions; the entitlement table (7 rows: 5 regions + 2 All); where the rule is enforced and why; how it is tested; what is **not** protected (Pulse metrics on a source without RLS, exported PDFs) and how that is handled | M01, M07 |
| Refresh and latency targets | A schedule table: flow run, extract refresh, Pulse recompute, PDF export, each with time, dependency and the latency a consumer sees ("Dana's digest reflects yesterday's sales by 07:00") | M02, M05, M06 |
| Licensing and cost sketch | Seat types and counts for Meridian's users (Creator, Explorer, Viewer), Data Management and Advanced Management add-ons, Bridge if any, and a yearly total using list prices you looked up with the date and source stated. Numbers will be out of date; the method is what is graded | M07, M09 |
| Risks | At least **six** risks with likelihood, impact, mitigation and owner. Expected among them: Conductor run fails silently; credential expiry; entitlement table out of date; TabPy down; extract growth; a wrong number reaching the board | M07 |

### 2.2 Working build

#### 2.2.1 Prep flow: `platform/Meridian-Sales-Flow.tfl` (or `.tflx`)

The Module 2 flow, finished:

- **Parameters:** `Input Folder` (text; default the `sales_monthly/` path) and `As Of Date` (date; default 2026-10-31). The wildcard input union reads `sales_*.csv` from the parameter folder.
- **Incremental refresh** enabled on the input with `OrderDate` as the incremental field, writing to a published data source output with **Append**.
- **Script step** `rfm_score.py` (M02 snippets), called after an aggregate step *Customer RFM Input* (CustomerID, MAX OrderDate, COUNTD OrderID, SUM LineTotal), outputting to the Module 2 published source **Meridian Customers (RFM)** (if you add the churn score to the same output you may rename it *Meridian Customer Scores*; say which in `architecture.md`). Expected segment counts when the folder holds the 58 standard months:

| RFM Segment | Customers |
|---|---|
| Champions | 3,404 |
| Loyal | 5,687 |
| Big Spenders | 2,644 |
| Recent | 3,493 |
| Needs Attention | 2,026 |
| At Risk | 1,899 |
| Lost | 3,573 |
| **Total** | **22,726** |

- **Scheduled** on Prep Conductor (nightly, after the source files land) with a **linked task**: flow → extract refresh of the certified source. Students without Data Management: schedule the flow with the Module 2 `publish_datasource.py` pattern from a cron entry or Task Scheduler and document it in `platform/schedule.md`; same points.
- **Incremental proof:** `platform/incremental-proof.md` with before/after row counts and revenue and the Jobs page entry (text is fine). Drop `sales_2026-11.csv` (M02 snippets: 40 rows, OrderDate 2026-11-01 to 2026-11-18, LineTotal $13,023.14) into the input folder and run the flow once:

| | Before | After |
|---|---|---|
| Order lines | 169,502 | **169,542** |
| SUM(LineTotal) | $50,613,219.96 | **$50,626,243.10** |
| Months | 58 | 59 |

If you use the Module 1 file `new_rows_2026-11.csv` instead (20 rows, orders SO-208696…SO-208709, $12,602.67), the after values are 169,522 and $50,625,822.63; say which file you used. The two files use different order numbers (M02 SO-208801…SO-208823), so they can both be loaded if one is renamed to still match `sales_*.csv` (for example `sales_2026-11b.csv`): then the after values are 169,562 and $50,638,845.77, and the proof must show that arithmetic. Running the flow a second time with no new file must add **zero** rows.

#### 2.2.2 Certified published data source: *Meridian Sales (Certified)*

The Module 1 product, in **Meridian Analytics / Certified / Sales** after the Module 7 migration (or still in **Meridian Analytics / Prod** if you have not run that migration; `permissions.md` says which):

- Relationships as in the Level 2 capstone (Sales, Returns, Targets, Inventory, Employees, Products, Stores, Customers, Dates, Category bridge), fed by the flow's output or by the files; curated names, comments on at least 15 fields, folders, hidden technical fields, description on the site, **certified** with a note.
- **Incremental extract** on `Order Date`; refresh on a schedule (or the linked task above).
- **Security:** a **data policy** on the virtual connection *Meridian DB - Retail* using the M01 condition, applied to the policy column Region of Sales (via `vw_SalesDetail`) and Stores; **or** the fallback **data source filter** `USERNAME() = [Security Email] AND ([Security Region] = [Region] OR [Security Region] = "All")`. Tested with Filter as User and recorded in `platform/rls-test-matrix.md`:

| User | Region | Expected SUM(Line Total) | 2026 Jan–Oct |
|---|---|---|---|
| catherine.king@meridianoutfitters.example | West | $9,223,765.26 | $1,671,490.67 |
| kari.anderson@meridianoutfitters.example | Mountain | $4,652,022.13 | $832,423.69 |
| stacie.ross@meridianoutfitters.example | Central | $6,130,369.16 | $1,136,956.07 |
| luis.brown@meridianoutfitters.example | East | $8,720,854.58 | $1,845,212.57 |
| benjamin.garcia@meridianoutfitters.example | Online | $21,886,208.83 | $5,271,057.20 |
| dana.whitfield@… · marcus.oyelaran@… | All | $50,613,219.96 | $10,757,140.20 |

Unfiltered checks the grader reads off one hidden *00 Totals* sheet: SUM(Line Total) $50,613,219.96 · COUNTD(Order ID) 108,695 · Margin % 46.02% · COUNT(Return ID) 12,937 · SUM(Target Revenue) $57,267,737 · Units on hand at latest snapshot 134,219.

- A second published source **Meridian Web Sessions** (the M02 `build_hyper.py` + `publish_datasource.py` route, or a Desktop extract): 300,000 sessions, 126,000 identified (42.0%), conversion 6.38%, attributed revenue $4,042,829.24; aggregated extract allowed (11,858 rows at SessionDate × Device × Channel) if documented.
- **Catalog:** lineage from the certified source to every workbook and metric; a data quality warning on the source saying November 2026 is partial once the incremental run has happened.

#### 2.2.3 Dashboards: `workbooks/Meridian-L3-Capstone.twbx`

Built by copying the Module 3 *Meridian Template* and running **Data → Replace Data Source** onto the certified source. Fixed 1400 × 900, Meridian palette family, 8 px grid.

| Dashboard / tab | Must contain | Expected values |
|---|---|---|
| **Overview** tab | KPI row with ▲▼ (Revenue, Margin %, Orders, Online share: 2026 Jan–Oct vs 2025 Jan–Oct), rolling 12 months, web sessions KPI from the second source, the collapsible filter pane, the **role-based analyst zone** (`ISMEMBEROF("Meridian Analysts") OR [Preview Role] = "Analyst"`), the empty state | Revenue $10,757,140.20 vs $9,504,432.82 (+13.18%); Online share 49.00%; sessions 300,000, conversion 6.38% |
| **Products** tab | Category × month with the **Dates scaffold** so months with no sales show 0 (Marcus's gap: Portland S038 Camping Mar 2026 $2,123.68 · Apr 2026 **0** · May 2026 $2,385.39); **regex** fields SKU Category Code and Promo Pct / Promo Family from M04 `calcs.txt` | SKU codes: ACC 24,886 · APP 27,737 · CAM 22,893 · CLI 23,744 · FOO 24,763 · HIK 23,671 · WAT 21,808 lines; lines with a promo code 50.09% |
| **Stores** tab | **Inventory aging** via the Dates × Products × Stores scaffold at the `Anchor Date` parameter (default 2026-10-31); store attainment; **dynamic range** parameters `Months Back` and `Anchor Date` with Revenue In Range vs LY and FYTD | Units at anchor 134,219; below reorder point 69 of 2,540 store-product pairs; last 12 months to 2026-10-31 $13,068,366.99 vs prior $11,543,712.01 (+13.21%); FYTD at anchor (FY2027 = Oct 2026) $786,398.48 |
| **Churn risk** (fourth tab or separate dashboard for Priya) | Risk score per customer from TabPy (`SCRIPT_REAL` calling the deployed `churn_score` function from M08, computed by Customer ID) **or** from the pre-scored `churn_scores_2026-10-31.csv` joined on CustomerID; RFM Segment from the flow on the same row; a **top-decile** list filtered to Monetary ≥ $5,000; a caveat text zone quoting the model's hold-out AUC | 22,726 scored; mean risk 0.5222, range 0.4851–0.5756; top decile = risk ≥ 0.5373 (2,281 customers), of whom **35** have Monetary ≥ $5,000; model test AUC 0.4992, accuracy 0.505 |

**Accessibility pass:** `workbooks/accessibility.md` with the Module 3 checklist applied: contrast ratios for the text and palette colours actually used (text `#333333` on white ≈ 12.6:1), no font below 9 pt, alt text on every dashboard object, keyboard path through the tab row and the filter pane, colour never the only encoding.

All calculations in a Data pane folder per family (*Scaffold*, *Dynamic range*, *Regex*, *Churn*, *KPI*), commented with `//` lines.

### 2.3 Pulse metrics: `pulse/pulse-spec.md` (+ the metrics on the site)

The five Module 6 metrics, named exactly as there (**Revenue**, **Margin %**, **Orders**, **Online Share %**, **Return Rate**), defined on the certified source (or on a Pulse-suitable copy without RLS, documented as a security decision), time dimension Order Date (Return Date for Return Rate), with goals and the digest for Dana:

| Metric | Measure | Goal (source) | October 2026 | Compared to |
|---|---|---|---|---|
| Revenue | SUM(Line Total) | Monthly target from `targets_monthly.csv`: Oct 2026 $823,556 | $786,398.48 → **95.49%** of goal | Oct 2025 $679,695.64, **+15.70%** |
| Margin % | (SUM Line Total − SUM Line Cost) ÷ SUM Line Total | 46.0% (Lena's floor, the all-years rate is 46.02%) | **45.61%** | Sep 2026 46.15% |
| Orders | COUNTD(Order ID) | none; trend only | **2,094** | Oct 2025 1,819 |
| Online Share % | Online-channel revenue ÷ revenue (`[Channel] = "Online"`, i.e. store WEB) | 50% (Priya's 2026 ambition) | **48.38%** | Sep 2026 52.22% |
| Return Rate | COUNT(Return ID) ÷ COUNT(Order Line ID) | ≤ 8.0% (2025 full year was 7.51%) | **9.31%** (298 ÷ 3,201) | Sep 2026 7.81% |

Two deliberate changes from the Module 6 lab, to be stated in the spec: the Revenue goal is the month's own target from `targets_monthly.csv` (Module 6 used the 2026 monthly average, $1,104,374, as a fixed goal), and Return Rate is on the **Return Date** basis so the newest month is not understated (Module 6 chose Order Date, which reads 3.09% for October 2026 because October's returns have not arrived; the Return Date basis reads 9.31%). Record both numbers and the reason, as Module 6 taught.

The spec states, per metric: definition, filters, adjustable metric filters (Region, Category), goal and its source, who follows it, digest frequency. **Validation:** each October 2026 value checked against the dashboard and listed. Fallback without Pulse (Server, or no Cloud access): the spec plus a *Metrics* sheet in the workbook showing the same five values.

### 2.4 Delivery: `delivery/`

| Artifact | Must do | Evidence |
|---|---|---|
| `embed/index.html` + `embed/make_jwt.py` | Embedding API v3 web component showing the Overview; **connected app** (direct trust) JWT built in Python with `PyJWT` from `TABLEAU_CA_CLIENT_ID`, `TABLEAU_CA_SECRET_ID`, `TABLEAU_CA_SECRET` in the environment; `scp: ["tableau:views:embed"]`, 5-minute expiry; a Region filter control and a `FirstInteractive` / mark-selection event listener. **Fallback:** Tableau Public embed with a note on what the JWT would add | `embed/README.md` with a screenshot description and the dry output of `make_jwt.py --print-claims` (claims only, never the signature) |
| `scripts/refresh_export_tag.py` | With `tableauserverclient`: (1) refresh the certified source and **wait for the job**, exit non-zero on failure; (2) export the Executive view to `Executive_<date>.pdf`; (3) find workbooks not updated or viewed in 90 days and add the tag `stale` (never delete). `--dry-run` prints every call and touches nothing; PAT from `TABLEAU_PAT_NAME` / `TABLEAU_PAT_SECRET` | `scripts/dry-run.txt` (the transcript) and `scripts/run.txt` (a real run against Dev) |
| `scripts/lineage_query.graphql` + `lineage_result.json` | Metadata API query: everything downstream of *Meridian Sales (Certified)*: workbooks, sheets, dashboards, metrics, with owners; and upstream: the database tables and columns feeding `Line Total` | Result file; a sentence in `architecture.md` on what you would check before renaming Line Total |

Optional (Exemplary): the M05 `.trex` extension on the Churn risk tab showing the selected customers' total Monetary; a webhook `DatasourceRefreshSucceeded` that triggers the PDF export.

### 2.5 Governance pack: `governance/`

| File | Contents |
|---|---|
| `standards.md` | Meridian BI standards: naming (M01 table), folders and hidden fields, number formats, palette, dashboard sizes, calculation comments, publishing rules, the `--dry-run` rule for scripts, the no-secrets rule |
| `certification-checklist.md` | The Module 1 six-step checklist **applied to your own certified source**, each step ticked with evidence (row count, totals, RLS matrix, schedule, owner) and the certification note text |
| `permissions.md` | Project tree from Module 7 (Meridian Analytics → Certified with its domain sub-projects, Sandbox, Archive, Design System; Dev and Prod retire after the migration; add a locked `Certified/Executive` sub-project if Pulse runs on an unsecured copy), locked permissions, groups (Meridian Viewers, Meridian Analysts, Meridian Stewards from Module 7; Executives from Module 6; the board-portal service account as a Viewer in Meridian Viewers; the regional managers are Meridian Viewers with entitlement rows, not a group of their own), site roles, a permission template per project as a table; who may publish, certify, delete |
| `lifecycle-policy.md` | Thresholds from the M07 Admin Insights sample: as of 2026-11-19 the sample site has 40 content items, **12** not viewed in 90 days, **10** certified, **3** failed extract refreshes, **6** items over 100 MB. Policy: warn at 60 days, tag `stale` at 90, move to Archive at 180, delete at 365 with owner confirmation; exceptions for certified content |
| `migration-plan.md` | Dev → Prod with Content Migration Tool steps (or the manual sequence: data source first, repoint, workbook, permissions, schedules, certification), a rollback step, and who approves |

### 2.6 Presentation and runbook: `handover/`

- **`presentation.pdf`** (or `.pptx`): at most **8 slides** for 15 minutes, in the deck's order: the ask, the diagram, three decisions, the proof, risks and cost, handover. Delivered to the panel (instructor + a peer playing Sam) with 5 minutes of questions.
- **`runbook.md`**: **one page**, four incidents, each with symptom, first check (exact page or menu), diagnosis steps, fix, who to tell, and how to prevent it:
  1. **Refresh failed** (Conductor job or extract refresh)
  2. **Wrong number on a dashboard** (trace through lineage to the file)
  3. **A user cannot see their data** (RLS: entitlement row, email match, All rows, group membership)
  4. **A slow dashboard** (Performance Recorder, extract vs live, marks, filters, Admin Insights)

## 3. Constraints

1. **Meridian only.** No personal or external data or projects; everything is built on `shared-data/data/` and the module snippets.
2. **Everything documented.** A deliverable that exists on the site but is not described in `architecture.md` or the relevant file does not count. The grader reads first and clicks second.
3. **Secrets never in code or in the folder.** No PAT, connected-app secret, password or JWT signature in any file, including notebooks, transcripts and screenshots. One occurrence zeros criteria E1, E2 and F1. Use environment variables and say so in each script's header.
4. **Dry run before real run.** Every script that writes to the site has a `--dry-run` flag; the dry-run transcript is submitted.
5. **Numbers must match** `shared-data/REFERENCE_NUMBERS.md` and section 2 of this brief. The grader verifies at least twelve.
6. **Security is enforced in a data policy or data source filter**, never in a worksheet, dashboard or quick filter, and is tested for all seven entitlement rows.
7. **Fallbacks are allowed and equal** when documented: no Data Management → data source filter + external schedule; no TabPy → pre-scored CSV; no connected app → Public embed + JWT claims printed; no Pulse → *Metrics* sheet. Say which you used and why in the options table.
8. **Your own work** (pairs allowed if both names are on the document and the presentation is shared). Reusing your Modules 01–09 work is expected.

## 4. Rejoining if you are missing a module's deliverable

Each line rebuilds the minimum; budget the time shown.

| Missing | Rebuild (time) |
|---|---|
| M01 certified source | Open `Meridian-L2-Capstone.twbx`; curate names, comments, folders; **Data → Extract → Incremental refresh** on Order Date; publish to Meridian Analytics/Prod; certify. Data source filter RLS from L2 M12 section 4 (90 min) |
| M02 flow | New flow: wildcard input on `sales_monthly/sales_*.csv` with a folder parameter; clean step; aggregate *Customer RFM Input*; script step with `snippets/rfm_score.py`; outputs to two published sources. Run `python3 -I rfm_score.py <sales_all.csv>` to confirm the seven segment counts (90 min) |
| M03 template | Load `Preferences.tps` (three palettes); a 1400 × 900 dashboard with a tab row driven by `Active Tab` and `Show Overview / Products / Stores` booleans; `Show Analyst Zone`; KPI tile sheet (120 min) |
| M04 calcs | Paste from `module-04-advanced-calculations/snippets/calcs.txt`: Parts A (scaffold), B (aging), D (dynamic range), E (regex) (45 min) |
| M05 scripts | `publish_datasource.py` from M02 shows the TSC and dry-run pattern; the Embedding API v3 script tag and `<tableau-viz>` element; `PyJWT` for the connected app (90 min) |
| M06 Pulse | Create five metric definitions in Pulse from the certified source; the spec table above gives the fields and goals (45 min) |
| M07 governance | Use `snippets/sample_site_content.csv` and `sample_ts_events.csv` for the lifecycle numbers; the M01 naming table for standards (60 min) |
| M08 churn | `snippets/churn_scores_2026-10-31.csv` (22,726 rows) joined on CustomerID replaces TabPy; `churn_model.json` has the coefficients and the AUC to quote (30 min) |
| M09 memo | Not required for the capstone; the licensing section of `architecture.md` replaces it |

## 5. Submission checklist and folder layout

```
Meridian-L3-Capstone/
├── architecture.md                  (Mermaid diagram, options, security, targets, cost, risks)
├── platform/
│   ├── Meridian-Sales-Flow.tfl      (parameters, incremental, script step)
│   ├── schedule.md                  (Conductor schedule + linked task, or the external schedule)
│   ├── incremental-proof.md         (169,502 → 169,542; $50,613,219.96 → $50,626,243.10)
│   ├── data-source-spec.md          (the certified source, from M01's template)
│   └── rls-test-matrix.md           (7 users, expected and observed)
├── workbooks/
│   ├── Meridian-L3-Capstone.twbx    (Overview / Products / Stores / Churn risk)
│   └── accessibility.md
├── pulse/pulse-spec.md
├── delivery/
│   ├── embed/index.html, make_jwt.py, README.md
│   └── scripts/refresh_export_tag.py, dry-run.txt, run.txt, lineage_query.graphql, lineage_result.json
├── governance/standards.md, certification-checklist.md, permissions.md, lifecycle-policy.md, migration-plan.md
├── handover/presentation.pdf, runbook.md
└── Self-check.md
```

- [ ] `architecture.md` has all eight sections, a Mermaid diagram that renders, ≥ 3 decisions with options and trade-offs, ≥ 6 risks, a dated cost sketch.
- [ ] Flow has `Input Folder` and `As Of Date` parameters, incremental refresh on OrderDate, the `rfm_score.py` step; segment counts match (Champions 3,404 … Lost 3,573; total 22,726).
- [ ] `incremental-proof.md`: 169,502 → 169,542 lines, $50,613,219.96 → $50,626,243.10 (or the M01 file's 169,522 / $50,625,822.63, stated); second run adds 0.
- [ ] Certified source in Prod with note, incremental extract, description, ≥ 15 field comments; *00 Totals* sheet matches; quality warning on partial November.
- [ ] Data policy or data source filter; `rls-test-matrix.md` with all 7 rows observed = expected.
- [ ] Workbook from the template: tabs work, analyst zone hidden for non-analysts, empty state triggers; scaffold shows Portland Camping Apr 2026 = 0; aging at anchor 134,219 units, 69 pairs below reorder; last 12 months $13,068,366.99 (+13.21%); regex SKU codes match; `accessibility.md` complete.
- [ ] Churn tab: 22,726 scored; top decile ≥ 0.5373 (2,281), 35 with Monetary ≥ $5,000; caveat quotes AUC 0.4992.
- [ ] Five Pulse metrics (Module 6 names) with goals; October 2026 values match the table (Revenue 95.49% of goal; Return Rate 9.31%, Return Date basis, both bases documented); digest configured for Dana (or *Metrics* sheet fallback).
- [ ] Embed page loads with a JWT (or Public fallback + claims); filter control and event listener work; no secret anywhere in the folder.
- [ ] `refresh_export_tag.py --dry-run` transcript and a real run transcript; PDF dated; `stale` tag applied, nothing deleted.
- [ ] Lineage query and result; sentence on renaming Line Total.
- [ ] Governance pack: five files; checklist applied to your own source; lifecycle thresholds and the four sample-site numbers.
- [ ] `runbook.md` one page, four incidents with exact pages and menus; `presentation.pdf` ≤ 8 slides; rehearsed to 15 minutes.
- [ ] `Self-check.md` from `rubric.md`, one line of evidence per criterion.

Zip as `Meridian-L3-Capstone-<YourName>.zip` or upload to the folder your instructor named. The panel receives `architecture.md` 48 hours before the presentation.
