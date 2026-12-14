# Capstone project brief: Meridian Sales Performance report

**Course:** Power BI · Level 1 · Module 12 (capstone)
**Time:** self-paced 4–6 hours; in class 3 hours plus homework
**Stakeholder request:** Dana Whitfield, CEO, asks: "Give me one report that tells me where Meridian's money comes from, where it is going, and what I should ask about on Monday."
**You will build:** a four-page, published Meridian Sales Performance report with at least 15 measures (the 12 from Module 7 plus at least 3 you write yourself; the 5 carried from Modules 9–10 count too) and full Level 1 interactivity, plus a one-page Findings memo
**Start from:** `Meridian-L1-M11.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-Capstone.pbix`

---

## 1. The request

> **From:** Dana Whitfield, CEO
> **To:** Analytics team
> **Subject:** One sales report for Monday mornings
>
> I have been getting the Overview page Marcus asked for, Tomás's product matrix, and whatever Priya screenshots into Slack. I want one report, built by one person, that I can open on my laptop before the Monday leadership meeting and on my phone on the way in.
>
> It needs to answer six things:
>
> 1. **Size and health.** How much revenue and margin do we make, and is margin holding? I think it is about 46% but I want to see it by year and by category.
> 2. **Growth.** Are we growing, how fast, and when in the year does the money arrive? Lena says 2026 looks down; I suspect that is because we are only in October.
> 3. **What sells.** Which categories, brands and individual products carry the business? How much of our revenue is our own Meridian brand?
> 4. **Online.** How quickly is the website overtaking the stores? Priya says it will pass 50% next year. Show me the trend.
> 5. **Stores and regions.** Which stores and regions lead and lag? The three East stores we opened in 2024–2025 (Burlington, Tampa, Portland): are they ramping up or should I worry?
> 6. **Customers.** Who buys from us? Which loyalty tiers and customer segments matter most, and how many customers have actually bought something?
>
> I do not need every number. I need the five things that stand out, written in plain English on one page, with the figures that back them up. Then the report is where I go to see for myself.
>
> Please also publish it where the leadership team can get to it, with the headline numbers on a dashboard I can glance at.
>
> — Dana

## 2. Required deliverables

### 2.1 The report file: `Meridian-L1-Capstone.pbix`

**Four report pages, named exactly, in this order:**

| # | Page name | Must answer | Minimum content |
|---|---|---|---|
| 1 | **Executive summary** | Questions 1, 2, 4 at a glance | 4–6 KPI cards; one trend visual; one composition visual; one store or region visual; a Year slicer. This page gets the mobile layout. |
| 2 | **Sales trends** | Question 2 and the online trend from 4 | Revenue by month with Year as legend (seasonality); Online Share by year; Revenue by Year × Category (matrix or clustered column). **No year-over-year measure** (see constraints). |
| 3 | **Products & brands** | Question 3 | Revenue and Margin % by Category; Brand share; Top 10 products; Category/Subcategory matrix. Hovering a product or category shows your **tooltip page**. |
| 4 | **Stores & customers** | Questions 5 and 6 | Store ranking (bar or table) with **drill-through** to *Store detail*; Region map or bar; Revenue per Store; Revenue by LoyaltyTier; Revenue by Segment; Customer Count card. |

