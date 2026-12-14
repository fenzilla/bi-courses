# Capstone project brief: Meridian Executive Analytics

**Course:** Tableau · Level 2 · Module 12 (capstone)
**Time:** self-paced 6–8 hours; in class 2 × 3-hour working sessions plus homework
**Stakeholder request:** Dana Whitfield, CEO, asks: "One secured workbook for the whole leadership team: targets, returns, stock and customers, not just sales, and each regional manager sees only their region."
**You will build:** five fixed-size dashboards and a story in one published, row-level-secured, performance-tuned Tableau workbook on the multi-fact Meridian model, with at least 8 LOD expressions, 6 advanced table calculations, 6 advanced chart types, a layered map, a forecast, a cluster, set and parameter actions with dynamic zone visibility, plus a findings memo and a one-page data source document
**Start from:** `Meridian-L2-M11.twbx` (or see *Rejoining* in section 4)
**Save as:** `Meridian-L2-Capstone.twbx`

---

## 1. The request

Four stakeholders wrote to the analytics team in the same week. Dana collected the notes and sent them on with one line: "Build this once, properly, and I will stop getting four different numbers for the same thing."

### 1.1 Dana Whitfield, CEO

> I liked the Level 1 workbook. Now I want the one that runs the Monday meeting. One **Executive** page: revenue, margin, orders and online share for the year to date with an arrow telling me whether each is up or down on the same months last year, the rolling 12-month trend, and a forecast for the next six months so we can talk about Christmas before it happens. When I click a KPI the trend below should switch to that measure. I want the whole thing as a story I can step through in the meeting, and I want each regional manager to open the same link and see only their region. Marcus and I see everything.

### 1.2 Marcus Oyelaran, VP Retail Operations

> Two things. **Sales against target.** Lena's targets are by store, category and month. Show me attainment by year, by region, by category, and every store as a bullet against its target. Which stores are furthest behind, and are the three new stores catching up? I also want to click a region on the map, add it to a selection and watch the category mix for that selection update without the rest of the dashboard disappearing. **Inventory.** Sam's snapshot table is month-end stock per store and product. Tell me how many units we hold right now, how that moves through the year, how many store-product combinations are below their reorder point, and how much of the stock sits in the web warehouse. And please do not SUM the snapshots; the last person who did that reported ten million units.

### 1.3 Lena Okafor, Finance Controller

> Targets and returns are my numbers, so get them right. Attainment is actual divided by target, both summed to the same grain, never an average of percentages. Refunds come off revenue; I want refunds as a percent of revenue by category, and returns as a percent of order lines, and I want to see both the count and the dollars. The returns table carries Order Line ID and the temptation is to join it to Sales; relate it to the dimensions instead, as Module 1 did, and if your model double-counts a single return or drops a single sale I will find it. Fiscal year starts 1 October: FY2026 attainment please, not just calendar. And the workbook must open in under five seconds on the Cloud site; the last one took twenty.

### 1.4 Priya Natarajan, Head of E-commerce

> Customers. Online passed 49% of revenue this year and I want to know who those customers are. How many have bought more than once, how much of each year's revenue comes from customers we acquired that year versus customers we already had, what the average basket looks like, how lifetime value is distributed, and which product leads each subcategory so merchandising can feature it. Which customers have ever returned something? And I would like a calendar of daily revenue for 2025 so I can see what Black Friday and the December weekends really did.

## 2. Required deliverables

### 2.1 The workbook: `Meridian-L2-Capstone.twbx`

**Five dashboards, named exactly, in this order on the tabs, plus one story.** Every dashboard is fixed size 1400 × 900 (Dana reads on a laptop; no phone layout is required at Level 2, a Tablet layout on *Executive* is an optional extra).

| # | Dashboard | Owner | Must answer | Minimum content |
|---|---|---|---|---|
| 1 | **Executive** | Dana | YTD health, trend, forecast | 4 **KPI tiles with ▲▼ arrows** (Revenue, Margin %, Orders, Online share: 2026 Jan–Oct vs 2025 Jan–Oct); a **Rolling 12M** line (WINDOW_SUM); a trend sheet whose measure is set by a **parameter action** from the KPI tiles; a **forecast** of monthly revenue 6 months ahead with prediction bands; a **Running Max** / record-month indicator |
| 2 | **Sales vs target** | Marcus, Lena | Attainment at every grain | Attainment % by Year (incl. **FY2026**); attainment by Region and by Category for a selected year; a **bullet graph** of every store vs its 2025 target; a **waterfall** of 2025 month-on-month revenue change; a **map with two layers** (filled States by revenue, store points sized by revenue, coloured by attainment); a **set action** from the map that adds regions to a *Selected Regions* set and drives a proportional-brushing category bar; a **Year** parameter or filter |
| 3 | **Products & returns** | Lena, Dana | What sells, what comes back | **Pareto** of products with the 80% line; **bump chart** of category rank by year; return rate (returns ÷ lines) and refund % of revenue by Category; return **Reason** breakdown; **top product per subcategory** (nested LOD); **dynamic zone visibility**: a parameter toggles between a Subcategory bar chart and a detail table in the same zone |
| 4 | **Inventory** | Marcus | Stock now and over time | Units on hand at the **latest snapshot** (LOD, not SUM); units by month-end as a line; units by Category and by Region at the latest snapshot; count and list of store-product pairs **below reorder point**; WEB share of units; a **cluster** of physical stores (k = 3 on revenue, AOV, units) saved as a group and shown on the store list |
| 5 | **Customers** | Priya | Who buys, who returns | Customers acquired per **cohort year**; **new vs returning** revenue by year; **repeat purchase rate**; **lines and units per order**; **CLV bands** with a threshold parameter; **ever returned** share (cross-fact LOD); a **calendar heat map** of daily revenue 2025; a **3-month moving average** on monthly revenue |

