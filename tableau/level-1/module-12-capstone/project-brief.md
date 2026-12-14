# Capstone project brief: Meridian Sales Performance dashboard

**Course:** Tableau · Level 1 · Module 12 (capstone)
**Time:** self-paced 4–6 hours; in class 3 hours plus homework
**Stakeholder request:** Dana Whitfield, CEO, asks: "Give me one workbook that tells me where Meridian's money comes from, where it is going, and what I should ask about on Monday."
**You will build:** three fixed-size dashboards plus a 5-point story in one published Tableau workbook, with at least 12 calculated fields, 3 table calculations, 2 parameters and 3 dashboard actions, and a one-page Findings memo
**Start from:** `Meridian-L1-M11.twbx` (or see *Rejoining* in section 4)
**Save as:** `Meridian-L1-Capstone.twbx`

---

## 1. The request

> **From:** Dana Whitfield, CEO
> **To:** Analytics team
> **Subject:** One workbook for Monday mornings
>
> I have Marcus's Sales Overview dashboard, Tomás's Products dashboard, the story you built in Module 11, and whatever Priya screenshots into Slack. I want one workbook, built by one person, that I can open on my laptop before the Monday leadership meeting and on my phone on the way in.
>
> It needs to answer six things:
>
> 1. **Size and health.** How much revenue and margin do we make, and is margin holding? I think it is about 46% but I want to see it by year and by category.
> 2. **Growth.** Are we growing, how fast, and when in the year does the money arrive? Lena says 2026 looks down; I suspect that is because we are only in October.
> 3. **What sells.** Which categories, brands and individual products carry the business? How much of our revenue is our own Meridian brand?
> 4. **Online.** How quickly is the website overtaking the stores? Priya says it will pass 50% next year. Show me the trend.
> 5. **Stores and regions.** Which stores and regions lead and lag? The three stores we opened in 2024–2025 (Burlington, Tampa, Portland): are they ramping up or should I worry?
> 6. **Customers.** Who buys from us? Which loyalty tiers and customer segments matter most, and how many customers have actually bought something?
>
> I do not need every number. I need the five things that stand out, written in plain English on one page, with the figures that back them up. Then the workbook is where I go to see for myself.
>
> Please publish it where the leadership team can get to it. I want to be able to pick a year and have everything follow.
>
> — Dana

## 2. Required deliverables

### 2.1 The workbook: `Meridian-L1-Capstone.twbx`

**Three dashboards, named exactly, in this order on the tabs:**

| # | Dashboard name | Must answer | Minimum content |
|---|---|---|---|
| 1 | **Executive summary** | Questions 1, 2, 4 at a glance | 4–6 KPI tiles (text sheets); one trend sheet (monthly revenue line with a table calculation on it or beside it); one composition sheet (category share); one Online vs Store sheet by year; a **Year** filter card that applies to all three dashboards. This dashboard gets the **phone layout**. |
| 2 | **Products & brands** | Question 3 | Revenue and Margin % by Category (dual-axis or side-by-side); Brand share with the **Brand Type** group (House vs Partner, Module 3); Top N products driven by the **Top N** parameter; Category > Subcategory drill (hierarchy) or Pareto sheet. At least one mark here shows your **Viz in Tooltip**. |
| 3 | **Stores & customers** | Questions 5 and 6 | Store symbol map or ranked bar with the **Store Rank in Region** table calculation (Module 8); Revenue per Store; the three new stores by year; Revenue by Loyalty Tier; Revenue by Segment; a Customer Count tile (COUNTD). Clicking a store or region filters the rest of this dashboard. |

Keep your existing *Sales Overview* and *Products* dashboards from Modules 9–10 if you like, but **hide them** (right-click the tab → **Hide Sheet**) so Dana sees only the three above plus the story. Hidden worksheets that feed dashboards are fine and expected.

