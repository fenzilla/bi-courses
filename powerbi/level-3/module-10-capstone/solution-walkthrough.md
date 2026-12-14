# Capstone solution walkthrough: Meridian Enterprise Analytics Platform

**Course:** Power BI · Level 3 · Module 10 (capstone)
**Audience:** instructors, graders and panel reviewers; students only after submission
**Reference build:** `Meridian-L3-Capstone/` as described below (one good answer, not the only one)

Twelve parts: (1) the reference architecture, (2) the storage-mode decisions, (3) the model, (4) measures and patterns with expected values, (5) RLS/OLS test matrix, (6) BPA expectations, (7) refresh design, (8) cost sketch, (9) panel review model answers, (10) reports, automation and governance expectations, (11) the reference runbook, (12) the 30-minute grading walkthrough mapped to `rubric.md`.

**Where the numbers come from.** Values marked *REF* are quoted from `shared-data/REFERENCE_NUMBERS.md` (grand totals, Level 2 facts, Level 3 facts, regional managers, and the appendices, including the Level 2 capstone appendix). Values marked *computed* were produced with pandas over the CSVs or SQLite over `shared-data/data/database/meridian.db`, with the same conventions (Revenue = SUM(LineTotal), Cost = SUM(LineCost), customers = distinct CustomerID, cohort month = month of first OrderDate, months since = whole calendar months, ABC on all-years revenue with 70/90 cut-offs on cumulative share, currency = daily rate on OrderDate). The Module 4 script `powerbi/level-3/module-04-advanced-dax-patterns/snippets/expected_values.py` reproduces the cohort, ABC, currency and hierarchy numbers; the capstone-specific ones (web sessions by month, partition sizes, the Denver P&L) are also listed in the *Level 3 capstone* appendix of REFERENCE_NUMBERS.

We cannot run Fabric, Desktop or Tabular Editor in this repository, so this walkthrough quotes no measured timings or CU readings; where a grader needs a measurement it says what evidence to look for and what order of magnitude is plausible.

---

## Part 1: The reference architecture

### 1.1 Narrative

Meridian's problem is not a missing report; it is thirty reports on four disagreeing models in personal workspaces. The platform answers that with one path for data and one model for truth.

Data lands once. The source extracts (the Level 1–3 CSVs today; the ERP, e-commerce platform and web analytics tool in real life) are copied into the **bronze** area of a Fabric lakehouse as files, untouched. A Dataflow Gen2 and a notebook clean them into **silver** Delta tables: typed, deduplicated (the 18 duplicate rows in `products_export_raw`), conformed keys. A second notebook builds **gold**: the star schema as Delta tables (`fact_sales`, `fact_returns`, `fact_targets`, `fact_inventory`, `fact_web_sessions`, `dim_product`, `dim_store`, `dim_customer`, `dim_employee`, `dim_date`, `dim_device_channel`, `dim_exchange_rate`, `dim_security`). Gold is the only layer anything downstream reads.

One certified semantic model sits on gold. It is **composite**: the core star is Import for speed and full DAX; `WebSessions` (300,000 rows, growing fastest) is DirectQuery against the lakehouse SQL analytics endpoint, with an Import aggregation table at Date × Device × Channel grain that answers almost every web question in memory; the dimensions shared between the two sides are Dual. Sales refreshes incrementally. Security lives in the model: dynamic RLS on `Stores` from the security table, OLS hiding customer emails from regional managers. The model carries descriptions, synonyms and verified answers so Copilot answers from the same definitions Lena signed off.

Everything that reads the model is thin: an executive report with a live connection, a paginated store P&L that is subscribed to store managers, Copilot, and whatever Excel or self-service reports people build on it. Three workspaces (Dev, Test, Prod) on one F SKU, moved by a deployment pipeline with rules. The whole thing is in Git as PBIP/TMDL, notebooks, an `.rdl`, scripts and documents. A nightly pipeline refreshes, exports, scans and shouts when it fails.

### 1.2 Diagram (Mermaid)

```mermaid
flowchart LR
  subgraph SRC[Sources]
    CSV[CSV extracts<br/>L1 / L2 / L3]
    DB[(SQL Server Express<br/>dbo.WebSessions, Module 1)]
  end
  subgraph LH[Fabric lakehouse: Meridian Analytics Prod]
    B[Bronze<br/>raw files]
    S[Silver<br/>typed Delta tables]
    G[Gold<br/>fact_* dim_* Delta]
    SQL[SQL analytics endpoint]
    B -->|Dataflow Gen2 + notebook| S -->|notebook| G --> SQL
  end
  CSV -->|pipeline copy| B
  DB -.->|fallback: DirectQuery via gateway| WS
  subgraph SM[Certified semantic model: composite]
    IMP[Import: Sales incremental,<br/>Returns, Targets, Inventory, dims]
    AGG[Import: WebSessions_Agg<br/>11,858 rows]
    WS[DirectQuery: WebSessions<br/>300,000 rows]
    DUAL[Dual: Dates, Device, Channel]
    RLS[RLS Region Manager / Executive<br/>OLS Customers.Email]
  end
  G -->|refresh 02:30| IMP
  G -->|refresh 02:30| AGG
  SQL --> WS
  subgraph CONS[Consumers]
    EXEC[Thin executive report]
    PNL[Paginated Store P&L<br/>subscriptions 07:00 on the 1st]
    COP[Copilot]
    XLS[Excel / self-service]
  end
  SM --> EXEC & PNL & COP & XLS
  subgraph OPS[Operations]
    GIT[Git: PBIP/TMDL, .rdl, notebooks, scripts]
    PIPE[Deployment pipeline Dev → Test → Prod]
    NIGHT[Nightly pipeline / GitHub Action:<br/>refresh → export → scan → alert]
  end
  GIT --> PIPE --> SM
  NIGHT --> SM
```

An acceptable text description names the same boxes and arrows. The grader checks that the diagram matches the build (A2): a student whose model has an aggregation table but whose diagram does not is at Proficient, not Exemplary.

### 1.3 Workspaces and roles

| Workspace | Holds | Admin | Member | Contributor | Viewer |
|---|---|---|---|---|---|
| Meridian Analytics (Dev) | Lakehouse (dev copy or shortcut), model, scratch reports, notebooks | Sam | BI developers | — | — |
| Meridian Analytics (Test) | Model and reports deployed by pipeline | Sam | Pipeline service principal | Lena (UAT) | Marcus, Priya |
| Meridian Analytics (Prod) | Lakehouse, certified model, thin report, paginated report | Sam | Pipeline service principal only | — | App audience: all managers |