**A story named *Meridian in six points*** with exactly six story points, one per memo finding, each using one of the dashboards or a worksheet with a one-sentence caption that states the finding.

**Level of Detail expressions.** At least **8**, in a Data pane folder called *LOD*. Each used on a dashboard. The eight the walkthrough grades, with expected values when nothing is filtered:

| # | LOD | Pattern | Expected |
|---|---|---|---|
| L1 | First Order Date / Cohort Year | `{FIXED [Customer ID] : MIN([Order Date])}` | 22,726 customers have one; Cohort 2025 = **1,892** customers |
| L2 | Customer Status (new vs returning) | FIXED year compared to order year | 2025: New **$1,448,347.65** · Returning **$10,367,311.96** |
| L3 | Order Value | `{FIXED [Order ID] : SUM([Line Total])}` | orders over $1,000 = **12,367** (39.1% of revenue) |
| L4 | Repeat Purchase Rate | `{FIXED [Customer ID] : COUNTD([Order ID])}` ≥ 2 | **92.2%** (20,959 of 22,726) |
| L5 | Lines per Order (basket) | `{FIXED [Order ID] : COUNT([Order Line ID])}` | **1.56** lines, **1.93** units per order |
| L6 | Customer Lifetime Revenue + CLV Band | `{FIXED [Customer ID] : SUM([Line Total])}` | $2k–5k band: **9,510** customers, **$29,625,640.81** |
| L7 | Top Product per Subcategory | nested `{FIXED [Subcategory] : MAX({FIXED [Subcategory],[Product Name] : SUM(...)})}` | Kayaks → Expedition Kayak 960 **$662,568.73**; 35 winners |
| L8 | Returns per Customer (cross-fact) | `{FIXED [Customer ID (Customers)] : COUNT([Return ID])}` (the Customers table's key, which both facts reach) | **9,483** customers ever returned (41.7% of buyers) |

Two more are needed by the brief and count toward the Exemplary level: **Latest Snapshot** `{FIXED : MAX([Snapshot Date])}` for inventory (units at 2026-10-31 = **134,219**) and a **Store Target Attainment** that divides sums, not percentages.

**Advanced table calculations.** At least **6**, each with Compute Using set deliberately, in a folder *Table calcs*:

| # | Table calc | Expected |
|---|---|---|
| T1 | Rolling 12M Revenue `WINDOW_SUM(SUM([Line Total]), -11, 0)` | Oct 2026 = **$13,068,366.99** |
| T2 | YoY % by `LOOKUP(…, -12)` on a monthly axis | Jan 2025 = **20.03%**; Oct 2026 = **15.70%** |
| T3 | Rank: `RANK_DENSE` category rank by year (bump) and Rank within Region | Water Sports = 1 every year; Grand Rapids = 1 in Central |
| T4 | Pareto: `RUNNING_SUM(SUM / TOTAL)` on products | **172** products reach 80% (by Product ID); 69 reach 50% |
| T5 | 3-Month Moving Average `WINDOW_AVG(…, -2, 0)` | Oct 2026 = **$1,138,876.64** |
| T6 | Running Max `RUNNING_MAX` + record flag | **13** record months; latest Jul 2026 **$1,667,118.48** |

**Advanced charts.** At least **6** of these: bump chart, waterfall (Gantt bar + running sum), Pareto (dual axis), bullet graph, calendar heat map, KPI tiles with ▲▼ arrows. Slope, Gantt, lollipop or sparklines may be added but do not replace these six.

**Map with layers.** One map sheet with at least two marks layers: a filled map of physical-store States by revenue (27 states; CA **$3,095,628.83** top) and store points sized by revenue. Online revenue has no geography; show it in a caption.

**Analytics.** One **forecast** (monthly revenue, 6 months, exponential smoothing with seasonality, prediction interval shown) and one **cluster** (physical stores, k = 3, on SUM(Line Total), AOV and SUM(Quantity)), saved as a group named *Store Cluster*.

**Interactivity.** At least one **set action** (map or bar → *Selected Regions* set → proportional brushing), at least one **parameter action** (KPI tile → *Trend Measure* parameter), and **dynamic zone visibility** (a Boolean or parameter shows one container and hides another). Plus the ordinary filter and highlight actions you need. All actions named.

**Row-level security.** The *Meridian Sales* data source carries a **data source filter** built from `security_region_access.csv` exactly as in Module 11: the table cross-joined into the Stores physical layer, its fields named *Email* and *Entitled Region*, and the Boolean `RLS Filter` (`[Email] = USERNAME() AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")`) kept True, so that the signed-in user sees only their entitled region and rows with *All* see everything. Tested with **Filter as User** (status bar, after signing in to Tableau Cloud) for each of the five regional managers: Catherine King must see **$9,223,765.26**, Kari Anderson **$4,652,022.13**, Stacie Ross **$6,130,369.16**, Luis Brown **$8,720,854.58**, Benjamin Garcia **$21,886,208.83**; Marcus and Dana **$50,613,219.96**. Tableau Public users: build the filter, document that Public has no user identity, and show the five filtered totals with a *Test User* parameter instead.

**Performance.** Extract (aggregate where a dashboard allows it), unused fields hidden, no more than 3 quick filters per dashboard, no sheet over 5,000 marks, fixed size, **Workbook Optimizer** run from the publish dialog with every rule in *Passed* or *Needs review* with a written justification; none in *Take action*. A before/after note from Performance Recorder on *Executive* (the brief's budget is 5 seconds on Cloud).

### 2.2 Beyond the workbook

**Published to Tableau Cloud** (the dev site from Module 11, project *Meridian Analytics (Dev)*), sheets as tabs, extract embedded, with a **subscription** (Dana, weekly Monday 07:00, *Executive* as image + PDF) and a **data-driven alert** (on *Sales vs target*: when any month's attainment on the continuous axis drops below 90%, or on *Executive*: when monthly revenue falls below $600,000). Screenshots are not required; the grader signs in. **Tableau Public alternative:** publish hidden, and submit `publishing-plan.md` describing the Cloud project, permissions, RLS test, schedule, subscription and alert you would configure, with the exact menu paths.

**Findings memo: `Findings-memo.pdf` (or `.docx`).** One page to Dana, copied to Marcus, Lena and Priya. **Six** numbered insights, one per dashboard plus one for the forecast or the customers' cohorts, each with at least one figure from the workbook. Caveats: 2026 is Jan–Oct; the forecast is a model, not a plan; data is synthetic.

**Data source documentation: `Data-source.md` (one page).** Tables and grains, relationships and keys, the Category bridge, which fields are hidden, the RLS filter and how to test it, the extract and refresh schedule, the LOD and table-calc folders with one line each, known limitations (Targets have no product grain; Inventory is semi-additive).

**Self-check: `Self-check.md`** from `rubric.md`, filled in honestly with one line of evidence per criterion.

## 3. Constraints

1. **Data.** `L1-core/` and `L2-analyst/` only, plus `L3-enterprise/stores.geojson` if you want spatial points (optional). No `web_sessions.csv` or exchange rates; they are Level 3.
2. **One data source** for the five fact and dimension tables, built with relationships (the Module 1 model). A second data source is allowed only for a blended budget sheet, and must be documented.
3. **Numbers must match** `shared-data/REFERENCE_NUMBERS.md` and this brief. The grader verifies at least ten.
4. **Attainment is a ratio of sums.** `SUM([Line Total]) / SUM([Target Revenue])`, never `AVG` of a row-level ratio. Lena will check the Online row: 2025 = **96.54%**.
5. **Inventory is never SUMmed across snapshots.** Use the latest-snapshot LOD or a last-value table calc; the walkthrough shows both.
6. **No SCRIPT_ functions, extensions, or TabPy.** Forecast and clusters come from the Analytics pane.
7. **Your own work.** Reusing your Modules 1–11 workbooks is expected; copying another student's is not.
8. **Five dashboards plus the story.** Hide feeder sheets and the Modules 5–10 dashboards.

## 4. Rejoining if you do not have `Meridian-L2-M11.twbx`

Budget about 90 minutes. You need the Module 1 model and a handful of Module 3–5 fields; everything else is built in the capstone.

1. New workbook. **Connect → Text file** → `L1-core/sales_all.csv` (or the 58-file wildcard union). Drag `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` to the logical canvas and relate on ProductID, StoreID, CustomerID, OrderDate = Date. Performance Options **Many to One** toward Sales. Check 169,502 rows and $50,613,219.96.
2. Drag `L2-analyst/returns.csv` onto **Products** (not onto Sales) and accept ProductID = ProductID, then drag the Returns table onto Stores (StoreID), Customers (CustomerID) and Dates (ReturnDate = Date), all Many to One, "Some records match": Returns is a second base table, as in Module 1, with no noodle to Sales. Check COUNT(Return ID) = **12,937** and SUM(Refund Amount) = **$2,828,135.51**; SUM(Line Total) must still be $50,613,219.96.
3. Build `category.csv` (seven rows: the distinct Category values from products.csv) in a text editor or Prep. Relate **Products → Category** on Category and **Targets → Category** on Category; relate `targets_monthly.csv` to **Stores** on StoreID and to **Dates** on TargetDate = Date. Check SUM(Target Revenue) = **$57,267,737** and Attainment 2025 = **93.93%**.
4. Relate `inventory_snapshots.csv` to Stores (StoreID), Products (ProductID) and Dates (SnapshotDate = Date). Relate `employees.csv` to Stores on StoreID. Check Employees = 255.
5. Add `security_region_access.csv` as a physical join inside the Stores logical table, exactly as in Module 11: double-click Stores to open the physical layer, drag the security table in, set the join to **Inner** and give it one clause made of a **join calculation** on each side that types the constant `1` (so the clause reads `1 = 1`). That is a deliberate cross join: every store row meets every security row (40 × 7 = 280 rows), and the data source filter in step 6 keeps only the rows that belong to the signed-in user. Keep the security table's *Email* field name and rename its *Region* to **Entitled Region** so it cannot be confused with the Stores *Region*.
6. **Data Source page → Filters → Add**: filter on the calculated field `RLS Filter = [Email] = USERNAME() AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")`, keep True. Sign in to Tableau Cloud (**Server → Sign In**) so **Filter as User** appears in the status bar.
7. Recreate the Module 3–5 fields you want to carry: First Order Date, Cohort Year, Order Value, Rolling 12M, YoY Monthly, Category Rank, Running Max. Formulas are in section 2 of `solution-walkthrough.md`. Rename the data source **Meridian Sales**, switch to **Extract**, hide unused fields (Data pane menu → **Hide All Unused Fields** after your sheets exist).
8. Load the Meridian palette (`Preferences.tps` from Level 1 Module 10). Check a text table: SUM(Line Total) = $50,613,219.96 and COUNT(Return ID) = 12,937 on the same sheet.

## 5. Submission checklist

- [ ] `Meridian-L2-Capstone.twbx` opens without a data prompt; tabs in order: *Executive*, *Sales vs target*, *Products & returns*, *Inventory*, *Customers*, story *Meridian in six points* (6 points); feeder sheets hidden.
- [ ] One *Meridian Sales* data source: Sales, Returns, Targets, Inventory, Employees, Products, Stores (+security), Customers, Dates, Category; all relationships on the right keys; SUM(Line Total) $50,613,219.96 · COUNT(Return ID) 12,937 · SUM(Target Revenue) $57,267,737 on one sheet.
- [ ] *LOD* folder: ≥ 8 LODs, all on dashboards; values match section 2 (Cohort 2025 = 1,892; repeat 92.2%; orders > $1,000 = 12,367; ever returned 9,483).
- [ ] *Table calcs* folder: ≥ 6 with deliberate Compute Using; Rolling 12M Oct 2026 = $13,068,366.99; Pareto 172 products at 80%; 13 record months.
- [ ] ≥ 6 advanced charts: bump, waterfall, Pareto, bullet, calendar, KPI ▲▼.
- [ ] Map with ≥ 2 layers; forecast with prediction bands; *Store Cluster* group (3 clusters) used on *Inventory*.
- [ ] Set action → *Selected Regions* + proportional brushing; parameter action from KPI tiles; dynamic zone visibility toggle; all actions named (**Dashboard → Actions**).
- [ ] RLS data source filter present; Filter as User tested for 5 managers + 2 *All* users (table in section 2); or Public alternative documented.
- [ ] Workbook Optimizer: nothing in *Take action*; Performance Recorder before/after note; dashboards fixed 1400 × 900; extract; unused fields hidden.
- [ ] Published to Cloud with sheets as tabs; subscription and alert exist (or `publishing-plan.md`).
- [ ] `Findings-memo.pdf` (6 insights with numbers, caveats), `Data-source.md` (1 page), `Self-check.md`.
- [ ] Unfiltered checks: Margin % 46.02% · COUNTD(Order ID) 108,695 · Attainment 2025 93.93% · Units on hand (latest snapshot) 134,219 · Return rate 7.63% · Online share 2026 49.00%.

Zip as `Meridian-L2-Capstone-<YourName>.zip` or upload to the folder your instructor named.
