# Capstone project brief: Meridian Executive Analytics

**Course:** Power BI · Level 2 · Module 12 (capstone)
**Time:** self-paced 6–8 hours; in class 2 × 3-hour sessions plus homework
**Stakeholder request:** Dana Whitfield, CEO, asks: "One secured, trustworthy model and one report that the whole leadership team can run Meridian from: sales against target, what comes back, what we are holding, and who is buying."
**You will build:** a five-page executive report on the full Level 2 model with at least 25 measures, dynamic row-level security, a measured performance budget, a Power BI Project in Git deployed Dev → Test, a six-finding memo and a one-page model document
**Start from:** `Meridian-L2-M11.pbip` (or see *Rejoining* in section 5); section 2.2a lists what that file already contains
**Save as:** `Meridian-L2-Capstone.pbip` (a folder: `Meridian-L2-Capstone.pbip`, `Meridian-L2-Capstone.Report/`, `Meridian-L2-Capstone.SemanticModel/`)

---

## 1. The request

Four people have questions. Every page and every measure you build should answer one of them.

> **From:** Dana Whitfield, CEO
> **Subject:** The Monday pack, properly this time
>
> Last year's sales report was good. Now I want the real picture: revenue *after* returns, how we are doing against the targets Lena and Marcus set, what we are sitting on in the stores, and who is buying. One report, five pages, numbers I can trust, and each regional manager seeing only their own region without me having to think about it. Tell me the six things that matter in one page.

> **From:** Marcus Oyelaran, VP Retail Operations
>
> 1. Which stores and regions are beating or missing their monthly targets? I want attainment as a percentage, by store, by region, by month, and I want it to compare like with like: 2026 targets exist to December but we only have sales to October.
> 2. What are we holding? Units on hand at the latest month-end, by region and category, and how many store-product lines are below their reorder point. Do not add up the monthly snapshots; that number is nonsense and I have seen it in a slide before.
> 3. Rank the stores. I want to see the rank move when I change the year.

> **From:** Lena Okafor, Finance Controller
>
> 1. Gross margin % by year and by category, and the margin *after* refunds. I believe refunds cost us more than five percent of revenue.
> 2. Fiscal-year-to-date revenue (our year starts 1 October), FY2026 total, and a rolling twelve months. The "2026 is down 9%" line has to stop: compare January–October with January–October.
> 3. The impact of returns: return rate by category, refunds as a share of revenue, and which categories carry the problem. Give me net revenue as a first-class number everywhere revenue appears.

> **From:** Priya Natarajan, Head of E-commerce
>
> 1. Online share of revenue by year and by month. I said it would pass 50% in 2027; did it happen earlier?
> 2. Promo effectiveness: for each code, revenue, discount cost, margin and whether promo baskets are any bigger or get returned more. Let me play with a discount scenario and see projected revenue move.
> 3. New versus returning customers in 2025: how many of each, and how much revenue each group brought.

## 2. Required deliverables

### 2.1 The semantic model (in `Meridian-L2-Capstone.SemanticModel/`)

Your M11 model, audited and cleaned. It must contain exactly these tables and nothing else:

| Table | Grain | Source |
|---|---|---|
| Sales | order line (169,502) | `sales_all.csv` |
| Returns | return (12,937) | `returns.csv` |
| Targets | store × category × month (16,800) | `targets_monthly.csv` |
| Inventory | store × product × month-end snapshot (147,320) | `inventory_snapshots.csv` |
| Products, Stores, Customers, Employees | dimensions (343 / 40 / 24,000 / 255) | L1-core and L2-analyst CSVs |
| Category | 7 rows, DAX `DISTINCT ( Products[Category] )` | calculated table |
| Dates | 1,826 rows, DAX, **marked as date table**, fiscal columns | calculated table |
| Security Region Access | 7 rows, hidden, related to nothing (Module 10) | `security_region_access.csv` |
| `_Measures` | measure home | empty table |
| Time Calculations | calculation group, six items: Current, PY, YoY %, YTD, Rolling 12M, FYTD (Module 07) | Model view |
| Measure Selector, Dimension Selector, Discount Scenario, Region Selector | field parameters, what-if parameter and the disconnected TREATAS selector (Module 07) | calculated tables |

