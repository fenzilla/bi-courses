# Power BI Level 1: Foundations (Report Builder)

**Audience:** Excel-literate business users with no Power BI experience.
**Outcome:** build, publish and share a clean, interactive, well-modeled report from files, then prove it in a graded capstone.
**Time:** 12 modules × (60 min lecture + 60–90 min lab + 15 min quiz) ≈ 30 hours, plus a 4–6 hour capstone.
**Tools:** Power BI Desktop (free, latest monthly release, Windows only); a Microsoft Fabric trial or Power BI Pro licence for Modules 11–12 (an offline alternative is provided and graded equally).
**Data:** `shared-data/data/L1-core/` only. Every number in every lab is in `shared-data/REFERENCE_NUMBERS.md`.

The whole level tells one story: you are the new analyst on the analytics team at **Meridian Outfitters**, a fictional US outdoor-gear retailer with 39 stores and a website. Each lab is a request from a named stakeholder, and each lab opens the file the previous lab saved.

## Syllabus

| # | Module folder | Title | Lecture covers | Lab (stakeholder) → deliverable |
|---|---|---|---|---|
| 01 | [module-01-landscape](module-01-landscape/) | The BI landscape and the Power BI ecosystem | What BI is; the get → transform → model → calculate → visualize → share workflow; Desktop vs Service vs Mobile vs Fabric; licensing; the Desktop UI | Dana (CEO) wants one trusted revenue number. Install Desktop, load `sales_all.csv`, card $50,613,219.96, column chart by year → `Meridian-L1-M01.pbix` |
| 02 | [module-02-get-data](module-02-get-data/) | Getting data | Connector gallery; Text/CSV, Excel, Folder (Combine files), Web, ODBC; Navigator; Load vs Transform; Import vs DirectQuery; data source settings; refresh | Sam (IT) hands over the extracts. Queries `Products`, `Stores`, `Customers`, `Dates`, and `Sales` from 58 monthly files (169,502 rows); delete `sales_all` → `Meridian-L1-M02.pbix` |
| 03 | [module-03-power-query-essentials](module-03-power-query-essentials/) | Power Query essentials | The editor; applied steps; data types and locale; rows, columns and text transforms; split/merge; unpivot; profiling; a first look at M | Tomás (Merchandising) sends the raw ERP export. Clean it to 343 rows and make it `Products` (old query → `Products_Original`, load off); unpivot Marcus's budget to `StoreBudget2026` (480 rows) → `Meridian-L1-M03.pbix` |
| 04 | [module-04-power-query-intermediate](module-04-power-query-intermediate/) | Power Query intermediate | Append vs merge; join kinds; conditional and custom columns; `Date.FromText`; Group By; parameters; Reference vs Duplicate; Enable load; folding; the odd file in a folder | Priya (E-commerce) needs one customer list. `DataFolder` parameter on Products and Sales; three staging queries appended into a 24,000-row `Customers`; `CategoryManager` merged into Products → `Meridian-L1-M04.pbix` |
| 05 | [module-05-data-modeling](module-05-data-modeling/) | Data modeling fundamentals | Why one flat table fails; facts, dimensions, grain; star schema; relationships, cardinality, direction; Model view tidy-up | Marcus (Retail Ops) wants numbers that add up. Four many-to-one relationships from Sales; hide keys; formats; data categories; sort by column. 2025 = $11,815,659.61; Water Sports 39.20% → `Meridian-L1-M05.pbix` |
| 06 | [module-06-date-tables](module-06-date-tables/) | Date tables and time basics | Auto date/time trap; date tables in M and DAX; mark as date table; hierarchies; fiscal year (1 October); role-playing dates | Lena (Finance) needs fiscal years. DAX `Dates` table 2022–2026, marked, `Calendar` hierarchy, inactive ShipDate relationship. FY2026 = $12,961,664.15 → `Meridian-L1-M06.pbix` |
| 07 | [module-07-dax-first-measures](module-07-dax-first-measures/) | DAX I: calculated columns and measures | What DAX is; measures vs calculated columns; SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT, DIVIDE; filter context; `_Measures` table; formats and naming | Lena wants margin she can trust. Twelve measures in `_Measures` (Total Revenue … Revenue per Customer); calculated column `Sales[Line Margin]` for comparison → `Meridian-L1-M07.pbix` |
| 08 | [module-08-core-visuals](module-08-core-visuals/) | Core visuals | Choosing a chart; card, bar/column, line, combo, donut, table, matrix, slicer, map; Format pane; conditional formatting; filter scopes and Top N | Marcus wants a Sales Overview. Pages **Overview** (4 cards, monthly line, category bar, store map, Year and Region slicers) and **Products** (matrix, Top 10 bar, brand donut, table) → `Meridian-L1-M08.pbix` |
| 09 | [module-09-interactivity](module-09-interactivity/) | Interactivity | Cross-filter vs highlight; Edit interactions; drill; drill-through; tooltip pages; bookmarks; buttons and navigators; sync slicers; Q&A | Marcus wants it interactive. **Store detail** drill-through (Denver $781,737.50), **Product tooltip** page, `Reset view` and `Water Sports focus` bookmarks, navigation row, synced Year slicer → `Meridian-L1-M09.pbix` |
| 10 | [module-10-report-design](module-10-report-design/) | Report design and storytelling | Audience and purpose; 12-column grid; whitespace; color and contrast; theme JSON; insight titles; mobile layout; accessibility; anti-patterns | Dana wants it readable. Meridian theme; Overview rebuilt on the grid with an `Online Share` card and measure-driven titles; mobile layout; alt text; critique and rebuild the bad **Executive** page → `Meridian-L1-M10.pbix` |
| 11 | [module-11-publish-share](module-11-publish-share/) | Publishing and sharing | The Service; workspaces and roles; semantic model vs report; dashboards; apps; sharing and licensing; scheduled refresh and gateways; endorsement; subscriptions; mobile | Dana wants it on her phone; Sam wants a Dev workspace. Publish to **Meridian Analytics (Dev)**, **Meridian Executive** dashboard with a $50M alert, refresh plan (gateway or SharePoint), **Meridian Analytics** app → published items + `Meridian-L1-M11.pbix` (or the offline plan + PDF) |
| 12 | [module-12-capstone](module-12-capstone/) | Level 1 capstone: Meridian Sales Performance report | Brief, rubric, build order, pitfalls, presenting in five minutes, peer review | Dana wants the whole picture. Four pages (Executive summary · Sales trends · Products & brands · Stores & customers), ≥15 measures with ≥3 new, full interactivity, theme, published, plus a one-page Findings memo → `Meridian-L1-Capstone.pbix` |