Members and above bypass RLS when they open the model directly; that is why Prod has no human Members and consumers reach reports through an app.

## Part 2: Storage-mode decisions and why

### 2.1 Options table (the reference answer to brief section 2.1.2)

| Option | Freshness | Model size | DAX / feature fit | Performance | Cost / licence | Operational risk |
|---|---|---|---|---|---|---|
| A. All Import | Nightly (web sessions too) | ~+25 MB for 300k sessions today; grows ~15k rows/month | Everything works | Fastest for every query | Any F SKU; Pro per author | Session-level questions need a refresh; model grows without bound; refresh time grows |
| B. Import star + DirectQuery WebSessions, no aggregation | Web live, star nightly | Smallest | Some DAX restricted on the DQ table | Every web visual hits the SQL endpoint: seconds, and CU per query | Endpoint CU on every web query | Endpoint outage blanks the Web page; query load unpredictable |
| **C. Import star + DQ WebSessions + Import aggregation (chosen)** | Web live at session grain, in-memory at day grain | Star + 11,858-row agg | Full DAX on the star; web measures written on the detail table | Aggregation hits in milliseconds; misses only for SessionID-level questions | Same as A plus occasional endpoint queries | Aggregation must refresh before the star; one more thing to explain |
| D. Direct Lake on gold | Minutes (reframe after each gold write) | None in the model; memory on demand | No calculated columns/tables; calc groups fine; falls back to DQ on guardrails | Warm: Import-like; cold: first query pays column load; fallback: DQ speed | Needs an F SKU (any size); memory guardrail per SKU (F2–F8 3 GB) | Fallback is silent unless monitored; TMDL authoring is web-only or via Tabular Editor; less mature tooling for incremental refresh (not needed) |
| E. DirectQuery everything | Live | Smallest | Many restrictions; calc groups and time intelligence slow | Slowest | Endpoint CU on every query | Capacity throttling on a busy Monday |

**Decision (two sentences):** C keeps the full DAX feature set Lena's and Tomás's patterns need (calculation groups, cohort and ABC iterators, PATH columns) on the Import star while giving Priya session-level freshness without importing a table that doubles every two years. D is the natural next step once the gold layer is stable and the team is comfortable monitoring Direct Lake fallback; the reference build publishes a Direct Lake model on gold as a documented experiment, not as the certified model.

A student who chooses D as the certified model is **not** wrong: grade A1 on the quality of the comparison and whether the build matches. Common weak answers: picking A "because it is simplest" with no growth figure; picking D without mentioning fallback or the guardrails; filling cells with ticks.

### 2.2 Per-table storage modes

| Table | Mode | Why |
|---|---|---|
| Sales (169,502), Returns, Targets, Inventory | Import | Full DAX, fast, small; Sales incremental |
| Products, Stores, Customers, Employees, Category, ExchangeRates, Security Region Access | Import | Dimensions; Security Region Access must be Import for `USERPRINCIPALNAME()` filters to evaluate in memory |
| Dates, Device, Channel | **Dual** | Shared between the Import star and the DQ WebSessions; Dual lets the engine use them in memory for Import/aggregation queries and push them to the source for DQ queries, so the relationship to WebSessions is regular, not limited |
| WebSessions (300,000) | DirectQuery | Session grain on demand; grows fastest |
| WebSessions_Agg (11,858) | Import, hidden | Registered under Manage aggregations: Sessions = Count rows, Converted = Sum, Revenue = Sum, GroupBy on SessionDate/Device/Channel |

Expected DAX Studio evidence (Module 1 Part B): with *Server Timings* on, a query for Sessions by Device shows a single Storage Engine (VertiPaq) event against `WebSessions_Agg` and the *Aggregation hit* flag; a query for `COUNTROWS ( WebSessions )` filtered to one `SessionID` shows a DirectQuery event with the SQL text. Both screenshots or the exported trace satisfy B2.

## Part 3: The model

### 3.1 Tables (the certified model, `model/Meridian-L3-Capstone.SemanticModel`)

| Table | Rows | Mode | Source (gold / fallback) | Notes |
|---|---|---|---|---|
| Sales | 169,502 | Import, incremental | `fact_sales` / dataflow `Sales` | RangeStart/RangeEnd on OrderDate; hidden keys |
| Returns | 12,937 | Import | `fact_returns` | |
| Targets | 16,800 | Import | `fact_targets` | Through `Category` bridge |
| Inventory | 147,320 | Import | `fact_inventory` | Semi-additive |
| WebSessions | 300,000 | DirectQuery | SQL endpoint `fact_web_sessions` / SQL Server `dbo.WebSessions` (Module 1; ODBC is Import-only) | `SessionDate` column = date of SessionStart, added in gold (fallback: in M, must fold) |
| WebSessions_Agg | 11,858 | Import, hidden | Group By in gold (`agg_web_sessions_daily`) or M | 669 days × 3 devices × 6 channels minus empty cells |
| Products / Stores / Customers / Employees | 343 / 40 / 24,000 / 255 | Import | `dim_*` | Employees carries `Path`, `Level1`–`Level5` columns |
| Category | 7 | Import | DAX `DISTINCT ( Products[Category] )` or `dim_category` | |
| Dates | 1,826 | **Dual** | `dim_date` (2022-01-01 → 2026-12-31) | Marked as date table; FY starts 1 Oct |
| Device / Channel | 3 / 6 | **Dual** | `dim_device_channel` | |
| ExchangeRates | 8,825 | Import | `dim_exchange_rate` | RateDate, ToCurrency, Rate |
| Currency | 4 | Import | DAX `DATATABLE` (USD, EUR, GBP, CAD) | Disconnected selector |
| Security Region Access | 7 | Import, hidden | `dim_security` | Email, Region (Level 2 Module 10 name) |
| `_Measures` | 0 | — | | Measure home, display folders by stakeholder |
| Time Calculations | 5 items | Calculation group | | Current, PY, YoY %, YTD, Rolling 12M |
| ABC Class (optional) | 3 | Import | DAX | Disconnected A/B/C for the dynamic pattern |