Remove the teaching leftovers before you start: the `Top 10 Products` calculated table (Module 07), `Online Categories` and the `Top N` parameter table if you built them (Module 04 stretch), `Sales_Agg` and `WebSessions` (Module 09 stretch), any `Diagnostics_` or `Db_Sales` query (Module 02), the six `Bad …` measures (Module 09), `Who Am I` (Module 10) and anything with "Wrong" in its name (Module 03). Module 03's inspector measures and Module 05's teaching measures may stay if they are formatted and listed in your measure dictionary.

Rules: every relationship many-to-one, **single direction**, from a dimension to a fact; Targets reaches Products only through Category (Products → Category ← Targets); Returns relates to Dates on ReturnDate and to Products, Stores and Customers directly, and is **not** related to Sales (Module 01's rule; Module 08's `Sales[Was Returned]` reaches it with LOOKUPVALUE on OrderLineID); Inventory relates to Dates on SnapshotDate; Sales[ShipDate] → Dates inactive. No bidirectional relationships anywhere (the one Module 1 "legitimate use" is not needed here). Security Region Access relates to nothing. Foreign keys and technical columns hidden; `OrderLineID`, `ReturnID` and `SnapshotDate` columns may be hidden if you do not use them in visuals.

### 2.2a What you inherit from Modules 01–11

Your `Meridian-L2-M11.pbip` already holds most of what the rubric checks. Use these names exactly; the grader looks for them, and renaming a measure that a later module referenced breaks the chain for anyone who rejoins from your file.

| From | Measures in `_Measures` | Other artefacts |
|---|---|---|
| Level 1 / starter | Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Line Count, Customer Count, Average Order Value (DIVIDE), Lines per Order, Average Discount, Revenue per Customer; a Level 1 capstone file also has Online Revenue, Online Share, Selected Store, Overview Title, Channel Title | Sales, Products, Stores, Customers; DAX `Dates` (marked, `Calendar` hierarchy, fiscal columns); inactive `Sales[ShipDate]` relationship; `_Measures` |
| 01 Modeling II | Return Count, Refund Amount, Return Rate, Target Revenue, Attainment %, Employee Count (the naive `Units On Hand (naive, do not use)` was deleted in Module 06) | Returns, Targets, Category (`DISTINCT`), Employees (+ `Path`, `Level`), Inventory; Stores from `stores_with_managers.csv`; optional `Stores[Store Manager]` |
| 02 Power Query | — | `fnCleanText`, `fnParseDate`, `fnNormalizeSales`; `RangeStart`/`RangeEnd` and the `FilterRange` step; load-disabled `Lab2 Staging` group |
| 03 Evaluation context | Customer Rows, Rows In Context, Categories In Context, Is Category Filtered, Selected Year, Avg Line Revenue (and its Wrong twin, to delete), Avg Product Revenue, Avg Customer Revenue, optionally Revenue per Order | `Sales[Category]`, `Products[Product Revenue]` (and optionally `Product Revenue X`), `Customers[First Order Date]`, `Customers[Order Count]` |
| 04 CALCULATE | Revenue All Categories, % of Total Revenue, % of Category (parent), % of Visual Total, Online Revenue, Store Revenue, Online Share %, Water Sports Revenue, Water Sports Revenue (Keep), Revenue by Ship Date, Ship vs Order Difference, Target Revenue via Products, Revenue Ignoring Products, Category Rank, Store Rank in Region, Top 10 Products Revenue, Top 10 Products Share %, Attainment % (Stores only); optionally Top N Products Revenue | optional `Top N` parameter table |
| 05 Iterators | Discount Amount, Gross Revenue, Discount %, Average Order Value (X), Median Order Value, Max Order Value, Average Basket Lines, Weighted Avg Discount, Revenue of Orders over $1,000, Orders over $1,000, Average Product Revenue, Top 3 Categories (Margin %, Discount % and Average Order Value (X) refactored with VAR) | — |
| 06 Time intelligence | Revenue PY, Revenue YoY, Revenue YoY %, Revenue Prev Month, Revenue MoM %, Revenue YTD, Revenue YTD PY, Revenue YTD YoY %, Revenue FYTD, Revenue QTD, Revenue MTD, Revenue Rolling 12M, Revenue PY (to date), Revenue YoY % (to date), Units On Hand, Units On Hand (LASTDATE), Units On Hand (LNBV), Avg Monthly Revenue | **Time Intelligence** page |
| 07 Table functions | Projected Revenue, Revenue Delta vs Actual, Revenue for Selected Regions; generated `Discount Scenario Value` | calculation group **Time Calculations** (Current, PY, YoY %, YTD, Rolling 12M, FYTD); `Measure Selector`, `Dimension Selector`, `Discount Scenario`, `Region Selector`; teaching table `Top 10 Products` (remove) |
| 08 Visual calcs and AI visuals | Analytics Title, Analytics Subtitle (optionally Attainment Colour) | `Sales[Was Returned]`, `Sales[Discount Band]`, `Stores[StoreID (clusters)]`; **Analytics** page with its visual calculations |
| 09 Performance | Top Product Revenue, Discounted Revenue (the six `Bad …` measures deleted; optional Revenue (Agg)) | Fixed decimal money columns; `Customers[BirthDate]` removed; **Operations Overview** page; `perf_before.json` |
| 10 Security | (Who Am I deleted; optional Customer Email (masked)) | hidden, unrelated `Security Region Access`; roles **Region Manager** (dynamic, `All` handled), **Store Manager** (hierarchy), **Executive** (no filter); optional OLS on `Customers[Email]` |
| 11 Lifecycle | Net Revenue | PBIP with Git history, `.gitignore`, description on Total Revenue, `Meridian Analytics` pipeline, thin report `Meridian Exec (thin)` |

