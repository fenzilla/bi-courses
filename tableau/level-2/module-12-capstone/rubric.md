# Capstone rubric: Meridian Executive Analytics (100 points)

**Course:** Tableau · Level 2 · Module 12 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 30% of the Level 2 grade (quizzes 20%, labs 40%, practice exam 10%)

Seven areas, 26 criteria. Every criterion has four performance levels with the points for each level inside the cell. Reference values come from `shared-data/REFERENCE_NUMBERS.md` and section 2 of `project-brief.md`; the grading walkthrough in `solution-walkthrough.md` shows how to check each line in about 20 minutes.

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, and shows judgement beyond the minimum |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, inconsistent, or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

Tableau Cloud and Tableau Public submissions are graded identically except where a Public limitation is noted (RLS testing, subscriptions, alerts), where the documented plan earns the same points.

---

## A. Data model (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. Multi-fact relationships** (5) | 5: One *Meridian Sales* source; Sales, Returns, Targets, Inventory and Employees related through Products, Stores, Customers, Dates and a Category bridge; Returns is a second base table related to the four dimensions, not to Sales; no fact joined to a fact; the student can say why Targets cannot be split by Subcategory | 4: Same model; one performance option left at default (e.g. a Returns relationship left at Many to Many) | 2: One fact missing or one fact joined into Sales so a measure inflates (SUM(Target Revenue) ≠ $57,267,737 or COUNT(Return ID) ≠ 12,937) | 0: Flat join of everything, or Level 2 tables absent |
| **A2. Totals verified on one sheet** (3) | 3: One text sheet shows SUM(Line Total) $50,613,219.96 · COUNT(Return ID) 12,937 · SUM(Refund Amount) $2,828,135.51 · SUM(Target Revenue) $57,267,737 · COUNT(Employee ID) 255 simultaneously | 2: Four of five match | 1: Totals match only with a stray filter removed | 0: Revenue or returns inflated |
| **A3. Grain handled correctly** (4) | 4: Attainment is SUM ÷ SUM at every grain shown (2025 = 93.93%; Online 2025 = 96.54%); Inventory never summed across snapshots (latest snapshot = 134,219 units); the two "wrong" numbers (naive inventory SUM 9,892,629; average of store attainment %) are explained in the data source document | 3: Both correct; explanation missing | 2: One of the two grain traps present (e.g. AVG of a row-level attainment ratio) | 0: Both traps present |
| **A4. Field hygiene and extract** (3) | 3: Extract in use; unused fields hidden (Hide All Unused Fields after build); fields renamed with spaces; keys hidden; default number formats and Category/Region default colours set; folders *LOD*, *Table calcs*, *Parameters*, *Security* | 2: Extract and renames; folders or defaults incomplete | 1: Live connection to CSVs, or raw field names visible | 0: No hygiene |

## B. Level of Detail expressions (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Count, home and use** (3) | 3: ≥ 10 LODs in the *LOD* folder, every one used on a dashboard or in the story | 2: 8–9, all used | 1: 8+, two or more unused or outside the folder | 0: Fewer than 6 |
| **B2. Customer LODs** (6) | 6: First Order Date, Cohort Year, Customer Status, Repeat Purchase Rate, Customer Lifetime Revenue all correct: Cohort 2025 = 1,892; 2025 New $1,448,347.65; repeat 92.2%; $2k–5k band 9,510 customers; denominators use COUNTD, not AVG of a FIXED | 5: All present, one value off (e.g. repeat rate uses COUNT not COUNTD) | 3: Two wrong values, or AVG([Lines per Order]) = 1.98 presented as basket size | 0: Fewer than two customer LODs |
| **B3. Order and basket LODs** (3) | 3: Order Value with band or bins (12,367 orders > $1,000; 39.1% of revenue) and Lines per Order (1.56) / Units per Order (1.93), each shown on *Customers* | 2: Both present, one not on a dashboard | 1: One present | 0: Neither |
| **B4. Nested LOD** (3) | 3: Top Product per Subcategory via nested FIXED, flag field used to label or filter 35 winners; Kayaks → Expedition Kayak 960 $662,568.73 | 2: Correct nesting; result shown as a table only | 1: Attempted with a table calc (RANK) instead and labelled as LOD | 0: Absent |
| **B5. Cross-fact LOD** (3) | 3: Returns per Customer across the Returns relationship; Ever Returned share 41.7% (9,483 of 22,726) with ZN or NULL handling explained; a second cross-fact LOD (Return Rate by Category or Latest Snapshot) | 2: Returns per Customer correct | 1: Counts customers from the Customers table (39.5%) without saying so | 0: Absent |
| **B6. LOD judgement** (2) | 2: Every LOD is FIXED/INCLUDE/EXCLUDE for a stated reason; at least one case where the student chose an LOD over a table calc (or vice versa) and says why; no LOD where a plain aggregate would do | 2: Same | 1: One LOD that is a renamed SUM, or an EXCLUDE used where FIXED was needed and the filter breaks it | 0: LODs sprinkled without purpose |