Relationships: as in the Level 2 capstone (all many-to-one, single direction, Targets via Category, Sales[ShipDate] inactive) plus `WebSessions[SessionDate] → Dates[Date]`, `WebSessions[Device] → Device[Device]`, `WebSessions[Channel] → Channel[Channel]`, `WebSessions[CustomerID] → Customers[CustomerID]` (regular; 58% blank), and the same three for `WebSessions_Agg`. `ExchangeRates[RateDate] → Dates[Date]` is active (one rate per currency per day, so the measure filters ToCurrency). Bidirectional count: 0.

### 3.2 Direct Lake experiment (optional, documented)

A second model `Meridian-Gold-DirectLake` created from the lakehouse with the same gold tables, the same measures pasted from TMDL, no calculated columns (the Employees `Path` columns and `Category` are materialised in gold instead). The student records: first-query (cold) vs second-query (warm) time for Total Revenue by Year; whether `Sessions` falls back to DirectQuery (it should not at 300k rows on any SKU); the *Direct Lake behavior* setting (Automatic / Direct Lake only / DirectQuery only) and what "Direct Lake only" does when a guardrail is hit (query fails instead of silently slowing). This is worth a paragraph in A1 and a bonus remark in F2; it earns no separate points.

## Part 4: Measures and patterns with expected values

All Level 1–2 measures carry over with their Level 2 capstone values (Net Revenue **$47,785,084.45**, Attainment % To Date 2026 **94.03%**, Units On Hand **134,219**, Average Order Value **$465.64**, Online Revenue % **43.24%**, FY2026 **$12,961,664.15**, Rolling 12M at Oct 2026 **$13,068,366.99**, Like-for-like YoY 2026 **13.18%**; all REF). The Level 3 additions:

### 4.1 Web (Module 1), written on the detail table

```dax
Sessions = COUNTROWS ( WebSessions )
Conversions = SUM ( WebSessions[Converted] )
Conversion Rate = DIVIDE ( [Conversions], [Sessions] )
Web Revenue Attributed = SUM ( WebSessions[RevenueAttributed] )
Revenue per Session = DIVIDE ( [Web Revenue Attributed], [Sessions] )
Identified Sessions = CALCULATE ( [Sessions], NOT ISBLANK ( WebSessions[CustomerID] ) )
```

| Measure | Context | Expected | Source |
|---|---|---|---|
| Sessions | none | **300,000** | REF |
| Sessions by Device | Desktop / Mobile / Tablet | 105,078 / **174,078** / 20,844 | REF |
| Conversion Rate | none; Mobile; Social | **6.38%**; 6.45%; 6.57% | REF |
| Web Revenue Attributed | none | **$4,042,829.24** | REF |
| Identified Sessions | none | 126,000 (42.0%) | REF |
| Sessions by month | Jun 2025 / Dec 2025 / Jul 2026 / Oct 2026 | 17,894 / 18,391 / 18,448 / 12,143 | computed |
| Sessions by year | 2025 / 2026 | 167,749 / 132,251 | computed |

All of these must hit the aggregation. A Sessions-by-month visual is the quickest B2 check: 22 bars, instant.

### 4.2 Calculation group *Time Calculations*

Same five items as Level 2 (`SELECTEDMEASURE`, `SAMEPERIODLASTYEAR`, `DIVIDE`, `DATESYTD`, `DATESINPERIOD -12 MONTH`); YoY % format string `"0.0%"`. Matrix with Year on rows, items on columns, Total Revenue: 2026 → PY **$11,815,659.61**, YoY **−9.0%**; 2025 → YoY **12.9%** (REF). Applied to Sessions with Year = 2026: PY 167,749; YoY −21.2% (computed; ten months vs twelve, which the presenter should point out).

### 4.3 Cohort retention (Module 4 Part A)

```dax
-- Calculated column on Customers (Import) or materialised in gold
First Order Month =
VAR f = CALCULATE ( MIN ( Sales[OrderDate] ) )
RETURN IF ( ISBLANK ( f ), BLANK (), DATE ( YEAR ( f ), MONTH ( f ), 1 ) )

Active Customers = DISTINCTCOUNT ( Sales[CustomerID] )

Cohort Customers =
VAR _since = SELECTEDVALUE ( 'Months Since'[Months Since] )
RETURN
    CALCULATE (
        [Active Customers],
        REMOVEFILTERS ( Dates ),
        FILTER (
            VALUES ( Sales[OrderDate] ),
            DATEDIFF ( RELATED ( Customers[First Order Month] ), Sales[OrderDate], MONTH ) = _since
        )
    )

Retention % = DIVIDE ( [Cohort Customers], CALCULATE ( [Cohort Customers], 'Months Since'[Months Since] = 0 ) )
```