Each module folder holds `README.md` (overview and objectives), `deck.json` (the lecture, rendered to `module-XX-<slug>-slides.pptx`), `lab.md` and `quiz.md`; Modules 6, 7 and 10 add a `snippets/` folder with code to copy. Module 12 replaces the lab and quiz with `project-brief.md`, `rubric.md` and `solution-walkthrough.md`.

## Setup

Do this before Module 1 (the Module 1 lab walks through it in detail, including Mac options).

1. **Windows.** Power BI Desktop runs on 64-bit Windows 10 or 11 only. Mac users need Windows in a virtual machine (Parallels Desktop, VMware Fusion, UTM) or a cloud Windows desktop (Windows 365, Azure Virtual Desktop). Give a VM at least 8 GB of RAM.
2. **Power BI Desktop.** Install from the **Microsoft Store** (search "Power BI Desktop", publisher Microsoft Corporation); it updates itself monthly, which keeps you in step with the course. If the Store is blocked, use the 64-bit installer from the Microsoft Download Center and update it yourself. Any 2026 monthly release works.
3. **Data.** Copy `shared-data/data/L1-core/` to a short local path with no spaces and outside any OneDrive-synced folder, for example `C:\Meridian\data\L1-core`. Module 4 stores this path once in a `DataFolder` parameter. Create `C:\Meridian\work` for your `.pbix` files.
4. **Account for Modules 11–12 (optional until then).** Publishing needs a work or school Microsoft account with a Power BI Pro licence or a Microsoft Fabric trial. In the Service (`app.powerbi.com`), open the account manager (your initials, top right) and choose **Start trial** a day or two before Module 11; tenant admins sometimes block self-service trials. Personal accounts (outlook.com, gmail.com) cannot sign in to Power BI. Students without an account complete the graded **offline alternative** in Modules 11 and 12.
5. **Optional extras.** Module 2's stretch goal uses the 64-bit SQLite ODBC driver and `shared-data/database/meridian.db`. Module 11's gateway-free refresh path uses OneDrive for Business or a SharePoint Online site. Module 11 Part E uses the Power BI Mobile app on a phone.
6. **Rendering the decks (instructors).** `cd` to the repository root and run `node tools/build_all.js powerbi/level-1` (Node.js required) to produce every `module-XX-<slug>-slides.pptx`. The speaker notes are the full lecture script.