**A story named *Meridian in five points*** with exactly five story points. Each point uses one of your dashboards or worksheets with a caption that states a finding in one sentence (the five memo insights are the natural choice). You may update the Module 11 story or start fresh.

**Parameters.** At least **2**, both used in at least one sheet that appears on a dashboard, both shown as parameter controls on that dashboard:

- **Top N** (Integer, range 5–25, step 5, as built in Module 6) driving the Top N products sheet, and
- **Select Measure** (String list: Revenue, Units, Gross Margin) driving a `Selected Measure` CASE calculation that swaps the measure on at least one sheet (Module 6 pattern).

You may add others (a target Margin % for a reference line is a good third).

**Calculated fields.** At least **12** in total, in a Data pane folder called *Calculations*. Each must be used somewhere in the workbook (unused fields earn nothing). Of the 12:

- at least **3 must be table calculations** (built with Quick Table Calculation or typed with `RUNNING_SUM`, `LOOKUP`, `TOTAL`, `RANK`, `WINDOW_AVG` and friends), each with Compute Using set deliberately (not left on the default when the default is wrong), and
- at least **3 must be new** (not in your M11 workbook). The suggested three are below; the solution walkthrough gives formulas and expected values for these and four alternatives.

The fields you already have from Modules 5–8 count toward the 12. Expected values when nothing is filtered:

| # | Field (Module) | Expected, no filters |
|---|---|---|
| 1 | Gross Margin (M5) | $23,292,778.06 |
| 2 | Margin % (M5/M7) | 46.02% |
| 3 | Order Lead Time (days) (M7) | WEB average 2.29 days; stores 0 |
| 4 | Is Online (M7) | True rows = $21,886,208.83 |
| 5 | Discount Amount (M7) | $3,982,066.65 (row-level SUM; see the rounding note in the walkthrough) |
| 6 | Price Band (M7) | four bands |
| 7 | Season (M7) | Summer is the largest season |
| 8 | Average Order Value (M7) | $465.64 |
| 9 | Order Year Label / FY (M7) | FY2026 = $12,961,664.15 |
| 10 | Selected Measure (M6) | = $50,613,219.96 when Revenue is selected |
| 11 | Running Total (M8, table calc on the *Running Total* sheet) | ends at $50,613,219.96 |
| 12 | Percent Difference (M8, table calc on the *YoY Growth* sheet) | 2025 vs 2024 = 12.90% |
| 13 | Percent of Total (M8, table calc on the *% of Total by Year* sheet) | Water Sports 39.20% all years; 39.23% in 2025 |
| 14 | Rank (M8, table calc on the *Store Rank in Region* sheet) | Meridian Grand Rapids = 1 in Central |
| 15 | Moving Average (M8, table calc on the *3-Month Moving Avg* sheet) | Oct 2026 = $1,138,876.64 |

Module 7 also left you Is Discounted, Customer Age at Order, Age Band and Share of Revenue; they count if you use them.

**Three new calculated fields** (write these yourself; pick at least three):

| Field | What it answers | Expected, no filters |
|---|---|---|
| Online Revenue Share | Question 4 | 43.24% (36.04% in 2022 → 49.00% in 2026) |
| Revenue per Store | Question 5 | $1,265,330.50 (40 stores incl. WEB); $736,590.03 for physical stores only |
| Avg Units per Order | Question 6 / basket | 1.93 |
| House Brand Share | Question 3 | 31.59% |
| Revenue per Customer | Question 6 | $2,227.11 |
| Realized Unit Price | Question 3 | $240.76 |
| Loyalty Tier Label | Question 6 | "No tier" = 44.92% of revenue |

**Dashboard actions.** At least **3**, of at least two different kinds, across the three dashboards:

- a **Filter** action (for example category bar → the rest of *Products & brands*, or store map → the rest of *Stores & customers*),
- a **Highlight** action (for example Region on *Stores & customers*),
- one more of your choice: a **Go to Sheet / navigation** button between dashboards, a **URL** action to a Meridian store page, or a **Change Parameter** action that sets *Select Measure* from a small selector sheet.

