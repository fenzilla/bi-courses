# Capstone solution walkthrough: Meridian Enterprise Analytics

**Course:** Tableau · Level 3 · Module 10 (capstone)
**Audience:** instructors and graders; students only after submission
**Reference submission:** the `Meridian-L3-Capstone/` folder described below (one good answer, not the only one)

Nine parts: (1) the reference architecture with its Mermaid diagram, (2) the decisions and why, (3) the artifact list with expected values, (4) the RLS test matrix, (5) refresh and Conductor schedule design plus the automation script, (6) the cost and licensing sketch, (7) the Pulse spec and the churn view, (8) the runbook, (9) a 30-minute grading walkthrough mapped to `rubric.md`.

**Where the numbers come from.** Values marked *REF* are in `shared-data/REFERENCE_NUMBERS.md` (main tables or appendices). Values marked *M0x* were published in a Level 3 module's deck, lab or snippets and are reused unchanged. Values marked *computed* were produced for this module with pandas over `shared-data/data/` and the module snippets; the method is stated beside each. We cannot run Tableau, Prep, TabPy or a Cloud site here: everything below describes what the product does and what the student's evidence should show, and where a product result may differ (k-means, tie-breaking in quintiles, PDF page size) a tolerance is given.

---

## Part 1: The reference architecture

```mermaid
flowchart LR
  subgraph SRC["Sources (owner: IT / business systems)"]
    F1["sales_monthly/ 58 files + new months"]
    F2["L2 CSVs: returns, targets, inventory, employees, entitlements"]
    DB[("meridian.db via Bridge or a reachable copy")]
    WS["web_sessions.csv 300,000 rows"]
  end
  subgraph PREP["Prep layer (owner: Analytics, operated by IT)"]
    FLOW["Prep Conductor flow: Input Folder + As Of Date params, incremental on OrderDate"]
    PY["Script step rfm_score.py on TabPy"]
    HYPER["build_hyper.py + publish_datasource.py (web sessions)"]
  end
  subgraph SEM["Semantic layer (owner: Analytics; VC owner: IT)"]
    VC["Virtual connection Meridian DB - Retail + data policy (7-row entitlement table)"]
    DS1["Meridian Sales (Certified): incremental extract"]
    DS2["Meridian Customers (RFM): RFM segment + churn score"]
    DS3["Meridian Web Sessions: aggregated extract"]
  end
  subgraph CONS["Consumption (owner: Analytics; content owners named)"]
    TPL["Meridian-Design-System.twbx (locked project)"]
    WB["Executive workbook: Overview / Products / Stores / Churn risk"]
    PULSE["Pulse: 5 metrics + Dana's digest"]
    EMB["Board portal: Embedding API v3 + connected-app JWT"]
    API["refresh_export_tag.py (REST) · lineage_query.graphql (Metadata)"]
  end
  subgraph OPS["Operations (owner: IT)"]
    AI["Admin Insights · Jobs page · Catalog lineage · quality warnings"]
  end
  TABPY[("TabPy: churn_score deployed function (M08)")]
  F1 --> FLOW
  F2 --> DS1
  DB --> VC --> DS1
  WS --> HYPER --> DS3
  FLOW --> DS1
  FLOW --> PY --> DS2
  TABPY -. live SCRIPT_REAL (option) .-> WB
  DS2 --> WB
  DS1 --> TPL --> WB
  DS3 --> WB
  DS1 --> PULSE
  WB --> EMB
  DS1 --> API
  WB --> API
  AI -.-> DS1
  AI -.-> WB
```

Read it left to right. Sources are files and a database nobody on the analytics team edits. The Prep layer is the only place data is transformed: the flow conforms the monthly files and scores customers with the Python step; a second, scripted route builds the web-sessions `.hyper` because Prep's wildcard union is slower than pantab on 300,000 rows. The semantic layer is three published sources, with the regional rule enforced in the data policy on the virtual connection so that any future source built on `meridian.db` inherits it. Consumption is the template and the workbook derived from it, Pulse, the embedded portal and the scripts. Operations is Admin Insights, the Jobs page and Catalog; the dotted lines mean "watches", not "feeds".

**Data flow and grain** (what A2 checks):

| Hop | Grain | Rows | Source of the count |
|---|---|---|---|
| `sales_monthly/` → flow → Meridian Sales | Order line | 169,502 (58 months), 169,542 after `sales_2026-11.csv` | REF; M02 snippet (40 rows, $13,023.14; computed) |
| Flow aggregate → `rfm_score.py` → Meridian Customers (RFM) | Customer who ever bought | 22,726 | REF (customers who purchased); M02 script output |
| `churn_scores_2026-10-31.csv` (or TabPy at view time) | Customer | 22,726 | M08 snippet (22,727 lines incl. header; computed) |
| `web_sessions.csv` → `.hyper` → Meridian Web Sessions | Session; aggregated extract at SessionDate × Device × Channel | 300,000 → 11,858 | REF L3 M01 appendix |
| Meridian Sales → Pulse | Month (Order Date) | 58 → 59 months | REF |
| Executive view → `Executive_<date>.pdf` | One dashboard | 1 page per tab exported | n/a |

## Part 2: Decisions and why

The options table in a strong `architecture.md` looks like this. The *trade-off accepted* column is what A1 grades.

