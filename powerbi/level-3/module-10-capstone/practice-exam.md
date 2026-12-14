# Practice exam: enterprise Power BI and Fabric scenarios

**Course:** Power BI · Level 3 · Module 10 (capstone)
**Format:** 20 scenario questions in the style of DP-600 (Fabric Analytics Engineer) and PL-300 (Power BI Data Analyst); 45 minutes; closed book
**Scoring:** 1 point each; 14+ is passing, 17+ means you are ready to book the exam. Every question uses the Meridian platform you built in the capstone.

Each question names the certification objective it maps to. Answer all 20 before reading the key.

---

## Questions

**1.** Meridian's certified model holds the Sales star in Import and `WebSessions` in DirectQuery. Priya's "Sessions by month" visual takes six seconds. Which change makes it fast without losing session-level drill-down? *(DP-600: design and build semantic models; PL-300: optimize model performance)*

- A. Switch `WebSessions` to Import
- B. Add an Import table grouped by SessionDate, Device and Channel and register it with Manage aggregations
- C. Set `WebSessions` to Dual
- D. Replace the line chart with a table

**2.** You add the aggregation table from question 1, but DAX Studio shows every query still going to the SQL endpoint. `Dates` is in Import mode. What is the most likely cause? *(DP-600: optimize enterprise-scale semantic models)*

- A. The aggregation table must be in DirectQuery mode
- B. The relationship between `WebSessions` and `Dates` is limited because `Dates` is not Dual
- C. Aggregations only work with calculated tables
- D. The measure uses `COUNTROWS` instead of `SUM`

**3.** Sam asks why the Direct Lake experiment model was fast on Monday and slow on Tuesday morning after the nightly gold rebuild. What explains it? *(DP-600: Direct Lake)*

- A. Direct Lake models re-import all data after every Delta write
- B. After a reframe, the first query on each column pays the cost of loading it from OneLake into memory (cold cache)
- C. Direct Lake falls back to Import on Tuesdays
- D. The lakehouse SQL endpoint was throttled

**4.** Your Direct Lake model on an F2 capacity suddenly returns results in seconds instead of milliseconds for every visual, with no error. Which setting lets you see the problem immediately instead of silently living with it? *(DP-600: Direct Lake fallback)*

- A. Set *Direct Lake behavior* to **Direct Lake only**, so queries fail instead of falling back to DirectQuery
- B. Turn on *Large semantic model storage format*
- C. Enable *Automatic page refresh*
- D. Set the model to Import

**5.** Sales uses incremental refresh with archive 5 years and refresh 1 month. A developer adds a Power Query step that changes `OrderDate` to text and back before the `RangeStart`/`RangeEnd` filter. The next refresh takes 40 minutes instead of 2. Why? *(PL-300: configure incremental refresh; DP-600: optimize refresh)*

- A. The refresh period is now 5 years
- B. The filter no longer folds to the source, so every partition pulls the whole table and filters locally
- C. Text dates create more partitions
- D. Incremental refresh requires `OrderDate` to be the primary key

**6.** The policy has *Detect data changes* on `ShipDate`. WEB orders ship up to seven days after the order date. A refresh on 3 November with a 1-month window processes which partition(s)? *(PL-300: incremental refresh)*

- A. Only 2026Q411; late-October shipments that changed in the 2026Q410 partition are not picked up
- B. All partitions, because detect data changes forces a full refresh
- C. 2026Q410 and 2026Q411, because ShipDate spans both
- D. Nothing, because there is no November data

**7.** Over the XMLA endpoint you list partitions on Sales in November 2026 and see yearly partitions 2021–2025, quarterly 2026Q1–Q3, and monthly 2026Q410 (October) and 2026Q411 (November). Which statement is true? *(DP-600: manage semantic models with XMLA)*

- A. Something is wrong; incremental refresh creates one partition per month only
- B. This is the expected pattern: whole years, then quarters of the current year, then months of the current quarter
- C. The 2021 partition means data exists for 2021
- D. The quarterly partitions are refreshed nightly

**8.** Which workspace role lets a user see all regions' data even though they are a member of the *Region Manager* RLS role? *(PL-300: implement row-level security; DP-600: secure semantic models)*

- A. Viewer
- B. App audience
- C. Member (and Contributor and Admin), because workspace write roles bypass RLS
- D. None; RLS always applies

**9.** You need regional managers to be unable to use `Customers[Email]` in any visual while executives can. Where do you configure this? *(DP-600: object-level security)*

- A. Power BI Desktop → Manage roles → filter `Customers[Email] = BLANK()`
- B. Tabular Editor → the column's Object Level Security property → *Region Manager* = None
- C. Hide the column in Report view
- D. A sensitivity label on the column