Start from the pages you already have: rename **Overview** to **Executive summary** and **Products** to **Products & brands** and reuse their visuals; the Module 10 **Executive** page is a good source of visuals for the Executive summary, after which delete it and the **Executive critique** page (a report may not carry pages that do not answer Dana's questions). Keep your existing **Store detail** (drill-through) and **Product tooltip** pages; they do not count toward the four but must still work. Hide them from the page tabs (right-click → **Hide page**) as Module 9 taught. "Region" always means `Stores[Region]`: the `Customers` table has had no Region column since Module 4.

**At least 15 explicit measures**, all in the `_Measures` table, all with a display format. The 12 you already have from Module 7:

| # | Measure | Expected (no filters) |
|---|---|---|
| 1 | Total Revenue | $50,613,219.96 |
| 2 | Total Cost | $27,320,441.90 |
| 3 | Gross Margin | $23,292,778.06 |
| 4 | Margin % | 46.02% |
| 5 | Units Sold | 210,224 |
| 6 | Order Count | 108,695 |
| 7 | Line Count | 169,502 |
| 8 | Customer Count | 22,726 |
| 9 | Average Order Value | $465.64 |
| 10 | Lines per Order | 1.56 |
| 11 | Average Discount | 7.29% |
| 12 | Revenue per Customer | $2,227.11 |

If any are missing from your M11 file, rebuild them from the Module 7 answer key before you start. Your M11 file also carries five measures from Modules 9–10: `Selected Store`, `Online Revenue`, `Online Share` (43.2%, the online share of revenue; 43.24% at two decimals), `Overview Title` and `Channel Title`. They count toward the 15 but **not** toward the three new measures below, because you built them by following a lab. Keep `Online Share`: Dana's question 4 needs it, and it is the measure the grader checks.

**At least 3 new measures you write yourself.** Suggested (pick three or more; the solution walkthrough gives DAX and expected values for all of them):

| Measure | What it answers | Expected (no filters) |
|---|---|---|
| Revenue per Store | Question 5 | $1,265,330.50 (40 stores incl. WEB); $736,590.03 when filtered to Channel = Store |
| Average Units per Order | Question 6 / basket | 1.93 |
| House Brand Revenue % | Question 3 | 31.59% |
| Discount Amount | Question 1 | $3,982,066.65 (SUMX of Quantity × UnitPrice × Discount, as in the Module 7 stretch goal) |
| Average Unit Price | Question 3 | $240.76 |
| Store Revenue % | Question 4 | 56.76% |

**Not allowed: a year-over-year measure.** "YoY %", "Prior Year Revenue", `SAMEPERIODLASTYEAR`, `DATEADD`, `TOTALYTD` and the rest of the time-intelligence family are Level 2 Module 3. They need the marked date table you built in Module 6 and a model of filter context you do not have yet. Answer Dana's growth question by placing years side by side in a visual; state the growth percentage in the memo from the visible numbers. A YoY measure in the file loses points under the Measures criterion even if it is correct.

One DAX function beyond Module 7 is allowed: CALCULATE with one simple filter is the one Level 2 function we borrow; copy it exactly; Level 2 Module 4 explains it. Module 10 used it for `Online Revenue` (`CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )`) and House Brand Revenue % uses the same form with `Products[Brand] = "Meridian"`. Nothing more elaborate.

**Interactivity (Module 9):**

- One **drill-through** page (your existing *Store detail*), reachable by right-clicking any store in the Stores & customers page, with a working **Back** button.
- **Two or more bookmarks** wired to **buttons**. Typical pair: *Reset view* (your Module 9 bookmark: clears the slicers with Current page unticked, so one Reset button serves every page) and *Online only* (Channel slicer set to Online) or *Show table / Show chart* toggles via the Selection pane. The Module 9 *Water Sports focus* bookmark counts if you re-capture it on a capstone page.
- One **tooltip page** attached to at least one visual on Products & brands.
- The **Year slicer synced** across pages 1–4 (**View → Sync slicers**).
- A **navigation bar** of buttons (Page navigation action) on every page, or the Page navigator button.
- Edit interactions deliberately: for example, if you keep an all-years "Total Revenue" card on the Executive summary, set the Year slicer's interaction with it to None (the Edit interactions technique from Module 9, where the map was stopped from filtering the cards).

**Design & accessibility (Module 10):**

- The **Meridian theme** applied (the JSON from the Module 10 snippets; your M11 file already carries it).
- **Insight titles** on every chart: a sentence that states what the chart shows ("Water Sports is 39% of revenue, more than the next three categories combined"), not a field name ("Revenue by Category").
- **Alt text** on every visual (**Format visual → General → Alt text**), describing the insight.
- Consistent number formats: currency to 0 decimals on charts and cards, 2 decimals on tables; percentages to 1 decimal.
- A **mobile layout** for the Executive summary page (**View → Mobile layout**). Mobile layouts for all four pages earn Exemplary.
- Layout on a grid with aligned edges and deliberate whitespace, following the Module 10 Z-pattern.

### 2.2 Published outputs (Module 11)

With a Fabric trial or Pro licence:

1. Publish `Meridian-L1-Capstone.pbix` to the **Meridian Analytics (Dev)** workspace (**Home → Publish**).
2. Create a dashboard **Meridian Sales Performance** with **at least 4 pinned tiles** (e.g. Total Revenue, Margin %, Online Share, Revenue by month).
3. Create (or update) the workspace **app**, include the report and the dashboard, set the Executive summary as the landing page, and publish it. Copy the app link for submission.
4. Optional: subscribe Dana (any address you control) to the Executive summary page.

**Offline alternative (same 10 points):** if you have no Service access, export the report to PDF (**File → Export → Export to PDF**) and write a half-page `publishing-notes.md` listing: the workspace name and role you would use, the four tiles you would pin and from which page, the app name, landing page and audience, and the exact menu paths for each. The grader scores this on completeness and correctness of the paths.

### 2.3 The Findings memo

One page (≤450 words), PDF or DOCX, titled *Meridian Sales Performance: five things to know*, addressed to Dana. Five numbered insights, each:

- one sentence stating the finding in plain English,
- one sentence with the number(s) from your report that support it (e.g. "$19.84M of $50.61M, 39.2%"),
- optionally one sentence saying what Dana might ask about.

End with a two-line *Caveats* note: data runs 1 Jan 2022 – 31 Oct 2026, 2026 is a partial year, returns are not yet in the model.

Your findings may differ from the reference solution. The numbers must be correct to the reference data, and every insight must be visible somewhere in your report.

### 2.4 The self-check

Fill in the self-check version of the rubric (bottom of `rubric.md`) and submit it with the file. It is not graded for accuracy; omitting it costs 2 points under Publishing (submission completeness).

## 3. Constraints

1. **No new data sources.** Only the tables already in your M11 model (Sales, Products, Stores, Customers, StoreBudget2026 if you kept it, the DAX Dates table, `_Measures`). You may not add any CSV, Excel sheet, web table or manual table. The Level 2 files (`returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`) are off limits.
2. **Level 1 techniques only.** Anything taught in Modules 1–11, plus single-filter `CALCULATE`. No time intelligence, no `USERELATIONSHIP` beyond what Module 6 set up, no calculation groups, no field parameters, no custom visuals from AppSource, no Python/R visuals, no row-level security. If you are unsure whether something is allowed, the test is: "which Level 1 lab taught this?" If none did, leave it out and mention it as a next step in your presentation.
3. **Your own work.** Reusing your own earlier labs is expected. Using a classmate's file or memo is not.
4. **Keep it to four pages plus the hidden Store detail and tooltip pages.** More pages do not earn more points and are likely to cost design points.
5. **Numbers must match** `shared-data/REFERENCE_NUMBERS.md`. The grader verifies several.

## 4. Rejoining if you do not have `Meridian-L1-M11.pbix`

Budget about 45 minutes before starting the capstone proper.

1. New file. **Home → Get data → Text/CSV** for `products.csv`, `stores.csv`, `customers.csv` and `sales_all.csv` from `shared-data/data/L1-core/`. Load all four (169,502 Sales rows).
2. **File → Options and settings → Options → Current file → Data Load**: untick **Auto date/time**.
3. **Modeling → New table** and paste the Dates table from the Module 6 answer key (CALENDAR 2022-01-01 to 2026-12-31 with Year, MonthNumber, MonthName, YearMonth, Quarter, FiscalYear). **Table tools → Mark as date table** on `Dates[Date]`. Create the `Calendar` hierarchy (Year > Quarter > MonthName) as in Module 6.
4. **Model view**: relate Sales[ProductID] → Products[ProductID], Sales[StoreID] → Stores[StoreID], Sales[CustomerID] → Customers[CustomerID], Sales[OrderDate] → Dates[Date]. All many-to-one, single direction. Hide the key columns on the Sales side. Sort `Dates[MonthName]` by `MonthNumber`.
5. **Home → Enter data**, create an empty table named `_Measures`, then add the 12 Module 7 measures from that lab's answer key, plus `Online Revenue` and `Online Share` from the Module 10 answer key. Delete the placeholder column so the table shows the calculator icon.
6. **View → Themes → Browse for themes**, load the Meridian theme JSON from the Module 10 snippets.
7. Check a card: Total Revenue = **$50,613,219.96**. You can now start at step 3 of the build order (you will build Store detail and the tooltip page yourself as part of pages 3 and 4; the Module 9 lab shows how).

You will not have the Module 11 publish history; publish fresh in step 8 of the build order.

## 5. Submission checklist

Submit all of the following, named as shown:

- [ ] `Meridian-L1-Capstone.pbix` — opens without errors; pages named *Executive summary*, *Sales trends*, *Products & brands*, *Stores & customers*; *Store detail* and tooltip pages hidden.
- [ ] `_Measures` table has ≥15 explicit measures, all formatted; no implicit "Sum of…" fields relied on in visuals.
- [ ] No time-intelligence functions anywhere in the model (search the DAX query view or the Model view's measure list).
- [ ] Drill-through to *Store detail* works from the store ranking; Back button returns.
- [ ] ≥2 bookmarks, each wired to a button, each tested after your last edit.
- [ ] Tooltip page appears on hover over at least one visual on *Products & brands*.
- [ ] Year slicer synced on all four pages.
- [ ] Every visual has an insight title and alt text.
- [ ] Mobile layout exists for *Executive summary*.
- [ ] Published to **Meridian Analytics (Dev)**; dashboard with ≥4 tiles; app link included — **or** `publishing-notes.md` plus the PDF export.
- [ ] `Findings-memo.pdf` (or `.docx`), one page, five numbered insights with numbers, caveats line.
- [ ] `Self-check.md` (the filled self-check from `rubric.md`).
- [ ] Unfiltered checks pass: Total Revenue $50,613,219.96 · Margin % 46.02% · Order Count 108,695 · Online Share 43.2% (43.24% at two decimals).

Zip the files as `Meridian-L1-Capstone-<YourName>.zip` or upload them to the folder your instructor named.