## The file chain and what each module expects

Labs are cumulative. Lab N opens `Meridian-L1-M(N−1).pbix` and saves `Meridian-L1-MN.pbix`. Every lab has a **Rejoining** section that rebuilds the minimum from the CSVs if the previous file is missing, so a missed week never blocks the next one. Names matter: later modules look for these exactly.

| After module | Queries / tables in the model | Other objects later modules rely on |
|---|---|---|
| 01 | `sales_all` | page **Revenue overview** |
| 02 | `Products`, `Stores`, `Customers`, `Dates`, `Sales` (Folder connector, helper-query group) | `sales_all` deleted |
| 03 | `Products` is now the cleaned ERP export; `Products_Original` load off; `StoreBudget2026` | — |
| 04 | `Customers` is the 24,000-row append (12 columns, no Region: use `Stores[Region]`); staging queries `Customers_West/Central/East`, `SalesByStore` load off; `CategoryManager` merged into `Products` as `Manager` | parameter `DataFolder` on the Products, Sales and staging sources |
| 05 | Star schema: Sales → Products, Stores, Customers, Dates (many-to-one, single, active); `CategoryManager` load off; `StoreBudget2026` unrelated | keys hidden; currency and percent formats; geography data categories on Stores; page **Verify** |
| 06 | `Dates` is a DAX calculated table (1,826 rows, marked as date table); `Dates_csv` load off | `Calendar` hierarchy (Year > Quarter > MonthName); auto date/time off; inactive `Sales[ShipDate]` → `Dates[Date]` |
| 07 | `_Measures` with 12 measures: Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Line Count, Customer Count, Average Order Value, Lines per Order, Average Discount, Revenue per Customer | calculated column `Sales[Line Margin]`; raw numeric columns hidden |
| 08 | — | pages **Overview** (cards Total Revenue, Gross Margin, Margin %, Order Count; line; category bar; store map with `Channel` = Store filter; Year and Region slicers) and **Products** |
| 09 | measure `Selected Store` | hidden pages **Store detail** (drill-through on `Stores[StoreName]`) and **Product tooltip**; bookmarks `Reset view`, `Water Sports focus`; Reset button; navigation row; Year slicer synced |
| 10 | measures `Online Revenue`, `Online Share`, `Overview Title`, `Channel Title` | Meridian theme; Overview on the 12-column grid (Gross Margin card replaced by Online Share); mobile layout; pages **Executive** and **Executive critique** |
| 11 | sources re-pointed to SharePoint (Fix 2 students only); `Products_Original` and `Dates_csv` deleted | workspace **Meridian Analytics (Dev)**; semantic model **Meridian Sales**; report **Meridian Sales Overview**; dashboard **Meridian Executive**; app **Meridian Analytics** |
| 12 | ≥15 measures (the 17 carried + ≥3 new) | `Meridian-L1-Capstone.pbix` with pages Executive summary · Sales trends · Products & brands · Stores & customers, published to the same workspace |

One Level 2 function appears in Level 1: `CALCULATE` with one simple filter (Module 10's `Online Revenue`, the capstone's House Brand Revenue %). Copy it exactly; Level 2 Module 4 explains it. Time intelligence (`SAMEPERIODLASTYEAR`, `TOTALYTD`, …) is Level 2 and is not allowed in the capstone.

## Schedules