**10.** A regional manager opens the executive report and one table shows "This visual can't be displayed" with a message about a field. Other visuals work. What is the most likely cause? *(DP-600: OLS behaviour)*

- A. The RLS filter returned no rows
- B. The visual uses a column protected by OLS for that user's role
- C. The aggregation table is hidden
- D. The paginated report subscription failed

**11.** Lena needs the store P&L delivered monthly as a PDF to each store manager with only that manager's store. The report uses the certified model with RLS. What is the correct design? *(PL-300: paginated reports and subscriptions; DP-600: secure data)*

- A. Marcus creates one subscription for all managers; RLS filters each recipient automatically
- B. Each manager (or an automated process acting as them) subscribes with the Store parameter fixed; a subscription runs under the identity that created it
- C. Export the PDF nightly with a service principal and email it; service principals are subject to RLS
- D. Turn RLS off for paginated reports

**12.** The deployment pipeline has Dev → Test → Prod. The Test stage must read `gold` in the Test lakehouse instead of Dev's. Which feature do you use? *(PL-300 / DP-600: deployment pipelines)*

- A. A deployment rule on the Test stage for the data source (or parameter)
- B. A separate Git branch per stage
- C. Edit the connection manually in Test after each deployment
- D. Sensitivity labels

**13.** A developer publishes directly from Desktop to the Prod workspace, bypassing the pipeline. Which two controls would have prevented it? (Choose the best pair.) *(DP-600: lifecycle management)*

- A. Make Prod workspace membership pipeline-only (no human Members/Contributors) and require changes through Git + pipeline in the standards doc
- B. Rename the Prod workspace and hide it
- C. Turn off the XMLA endpoint and disable Publish to web
- D. Use PPU licences for Prod

**14.** Which Fabric item would you choose to land raw CSV extracts untouched, keep typed Delta tables, and expose a SQL endpoint for DirectQuery, all in one item? *(DP-600: choose Fabric items)*

- A. Warehouse
- B. Lakehouse
- C. KQL database
- D. Dataflow Gen1

**15.** Sam wants the bronze → silver cleaning of `products_export_raw.csv` (junk header rows, duplicates, `$` prefixes) done by a low-code tool that a BI developer can maintain, writing to the lakehouse. Which item fits best? *(DP-600: ingest and transform)*

- A. Dataflow Gen2 with a lakehouse destination
- B. A paginated report
- C. An Eventstream
- D. A deployment pipeline

**16.** You estimate capacity for Meridian: ~60 users, one Import model under 100 MB, a nightly pipeline, Copilot. Which statement about F SKUs is correct? *(DP-600: capacity planning)*

- A. Viewers need Pro licences on any F SKU
- B. Below F64, viewers need Pro licences; at F64 and above they do not, so F64 pays off only above a few hundred viewers
- C. Copilot requires F64 or above in all regions
- D. Incremental refresh requires F32 or above

**17.** The nightly enhanced refresh is called with `commitMode: transactional`. What does Meridian gain? *(DP-600: refresh with the REST API)*

- A. Faster refresh
- B. Users never see a half-refreshed model: either every partition commits or none does
- C. Automatic retry of the paginated subscription
- D. Row-level security during refresh

**18.** `refresh.ps1` is checked into Git with the service principal's client secret as a string literal. Rotating the secret is step one; what is step two? *(DP-600 / PL-300: security practices)*

- A. Nothing; the repository is private
- B. Move the secret to a Key Vault or repository secret, reference it by name, and purge the literal from Git history
- C. Base64-encode the secret in the script
- D. Move the script to a personal workspace

**19.** The scanner API (`workspaces/getInfo` → `scanStatus` → `scanResult`) returns four semantic models in personal workspaces, two of them named "Meridian Sales copy". Which governance action follows directly from this evidence? *(DP-600: administer Fabric; PL-300: governance)*

- A. Delete the users' accounts
- B. Record them in the inventory, apply the standards doc (no personal workspaces), and point their owners to the certified model with a deadline
- C. Certify all four to make them consistent
- D. Ignore them; personal workspaces are not scanned

**20.** Which combination best describes a model that is "prepared for Copilot"? *(PL-300: prepare a model for AI; DP-600: semantic model design)*

- A. Large semantic model format and DirectQuery
- B. Descriptions on visible objects, synonyms on commonly asked fields, verified answers for key measures, and hidden technical columns
- C. A Copilot visual on every page
- D. A Fabric data agent instead of a semantic model

---

## Answer key