Every action must have a sensible name (not "Filter 1") and must be tested after your last edit.

**Formatting and accessibility.** The Meridian palette and fonts from Module 10 on every sheet; one number format per kind of number (currency `$#,##0` or `$#,##0.0,,"M"`, percentages with 1 decimal, counts with thousands separators); every sheet has a title that says what the chart shows (not "Sheet 7"); tooltips edited so field names read as English; at least one **Viz in Tooltip** (the Module 10 monthly-trend-per-store pattern or your own); colour never the only encoding of meaning (labels or shapes back it up); dashboards at **fixed size 1200 × 800**; a **Phone** device layout for *Executive summary* that stacks the KPI tiles and the trend.

### 2.2 Beyond the workbook

**Published.** One of:

- **Tableau Public:** publish the workbook, then on your profile set the viz to **hidden** (the toggle on the viz page) and tick "Show sheets as tabs". Submit the URL. Or
- **Tableau Cloud / Server:** publish to the project your instructor named (Module 11 used *Meridian Analytics (Dev)*), with sheets as tabs, extract included. Submit the URL.

If you can do neither (no internet at an exam centre, corporate block), submit `publishing-notes.md` describing the steps you would take plus PDF exports of all three dashboards (**File → Print to PDF**, "Entire workbook"). It is worth the same points.

**Findings memo: `Findings-memo.pdf` (or `.docx`).** One page, addressed to Dana. Five numbered insights, each one or two sentences, each with at least one figure from the workbook. A one-line caveat at the end (2026 is a partial year; the data is synthetic). No charts needed; the dashboards are the charts.

**Self-check: `Self-check.md`.** The self-check table from `rubric.md`, filled in honestly, with one line of evidence per criterion ("Store Rank in Region: Specific Dimensions → Store Name; Grand Rapids = 1").

## 3. Constraints

1. **No new data sources.** Only the *Meridian Sales* data source from Module 2 (Sales unioned from the 58 monthly files, related to Products, Stores, Customers and Dates). You may not add any CSV, Excel sheet or web connection. The Level 2 files (`returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`) are off limits.
2. **Level 1 techniques only.** Anything taught in Modules 1–11. Specifically **no Level of Detail expressions** (`{FIXED …}`, `{INCLUDE …}`, `{EXCLUDE …}`): they are Module 1 of Level 2. No Tableau Prep flows, no custom SQL, no map layers beyond a single symbol or filled map, no extensions, no Python or R. If you are unsure whether something is allowed, the test is: "which Level 1 lab taught this?" If none did, leave it out and mention it as a next step in your presentation.
3. **Your own work.** Reusing your own earlier labs is expected. Using a classmate's workbook or memo is not.
4. **Three dashboards plus the story.** More dashboards do not earn more points and usually cost design points. Hide anything else.
5. **Numbers must match** `shared-data/REFERENCE_NUMBERS.md`. The grader verifies several.

### What Level 1 cannot do, and that is fine

Some of Dana's questions have a "proper" answer that needs Level 2:

- *Customers who bought in more than one year* and *revenue per customer inside a filtered view* need `{FIXED [Customer ID] : …}`. At Level 1, answer "how many customers have bought" with `COUNTD([Customer ID])` = 22,726 and leave the rest for the memo's caveat.
- *Target attainment* needs the targets table. Use a parameter-driven reference line instead (for example a Margin % target of 46%).
- *Return rates* need `returns.csv`. Mention them as a next step.

Writing "this needs an LOD expression; Level 2" in your presentation is worth more than a wrong workaround.

## 4. Rejoining if you do not have `Meridian-L1-M11.twbx`

Budget about 45 minutes before starting the capstone proper.