### 12-week cadence (one module per week, about 2.5 hours per week)

| Week | Module | Session plan | Homework |
|---|---|---|---|
| 1 | 01 | Setup check (15 min) · lecture (60) · lab start | Finish Lab 1, quiz 1 |
| 2 | 02 | Lecture · lab | Quiz 2 |
| 3 | 03 | Lecture · lab Parts A–B | Lab Part C, quiz 3 |
| 4 | 04 | Lecture · lab Parts A–B | Lab Parts C–D, quiz 4 |
| 5 | 05 | Lecture · lab | Quiz 5 |
| 6 | 06 | Lecture · lab | Quiz 6; start Fabric trial if not yet done |
| 7 | 07 | Lecture · lab | Quiz 7 |
| 8 | 08 | Lecture · lab Part A | Lab Parts B–C, quiz 8 |
| 9 | 09 | Lecture · lab | Quiz 9 |
| 10 | 10 | Lecture · lab Parts A–C | Lab Parts D–E, quiz 10 |
| 11 | 11 | Lecture · lab (or offline alternative) | Quiz 11; read the capstone brief |
| 12 | 12 | Capstone launch deck (30 min) · working session (2.5 h) · pair review | Finish and submit the capstone within one week; presentations in a follow-up session |

### 6-week cadence (two modules per week, about 5 hours per week; works as two evenings or one half-day)

| Week | Modules | Notes |
|---|---|---|
| 1 | 01 + 02 | Desktop must be installed before the first session; send the setup section a week ahead |
| 2 | 03 + 04 | The two Power Query modules; Lab 4 is the longest, allow 90 minutes |
| 3 | 05 + 06 | Modeling and dates; the file chain is most fragile here, so check Checkpoint D of Lab 5 before starting Lab 6 |
| 4 | 07 + 08 | Measures, then the first report; students who fall behind can rejoin Lab 8 from the CSVs in 20 minutes |
| 5 | 09 + 10 | Interactivity and design; Lab 10 can be split A–C / D–E across the two sessions |
| 6 | 11 + 12 | Publish, then launch the capstone; the capstone itself is finished as homework over the following one to two weeks |

Self-paced learners: budget about 2.5 hours per module and do them in order. Do not skip Modules 5–7 even if the Power Query modules felt slow; every later module depends on the star schema, the `Dates` table and the twelve measures.

## Grading

| Component | Weight | How |
|---|---|---|
| Quizzes (Modules 1–11) | 20% | 10–15 questions each, answer key in `quiz.md`; 2–3 per quiz are marked **[PL-300]** exam style. Best 10 of 11 count. |
| Labs (Modules 1–11) | 40% | Each lab is complete when its checkpoints match the answer key and the saved `.pbix` opens with the expected objects; the `Checkpoint` boxes and the answer-key table in each `lab.md` are the marking scheme. Stretch goals are optional and earn no extra credit, but they are good interview material. |
| Capstone (Module 12) | 40% | 100-point rubric in `module-12-capstone/rubric.md`: Data & model 20 · Measures 20 · Visuals & interactivity 25 · Design & accessibility 15 · Publishing (or offline alternative) 10 · Findings memo 10. Passing 70, distinction 85. A grader checks a submission in about 15 minutes with `solution-walkthrough.md`. |

Module 11 and the capstone's publishing criteria accept the **offline alternative** (PDF export plus a written publishing plan) at full marks for students who cannot get a Power BI account.

## PL-300 mapping

Level 1 covers roughly 35% of the Microsoft PL-300 (Power BI Data Analyst) objectives, concentrated in two domains. Exam-style quiz questions are marked **[PL-300]** in each module.