## C. Table calculations and advanced charts (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Six table calcs, deliberate Compute Using** (6) | 6: Rolling 12M (Oct 2026 $13,068,366.99, warm-up hidden with INDEX() > 11); YoY LOOKUP(-12) (Jan 2025 20.03%); RANK_DENSE partitioned by Year; Pareto nested with both pieces addressed by Product (172 at 80%); 3M moving average (Oct 2026 $1,138,876.64) with Show Missing Values; Running Max with 13 record flags; each pill's Compute Using named on request | 5: All six present; one default Compute Using left where it happens to be right | 3: Six present, one or two wrong (e.g. Pareto inner TOTAL on Table (across), curve ends at 14%) | 0: Fewer than four |
| **C2. Table calcs survive filters** (2) | 2: Year/Region filters applied; percentages still sum to 100%, ranks re-partition, the Rolling 12M does not shift when a month has no data (Show Missing Values on) | 2: Same | 1: One breaks under the grader's filter and the student can explain | 0: Breaks and cannot explain |
| **C3. Six advanced charts built correctly** (8) | 8: Bump (lines + circles, rank axis reversed, Apparel 4→6 and Hiking 6→4 in 2026 visible), waterfall (Gantt + running sum, negative months coloured, Dec 2024 $1,341,078.74 → Dec 2025 $1,526,538.22), Pareto (bars + cumulative line, 80% reference line), bullet (store bar vs target reference line with 60/80% distribution bands, Portland ME 54.17% stands out), calendar (weekday × week, 365 cells, 7 Dec 2025 $91,067.30 darkest), KPI tiles with ▲▼ from UNICHAR coloured by sign | 6: All six; one has a construction flaw (e.g. waterfall bars not sized by the change) | 4: Four or five correct | 0: Fewer than three |
| **C4. Chart fit and 2026 flagged** (2) | 2: Every chart answers the stated question; 2026 marked partial (Jan–Oct) wherever years are compared; forecast months visually distinct from actuals | 2: Same | 1: One chart type mismatch or 2026 unflagged | 0: Several |
| **C5. Map with layers** (2) | 2: ≥ 2 marks layers (filled States + store points); CA $3,095,628.83 darkest; store points sized by revenue and coloured by attainment with a diverging palette centred at 100% (or 93.9%); Online noted in a caption | 2: Same | 1: Single layer, or online revenue silently dropped | 0: No map |

## D. Interactivity and design (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Set action and proportional brushing** (4) | 4: Map/bar → *Selected Regions* set (Add/Remove values, keep set on deselect or clear to all); category bar shows IN-set share over full bar: West + Mountain = $13,875,787.39, Water Sports 39.0% within | 3: Works; clearing the selection empties the set instead of showing all | 2: Set action filters instead of brushing | 0: None |
| **D2. Parameter action and dynamic zone visibility** (4) | 4: KPI tile click sets *Trend Measure* and the trend sheet switches (Revenue/Margin %/Orders/Online share); a toggle parameter or Boolean shows/hides containers on *Products & returns* (bar vs table) with nothing overlapping | 3: Both present; one needs a second click or leaves a blank zone | 2: One of the two | 0: Neither |
| **D3. Five dashboards, story, actions named** (3) | 3: Five dashboards named and ordered as the brief; story with 6 captions stating findings; every action named; feeders hidden | 2: One name or order differs, or 5 story points | 1: Three or four dashboards | 0: Fewer |
| **D4. Design system** (4) | 4: Meridian palette and one font; one format per number kind (`$#,##0.0,,"M"`, 1-dp percentages, separators); every sheet titled; tooltips in sentences; colour never the only encoding; fixed 1400 × 900 with containers; ≤ 3 quick filters per dashboard; nothing a leadership team would not use | 3: One lapse (a default-blue sheet, a `0.9393` attainment) | 2: Mixed palettes or raw tooltips in two places | 0: Defaults everywhere |