| # | Answer | Explanation |
|---|---|---|
| 1 | **B** | A user-defined aggregation answers day-grain questions from memory while session-level questions still reach DirectQuery; A loses nothing today but grows unboundedly and the brief wants session-level freshness; C (Dual) is for dimensions, not a 300k-row fact; D does not address the query. |
| 2 | **B** | For an aggregation hit, the dimensions used in the query must be reachable from both the detail and the aggregation table with regular relationships; a dimension in Import related to a DirectQuery table forms a limited relationship, so the engine cannot use the aggregation. Set `Dates` (and Device, Channel) to Dual. |
| 3 | **B** | Direct Lake reads Delta/Parquet columns into memory on first use after framing; the first queries after a reframe are cold. A is false (no import), C is nonsense, D would produce errors or slow DQ fallback, not a one-day pattern. |
| 4 | **A** | Automatic behaviour silently falls back to DirectQuery when a guardrail (row count, memory, unsupported feature) is hit; *Direct Lake only* makes the failure visible so it can be fixed. Large format does not change fallback. |
| 5 | **B** | Incremental refresh requires the RangeStart/RangeEnd filter to fold into the source query; a non-folding step before it makes each partition fetch the whole table. The policy itself did not change. |
| 6 | **A** | The refresh window (1 month) is the only set of partitions refreshed; detect data changes decides *whether* a partition in the window needs refreshing, it does not widen the window. Widen to 2 months or state OrderDate as the grain of truth. |
| 7 | **B** | Power BI creates yearly partitions for complete years in the archive, quarterly for complete quarters of the current year and monthly within the current quarter (daily if the policy is in days). 2021 exists because the archive is 5 years, even if empty. Only partitions in the refresh window refresh nightly. |
| 8 | **C** | Workspace Admin, Member and Contributor roles bypass RLS and OLS on models in that workspace; only Viewers and app consumers are filtered. Hence Prod has no human Members. |
| 9 | **B** | OLS is set per role per column (or table) in Tabular Editor (or TMDL); Desktop's Manage roles authors RLS only. A filters rows, not the column; hiding is not security; labels classify, they do not restrict. |
| 10 | **B** | OLS removes the column from the role's metadata, so a visual referencing it errors for that user while other visuals render. An empty RLS filter shows blanks, not an error. |
| 11 | **B** | Power BI subscriptions run with the subscriber's identity, so RLS applies to the person who created the subscription; one subscription per manager (created by them, or by an administrator acting as them where the tenant allows) with the parameter fixed is correct. A would send Marcus's full view to everyone; C is wrong because service principals are not RLS users unless effective identity is passed through embedding. |
| 12 | **A** | Deployment rules change data source connections and parameter values per stage at deployment time. Branches per stage are a Git workflow, not a pipeline feature. |
| 13 | **A** | Publishing needs a write role in the target workspace; removing human write roles from Prod and making the pipeline (service principal) the only Member enforces the process; the standards doc makes it policy. C and D are unrelated controls. |
| 14 | **B** | A lakehouse stores files (bronze) and Delta tables (silver/gold) and exposes a read-only SQL analytics endpoint. A warehouse holds tables only (no raw files); KQL is for streaming/log data; Dataflow Gen1 is not a storage item. |
| 15 | **A** | Dataflow Gen2 is Power Query in Fabric with destinations (lakehouse, warehouse); exactly the Module 2 silver step. Eventstreams are for real-time events. |
| 16 | **B** | Viewer licensing: Pro below F64, free at F64+. Copilot became available on F2+ (verify current regional availability); incremental refresh has no SKU requirement. |
| 17 | **B** | Transactional commit makes the refresh atomic across partitions and objects; partial-batch commits trade that for memory. Refresh speed, subscriptions and RLS are unaffected. |
| 18 | **B** | A secret committed once is compromised; rotate, move to a secret store, reference it by name, and rewrite history (or treat the repo as leaked). Private repositories and encoding are not controls. |
| 19 | **B** | The inventory is evidence for governance: enforce the standard, migrate owners to the certified model, decommission copies. Certifying copies defeats the single-source goal. |
| 20 | **B** | Copilot reads descriptions, synonyms and verified answers and is confused by visible technical columns and implicit measures; storage mode and visuals do not prepare a model. |

### Objective coverage

| Area | Questions |
|---|---|
| Storage modes, composite models, aggregations | 1, 2 |
| Direct Lake and fallback | 3, 4 |
| Incremental refresh and partitions | 5, 6, 7 |
| RLS, OLS and workspace roles | 8, 9, 10, 11 |
| Deployment pipelines and lifecycle | 12, 13 |
| Fabric items | 14, 15 |
| Capacity and licensing | 16 |
| Refresh API and automation security | 17, 18 |
| Governance and Copilot readiness | 19, 20 |

If you scored below 14, revisit: Module 1 (questions 1–2), Module 2 (3–4, 14–15), Module 3 (5–7), Modules 5 and 10 (8–11), Module 8 (12–13, 16, 19), Module 7 (17–18), Module 9 (20).