| # | Decision | Options | Chosen | Trade-off accepted |
|---|---|---|---|---|
| 1 | Where the regional rule lives | (a) Data policy on the virtual connection · (b) Data source filter on each published source · (c) Workbook or quick filter | **(a)**; (b) when Data Management is unavailable | (a) needs the Data Management add-on and a database Cloud can reach (Bridge for SQLite); in return Sales, Returns and Inventory are protected by one condition. (b) is free but must be copied to each source and re-tested on every republish. (c) is never acceptable: a Creator connecting to the source bypasses it |
| 2 | How the flow runs | (a) Prep Conductor schedule + linked task · (b) Scheduled Python (`pantab` → `publish_datasource.py --refresh`) · (c) Manual run in Prep Builder | **(a)**; (b) as fallback | (a) is visible on the Jobs page, retries, and the linked task starts the extract refresh only after the flow succeeds, which removes the "refreshed before the flow finished" bug; it needs Data Management. (b) is cheaper and more flexible but its failures are only in a log IT must read. (c) is how numbers go wrong on a holiday |
| 3 | How churn is scored | (a) Live `SCRIPT_REAL` to TabPy in the view · (b) Batch score in the Prep flow (a second script step calling the same model JSON) · (c) Pre-scored CSV published monthly | **(b)** for Prod, (a) kept for the analyst zone, (c) for students without TabPy | (a) scores what the user filters and shows the model is real, but every dashboard load depends on TabPy being up and the table calc must be addressed per customer. (b) scores once a night, is cached in the extract, and the score is the same on every dashboard; the model is frozen between retrains. (c) is identical in output to (b) but someone must remember to run it |
| 4 | Extract strategy | (a) Incremental on Order Date · (b) Full nightly · (c) Live | **(a)** for Sales (append-only) and the aggregated **(b)** for Web Sessions | Incremental never picks up edits to old rows; Meridian's monthly files are never edited after month end, so a full refresh on the first Sunday of the month is the safety net. Web Sessions is aggregated to 11,858 rows, so a full refresh is seconds and incremental is not worth the complexity |
| 5 | Pulse security | (a) Pulse on the certified source with RLS · (b) Pulse on a copy without RLS in a locked `Certified/Executive` sub-project | **(b)** | Pulse metric definitions on an RLS-protected source compute per follower, which is correct but means the regional managers' digests show regional totals that look like company totals. Meridian's five metrics are company-level and for executives; the source lives in a locked `Certified/Executive` sub-project (an addition to the Module 7 tree) with View for the Executives group (Module 6) only. Documented as the one place the regional rule does not apply |

Any of these can be argued the other way. The grade is for the argument, not the choice.

## Part 3: Artifacts and expected values

### 3.1 The flow (`platform/Meridian-Sales-Flow.tfl`)