1. New workbook. **Connect → To a File → Text file** → `shared-data/data/L1-core/sales_monthly/sales_2022-01.csv`. In the left pane expand the file's folder, drag **New Union** onto the canvas, choose **Wildcard (automatic)**, pattern `sales_*.csv`, **OK**. Check the row count in the data grid: **169,502**.
2. Drag `products.csv`, `stores.csv`, `customers.csv` and `dates.csv` onto the logical canvas one at a time; relate on ProductID = ProductID, StoreID = StoreID, CustomerID = CustomerID, OrderDate = Date. Set Performance Options to **Many to One** toward Sales. Rename the data source **Meridian Sales**.
3. Rename fields with spaces (`Line Total`, `Order Date`, `Store ID`, …) and hide `Path` and `Table Name`. Switch to **Extract** and go to a sheet so the extract is created.
4. Build the two hierarchies **Product** (Category > Subcategory > Product Name) and **Location** (Region > State > City) and the **Brand Type** group with **House** (Meridian) and **Partner** (everything else), as in Module 3.
5. Create the Module 5–7 calculated fields (Gross Margin and Margin % from Lab 5; the rest from `tableau/level-1/module-07-calculated-fields/snippets/calculations.txt`: Order Lead Time (days), Is Online, Discount Amount, Price Band, Season, Average Order Value, Order Year Label). Put them in a folder *Calculations*.
6. Create the two parameters (*Top N*: Integer, range 5–25 step 5, current 10; *Select Measure*: String list Revenue / Units / Gross Margin) and the `Selected Measure` CASE field.
7. Build the five Module 8 table-calc sheets (**Running Total**, **YoY Growth**, **% of Total by Year**, **Store Rank in Region**, **3-Month Moving Avg**). The solution walkthrough lists their exact fields.
8. Load the Meridian palette: the `Preferences.tps` snippet from Module 10 goes in `My Tableau Repository`; restart Tableau. Check a text table: SUM(Line Total) = **$50,613,219.96**.

You will not have the Module 11 publish history; publish fresh in step 8 of the build order on the deck. Tableau Public users: skip the extract step (Public always extracts) and save with **File → Save to Tableau Public As**.

## 5. Submission checklist

Submit all of the following, named as shown:

- [ ] `Meridian-L1-Capstone.twbx` — opens without errors; dashboards named *Executive summary*, *Products & brands*, *Stores & customers*; story *Meridian in five points* with 5 points; older dashboards hidden.
- [ ] *Calculations* folder has ≥12 calculated fields, all used; ≥3 are table calculations; ≥3 are new since M11.
- [ ] No LOD expressions anywhere (search the Data pane: no field with `{` in its formula).
- [ ] Parameters *Top N* and *Select Measure* exist, are shown as controls, and change at least one dashboard sheet each.
- [ ] ≥3 dashboard actions of ≥2 kinds, named, tested after the last edit (**Dashboard → Actions**).
- [ ] Viz in Tooltip appears on hover over at least one mark on *Products & brands* (or another dashboard).
- [ ] Year filter card shown on each dashboard, applied to **All Using This Data Source** (or all related sheets).
- [ ] All three dashboards fixed 1200 × 800; *Executive summary* has a Phone layout that was checked in **Device Preview**.
- [ ] Every sheet titled; Meridian palette and fonts; one format per number kind; colour not the only encoding.
- [ ] Published URL (Public hidden, or Cloud project) — **or** `publishing-notes.md` plus the PDF export.
- [ ] `Findings-memo.pdf` (or `.docx`), one page, five numbered insights with numbers, caveat line.
- [ ] `Self-check.md` (the filled self-check from `rubric.md`).
- [ ] Unfiltered checks pass: SUM(Line Total) $50,613,219.96 · Margin % 46.02% · COUNTD(Order ID) 108,695 · Online Revenue Share 43.24% · COUNTD(Customer ID) 22,726.

Zip the files as `Meridian-L1-Capstone-<YourName>.zip` or upload them to the folder your instructor named.