## E. Analytics (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Forecast** (4) | 4: Monthly revenue, 6 months (Nov 2026–Apr 2027), exponential smoothing with seasonality (**Describe Forecast** names a seasonal model, 12-month season), prediction bands shown, forecast months visually distinct; Dec 2026 point forecast in the $1.5M–$1.9M range (naive seasonal reference $1.71M); the memo states the 6-month total (reference ≈ $5.7M) with its uncertainty | 3: Correct forecast, bands hidden or no uncertainty sentence | 2: Forecast on a yearly axis, or trend-only model with no seasonality on seasonal data | 0: None |
| **E2. Cluster** (3) | 3: k = 3 on physical stores with SUM(Line Total), AOV (Line Total ÷ COUNTD(Order ID)) and SUM(Quantity); **Describe Clusters** read; saved as group *Store Cluster*; the three 2024–25 openings fall in one cluster (mean revenue ≈ $358K); used on *Inventory* | 2: Cluster saved and used; variables include a row-level field or WEB left in (WEB dominates) | 1: Cluster shown but not saved as a group or not on a dashboard | 0: None |
| **E3. Analytics judgement** (3) | 3: Reference lines/bands used where they help (80% Pareto, 100% attainment, distribution bands on the bullet); memo and story describe the forecast as a model with an interval, not a plan; cluster labelled by what it means (new stores, outlets, standard) not "Cluster 1/2/3" | 2: Same minus one label | 1: Forecast quoted as a certain number | 0: Analytics decorate rather than inform |

## F. Security and performance (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. RLS via entitlement table** (5) | 5: Data source filter `RLS Filter` = `[Email] = USERNAME() AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")` on the Stores cross join from Module 11; tested with Filter as User for all 7 rows; the five regional totals and the two $50,613,219.96 totals match the walkthrough matrix; Targets and Inventory also restricted (Catherine King sees 2025 target $2,120,542); the student can say why a worksheet filter would not be secure | 4: Correct and tested; "All" rows handled by two filters instead of one | 2: Filter present, not tested, or Dana sees only one region ("All" not handled) | 0: No RLS, or RLS as a hidden quick filter |
| **F2. Workbook Optimizer and Performance Recorder** (3) | 3: Optimizer screenshot or note: zero *Take action*; each *Needs review* justified in one line; Performance Recorder before/after on *Executive* with the slowest query named and what fixed it; dashboards fixed size; extract | 2: Optimizer clean; no recorder note | 1: One *Take action* item unresolved (e.g. unused fields not hidden, a 170k-mark sheet) | 0: Not run |
| **F3. Performance budget met** (2) | 2: No sheet > 5,000 marks; ≤ 3 quick filters per dashboard; no "Only relevant values" on high-cardinality filters; string LODs avoided; calendar heat map 365 marks; *Executive* opens in under 5 s on Cloud (or the recorder shows < 5 s locally) | 2: Same | 1: One item over budget with a reason | 0: Several |

## G. Publishing, memo and documentation (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **G1. Published with subscription and alert** (3) | 3: Cloud project correct, sheets as tabs, extract embedded; weekly Monday subscription to Dana with *Executive*; a data-driven alert on a continuous axis (attainment < 90% or monthly revenue < $600K) with a sensible frequency; RLS works in the browser | 2: Published; one of subscription/alert missing | 1: `publishing-plan.md` complete and accurate (Public route) or published but RLS fails in browser | 0: Not published and no plan |
| **G2. Findings memo** (4) | 4: Six numbered insights, one per dashboard plus forecast/cohorts, each with a correct figure, phrased as findings, addressed to Dana cc Marcus/Lena/Priya; caveats on 2026 partial year, forecast uncertainty and synthetic data; one page | 3: Six insights, one phrased as a description | 2: Five insights, or one number unsupported | 0: No numbers |
| **G3. Data source documentation** (2) | 2: One page: tables and grains, relationships and keys, Category bridge, hidden fields, RLS filter and test method, extract/refresh, LOD and table-calc folders one line each, two known limitations | 2: Same | 1: Missing RLS or grain limitations | 0: Absent |
| **G4. Packaged workbook** (1) | 1: `Meridian-L2-Capstone.twbx` opens with no prompt; extract inside; file name exact | 1: Same | 0: `.twb` or prompts for CSVs | 0: Does not open |