Steps, in order: **Input** wildcard union `sales_*.csv` from parameter `Input Folder` (text, default the `sales_monthly/` path) with incremental refresh on `OrderDate`; **Clean** (types, trim, `As Of Date` parameter used in a calculated field `Is Before As Of = [OrderDate] <= [As Of Date]`); **Join** to Products, Stores, Customers for the conformed output; **Output 1** → published source *Meridian Sales (Certified)*, Append; **Aggregate** *Customer RFM Input* (CustomerID; MAX OrderDate as LastOrderDate; COUNTD OrderID as Orders; SUM LineTotal as Revenue); **Script** TabPy, file `rfm_score.py`, function `rfm_score`; **Output 2** → *Meridian Customers (RFM)* (Module 2's source; *Meridian Customer Scores* if the student extended it with the churn score and said so), Full refresh (the whole customer table is rescored nightly, 22,726 rows).

Expected `rfm_score` output (M02; reproduced here with `python3 -I rfm_score.py shared-data/data/L1-core/sales_all.csv`):

| Segment | Customers | Segment | Customers |
|---|---|---|---|
| Champions | 3,404 | Needs Attention | 2,026 |
| Loyal | 5,687 | At Risk | 1,899 |
| Big Spenders | 2,644 | Lost | 3,573 |
| Recent | 3,493 | **Total** | **22,726** |

Quintiles are 4,545 / 4,545 / 4,545 / 4,545 / 4,546 for each of R, F and M; sum of Monetary = $50,613,219.96. Top three by score then Monetary: C015400 ($10,636.48), C012632 ($10,570.82), C002355 ($10,332.30), all 555 Champions. Tolerance: a student whose aggregate step breaks ties differently (Prep's COUNTD vs the script's nunique agree; a `COUNT` of OrderLineID instead of COUNTD of OrderID does not) may be off by tens of customers in Loyal and Needs Attention; accept if explained.

**Incremental proof** (computed from the M02 snippet `sales_2026-11.csv`: 40 rows, OrderDate 2026-11-01 to 2026-11-18, SUM LineTotal 13,023.14):

| | Before | After run 1 | After run 2 (no new file) |
|---|---|---|---|
| Order lines | 169,502 | **169,542** | 169,542 |
| SUM(LineTotal) | $50,613,219.96 | **$50,626,243.10** | $50,626,243.10 |
| Distinct months | 58 | 59 | 59 |

With the M01 file `new_rows_2026-11.csv` (20 rows, OrderDate 2026-11-03 to 2026-11-29, $12,602.67): 169,522 and $50,625,822.63. A student who dropped both files in (they carry different order numbers, SO-208696…208709 and SO-208801…208823, so one must be renamed, e.g. `sales_2026-11b.csv`) gets 169,562 and $50,638,845.77; accept with the arithmetic shown and the file names stated. Students should also note that the RFM output changes after the load (as-of date moves to the latest November order date; a handful of customers move segment); the counts above are for the 58-month folder.

### 3.2 The certified source

*00 Totals* sheet, no filters, not filtered as a user:

| Measure | Expected | Source |
|---|---|---|
| SUM(Line Total) | $50,613,219.96 | REF |
| COUNTD(Order ID) | 108,695 | REF |
| Margin % | 46.02% | REF |
| COUNT(Return ID) | 12,937 | REF |
| SUM(Target Revenue) | $57,267,737 | REF (L2 M12 appendix) |
| Units on hand, latest snapshot | 134,219 | REF |
| COUNT(Employee ID) | 255 | REF |

Site metadata to check: project *Meridian Analytics / Certified / Sales* (or *Prod* if the Module 7 migration was not run; `permissions.md` must say which); certified badge with a note like "Certified 2026-11-19: totals verified against REFERENCE_NUMBERS, RLS tested 7/7, nightly incremental 02:30, owner analytics@…"; description; ≥ 15 field comments (Revenue, Order Date, Line Total, Line Cost, Discount, Promo Code, Region, Channel, Store ID, Product ID, Customer ID, Return ID, Refund Amount, Target Revenue, Units On Hand is the natural fifteen); folders *Sales*, *Products*, *Stores*, *Customers*, *Returns*, *Targets*, *Inventory*, *Security*; hidden: raw keys, `Path`, `Table Name`, `Security Email`. Data quality warning (type *Warning*, high visibility optional): "November 2026 is partial (through 18 Nov)". Lineage in Catalog shows the workbook, the five Pulse metrics and the Web Sessions source as separate assets.

*Meridian Web Sessions*: 300,000 sessions; identified 126,000 (42.0%); conversion 6.38%; attributed revenue $4,042,829.24 (REF). By device: Desktop 105,078 / 6.34% / $1,404,549.59 · Mobile 174,078 / 6.45% / $2,371,384.08 · Tablet 20,844 / 6.04% / $266,895.57 (REF). October 2026 alone: 12,143 sessions, 770 conversions (6.34%), $158,587.93 (computed: `w[SessionStart in 2026-10]`). If aggregated: 11,858 rows (REF).

### 3.3 The workbook (`workbooks/Meridian-L3-Capstone.twbx`)

Derived from the Module 3 template: the Tokens sheet is still present (hidden), palette family loaded, 1400 × 900, header strip 72 px, 8 px padding everywhere. Tabs through `Active Tab` with `Show Overview / Show Products / Show Stores` (M03). A fourth tab *Churn risk* uses `Show Churn = [Active Tab] = "Churn risk"`.

**Overview.** KPI row (M03 KPI tile sheet × 4) with the Level 2 capstone's like-for-like fields:

| Tile | 2026 Jan–Oct | 2025 Jan–Oct | Change | Source |
|---|---|---|---|---|
| Revenue | $10,757,140.20 | $9,504,432.82 | **+13.18%** ▲ | REF |
| Margin % | 46.11% | 46.09% | +0.02 pts ▲ | REF (full-year 2025 rounds the same) |
| Orders | 21,946 | 19,266 | +13.91% ▲ | REF; L2 M12 walkthrough |
| Online share | 49.00% | 45.65% (FY 2025) | +3.3 pts ▲ | REF |

Rolling 12 months ending 2026-10-31 $13,068,366.99 (REF). Web sessions KPI from the second source: 300,000 and 6.38%. Analyst zone: a detail table of order lines, hidden unless `ISMEMBEROF("Meridian Analysts") OR [Preview Role] = "Analyst"`. Empty state: `No Rows = {FIXED : COUNT([Order Line ID])} = 0` with the dashboard filters in context; triggers for Region = Online with Format = Flagship (M03).

**Products.** Dates scaffold (M04 Part A): the Dates table related to Sales so every month exists for every Category × Store; `Revenue (ZN) = ZN(SUM([Line Total]))`. Marcus's gap: Portland S038, Camping, Mar 2026 $2,123.68 · Apr 2026 **$0** · May 2026 $2,385.39 (REF). The grand total must still be $50,613,219.96; if it is larger the scaffold was joined. Regex (M04 Part E): `REGEXP_EXTRACT([SKU], 'MO-([A-Z]{3})-')` gives ACC 24,886 · APP 27,737 · CAM 22,893 · CLI 23,744 · FOO 24,763 · HIK 23,671 · WAT 21,808 lines (REF); `INT(REGEXP_EXTRACT([Promo Code], '(\d+)$'))` gives 25 for BF25, 5 for LOYAL5, 10, 15, 10; `REGEXP_REPLACE([Promo Code], '\d+$', '')` gives the family; lines with a promo code 50.09% (REF); revenue by promo code as in REF (BF25 $4,080,750.16 … SUMMER15 $4,561,681.34).

**Stores.** Inventory aging (M04 Part B) with `Anchor Date` default 2026-10-31: `Units at Anchor` = 134,219 (REF); by region Online 56,838 · East 25,585 · West 23,813 · Central 15,990 · Mountain 11,993 (REF); store-product pairs below reorder point 69 of 2,540 (West 26 · Central 20 · East 15 · Mountain 8 · Online 0), at or below 90 (REF). Aging buckets: with Meridian's data every one of the 2,540 pairs had stock at the anchor, so *0 - In stock* holds all of them; the point of the chart is that the scaffold shows every pair, including ones with zero units in some months. Dynamic range (M04 Part D) with `Months Back` = 12: Revenue In Range $13,068,366.99, LY $11,543,712.01, Range Growth **+13.21%** (REF); `Months Back` = 1 gives Oct 2026 $786,398.48 vs Oct 2025 $679,695.64, +15.70% (REF). FYTD at the anchor: FY2027 = Oct 2026 only = $786,398.48 (REF). Store attainment 2026 to date: Online 95.03 · Central 93.16 · West 93.14 · East 93.08 · Mountain 92.86 (REF).

**Churn risk.** See Part 7.2.

**Accessibility** (`workbooks/accessibility.md`, M03 Part D): text `#333333` on white ≈ 12.6:1 (REF); the M03 deck's finding that moss `#97BC62` text on white fails AA for body text and is replaced by forest `#2C5F2D` or by labels in `#333333`; no font under 9 pt; alt text on each dashboard object (Layout pane → *Add accessibility text* in 2025.x; if the student's version lacks it, a caption per object is accepted); keyboard path: tab row → filter pane toggle → filters → sheets; colour plus shape or label for status.