(The Module 4 lab's exact DAX varies; grade on the values.)

| Cohort (First Order Month) | Months since 0 | 1 | 2 | 3 | 6 | 12 | 24 |
|---|---|---|---|---|---|---|---|
| 2024-01 | **164** | 9 (5.49%) | 11 (6.71%) | **15 (9.15%)** | 17 (10.37%) | 7 (4.27%) | 6 (3.66%) |

Cohort sizes 2024 Jan→Dec (*computed*): 164 · 184 · 212 · 238 · 297 · 310 · 304 · 242 · 191 · 180 · 198 · 333. 58 cohort months in total; largest 2022-07 (1,194). Customers whose first order was in 2025: **1,892** (REF). Common error: counting order lines instead of distinct customers (month 0 then exceeds the cohort size).

### 4.4 ABC classification (Module 4 Part B)

Static calculated column on Products (cumulative share of all-years revenue, A ≤ 70%, B ≤ 90%, else C) **and** a dynamic measure that recomputes the class in the current filter context. Expected:

| Context | A | B | C | Source |
|---|---|---|---|---|
| All products, all years (static = dynamic) | **130** | **96** | **117** | REF |
| Revenue by class | $35,418,868.13 | $10,066,782.20 | $5,127,569.63 | computed |
| Boundary products | last A: 1210 Classic Base Layer 510 (rank 130, 69.98%) | last B: 1293 Granite Winter Boot 720 (rank 226, 89.87%) | | computed |
| Water Sports only (dynamic) | 24 | 12 | 13 | computed |
| 2025 only (dynamic) | 130 | 97 | 116 | computed |

If the static column and the dynamic measure disagree with no filter applied, the dynamic measure usually uses `<` instead of `<=` at the boundary, or ranks ties with `RANKX ... SKIP`.

### 4.5 Currency selector (Module 4 Part E)

```dax
Revenue (Selected Currency) =
VAR _cur = SELECTEDVALUE ( Currency[Currency], "USD" )
RETURN
    IF (
        _cur = "USD",
        [Total Revenue],
        SUMX (
            VALUES ( Dates[Date] ),
            [Total Revenue]
                * CALCULATE ( SELECTEDVALUE ( ExchangeRates[Rate] ), ExchangeRates[ToCurrency] = _cur )
        )
    )
```

| Currency | 2025 revenue | Method | Source |
|---|---|---|---|
| USD | 11,815,659.61 | | REF |
| **EUR** | **11,309,440.71** | daily rate on OrderDate (365 days, 0 missing) | computed |
| EUR | 11,276,473.83 | 2025 average rate 0.954367 × USD total (accepted at Proficient if labelled) | computed |
| GBP | 10,097,207.28 | daily | computed |
| CAD | 15,101,308.74 | daily | computed |
| EUR, all years | 48,240,285.27 | daily | computed |

A result between the daily and average figures usually means the rate was looked up on ShipDate, or the iterator ran over `Sales` rows with `RELATED` through an inactive relationship.

### 4.6 Parent-child hierarchy (Module 4 Part F)

Columns on Employees: `Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )`, `Level1..Level5 = LOOKUPVALUE ( Employees[FullName], Employees[EmployeeID], PATHITEM ( Employees[Path], n, TEXT ) )`, `Depth = PATHLENGTH ( Employees[Path] )`; hierarchy *Org* with the five levels and a `Hide Ragged` measure pattern (`ISINSCOPE` + `Depth`). Revenue rolls up through `Stores[ManagerEmployeeID]`/`Employees[StoreID]`.

| Node | Depth | Revenue (subtree) | Source |
|---|---|---|---|
| E0001 Dana Whitfield | 1 | $50,613,219.96 | REF |
| E0002 Marcus Oyelaran | 2 | $50,613,219.96 | REF |
| E0003 Catherine King (West) | 3 | **$9,223,765.26** | REF |
| E0007 Benjamin Garcia (Online) | 3 | $21,886,208.83 | REF |
| E0008 Heidi Lee (Store Manager) | 4 | $772,687.47 | computed |
| Depth distribution | 1 / 2 / 3 / 4 / 5 | 1 / 1 / 5 / 40 / 208 | computed |

Example path for E0008: `E0001|E0002|E0003|E0008`; maximum depth 5 (REF: 255 employees, 5 regional managers, 39 store managers).

### 4.7 Paginated P&L dataset (DAX query behind the `.rdl`)

```dax
DEFINE
    VAR _store = @Store
    VAR _month = @Month   // 'Dates'[YearMonth]
EVALUATE
SUMMARIZECOLUMNS (
    Category[Category],
    TREATAS ( { _store }, Stores[StoreID] ),
    TREATAS ( { _month }, Dates[YearMonth] ),
    "Revenue", [Total Revenue],
    "Cost", [Total Cost],
    "Margin", [Gross Margin],
    "Target", [Target Revenue],
    "Attainment", [Attainment %]
)
```

Expected for **Meridian Denver (S013)** (*computed*):

| Period | Category | Revenue | Cost | Margin | Target | Attainment % |
|---|---|---|---|---|---|---|
| 2025 (all months) | Water Sports | 76,887.48 | 41,083.78 | 35,803.70 | 89,633.00 | 85.78 |
| 2025 | Camping | 29,448.70 | 15,824.72 | 13,623.98 | 32,256.00 | 91.30 |
| 2025 | Climbing | 19,318.56 | 10,777.82 | 8,540.74 | 20,258.00 | 95.36 |
| 2025 | Apparel | 16,798.68 | 8,897.00 | 7,901.68 | 17,732.00 | 94.74 |
| 2025 | Hiking | 14,842.62 | 8,087.26 | 6,755.36 | 16,241.00 | 91.39 |
| 2025 | Footwear | 14,733.57 | 8,045.98 | 6,687.59 | 14,714.00 | **100.13** |
| 2025 | Accessories | 10,697.26 | 5,870.15 | 4,827.11 | 11,089.00 | 96.47 |
| **2025 total** | | **182,726.87** (REF) | 98,586.71 | 84,140.16 | 201,923.00 | **90.49** |
| Oct 2026 total | | 10,069.36 | 5,571.68 | 4,497.68 | 10,707.00 | 94.04 |

With Module 6's bands (green ≥ 95%, amber 85–95%, red < 85%) Denver 2025 shows three green cells (Footwear, Accessories, Climbing), four amber (Apparel, Hiking, Camping, Water Sports) and no red; only Footwear is actually over target. A total that reads $182,726.87 with a target of $2,423,076 means the Month parameter was not applied to Targets (all 12 months × 12 is a common slip when the parameter filters Sales through `OrderDate` but Targets through nothing).

## Part 5: Security: RLS and OLS

### 5.1 Roles (TMDL, `definition/roles/`)

```tmdl
role 'Region Manager'
	modelPermission: read

	tablePermission Stores =
			VAR userRegions =
			    CALCULATETABLE ( VALUES ( 'Security Region Access'[Region] ), 'Security Region Access'[Email] = USERPRINCIPALNAME () )
			RETURN
			    Stores[Region] IN userRegions

	tablePermission Customers

		columnPermission Email = none

role Executive
	modelPermission: read

	tablePermission Stores =
			CALCULATE ( COUNTROWS ( 'Security Region Access' ), 'Security Region Access'[Email] = USERPRINCIPALNAME (), 'Security Region Access'[Region] = "All" ) > 0
```

The role and table names are the Level 2 Module 10 names used throughout Level 3 (*Region Manager*, *Store Manager*, *Executive*; `Security Region Access`); a student who kept the starter's names has them already. OLS is set in Tabular Editor (select the column → Object Level Security → role → None); Desktop cannot author it but honours it.

**WebSessions and RLS.** `Stores` does not relate to `WebSessions`, so the Stores filter never reaches web data, and a filter such as `WebSessions[Channel] <> ""` only looks like security. The honest options are (a) secure WebSessions by the Online region only: `tablePermission WebSessions = "Online" IN userRegions || "All" IN userRegions`, so only Benjamin Garcia and executives see web data, or (b) leave web data unsecured and document that it is company-level marketing data with no store attribution. Either is Exemplary if documented; silence is Proficient (C1 = 4).

### 5.2 Test matrix (`tests/rls-ols-matrix.md`; Service: dataset → Security → test as role, or Desktop View as)

| Email (View as) | Role | Total Revenue | Net Revenue | Sessions (option a) | Customers[Email] visible? |
|---|---|---|---|---|---|
| catherine.king@meridianoutfitters.example | Region Manager (West) | $9,223,765.26 | $8,701,545.47 | blank | **No** (visual error) |
| kari.anderson@meridianoutfitters.example | Region Manager (Mountain) | $4,652,022.13 | $4,403,965.18 | blank | No |
| stacie.ross@meridianoutfitters.example | Region Manager (Central) | $6,130,369.16 | $5,783,434.91 | blank | No |
| luis.brown@meridianoutfitters.example | Region Manager (East) | $8,720,854.58 | $8,237,753.21 | blank | No |
| benjamin.garcia@meridianoutfitters.example | Region Manager (Online) | $21,886,208.83 | $20,658,385.68 | 300,000 | No |
| marcus.oyelaran@meridianoutfitters.example | Executive | $50,613,219.96 | $47,785,084.45 | 300,000 | Yes |
| dana.whitfield@meridianoutfitters.example | Executive | $50,613,219.96 | $47,785,084.45 | 300,000 | Yes |
| nobody@meridianoutfitters.example | either | blank | blank | blank | No |

Revenue and regions REF; Net Revenue by region REF (Level 2 capstone appendix). With option (b) the Sessions column reads 300,000 for everyone in a role.

The OLS evidence is a visual (table with `Customers[Email]`) on a scratch page: for Catherine it shows "This visual can't be displayed" style error text referencing a field she has no access to; for Marcus it renders. A student who puts OLS on the Executive role too has misread the brief (C1 = 2).

### 5.3 Documented limitations (A3/C1)

Workspace Admins, Members and Contributors bypass RLS and OLS when they open the model; Prod therefore has no human Members and consumers use the app. Subscriptions run under the subscribing user's identity for Power BI reports, so Marcus's full-company PDF is correct and a store manager's would be filtered; a subscription *created by* Marcus *for* a manager carries Marcus's identity unless the manager creates it themselves, which the runbook explains. The aggregation table is hidden and inherits the WebSessions permission. Export to Excel from a visual respects RLS; "Analyze in Excel" does too; a copy of the pbix does not, which is the incident Sam described.

## Part 6: BPA expectations

Rule sets: Microsoft's `BPARules-PowerBI.json` (loaded in Tabular Editor 2 via **Tools → Manage BPA Rules → Add rules from URL**) plus `powerbi/level-3/module-05-external-tools/snippets/bpa_rules_meridian.json`. After the Module 5 fixes and the capstone additions, the expected result is **0 errors**. Warnings a student may legitimately leave, each with a one-line note in `tests/bpa-report.txt`:

| Rule (typical text) | Why it fires | Accepted justification |
|---|---|---|
| Reduce usage of calculated columns | `Customers[First Order Month]`, `Products[ABC Class]`, `Employees[Path]`/`Level1–5`/`Depth` | Module 4 patterns; materialising them in gold is the follow-up (Direct Lake needs it anyway) |
| Avoid bi-directional relationships | should not fire | If it does, the student has one; fix it (B-area deduction) |
| Relationship columns should be of integer data type | `CustomerID` (text `C######`), `StoreID`, `OrderLineID` | Source keys are text; surrogate integer keys are a gold-layer change, noted |
| Large tables should be partitioned | Sales | Already incremental; rule may not detect policy partitions |
| Hide foreign keys | all facts | must be fixed, not justified (Error in the Meridian set) |
| Provide format string / Add descriptions | must be fixed | Errors in the Meridian set |
| Use the DIVIDE function | any `/` | fix |
| Avoid using the IFERROR function / Filter column values with proper syntax | fix | |
| Objects should not start or end with a space; Measures should not be direct references to other measures | fix or justify | |
| Unused columns/tables (Measure Killer) | `WebSessions_Agg` columns, `Security Region Access` | Agg columns are used by the engine; Security is read by roles |

Descriptions: Tabular Editor → run `set_descriptions_and_formats.csx` first, then refine. Check with the BPA rule *Add descriptions to visible measures/tables/columns*; also eyeball the five verified answers' measures, whose descriptions Copilot reads verbatim: a description like "Sum of LineTotal" is Proficient; "Gross revenue before refunds: Quantity × UnitPrice × (1 − Discount), summed over order lines. Use Net Revenue for revenue after refunds." is Exemplary.

Copilot prep (Module 9): synonyms on `Total Revenue` (sales, turnover, income), `Net Revenue` (revenue after returns), `Attainment % To Date` (vs target, target achievement), `Units On Hand` (stock, inventory), `Online Revenue %` (web share, e-commerce share), `Stores[Region]`, `Products[Category]`, `Dates[FiscalYear]`, `Sessions`, `Conversion Rate`. Verified answers: the five Monday numbers with their unfiltered values. Evidence: TMDL diff of `definition/cultures/en-US.tmdl` (linguistic metadata) or screenshots of the *Prep data for AI* pane.

## Part 7: Refresh design

### 7.1 Partitions on Sales (policy archive 5 years, refresh 1 month, *detect data changes* on ShipDate optional)

Power BI generates partitions relative to the refresh date: whole years for complete past years, quarters for complete quarters of the current year, months for the current quarter. For a refresh run in **November 2026** the expected list over XMLA (*computed* row counts):

| Partition | Rows | Refreshed nightly? |
|---|---|---|
| 2021 | 0 | No (archive; data starts 2022) |
| 2022 | 27,933 | No |
| 2023 | 31,924 | No |
| 2024 | 35,749 | No |
| 2025 | 39,694 | No |
| 2026Q1 / 2026Q2 / 2026Q3 | 7,078 / 11,385 / 12,538 | No |
| 2026Q410 (October) | **3,201** | No (complete month before the refresh window) |
| 2026Q411 (November) | 0 | **Yes** (refresh window; data ends 31 Oct 2026, so it stays empty until the generator is extended) |

Names follow Power BI's Year / YearQn / YearQnMM scheme (year `2022`, quarter `2026Q1`, month = quarter plus two-digit month, `2026Q410`), the same scheme Modules 3 and 7 quote. If the grader runs the refresh in a different month the names shift; the check is that yearly, quarterly and monthly partitions exist and their sums equal 169,502. With *detect data changes* on ShipDate, Power BI adds a hidden `max(ShipDate)` query per partition in the window; because WEB orders ship up to seven days after the order date, a November refresh with a 1-month window would miss late-October shipments if the business cared about ShipDate; the architecture document should either widen the window to 2 months or state that OrderDate is the grain of truth. A student who says this unprompted is at Exemplary on A4.

Folding evidence: in Power Query, right-click the filter step `OrderDate >= RangeStart and OrderDate < RangeEnd` → **View Native Query** shows the `WHERE` clause (SQL endpoint: T-SQL; SQLite ODBC: the ODBC driver folds basic comparisons; if the option is greyed out the student has a non-folding step before the filter, typically a type change on a text date).

### 7.2 Schedule (Prod)

| Time (local) | Step | Runs as | Duration (expected) | Fails first when |
|---|---|---|---|---|
| 01:30 | Pipeline copy: extracts → bronze | Pipeline | minutes | Source share unavailable |
| 01:45 | Dataflow Gen2 → silver; notebook → gold (incl. `agg_web_sessions_daily`) | Pipeline | 5–10 min on F2/F4 | Schema drift (a new column in a CSV) |
| 02:30 | Semantic model refresh (enhanced refresh API, `type: full` on the policy, `applyRefreshPolicy: true`): aggregation and dimensions first by dependency, Sales window partition, no WebSessions refresh (DQ) | Service principal | 2–5 min | Credential expiry; capacity throttling; a partition query that stopped folding |
| 03:00 | `export.ps1`: executive report → PDF to the share | Service principal | 1–2 min | Report-level change broke a visual |
| 03:15 | `scan.ps1`: scanner API → `inventory.csv` | Service principal (admin API enabled for SPs) | 1 min | Tenant setting switched off |
| 07:00 on the 1st | Paginated subscriptions | Subscriber | | Refresh at 02:30 failed → **stale PDF goes out** unless the pipeline's on-failure branch disables the subscription or emails first |
| Any failure | Teams/email notification with the run URL | Pipeline | | |

Latency a user sees: Import tables and the aggregation are as of 02:30; WebSessions session-level visuals are as of the last gold write (also 02:30 in this design; Direct Lake or a more frequent gold refresh would shorten it). State these in A4.

### 7.3 Failure handling

The nightly pipeline has three branches: on success nothing; on refresh failure, post the refresh's `serviceExceptionJson` to the channel, do **not** run the export, and if the date is the 1st, pause the subscriptions (Power BI REST: there is no public "pause subscription" call, so the reference build emails the subscribers a "numbers delayed" message and the runbook tells the on-call person to re-trigger `refresh.ps1` and then send the subscription manually via **Subscribe → Run now**); on export failure, retry once after five minutes. Enhanced refresh with `retryCount: 2` handles transient endpoint errors; `commitMode: transactional` guarantees users never see a half-refreshed model.

## Part 8: Cost sketch

Prices move; the method is what is graded. The reference uses US list prices as published on the Fabric and Power BI pricing pages at the time of writing (students state their own price date). Rounded figures used below: Fabric pay-as-you-go about **$0.18 per CU-hour**, reserved (1-year) about 41% less; **Pro $14** per user per month; **PPU $24**; a month taken as 730 hours. Verify against the current pricing page before quoting them to a finance committee.

| SKU | CU | PAYG per month (≈ CU × 730 × $0.18) | Reserved per month (≈ −41%) | Direct Lake / model memory guardrail | Notes |
|---|---|---|---|---|---|
| F2 | 2 | ≈ $263 | ≈ $155 | 3 GB | Smallest; Copilot available from F2 since 2025 (verify); viewers still need Pro |
| F4 | 4 | ≈ $526 | ≈ $310 | 3 GB | Reference choice for year one |
| F8 | 8 | ≈ $1,051 | ≈ $620 | 3 GB | |
| F16 | 16 | ≈ $2,102 | ≈ $1,240 | 5 GB | |
| F32 | 32 | ≈ $4,205 | ≈ $2,480 | 10 GB | |
| F64 | 64 | ≈ $8,410 | ≈ $4,960 | 25 GB | **Viewers need no Pro licence** at F64 and above |

Sizing logic for Meridian:

1. **Workloads on the capacity:** nightly pipeline + Dataflow Gen2 + two notebooks (background, smoothed over 24 h); one Import refresh of ~550k fact rows (background); interactive queries from ~60 users on a Monday morning, nearly all answered from memory; DirectQuery misses against the SQL endpoint for session-level questions (interactive, rare); paginated rendering on the 1st; Copilot (interactive, bursty). Nothing here is heavy: the model is well under 100 MB and the 3 GB guardrail is irrelevant for years.
2. **Start at F2 or F4, measure, then decide.** The Capacity Metrics app shows utilisation and throttling; sustained interactive utilisation above ~70% or any *interactive delay* throttling means move up one SKU. The reference picks **F4 reserved (≈ $310/month)** for headroom on Monday mornings and Copilot, with F2 as the honest minimum.
3. **Licences:** authors (2 BI developers, Sam, Lena for UAT) need Pro: 4 × $14 = $56/month. Viewers: 39 store managers + 5 regional managers + 2 executives + ~10 analysts ≈ 56 × $14 = **$784/month** below F64. Total year-one ≈ $310 + $56 + $784 ≈ **$1,150/month** reserved, or ≈ $1,370 PAYG.
4. **The F64 question:** F64 reserved ≈ $4,960 vs F4 reserved ≈ $310: the extra ≈ $4,650/month buys free viewing, which pays off only above ≈ 4,650 / 14 ≈ **330 viewers** (PAYG: (8,410 − 526) / 14 ≈ 560). Meridian has ~56. Do not buy F64 for licences; buy it if Copilot usage, Fabric workloads or a 10× growth in web data demand it.
5. **What changes the answer:** rolling the platform out to all 255 employees (≈ $3,570/month in Pro, still under the F64 break-even); heavy notebook workloads; Direct Lake for everything with many concurrent cold queries; a second domain (Finance) sharing the capacity.

A5 Exemplary requires this shape: arithmetic, a price date, licence counts and the F64 break-even. "F64 because that is what enterprises use" is Developing.

## Part 9: Panel review: model answers

Reviewers use the scorecard at the end of `rubric.md`. What a 3/3 answer sounds like:

| # | Question | A 3/3 answer |
|---|---|---|
| 1 | Cost and when the SKU changes | "About $1,150 a month reserved on F4 with 60 Pro users, priced on [date]. F4 → F8 when the Capacity Metrics app shows interactive utilisation over 70% for a week or any throttling; F64 only above roughly 330 viewers." |
| 2 | Pro licences | "Four authors and about 56 viewers; viewers drop to zero at F64, which is not worth it for us." |
| 3 | Who sees another region | "Nobody through the app: RLS on Stores filters every fact, tested for eight users, matrix in `tests/`. A workspace Member would bypass it, so Prod has no human Members; the pipeline service principal is the only Member." |
| 4 | The secret | "In Key Vault (or GitHub repository secrets), referenced by name from the scripts; expires in 12 months; the runbook's refresh-fails scenario starts with 'check the expiry'; I would set a calendar reminder at 11 months." |
| 5 | 06:45 refresh failure on the 1st | "The 07:00 subscription would send yesterday's numbers. The pipeline's failure branch emails the subscribers first; the on-call person re-runs `refresh.ps1`, then **Run now** on the subscription. Better: move the subscription to 08:00 and gate it; I have not built the gate." |
| 6 | SQL endpoint down | "Everything on the Import star and the aggregation keeps working; only session-level web visuals (SessionID drill) error. Direct Lake would have been fully down." |
| 7 | Why not Direct Lake | "Calculation groups work, but PATH columns, the ABC column and the cohort column are calculated columns, which Direct Lake does not allow; moving them into gold is the follow-up. Measured: cold first query ~N s vs warm ~M ms on the experiment model." |
| 8 | Slowest query | "The cohort matrix: an iterator over customers and dates, around N ms in DAX Studio; acceptable because it is one visual on one page used monthly, and it is Import." |
| 9 | Changing Net Revenue | "Edit TMDL in Dev on a branch, PR with the expected-values diff, merge, pipeline Dev → Test (Lena checks `tests/expected-values.md`), deploy to Prod. Roll back by redeploying the previous Git commit through the pipeline." |
| 10 | What the next person would not understand | Any honest specific answer: "why Targets goes through Category", "the aggregation refresh order", "the ragged-hierarchy hiding measure". |

## Part 10: Reports, automation and governance: what to expect

**Thin report.** `reports/Meridian-Exec.pbip` opens with *Live connection to the Power BI semantic model* in the status bar; **Transform data** is greyed out; the Data pane shows only the model's tables. Page 1 cards: $50,613,219.96 · $47,785,084.45 · 46.02% · 91.27% (all years to date; 2026: 94.03%) · 43.24% · 134,219. Page 2: Sessions by Device bar (174,078 Mobile), Conversion Rate by Channel (Social 6.57% highest), Sessions by month line (22 points). Page 3: currency slicer with EUR 2025 = 11,309,440.71; Org hierarchy matrix with Catherine King $9,223,765.26 and ragged levels hidden. Paginated report visual or button on page 4.

**Paginated report.** Part 4.7 values. Cascading parameters: Store list from `VALUES ( Stores[StoreID] )` with StoreName label; Month list filtered to months with sales. Export to PDF, publish to Prod (needs the author's Pro licence; viewing in an F SKU workspace below F64 needs Pro for the viewer too). Subscriptions: **Subscribe → Add new subscription**, schedule monthly on the 1st at 07:00, attachment PDF, parameter values fixed per subscription.

**Automation.** Scripts are judged on structure, not on the tenant: service principal from environment (`$env:MERIDIAN_TENANT_ID`, `$env:MERIDIAN_CLIENT_ID`, `$env:MERIDIAN_CLIENT_SECRET` set by the runner, never in the file), `Connect-PowerBIServiceAccount -ServicePrincipal`, `Invoke-PowerBIRestMethod -Method Post -Url "groups/$ws/datasets/$ds/refreshes" -Body '{"type":"full","commitMode":"transactional","applyRefreshPolicy":true,"retryCount":2}'`, a poll loop on `GET .../refreshes?$top=1` until `status` is `Completed` or `Failed`, `exit 1` on failure, `-WhatIf` printing the URLs and bodies. Export: `POST groups/{ws}/reports/{id}/ExportTo` with `{"format":"PDF"}`, poll `exports/{exportId}`, `GET .../file`. Scan: `POST admin/workspaces/getInfo?lineage=True&datasourceDetails=True` with the workspace ids, poll `admin/workspaces/scanStatus/{id}`, `GET admin/workspaces/scanResult/{id}`, flatten to CSV. A GitHub Actions workflow with `on: schedule: - cron: "30 2 * * *"`, `secrets.MERIDIAN_CLIENT_SECRET`, two steps, `continue-on-error: false` is a complete D2 answer; a Fabric pipeline export with a *Semantic model refresh* activity and an *Office 365 Outlook* activity on the failure path is the other.

**Governance pack.** `tenant-settings-review.md` should contain at least: Export to Excel/CSV (on, security groups), Publish to web (off), External sharing (off or named guests), Certification (on, enabled for the BI team group only), Sensitivity labels (on, mandatory in Prod), Service principals can use Fabric APIs (on, one security group), Admin APIs for service principals (on, same group), Copilot (on, F SKU workspaces), XMLA endpoint read/write (Dev/Test on, Prod read-only), Git integration (on, BI team), Deployment pipelines (on), Analyze in Excel / Live connections (on). The scan inventory should be referenced ("the scan found N models in personal workspaces; the standards doc forbids them from [date]").

## Part 11: The reference runbook (`docs/runbook.md`)

> **Meridian Enterprise Analytics Platform: runbook (one page)**
> Owner: BI team (Sam Kowalczyk, escalation). On-call: this week's BI developer. Links: Prod workspace · nightly pipeline run history · Git repository · Capacity Metrics app · `tests/expected-values.md`.
>
> **1. Refresh failed (Teams alert from the nightly pipeline, or the 02:30 refresh shows Failed).**
> First check: open the refresh history → the error text. *Credentials/401/AADSTS*: the service principal secret expired → rotate in Key Vault, update the data source credential in Prod, re-run `refresh.ps1`. *Capacity/throttled*: Capacity Metrics app → if the background spike is ours, re-run after 03:30; if sustained, raise a ticket to scale the SKU. *Query folding / timeout on partition 2026Mxx*: open the model in Tabular Editor over XMLA, process that partition alone; if it fails, a source step stopped folding → fix in Dev, deploy. *Gold table missing*: the notebook failed first; fix upstream, re-run from the pipeline. Tell: Sam; on the 1st, also Lena and Marcus (the P&L PDF will be late); send the subscription with **Run now** once green.
>
> **2. A number is wrong ("the Monday revenue changed").**
> First check: `tests/expected-values.md` against a fresh card in Prod: Total Revenue $50,613,219.96 (all years). If all years is right and a period is wrong, the calculation group or a slicer is involved: check the Time Calculations column is not stuck on PY. If a web number is wrong, run the DAX Studio hit test; a miss means the aggregation table did not refresh or a Dual dimension became Import. If a measure definition changed, `git log -p -- definition/tables/_Measures.tmdl` shows who and when; redeploy the previous commit through the pipeline (Dev → Test → Prod, ~10 minutes). Tell: the person who reported it, with the before/after and the commit.
>
> **3. A user cannot see data (blank visuals or "can't display this visual").**
> First check: *Blank everywhere*: are they in the app audience and in a model role? Then is their email in the Security table (`dim_security`)? A new regional manager needs a row there and a gold refresh. *Blank for web only*: expected for non-Online managers (option a) — tell them. *"Field has no access" error on a customer table*: OLS on Customers[Email] working as designed; the report page uses Email and should not for managers → remove the field or move the visual to an executive page. *They see too much*: are they a workspace Member? Remove; use the app. Tell: Sam if it is a security leak (same day, with the scan inventory and the audit log extract).

A runbook at this level earns F4 = 3; a runbook that says "check the logs and fix the problem" is Developing.

## Part 12: The 30-minute grading walkthrough

Grade the repository, not the presentation (the panel scorecard covers F1–F3). Keep `rubric.md` open; `tests/expected-values.md` and `tests/rls-ols-matrix.md` are the student's claims, which you spot-check.

| Minute | Do | Rubric | Pass looks like |
|---|---|---|---|
| 0–2 | `tree -L 2` on the folder; `git log --oneline | wc -l`; `cat .gitignore`; `git ls-files | grep -i cache.abf`; `git grep -i -E "client_secret|password" -- ':!*.md'` | D5, C1 cap | Structure as in the brief; ≥10 commits; no cache; grep hits only variable names |
| 2–7 | Open `docs/architecture.md`. Eight sections? Options table: count options, scan cells for evidence vs ticks. Diagram: compare boxes to the model you are about to open. Cost: arithmetic and price date present? Risks: count and check each has a mitigation. | A1–A5 | ≥3 options filled; diagram matches; F SKU with arithmetic; ≥6 risks |
| 7–12 | Open `Meridian-L3-Capstone.pbip` (Desktop). Model view: storage modes (WebSessions DQ, agg Import hidden, Dates/Device/Channel Dual). **Manage aggregations** on `WebSessions_Agg`: registered? Cards on a scratch page: Total Revenue, Net Revenue, Sessions, Conversion Rate, Web Revenue Attributed, Units On Hand. Incremental refresh dialog on Sales: 5 years / 1 month. | B1 (counts), B2, B3, B5 | Modes right; 6 of 6 values; policy on |
| 12–16 | Scratch visuals: matrix Year × Time Calculations (2026 PY $11,815,659.61); cohort matrix (2024-01 → 164, month 3 → 15); ABC table (130/96/117); currency slicer EUR 2025 (11,309,440.71); Org hierarchy (Catherine King $9,223,765.26). Open `tests/bpa-report.txt`: errors = 0; warnings justified? | B4, C3 | Five patterns correct; BPA 0 errors |
| 16–19 | **View as**: catherine.king (Region Manager): Total Revenue $9,223,765.26, a table with Customers[Email] errors; marcus.oyelaran (Executive): full and Email renders; nobody@: blank. Compare with `tests/rls-ols-matrix.md`. | C1, C2 | Three re-tests agree |
| 19–22 | Fabric (or screenshots in the repo): lakehouse tables and counts; partitions screenshot or TE2 partition list (sums to 169,502); DAX Studio hit/miss evidence; pipeline Dev → Test → Prod with rules; certification badge. Offline: `governance/pipeline.md` and `automation/README.md`. | B1, B2, B3, D4 | Evidence present and consistent |
| 22–25 | `automation/`: open each script; find the auth block (env/Key Vault), the poll loop, exit code, dry-run switch; `logs/`; `inventory.csv` columns; the pipeline JSON or `nightly.yml` with cron and failure step. | D1–D3 | Three scripts, dry-run, schedule, failure path |
| 25–27 | `reports/`: open the thin report (status bar: live connection; Transform data greyed); page 2 Mobile 174,078; `Store-PnL.rdl` in Report Builder: parameters cascade; run for S013 / 2025: total $182,726.87, Footwear green. Subscription screenshot. | E1–E3 | Values match; subscriptions present or documented |
| 27–29 | `governance/`: three docs present; tenant table 10–12 rows with reasons; standards match the build. `docs/runbook.md`: one page, three scenarios, real object names. | C4, F4 | Specific, not generic |
| 29–30 | Reconcile the panel scorecards into F1–F3; write the three ranked fixes. | F1–F3 | |

Typical distribution: strong students separate on A1/A5 (evidence-based options and real arithmetic) and F2 (naming the rejected alternative); most lose points on C1 (WebSessions left unsecured and unmentioned), D2 (a schedule with no failure path) and A4 (no refresh-to-subscription dependency). Students who built the Direct Lake experiment and reported a measured fallback or cold/warm difference almost always score Exemplary on F2.

Feedback template for the three ranked fixes:

1. e.g. "The options table compares Import and composite but Direct Lake is a one-liner with no fallback discussion; add the guardrail, the fallback behaviour and a cold/warm measurement from a Direct Lake model on gold (A1 +2, F2 +1)."
2. e.g. "`refresh.ps1` reads the secret from a literal on line 12; move it to `$env:MERIDIAN_CLIENT_SECRET` and rotate the secret now (C1 cap lifted: +3, D1 +2)."
3. e.g. "The nightly workflow has no failure step and the 07:00 subscription is independent of it; add an on-failure notification and document the Run-now recovery in the runbook (D2 +1, A4 +1, F4 +1)."