| PL-300 domain | Covered in Level 1 | Left for Level 2–3 |
|---|---|---|
| **Prepare the data** (25–30%) | Get data from files, folders, Excel, SharePoint (concept), ODBC (Modules 2, 11); connector settings and credentials; Power Query editor, data types, cleaning, shaping, append/merge, parameters, profiling (Modules 3–4); query folding (concept) | Database and cloud sources, dataflows, incremental refresh, performance tuning of queries |
| **Model the data** (25–30%) | Star schema, relationships, cardinality and direction, column properties, hierarchies, date tables and mark as date table (Modules 5–6); calculated columns, measures, aggregation functions, DIVIDE, filter context (Module 7) | CALCULATE in depth, time intelligence, iterators, calculation groups, role-playing with USERELATIONSHIP, RLS, performance |
| **Visualize and analyze the data** (25–30%) | Choosing and formatting visuals, conditional formatting, filters and slicers (Module 8); drill-through, tooltips, bookmarks, buttons, navigation, sync slicers, Q&A (Module 9); themes, accessibility, mobile layout (Module 10) | Analytics pane, key influencers, decomposition tree, paginated reports, advanced AI visuals |
| **Deploy and maintain assets** (15–20%) | Workspaces and roles, publishing, semantic model vs report, dashboards and alerts, apps, sharing and licensing, scheduled refresh, gateways (concept), endorsement, sensitivity labels (concept), subscriptions (Module 11) | Deployment pipelines, RLS assignment, usage metrics in depth, XMLA, large models |

Level 1 alone is not enough to pass PL-300; Level 2 completes the modeling and DAX domains.

## The Meridian cast

Keep these names and roles exactly when you extend the course.

| Person | Role | Asks for |
|---|---|---|
| Dana Whitfield | CEO | the executive view (Modules 1, 10, 11, 12) |
| Marcus Oyelaran | VP Retail Operations | store performance, targets, the Sales Overview (Modules 3, 5, 8, 9) |
| Priya Natarajan | Head of E-commerce | one customer list, the online channel (Module 4) |
| Tomás Reyes | Merchandising Director | the clean product master, product detail (Module 3) |
| Lena Okafor | Finance Controller | fiscal years, margin (Modules 6, 7) |
| Sam Kowalczyk | IT / Data Platform lead | the raw extracts, refresh, the Dev workspace (Modules 2, 11) |

## How to use this course

### Instructors

- **Before the cohort:** render the decks, run Lab 1's setup section yourself on a clean Windows machine, and confirm your tenant allows Fabric trials and workspace creation (Module 11's README has an honesty note on labels that move). Decide which cadence you run and send the Setup section two weeks ahead.
- **Each session:** the deck's speaker notes are the lecture; `demo` slides are live demonstrations the lab then repeats. Every deck has 3–6 quiz slides for in-class checks. Hand off with the `lab` slide, which lists tasks, duration and the deliverable.
- **During labs:** the Checkpoint boxes are your walk-round tool; if a student's number differs, the Troubleshooting table in the same lab names the likely cause. Students who lose a file use the lab's Rejoining section rather than your time.
- **Keeping the chain intact:** the table above lists what each module expects. If you change a name in one module, change it in every later module and in `CURRICULUM.md`.
- **Grading:** quizzes self-mark from the answer key; labs are checked against the answer-key table; the capstone uses the rubric and the 15-minute grading walkthrough. The capstone's `solution-walkthrough.md` is for graders only until students have submitted.
- **Numbers:** quote only values from `shared-data/REFERENCE_NUMBERS.md` (its appendix lists the extra values module authors computed). If you need a new one, compute it from `sales_all.csv` with the stated method and add it there.

### Self-paced learners

- Read each module's `README.md`, then the deck's speaker notes (open the `.pptx` in PowerPoint's Notes view, or read `deck.json`), then do the lab, then the quiz. The notes are written as the lecture, so you miss nothing by not having an instructor.
- Do the modules in order and keep every `Meridian-L1-MXX.pbix`; name them exactly, because the next lab opens them by name. Save the file under the new name at the start of each lab (**File → Save as**) so the previous one is never overwritten.
- Verify every Checkpoint before moving on. A wrong number early (a missing relationship, a mis-typed measure) surfaces as confusing errors three modules later.
- If you cannot get a Power BI account, do Modules 1–10 in full and the offline alternatives in Modules 11 and 12; you lose nothing in the grading.
- Stretch goals are optional. Do them when a module felt easy; skip them when it did not.
- Finish with the capstone, write the memo, fill in the self-check, and only then read the solution walkthrough. Level 2 opens your capstone file on day one.