### 3.4 Delivery files

`delivery/embed/index.html` (Embedding API v3):

```html
<script type="module"
  src="https://<site>.online.tableau.com/javascripts/api/tableau.embedding.3.latest.min.js"></script>
<tableau-viz id="viz" src="https://<site>.online.tableau.com/t/<site>/views/MeridianL3Capstone/Overview"
  token="<JWT inserted by the page server or pasted for the demo>" toolbar="hidden" hide-tabs>
  <viz-filter field="Region" value="West"></viz-filter>
</tableau-viz>
<script type="module">
  const viz = document.getElementById("viz");
  viz.addEventListener("firstinteractive", () => console.log("loaded"));
  viz.addEventListener("markselectionchanged", async (e) => {
    const marks = await e.detail.getMarksAsync();
    console.log("selected marks", marks.data[0].data.length);
  });
</script>
```

`make_jwt.py` claims (the student prints these with `--print-claims`; the signature is never printed):

```json
{"iss": "<connected app client id>", "sub": "board.portal@meridianoutfitters.example",
 "aud": "tableau", "jti": "<uuid4>", "exp": "<now + 5 min>", "scp": ["tableau:views:embed"]}
```

Header: `{"alg": "HS256", "typ": "JWT", "kid": "<secret id>", "iss": "<client id>"}`. Secrets from `TABLEAU_CA_CLIENT_ID`, `TABLEAU_CA_SECRET_ID`, `TABLEAU_CA_SECRET`. The `sub` must be a site user; the board portal account is a Viewer in the Executives group with an *All* entitlement row, which the student should add to the entitlement table and mention in the security model (A3). Public fallback: the Public embed code plus the claims block and two sentences on what the JWT adds (no second sign-in; the viewer's identity drives RLS).

`scripts/lineage_query.graphql` (Metadata API, `POST /api/metadata/graphql`):

```graphql
query MeridianLineage {
  publishedDatasources(filter: {name: "Meridian Sales (Certified)"}) {
    name owner { username } isCertified
    downstreamWorkbooks { name owner { username } projectName
      sheets { name } dashboards { name } }
    downstreamMetricDefinitions { name }
    fields(filter: {name: "Line Total"}) {
      name upstreamColumns { name table { name } }
      downstreamSheets { name workbook { name } }
    }
    upstreamTables { name schema database { name connectionType } }
  }
}
```

Expected shape of `lineage_result.json`: one data source; downstream the capstone workbook (and any Module 3–8 workbooks still connected); five metric definitions; `Line Total` upstream to `LineTotal` in `Sales` (or `vw_SalesDetail`) in `meridian.db`, downstream to every sheet that uses revenue. The architecture.md sentence on renaming: "Before renaming Line Total, run impact analysis in Catalog, warn the owners of the downstream workbooks, set a quality warning, rename in Dev, repoint one workbook, then release." Field availability in the Metadata API (`downstreamMetricDefinitions`) depends on the Cloud release; accept `downstreamMetrics` or an equivalent if the result file shows the metrics.

## Part 4: RLS test matrix

Filter as User (status bar, signed in to Cloud), or the browser as each user, against the certified source. The same seven rows apply whether the rule is the data policy or the data source filter.

| User | Region | SUM(Line Total) all years | 2026 Jan–Oct | 2025 Target Revenue | Units on hand 2026-10-31 |
|---|---|---|---|---|---|
| catherine.king@… | West | $9,223,765.26 | $1,671,490.67 | $2,120,542 | 23,813 |
| kari.anderson@… | Mountain | $4,652,022.13 | $832,423.69 | — | 11,993 |
| stacie.ross@… | Central | $6,130,369.16 | $1,136,956.07 | — | 15,990 |
| luis.brown@… | East | $8,720,854.58 | $1,845,212.57 | — | 25,585 |
| benjamin.garcia@… | Online | $21,886,208.83 | $5,271,057.20 | — | 56,838 |
| dana.whitfield@… | All | $50,613,219.96 | $10,757,140.20 | $12,578,883 | 134,219 |
| marcus.oyelaran@… | All | $50,613,219.96 | $10,757,140.20 | $12,578,883 | 134,219 |

Sources: all-years and 2026 by region REF; Catherine's 2025 target and the 2025 total REF (L2 M12 rubric and target table); inventory by region REF. The Targets and Inventory columns are the proof that Returns, Targets and Inventory are covered: with the data policy they are covered because every protected table maps a policy column; with the data source filter they are covered because the entitlement table is cross-joined inside the Stores logical table and every fact relates to Stores. A student whose Kari row shows $50,613,219.96 has the OR clause reversed or the email mismatched; a student whose Dana row shows one region or nothing lost the All rows to an equality join. The board portal service account (E1) should be an eighth row with *All*.

## Part 5: Refresh, schedule and the automation script

### 5.1 Schedule design (A4 and B2)

All times site-local; Meridian's site is US Mountain time (Denver head office).

| # | Job | When | Depends on | Consumer latency |
|---|---|---|---|---|
| 1 | Source files land in `sales_monthly/` (store POS export) | 01:00 daily | POS systems | — |
| 2 | Prep Conductor: *Meridian Sales Flow* (incremental; RFM rescored) | 02:00 daily | 1 | — |
| 3 | Linked task: extract refresh *Meridian Sales (Certified)* (incremental) | on success of 2 (≈ 02:30) | 2 | Dashboards show yesterday by 03:00 |
| 4 | Extract refresh *Meridian Web Sessions* (full, aggregated) | 02:30 daily | `build_hyper.py` run at 02:15 | Overview sessions KPI by 03:00 |
| 5 | Full refresh of *Meridian Sales (Certified)* (safety net for edited history) | 1st Sunday 04:00 | 3 | — |
| 6 | Pulse recompute | after 3 (Pulse follows the source refresh) | 3 | Dana's digest at 07:00 reflects yesterday |
| 7 | `refresh_export_tag.py --export-pdf` | Monday 06:30 | 3 | Board portal PDF before the 08:00 meeting |
| 8 | `refresh_export_tag.py --tag-stale` | 1st of month 05:00 | Admin Insights refresh | Lifecycle policy acts within a week |
| 9 | TabPy model retrain (`train_churn.py`) and redeploy | Quarterly, manual, Dev first | — | Score definition changes announced in the digest |

Failure handling: Conductor and extract failures email the owner (site setting *Send email when a flow or refresh fails*) and the `#meridian-data` channel via the mail-to-channel address; the Jobs page is the first check in the runbook. The script exits non-zero so the scheduler (cron, Task Scheduler or a CI runner) raises an alert.

### 5.2 `refresh_export_tag.py` (reference)

```python
"""refresh_export_tag.py — refresh the certified source, export the Executive
view to a dated PDF, tag stale workbooks. Secrets from TABLEAU_PAT_NAME /
TABLEAU_PAT_SECRET only. --dry-run prints the plan and exits 0."""
import argparse, datetime as dt, os, sys

def build_plan(a):
    today = dt.date.today().isoformat()
    plan = [f"sign in to {a.server} site {a.site} with PAT ${{TABLEAU_PAT_NAME}}"]
    if a.refresh:
        plan += [f"GET  datasources?filter=name:eq:{a.datasource}",
                 "POST datasources/<id>/refresh", "wait_for_job(<job>) ; exit 1 on failure"]
    if a.export_pdf:
        plan += [f"GET  views?filter=name:eq:{a.view}",
                 f"GET  views/<id>/pdf (A4 landscape) -> Executive_{today}.pdf"]
    if a.tag_stale:
        plan += [f"GET  workbooks (all) ; keep updatedAt < today-{a.days}d",
                 "PUT  workbooks/<id>/tags ['stale'] for each (never delete)"]
    plan += ["sign out"]
    return plan

def run(a, plan):
    import tableauserverclient as TSC
    name, secret = os.environ.get("TABLEAU_PAT_NAME"), os.environ.get("TABLEAU_PAT_SECRET")
    if not (name and secret):
        sys.exit("set TABLEAU_PAT_NAME and TABLEAU_PAT_SECRET")
    server = TSC.Server(a.server, use_server_version=True)
    with server.auth.sign_in(TSC.PersonalAccessTokenAuth(name, secret, site_id=a.site)):
        if a.refresh:
            ds = next(d for d in TSC.Pager(server.datasources) if d.name == a.datasource)
            job = server.datasources.refresh(ds)
            server.jobs.wait_for_job(job)          # raises on failure -> exit code 1
            print("refresh ok", job.id)
        if a.export_pdf:
            view = next(v for v in TSC.Pager(server.views) if v.name == a.view)
            opts = TSC.PDFRequestOptions(page_type=TSC.PDFRequestOptions.PageType.A4,
                                         orientation=TSC.PDFRequestOptions.Orientation.Landscape)
            server.views.populate_pdf(view, opts)
            out = f"Executive_{dt.date.today().isoformat()}.pdf"
            open(out, "wb").write(view.pdf); print("wrote", out)
        if a.tag_stale:
            cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days)
            for wb in TSC.Pager(server.workbooks):
                if wb.updated_at < cutoff and "stale" not in wb.tags:
                    wb.tags.add("stale"); server.workbooks.update(wb); print("tagged", wb.name)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--server", required=True); p.add_argument("--site", required=True)
    p.add_argument("--datasource", default="Meridian Sales (Certified)")
    p.add_argument("--view", default="Overview"); p.add_argument("--days", type=int, default=90)
    for f in ("refresh", "export-pdf", "tag-stale", "dry-run"):
        p.add_argument("--" + f, action="store_true")
    a = p.parse_args()
    plan = build_plan(a); print("\n".join(plan))
    if a.dry_run: sys.exit(0)
    run(a, plan)
```

Notes for graders: `updated_at` is the workbook's last modification, which is what the REST API exposes; "last viewed" needs Admin Insights (*TS Events*) or the Metadata API, and a student who joins the Admin Insights extract to decide staleness is Exemplary. `wait_for_job` raises `JobFailedException` on failure, which gives the non-zero exit. On the M07 sample site, 12 of 40 items are stale at 90 days as of 2026-11-19 (computed over `sample_site_content.csv`: `LastViewed < 2026-08-21`); a real run against the student's Dev project will tag however many of their own workbooks qualify, usually the Module 3–8 lab workbooks.

## Part 6: Cost and licensing sketch

The grade is for the method, not the figure: who needs which seat, which add-ons, a dated source for the prices, and the total. The prices below are **illustrative placeholders** chosen to be in the range of published list prices in recent years; the student must replace them with prices read from the vendor's pricing page on the day they write, and cite the date. Do not accept an undated table.

| Role | People | Seat | Why |
|---|---|---|---|
| Analytics team (build sources, flows, templates) | 3 | Creator | Desktop, Prep Builder, publish and certify |
| IT / Data Platform (admin, virtual connection, Conductor) | 2 | Creator (site admin) | Virtual connections need a Creator; site administration |
| Executives (Dana, Marcus, Priya, Tomás, Lena) | 5 | Explorer | Pulse, custom views, web edit of personal copies |
| Regional managers | 5 | Explorer (can publish) or Viewer | Explorer if they maintain their own regional views |
| Store managers | 39 | Viewer | Consume, subscribe, follow metrics |
| Board portal service account | 1 | Viewer | Embedded views only |
| **Total users** | **55** | | |

| Line | Illustrative unit price | Qty | Illustrative yearly |
|---|---|---|---|
| Creator | $75 / user / month | 5 | $4,500 |
| Explorer | $42 / user / month | 10 | $5,040 |
| Viewer | $15 / user / month | 40 | $7,200 |
| Data Management (virtual connections, data policies, Conductor, Catalog) | per-user add-on, e.g. $5.50 / user / month | 55 | $3,630 |
| Advanced Management (optional: CMT, activity log, RMT) | per-deployment add-on; quote | 0 | — |
| Bridge | included with Cloud | — | $0 |
| TabPy | open source; one small VM | 1 | ≈ $600 hosting |
| **Illustrative total** | | | **≈ $21,000 / year** |

What a strong document adds: the marginal cost of decision 1 (Data Management is the price of enforcing the rule once; without it the fallback costs analyst time per source instead), the saving from Viewer seats for the 39 store managers who only follow metrics, and the note that Tableau+ bundles may change the arithmetic. Students who built the Module 9 memo already have the Power BI comparison; one line comparing totals is enough here.

## Part 7: Pulse metrics and the churn view

### 7.1 Pulse spec (`pulse/pulse-spec.md`)

All computed values below are October 2026 unless stated (computed: pandas over `sales_all.csv` and `returns.csv` filtered to OrderDate / ReturnDate in 2026-10; targets from `targets_monthly.csv` Year 2026 Month 10).

| Metric | Definition | Time | Adjustable filters | Goal and source | Oct 2026 | Comparison |
|---|---|---|---|---|---|---|
| Revenue | SUM(Line Total) | Order Date, monthly | Region, Category | Monthly target from targets: Oct 2026 $823,556 | **$786,398.48** = 95.49% of goal | Oct 2025 $679,695.64, **+15.70%** (REF) |
| Margin % | (SUM Line Total − SUM Line Cost) ÷ SUM Line Total | Order Date, monthly | Region, Category | 46.0% floor (all-years 46.02%, REF) | **45.61%** | Sep 2026 46.15% |
| Orders | COUNTD(Order ID) | Order Date, monthly | Region, Channel | none | **2,094** | Oct 2025 1,819 (+15.1%) |
| Online Share % | SUM(IF Channel = "Online" THEN Line Total END) ÷ SUM(Line Total) (the WEB store) | Order Date, monthly | Category | 50% (Priya) | **48.38%** (REF) | Sep 2026 52.22% (REF) |
| Return Rate | COUNT(Return ID) ÷ COUNT(Order Line ID) | Return Date, monthly (returns dated when they happen; Module 6's lab chose Order Date, 3.09% for October: both bases in the spec) | Region, Category | ≤ 8.0% (2025 was 7.51%, REF) | **9.31%** (298 ÷ 3,201) | Sep 2026 7.81% (293 ÷ 3,750) |

September 2026 for context: revenue $1,152,825.72 against a target of $1,236,548 (93.23%, REF). October's return rate is high because the denominator is October's order lines (3,201, the smallest month of 2026) while returns of September purchases arrive in October; a strong spec says so. Digest: Dana follows all five, weekly on Monday 07:00, with Revenue and Return rate also daily; the regional managers follow Revenue and Return rate with the Region filter set. Validation table: each October value checked against the *Metrics* sheet in the workbook.

Pulse writes the digest text itself and it varies by release; graders check the five definitions, the goals, the followers and the validation table, not the prose.

### 7.2 The churn view

Scores come from the Module 8 logistic regression on recency, frequency and monetary (`churn_model.json`: trained as of 2026-04-30, label = no order in the following six months). Either the TabPy route from Module 8, `SCRIPT_REAL("return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']", AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))` with Compute Using Customer ID (the three FIXED LODs anchored to the As Of Date parameter), or the pre-scored `churn_scores_2026-10-31.csv` (22,726 rows) related on Customer ID.

Expected (computed over the M08 snippet):

| Statistic | Value |
|---|---|
| Customers scored | 22,726 |
| Mean risk | 0.5222 (median 0.5202) |
| Range | 0.4851 – 0.5756 |
| Top decile threshold (P90) | **0.5373** → 2,281 customers |
| Top decile with Monetary ≥ $5,000 (Priya's list) | **35** |
| Top-decile profile | mean recency 952 days, mean frequency 2.49 orders |
| Highest scores | C021602 0.5756 (recency 1,756 d, 1 order) · C023235 0.5756 · C019067 0.5753 |
| Mean risk by Segment / Loyalty Tier | 0.5220–0.5229 everywhere: the score does not separate segments |
| Model hold-out | accuracy 0.505, **AUC 0.4992** (`churn_model.json`) |

What the caveat zone should say, in the student's words: on Meridian's synthetic data the model is barely better than a coin toss (AUC ≈ 0.50); the score is almost entirely driven by recency (coefficient 0.0356 per standardised unit vs −0.0232 for frequency and 0.0072 for monetary), so the top decile is simply the customers who have not bought for about two and a half years. It is at most a **recency ranking** for Priya's re-engagement list (Module 8 showed the top-50 list is the biggest spenders with a coin flip attached) and useless as a **probability**; "0.52 risk" must not be read as "52% likely to churn", and the Module 8 Risk Band labels are not action tiers. A student who recommends retraining with more features, or replacing the model with a plain recency rule and saying so, is Exemplary in D2. Tolerance: with live TabPy and the as-of date moved to 2026-11-18 by the incremental load, recency shifts by 18 days for everyone and the threshold moves slightly; counts within ±2% are fine. Scores from the deployed function must be identical to the CSV for the same inputs (same JSON coefficients).

## Part 8: The runbook (`handover/runbook.md`)

One page. The reference version:

**1. Refresh failed.** *Symptom:* failure email; Overview as-of date not yesterday; Pulse digest unchanged. *First check:* **Jobs** page (site menu → Jobs), filter *Failed*, last 24 h. *Diagnose:* if the Conductor flow failed, open the job → error: input file missing or renamed (check `sales_monthly/` for a new file that does not match `sales_*.csv`), schema drift (a column renamed in the new file: open the flow in Prep Builder, *Input* step shows the new field in red), TabPy unreachable (script step error: ping the TabPy host, restart the service). If the linked extract refresh failed after a successful flow: credentials embedded in the source expired (**Data source → Connections → Edit connection**), or the Bridge client is offline (**Settings → Bridge**). *Fix:* correct and **Run now** on the flow (the linked task follows); for Bridge, restart the client on its machine. *Tell:* Sam's channel; Dana only if the Monday PDF is affected. *Prevent:* file-name validation step in the flow; PAT and connection credential expiry dates in the risk register with 30-day reminders.

**2. Wrong number on a dashboard.** *Symptom:* Lena says a tile is wrong. *First check:* **Catalog → the certified source → Lineage**: which workbook, sheet and field. Then the *00 Totals* sheet against REFERENCE_NUMBERS. *Diagnose:* totals right but tile wrong → the workbook (a filter, a calc, a scaffold join: check the grand total on the sheet); totals wrong → the source (duplicate load: distinct months on the Jobs page, a month file loaded twice shows as revenue above $50.6M by a whole month; a fact joined not related shows as inflation on one measure only) → the flow (open the last run's row counts) → the file. *Fix:* for a duplicate load, run the monthly **full refresh** (schedule 5) now; for a calc, fix in Dev, repoint, release. *Tell:* set a **data quality warning** on the source while fixing; tell the owners lineage lists. *Prevent:* the *00 Totals* check in the certification checklist on every republish.

**3. A user cannot see their data.** *Symptom:* a regional manager sees nothing, or everything, or someone else's region. *First check:* **Filter as User** in Desktop (signed in) with that user's email. *Diagnose:* nothing → no entitlement row, or the email on the site differs from the entitlement table (case, domain), or the user is not in the group the permission template requires (**Users → the user → Groups**); everything → an *All* row by mistake or the policy not applied to that table; another region → wrong row. For the embedded portal: the `sub` claim user has no entitlement row. *Fix:* correct `security_region_access.csv`, rerun the flow (the policy table reloads) or refresh the source; for a permission problem, add the user to the group, never grant to the user directly. *Tell:* the user and their manager; the governance log. *Prevent:* entitlement table owned by HR with a monthly reconciliation to `employees.csv`; the seven-row test matrix on every change.

**4. A slow dashboard.** *Symptom:* Overview takes more than 5 s. *First check:* **Help → Settings and Performance → Start Performance Recording** in Desktop, load the dashboard, stop; read the longest bar. *Diagnose:* long *Executing Query* → source is live when it should be an extract, or a filter uses "Only relevant values" on a high-cardinality field, or the analyst zone's detail table renders for everyone (check the visibility calc); long *Computing Layout* → too many marks (sheet over 5,000 marks) or the scaffold shows every store × product × month; many small queries → one sheet per KPI with separate filters, use the KPI tile sheet with Measure Names instead. On Cloud, **Admin Insights → Performance of Views** shows whether it is one user or everyone. *Fix:* extract, remove relevant-values filters, hide the analyst zone for non-analysts, aggregate the scaffold to the view's grain, run **Workbook Optimizer** before republishing. *Tell:* the owner in the lineage list. *Prevent:* the performance budget in `standards.md` (under 5 s, no sheet over 5,000 marks, ≤ 3 quick filters) checked at certification.

## Part 9: The 30-minute grading walkthrough

Open `architecture.md` first; everything else is checked against it.

| Min | Do | Criteria |
|---|---|---|
| 0–5 | Read `architecture.md`: options table (≥ 3 decisions with trade-offs), Mermaid renders with owners, data-flow counts (169,502 / 22,726 / 11,858), security model names the unprotected items, schedule table, dated cost, ≥ 6 risks | A1–A4 |
| 5–8 | `grep -ri -E "secret|token|password|eyJ" Meridian-L3-Capstone/` and read hits: environment variable names are fine; values are not. Open the scripts' headers | F4 (and the E zeros) |
| 8–11 | `incremental-proof.md`: 169,502 → 169,542 and $50,613,219.96 → $50,626,243.10 (or the M01 pair), second run +0; `schedule.md` linked task. Open the flow if submitted: parameters, incremental flag, script step function name | B1, B2 |
| 11–14 | On the site: Prod project, certified badge and note, description, comments, extract type incremental; open the workbook's *00 Totals*: six values; quality warning; Web Sessions source totals | B3 |
| 14–17 | `rls-test-matrix.md` seven rows; spot-check two in the browser or Filter as User (Kari $4,652,022.13; Dana $50,613,219.96) | B4 |
| 17–21 | Workbook: tabs switch; `Preview Role` hides the analyst zone; empty state; KPI +13.18%; Products: Portland Camping Apr 2026 = 0 and grand total unchanged; SKU code counts; Stores: 134,219 and 69 pairs; Months Back 12 → +13.21%; Churn: 2,281 / 35 and the caveat with AUC 0.4992; `accessibility.md` has measurements and one change | C1–C4, D2 |
| 21–23 | `pulse-spec.md`: five definitions, goals with sources, Oct 2026 values (95.49%; 9.31%), followers, validation; open one metric on the site if available | D1 |
| 23–27 | `python3 scripts/refresh_export_tag.py --server … --site … --refresh --export-pdf --tag-stale --dry-run` prints the plan and exits 0; read `run.txt` (job id, PDF name, tagged list); open `index.html` source: `<tableau-viz>`, filter, listener; `embed/README.md` claims block; `lineage_result.json` has downstream workbooks and the Line Total upstream column | E1–E4 |
| 27–29 | Governance pack: checklist applied to the student's source with evidence; permission table; lifecycle thresholds with the four sample numbers (12 / 10 / 3 / 6 of 40); migration rollback step | F1–F3 |
| 29–30 | `runbook.md`: four incidents, each with an exact first check; `presentation.pdf` ≤ 8 slides (G1 is scored live) | G2 |

### Common grading judgement calls

- **Data source filter instead of a data policy**, documented in the options table with the Data Management cost as the reason: full marks on B4 and A1. Undocumented: one level lower on B4.
- **Two November files loaded** (169,562 lines): accept if the arithmetic is shown and the quality warning says so.
- **RFM counts off by a few dozen** in Loyal / Needs Attention with a different tie rule: accept with the explanation; off by thousands means the aggregate used COUNT of lines, not COUNTD of orders.
- **Churn scores identical to four decimals for everyone**: the SCRIPT_REAL calc was addressed on Table instead of Customer ID; Developing on D2.
- **Pulse return rate as refunds ÷ revenue**: Developing on D1; it is a legitimate metric but not the one Lena defined.
- **Presentation at 16 minutes**: Proficient, not Developing; the cap applies from 17.
- **Pairs**: both names on the document; the panel asks each partner at least one question; one score for both unless the panel notes a clear imbalance.