The measures the capstone adds on top are marked **new** in 2.2: Refund % of Revenue, Net Margin %, Target Revenue To Date, Attainment % To Date, Inventory Value at Cost, Lines Below Reorder Point, Promo Revenue %, New Customers, Returning Customers (and New Customer Revenue if you want it).

### 2.2 At least 25 explicit measures

All in `_Measures` (the calculation group and visual calculations do not count towards 25). All formatted. The list below is the minimum set the grader checks; the walkthrough gives DAX and expected values for every line. Add more if a page needs them.

| Group | Requirement | Expected (no filters unless stated) |
|---|---|---|
| Base | Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Customer Count | $50,613,219.96 · $27,320,441.90 · $23,292,778.06 · 46.02% · 210,224 · 108,695 · 22,726 |
| Returns | Refund Amount, Return Count, Return Rate (returns ÷ order lines) (Module 01), **Net Revenue** (revenue − refunds, Module 11); **new:** Refund % of Revenue, Net Margin % | $2,828,135.51 · 12,937 · 7.63% · $47,785,084.45 · 5.59% · 40.43% |
| Targets | Target Revenue, Attainment % (Module 01); **new:** Target Revenue To Date, Attainment % To Date | $57,267,737.00 · 88.38% (2025: 93.93%) · $55,455,937.00 · 91.27% (2026: 94.03%) |
| Time intelligence (≥4) | Revenue PY, Revenue YoY %, Revenue YTD, Revenue FYTD (year end 30 Sep), Revenue Rolling 12M, Revenue PY (to date), Revenue YoY % (to date) (all Module 06) | 2026: PY $11,815,659.61 · YoY −8.96% · FY2026 $12,961,664.15 · R12M at Oct 2026 $13,068,366.99 · PY (to date) $9,504,432.82 · YoY (to date) 13.18% |
| Semi-additive | **Units On Hand** (closing balance, Module 06); **new:** Inventory Value at Cost, Lines Below Reorder Point | 134,219 · $17,816,788.44 · 69 (at 2026-10-31) |
| % of total and ranking | % of Total Revenue (categories), Category Rank (Module 04) | Water Sports 39.20%, rank 1 |
| Iterator | **Average Order Value (X)** = AVERAGEX over orders (Module 05; Level 1's DIVIDE `Average Order Value` stays alongside and reads the same) | $465.64 |
| Channel & promo | Online Share % (Module 04), Discount Amount (SUMX of Quantity × UnitPrice × Discount, Module 05); **new:** Promo Revenue % | 43.24% · $3,982,066.65 · 47.13% |
| Customers | **new:** New Customers, Returning Customers | 2025: 1,892 · 13,341 |
| What-if | Projected Revenue driven by the **Discount Scenario** parameter (Module 07) | $54,595,408.07 at 0%; $49,135,867.26 at 10% |

Plus:

- The **calculation group** *Time Calculations* (Module 07: Current, PY, YoY %, YTD, Rolling 12M, FYTD) applied in at least one visual to **≥3 base measures** (e.g. Total Revenue, Net Revenue, Units Sold), with a dynamic format string so YoY % shows as a percentage.
- **≥2 visual calculations** (e.g. `RUNNINGSUM` of monthly revenue; `RANK` of stores; `MOVINGAVERAGE`).
- One **field parameter** switching the measure shown: extend Module 07's `Measure Selector` so that it offers at least Total Revenue, Net Revenue, Gross Margin and Units Sold; Module 07's `Dimension Selector` (Category / Region / Brand / Segment) is optional here.
- The **what-if parameter** *Discount Scenario* (Module 07: 0–30%, step 1%, default 10%) with its slicer on the Customers page.

### 2.3 The report: five pages, named exactly, in this order

| # | Page | Answers | Minimum content |
|---|---|---|---|
| 1 | **Executive summary** | Dana | KPI cards for Total Revenue, Net Revenue, Margin %, Attainment % To Date, Online Share %, Units On Hand; a monthly trend with the *Time Calculations* group on the columns of a matrix (Current / PY / YoY %) for ≥3 base measures; Year slicer; the field-parameter visual |
| 2 | **Sales vs target** | Marcus 1 & 3, Lena 2 | Attainment % by month (actual vs target columns + attainment line); attainment by region; store table with Total Revenue, Target Revenue To Date, Attainment % To Date and a **visual-calculation RANK**; Revenue FYTD, Revenue Rolling 12M and Revenue YoY % (to date) cards; a Fiscal Year slicer |
| 3 | **Products & returns** | Lena 1 & 3, Tomás's domain | Revenue, Net Revenue and Margin % / Net Margin % by category; Return Rate and Refund % of Revenue by category; returns by Reason; % of Total Revenue and Category Rank in a table; a decomposition tree of Refund Amount by Category → Subcategory → Reason (Module 08) |
| 4 | **Inventory** | Marcus 2 | Units On Hand by Region and by Category at the selected month-end; Units On Hand by month (line, showing the closing-balance pattern); Lines Below Reorder Point card and table; Inventory Value at Cost card; a Date slicer (month) |
| 5 | **Customers** | Priya 1–3 | Online Share % by year and by month (visual calc **RUNNINGSUM** or **MOVINGAVERAGE** on one of them); promo table (code, Revenue, Discount Amount, Margin %, Return Rate, Average Order Value (X)); Discount Scenario slicer + Projected Revenue card; New vs Returning Customers 2025 with their revenue; Average Order Value (X) |

Keep Module 8's analytics features where they fit (key influencers, smart narrative, anomaly detection, forecast): at least **two** of them must appear somewhere in the five pages. Insight titles and alt text on every visual, Meridian theme, nav buttons, synced Year slicer: everything Level 1 required still applies.

### 2.4 Security

The three Module 10 roles, carried forward under their exact names, all filtering **Stores** so that Sales, Returns, Targets, Inventory and Employees follow:

- **Region Manager** (dynamic): `USERPRINCIPALNAME()` looked up in the hidden, unrelated `Security Region Access` table; a user sees the region(s) listed against their email, a user whose row says `All` (Marcus, Dana) sees everything, and an unknown email sees nothing.
- **Store Manager** (hierarchy): `PATHCONTAINS` on `Employees[Path]`, with the second filter on Stores so that revenue follows the manager's subtree.
- **Executive**: no filter; the explicit "everything" role that makes role union work in the Service.

Test with **Modeling → View as** → *Region Manager* + Other user for all seven emails in `security_region_access.csv` plus one unknown email, and record Total Revenue, Net Revenue and Units On Hand for each in your model document (the RLS test matrix). The expected numbers are in the walkthrough; the grader re-runs three of them. Object-level security (Module 10 Part E) is optional and not graded.

### 2.5 Performance budget

Measured on the lab machine with **Optimize → Performance Analyzer**, after **Clear cache** (or a fresh open) and **Refresh visuals**, with no slicer selected:

| Budget line | Limit | How you prove it |
|---|---|---|
| Any single visual, total duration | ≤ 1,500 ms | Performance Analyzer export (`PerformanceAnalyzer.json`) committed to the repo, or a screenshot per page |
| Any single DAX query | ≤ 1,000 ms | same export, *DAX query* line |
| Semantic model size on disk | ≤ 40 MB (`cache.abf` inside `.SemanticModel/.pbi/`, or the size Desktop reports) | stated in the model document; the reference solution is well under this |
| Bidirectional relationships | 0 | Model view |
| Calculated columns on fact tables | 0 new ones (Module 8's `Was Returned` and `Discount Band` on Sales are allowed) | model document |
| Visuals per page | ≤ 12 | count |

If a visual breaches 1,500 ms, fix the measure (Module 9 patterns: no `FILTER` over a whole fact table, no nested iterators, `DIVIDE` instead of `IF`), not the visual. Document any budget line you could not meet and why.

### 2.6 Lifecycle: Git and a pipeline

1. The project is saved as **PBIP** and committed to a Git repository (local is fine) with **≥5 commits** whose messages describe real steps ("Add Net Revenue and return measures", "Fix Attainment % To Date for partial 2026", "RLS test matrix verified", …). The grader reads `git log --oneline`.
2. `.gitignore` excludes `.pbi/cache.abf` and `.pbi/localSettings.json`.
3. A **deployment pipeline** with at least **Dev → Test** stages: the model and report published to *Meridian Analytics (Dev)*, deployed to Test, with a **deployment rule** on the Test stage for the `DataFolder` parameter (Module 11). Submit a screenshot or the pipeline URL.

**Offline alternative (same points):** if you have no Fabric/Pro workspace, write `pipeline-notes.md` (half a page): the two workspaces you would use, what the rule on `DataFolder` would be set to, the exact UI path to create the pipeline and the rule, and how you would verify the Test copy refreshes. Git with ≥5 commits is still required; it needs no licence.

### 2.7 The findings memo

One page (≤500 words), PDF or DOCX, titled *Meridian Executive Analytics: six things to know*, addressed to Dana with Marcus, Lena and Priya copied. Six numbered insights, each a claim in plain English followed by the numbers that support it, with at least one insight for each of the four stakeholders. End with a *Caveats* line: date range 1 Jan 2022 – 31 Oct 2026; 2026 is ten months; targets exist to Dec 2026; returns are dated by return date; inventory is month-end snapshots.

### 2.8 The model document

One page, `Model-documentation.md` (or PDF), with three sections:

1. **Tables**: name, grain, row count, source, refresh notes.
2. **Relationships**: a table (from, to, cardinality, direction, active) or a labelled diagram description; a sentence on why Targets goes through Category.
3. **Measure dictionary**: every measure in `_Measures` with its business definition in one line (not the DAX) and its format; the calculation-group items; the RLS test matrix; the model size and the Performance Analyzer maximum.

### 2.9 The self-check

Fill in the self-check at the bottom of `rubric.md` and submit it as `Self-check.md`. Omitting it costs 2 points under Performance & lifecycle (submission completeness).

## 3. Constraints

1. **Sources:** only the files in `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/`. No Level 3 files (`web_sessions.csv`, `exchange_rates.csv`), no manual tables other than `_Measures`, `Security` from the CSV, and the calculated/parameter tables listed.
2. **Techniques:** Levels 1–2 only. No DirectQuery, composite models, user-defined aggregations, Python/R visuals or custom visuals from AppSource (those are Level 3 or outside the course). Object-level security (Module 10 Part E, Tabular Editor) is allowed but not graded. Preview features that Module 7 or 8 taught (DAX UDFs, newer visual-calculation functions) are allowed but must be labelled in the model document.
3. **Correctness first:** every number the grader checks must match `shared-data/REFERENCE_NUMBERS.md` or the walkthrough's computed values within rounding.
4. **Your own work.** Your earlier labs, the course decks, Microsoft Learn and your notes are all allowed; another student's files are not.
5. **Five pages.** Hidden drill-through and tooltip pages are allowed and do not count; more visible pages cost design points.

## 4. Build order (recommended)

1. Open `Meridian-L2-M11.pbip`; **Save as** `Meridian-L2-Capstone.pbip`; `git init`, `.gitignore`, first commit.
2. Audit the model against 2.1: remove stray tables, check every relationship's direction, confirm Dates is marked, hide keys. Commit.
3. Write the measures in 2.2 group by group; after each group, drop them in a table on a scratch page and compare with the expected values. Commit after the returns/targets group and again after time intelligence.
4. Build pages 1–5 in order; add visual calcs, field parameter, what-if, analytics features. Commit.
5. RLS: create the two roles, run **View as** for the eight users, fill in the test matrix. Commit.
6. Performance Analyzer pass on every page; fix anything over budget; export the JSON. Commit.
7. Publish to Dev, create the pipeline, deploy to Test, set the rule. Write the memo and the model document, fill in the self-check, delete the scratch page, final commit.

## 5. Rejoining if you do not have `Meridian-L2-M11.pbip`

Budget 90 minutes. You will have a thinner model than M11 but everything the rubric checks.

1. Open `Meridian-L1-Capstone.pbix` (or rebuild its star schema from the Level 1 Module 12 brief, section 4: Sales, Products, Stores, Customers, DAX Dates table marked as date table, `_Measures` with the 12 Level 1 measures).
2. **Home → Get data → Text/CSV** for `returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`, `security_region_access.csv` from `shared-data/data/L2-analyst/`. Rename the queries Returns, Targets, Inventory, Employees, Security Region Access.
3. **Modeling → New table**: `Category = DISTINCT ( Products[Category] )`.
4. **Model view** relationships (all many-to-one, single): Returns[ProductID] → Products; Returns[StoreID] → Stores; Returns[CustomerID] → Customers; Returns[ReturnDate] → Dates[Date] (never Returns → Sales); Targets[StoreID] → Stores; Targets[TargetDate] → Dates[Date]; Targets[Category] → Category[Category]; Products[Category] → Category[Category]; Inventory[StoreID] → Stores; Inventory[ProductID] → Products; Inventory[SnapshotDate] → Dates[Date]; Employees[StoreID] → Stores. Make sure Power BI did not auto-create anything bidirectional.
5. **Model view → Calculation groups → New calculation group** named *Time Calculations* with items Current, PY, YoY %, YTD, Rolling 12M, FYTD (DAX in the Module 7 answer key and in the walkthrough). **Modeling → New parameter → Fields** for the measure selector; **Modeling → New parameter → Numeric range** for Discount Scenario.
6. **Modeling → Manage roles** for the three roles in 2.4 (DAX in the Module 10 answer key).
7. **File → Save as**, choose **Power BI project files (*.pbip)**, name `Meridian-L2-Capstone`. Check a card: Total Revenue = **$50,613,219.96**; Return Count = **12,937**. Continue from build-order step 1 (`git init`).

## 6. Submission checklist

- [ ] `Meridian-L2-Capstone.pbip` folder opens without errors; tables exactly as in 2.1; Dates marked; 0 bidirectional relationships.
- [ ] `_Measures` holds ≥25 explicit measures, all formatted; the ten bold/named minimums are present by those names (or a documented alias).
- [ ] Calculation group *Time Calculations* used on ≥3 base measures in a visual; YoY % formatted as a percentage.
- [ ] ≥2 visual calculations; one field parameter; the Discount Scenario what-if parameter with a working Projected Revenue card.
- [ ] Pages named exactly: *Executive summary*, *Sales vs target*, *Products & returns*, *Inventory*, *Customers*.
- [ ] ≥2 Module 8 analytics features present (decomposition tree counts as one).
- [ ] Roles *Region Manager*, *Store Manager* and *Executive* exist; RLS test matrix for 8 users in the model document.
- [ ] Performance: no visual > 1,500 ms; export or screenshots included; model size stated and ≤ 40 MB.
- [ ] Git repository with ≥5 commits; `.gitignore` excludes the cache; `git log --oneline` included as `git-log.txt`.
- [ ] Pipeline Dev → Test with `DataFolder` rule (screenshot/URL) **or** `pipeline-notes.md`.
- [ ] `Findings-memo.pdf` (or `.docx`): six numbered insights with numbers, one per stakeholder at least, caveats line.
- [ ] `Model-documentation.md`: tables, relationships, measure dictionary, RLS matrix, size and Performance Analyzer maximum.
- [ ] `Self-check.md`.
- [ ] Unfiltered checks pass: Total Revenue $50,613,219.96 · Net Revenue $47,785,084.45 · Return Count 12,937 · Units On Hand 134,219 · Average Order Value (X) $465.64 · Attainment % (2025) 93.93%.

Zip the repository (without `.pbi/cache.abf`) as `Meridian-L2-Capstone-<YourName>.zip` or push it to the remote your instructor named.