---

## Score sheet

| Area | Criteria | Points available | Awarded |
|---|---|---|---|
| A. Data model | A1–A4 | 15 | |
| B. LOD expressions | B1–B6 | 20 | |
| C. Table calcs & advanced charts | C1–C5 | 20 | |
| D. Interactivity & design | D1–D4 | 15 | |
| E. Analytics | E1–E3 | 10 | |
| F. Security & performance | F1–F3 | 10 | |
| G. Publishing, memo & documentation | G1–G4 | 10 | |
| **Total** | | **100** | |

Grade bands: 85–100 distinction · 70–84 pass · 55–69 resubmit (one resubmission within two weeks) · below 55 repeat the capstone after reviewing Modules 3–7 and 11.

Not scored but required in a cohort: the eight-minute presentation and the peer review (deck slide "Presenting the workbook in eight minutes").

---

## Self-check version (fill in before you submit; save as `Self-check.md`)

Tick the level you believe you have reached and give one line of evidence a grader can verify in under a minute.

```markdown
# Self-check: Meridian-L2-Capstone.twbx — <your name>, <date>

| # | Criterion | My level (E/P/D/M) | Evidence |
|---|---|---|---|
| A1 | Multi-fact relationships | | e.g. "Returns a second base table on Products/Stores/Customers/Dates; Targets via Category bridge" |
| A2 | Totals verified on one sheet | | e.g. "$50,613,219.96 · 12,937 · $2,828,135.51 · $57,267,737 · 255" |
| A3 | Grain handled correctly | | e.g. "Attainment 2025 93.93%; latest snapshot 134,219" |
| A4 | Field hygiene and extract | | |
| B1 | Count, home and use | | e.g. "10 LODs in folder, all on dashboards" |
| B2 | Customer LODs | | e.g. "Cohort 2025 = 1,892; repeat 92.2%" |
| B3 | Order and basket LODs | | e.g. "12,367 orders > $1,000; 1.56 lines" |
| B4 | Nested LOD | | e.g. "Kayaks → Expedition Kayak 960" |
| B5 | Cross-fact LOD | | e.g. "9,483 ever returned = 41.7%" |
| B6 | LOD judgement | | |
| C1 | Six table calcs | | e.g. "Rolling 12M Oct 2026 $13,068,366.99; Pareto 172" |
| C2 | Table calcs survive filters | | |
| C3 | Six advanced charts | | list them |
| C4 | Chart fit and 2026 flagged | | |
| C5 | Map with layers | | e.g. "States + store points; CA darkest" |
| D1 | Set action and proportional brushing | | e.g. "West+Mountain $13,875,787.39" |
| D2 | Parameter action and dynamic zone visibility | | |
| D3 | Five dashboards, story, actions named | | |
| D4 | Design system | | |
| E1 | Forecast | | e.g. "Seasonal model, 12-month; Dec 2026 ≈ $1.7M ± band" |
| E2 | Cluster | | e.g. "Store Cluster group; new stores in cluster 3" |
| E3 | Analytics judgement | | |
| F1 | RLS via entitlement table | | e.g. "Filter as User kari.anderson → $4,652,022.13" |
| F2 | Workbook Optimizer and Performance Recorder | | e.g. "0 Take action; Executive 11.2 s → 3.1 s" |
| F3 | Performance budget met | | |
| G1 | Published with subscription and alert | | URL: |
| G2 | Findings memo | | |
| G3 | Data source documentation | | |
| G4 | Packaged workbook | | |

Predicted score: ___ / 100
Three things I would fix with one more hour:
1.
2.
3.
```

A self-check within 10 points of the graded score, in either direction, shows you can evaluate your own work; instructors may note it in feedback.
