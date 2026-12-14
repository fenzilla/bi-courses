# Capstone rubric: Meridian Sales Performance dashboard (100 points)

**Course:** Tableau · Level 1 · Module 12 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 40% of the Level 1 grade

Six areas, 24 criteria. Every criterion has four performance levels. Points for each level are shown inside each cell; graders award an intermediate value only where a descriptor says "per …". Reference values come from `shared-data/REFERENCE_NUMBERS.md`; the grading walkthrough in `solution-walkthrough.md` shows how to check each line in about 15 minutes.

Level names used throughout:

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, and shows judgement beyond the minimum |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, inconsistent or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

Tableau Public and Tableau Desktop submissions are graded identically; where a Public limitation applies it is noted.

---

## A. Data source & model (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. One data source, right shape** (5) | 5: A single *Meridian Sales* data source; Sales (58-file wildcard union) related to Products, Stores, Customers and Dates in the logical layer; no second data source, no joins where a relationship belongs | 4: Correct, but a leftover unused data source (e.g. `sales_all.csv` from Module 1) is still in the workbook | 2: Relationships present but one table missing (e.g. Dates not related, date parts taken from Order Date only is acceptable; Customers missing is not) or one relationship built as a join without reason | 0: Flat single table, or a new data source added (constraint 1 broken) |
| **A2. Relationship settings** (3) | 3: All four relationships on the correct keys; Performance Options set Many-to-One toward Sales; row count 169,502 and SUM(Line Total) $50,613,219.96 unchanged | 2: Correct keys; Performance Options left on defaults | 1: One relationship on the wrong field pair, found and fixed when the grader asks | 0: Revenue total inflated or reduced (duplicates or lost rows) |
| **A3. Field hygiene** (3) | 3: Fields renamed with spaces, `Path`/`Table Name` and raw keys hidden, geographic roles set on City/State/Latitude/Longitude, Order Date default format set, Category/Brand default colours assigned | 2: Renamed and hidden; one default property (format or colour) not set | 1: Some renames; technical fields still visible in the Data pane | 0: Raw CSV names everywhere |
| **A4. Hierarchies and groups** (2) | 2: The *Product* (Category > Subcategory > Product Name) and *Location* (Region > State > City) hierarchies; the *Brand Type* group (House vs Partner), all used on a dashboard | 2: Same | 1: Hierarchies present but group missing, or vice versa | 0: Neither |
| **A5. Extract and verified totals** (2) | 2: Extract in use (Desktop) or Public extract; a text table with no filters shows $50,613,219.96 and 2025 = $11,815,659.61 | 1: One of the two numbers matches | 1: Totals match only after the grader removes a stray data source filter | 0: Totals do not match |

## B. Calculations: calculated fields and parameters (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Count, home and use** (4) | 4: ≥14 calculated fields in a *Calculations* folder, every one used in a sheet that reaches a dashboard or the story | 3: 12–13 fields, all used, in the folder | 2: 12+ fields but 2 or more unused, or scattered outside the folder | 0: Fewer than 10 calculated fields |
| **B2. Level 1 fields correct** (5) | 5: The Module 5–8 fields present and returning the reference values (Margin % 46.02%; Average Order Value $465.64; FY2026 $12,961,664.15; Is Online true = $21,886,208.83; WEB Order Lead Time (days) avg 2.29) | 4: Present, one wrong value (e.g. AOV uses COUNT not COUNTD) | 2: 2–3 wrong values, or Gross Margin typed as a row-level field that cannot be mixed with aggregates | 0: Most Level 1 fields missing or wrong |
| **B3. New fields written** (6) | 6: ≥4 new fields, each combining at least two functions or fields, each returning the reference value (Online Revenue Share 43.24%; Revenue per Store $1,265,330.50; Avg Units per Order 1.93) and the student can explain the denominator | 5: Exactly 3 new fields, all correct | 3: 3 new fields, one wrong value or one that is trivially a renamed SUM | 0: Fewer than 2 new fields, or new fields copied from the solution with no verification evidence |
| **B4. Parameters** (3) | 3: *Top N* and *Select Measure* both exist, both shown as controls on a dashboard, both change a sheet; a third parameter (e.g. target Margin %) drives a reference line | 3: Both exist, shown and working | 1: One parameter works; the other exists but is not wired to any sheet, or the control is not shown | 0: No working parameter |
| **B5. Level 1 scope** (2) | 2: No LOD expressions, no custom SQL, no Level 2 data; aggregate vs row-level used correctly throughout | 2: Same | 1: One LOD expression present (points lost here even if it is correct) | 0: Several Level 2 techniques used |

## C. Charts & table calculations (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Chart choice** (5) | 5: Every chart type fits its question (line for trend over continuous dates; sorted bar for ranking; highlight table or side-by-side for category × year; map or ranked bar for stores; text tiles for KPIs); no pie with more than 3 slices; no 3D, no dual axis without synchronised axes where the units match | 4: One chart could be better (e.g. a bar where a line shows the trend more clearly) | 2: Two or more mismatches, or a crosstab where a chart was asked for | 0: Mostly text tables or Show Me defaults left unexamined |
| **C2. Three table calculations present and correct** (6) | 6: ≥4 table calcs across the dashboards, each with Compute Using set deliberately: Running Total ends at $50,613,219.96; YoY Growth (Percent Difference) 2025 = 12.90%; % of Total Table (down) gives Water Sports 39.20% all years and each year sums to 100%; Store Rank in Region with Specific Dimensions → Store Name gives Grand Rapids = 1 in Central | 5: Exactly 3 correct table calcs with deliberate Compute Using | 3: 3 table calcs, one computed the wrong way (e.g. rank across all 40 stores labelled as "within region", or % of Total across years) | 0: Fewer than 2 table calcs, or none on a dashboard |
| **C3. Table calc robustness** (3) | 3: Table calcs survive the Year filter (filter is applied, totals still 100%; the Module 8 LOOKUP trick used where a dimension filter would break a % of Total) and the student can explain why | 2: Table calcs correct with no filter; one breaks when the grader filters a year and the student knows why | 1: Breaks and the student cannot explain | 0: Table calcs show nulls or wrong direction in the submitted state |
| **C4. Dates handled correctly** (3) | 3: Continuous month on the trend; discrete Year for comparison; 2026 labelled as partial (Jan–Oct) in a title or caption; fiscal-year field used at least once | 2: Correct dates; 2026 partial not flagged | 1: Discrete date parts used where a continuous axis was needed, so the trend reads as bars | 0: Date hierarchy left on the default Year level everywhere |
| **C5. Sort and Top N** (3) | 3: Ranked bars sorted descending by the measure (nested sort inside Region where relevant); Top N sheet driven by the parameter and respecting the Region context filter from Module 6 | 2: Sorted; Top N works but ignores region (no context filter) | 1: Alphabetical bars where a ranking was intended | 0: Top N hard-coded or absent |

## D. Dashboards & interactivity (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Three named dashboards** (3) | 3: *Executive summary*, *Products & brands*, *Stores & customers* in that order; older dashboards and all feeder worksheets hidden; story *Meridian in five points* present | 2: All present; one name differs or feeder sheets visible as tabs | 1: Two of the three dashboards | 0: Fewer than two |
| **D2. Executive summary content** (4) | 4: 4–6 KPI tiles, trend, composition, Online vs Store by year, Year filter card; a CEO can read Q1, Q2 and Q4 in 30 seconds | 3: All elements present but crowded or one tile duplicated | 2: Missing one element type (e.g. no Online vs Store sheet) | 0: Dashboard is a dump of crosstabs or has fewer than three sheets |
| **D3. Products & brands and Stores & customers content** (4) | 4: Both dashboards contain every minimum item in the brief; Top N and Select Measure controls are placed where a user finds them; new stores by year visible | 3: One minimum item missing across the two | 2: Two or three items missing | 0: Either dashboard missing or a single sheet |
| **D4. Actions** (4) | 4: ≥4 actions of ≥3 kinds (filter, highlight, plus navigation / URL / parameter), all named, all run on the intended event, filter actions clear to "Show all values" | 3: Exactly 3 actions of 2 kinds, named and working | 2: 3 actions but one broken (e.g. filter action leaves target blank after deselect because "Exclude all values" was left on) or named "Filter 1" | 0: Fewer than 2 working actions |
| **D5. Layout, size and device layout** (3) | 3: All three dashboards fixed 1200 × 800 built with layout containers (no floating except a logo/title); *Executive summary* Phone layout stacks tiles then trend, checked in Device Preview, nothing cut off | 2: Fixed size and containers; phone layout exists but one sheet is clipped | 1: Automatic size, or floating objects that overlap at 1200 × 800 | 0: No phone layout and layout breaks when resized |
| **D6. Filters and parameter controls** (2) | 2: One Year filter card on each dashboard, applied to All Using This Data Source, Only Relevant Values where useful; parameter controls labelled | 2: Same | 1: Year filter only on one dashboard, or applied to one sheet | 0: No shared filter |

## E. Design & accessibility (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Meridian palette and fonts** (4) | 4: Custom palette from the Module 10 `Preferences.tps` on every sheet; Category and Region colours identical across sheets and dashboards; one font family; workbook-level formatting used (Format → Workbook) | 3: Palette applied; one sheet still on Tableau 10 default colours | 2: Mixed palettes; Category colours differ between two dashboards | 0: Defaults everywhere |
| **E2. Number formats** (3) | 3: Currency in `$#,##0` or `$#,##0.0,,"M"` consistently; percentages 1 dp; counts with thousands separators; set as default field properties, not per sheet | 2: Consistent, but set sheet by sheet so one tile differs | 1: Margin % shows 0.4602 or revenue shows raw decimals somewhere | 0: No formatting |
| **E3. Titles, tooltips and captions** (3) | 3: Every sheet title states the finding or exactly what is shown; dashboard titles with dynamic Year inserted; tooltips edited into sentences; 2026 partial year flagged | 2: Titles descriptive; tooltips left on default field names | 1: Titles like "Sheet 7" visible on a dashboard | 0: No titles, raw tooltips |
| **E4. Accessibility** (3) | 3: Colour-blind-safe choices or labels/shapes backing every colour encoding; contrast adequate (dark text on light); text ≥ 9 pt on dashboards; Viz in Tooltip has a text fallback; filter cards have titles | 2: Labels back colour; one low-contrast element | 1: Colour is the only encoding on one key chart (e.g. an unlabelled diverging map) | 0: Red/green only, small grey text |
| **E5. Clarity and restraint** (2) | 2: Nothing on a dashboard a CEO would not use; white space; legends only where needed; no borders on every object | 2: Same | 1: Crowded; two charts answer the same question | 0: Dashboard unreadable at 1200 × 800 |

## F. Publishing & findings memo (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. Published and reachable** (3) | 3: URL opens; Public viz hidden from profile (or Cloud project correct) with sheets as tabs; the Year filter, parameters and actions all work in the browser; extract included | 2: Published and works; viz visible on the public profile, or tabs hidden | 1: `publishing-notes.md` plus PDF export (offline alternative) complete and accurate; or published but an action fails in the browser | 0: Not published and no alternative |
| **F2. Packaged workbook** (1) | 1: `Meridian-L1-Capstone.twbx` opens with no data-source prompt; extract inside | 1: Same | 0: `.twb` submitted, or prompts for the CSV path | 0: Does not open |
| **F3. Memo: five insights with numbers** (4) | 4: Five numbered insights, each with a correct figure, each answering one of Dana's six questions, phrased as a finding ("Water Sports is 39.2% of revenue") not a description ("this chart shows revenue by category"); the three new-store figures or online share by year used | 3: Five insights, numbers correct, one phrased as a description | 2: Five insights but one number wrong or unsupported by the workbook | 0: Fewer than three insights, or no numbers |
| **F4. Memo: form and caveat** (2) | 2: One page; addressed to Dana; plain English; caveat line about 2026 being Jan–Oct and the data being synthetic | 2: Same | 1: Over one page, or no caveat | 0: Not a memo (bullet dump, no audience) |

---

## Score sheet

| Area | Criteria | Points available | Awarded |
|---|---|---|---|
| A. Data source & model | A1–A5 | 15 | |
| B. Calculations | B1–B5 | 20 | |
| C. Charts & table calcs | C1–C5 | 20 | |
| D. Dashboards & interactivity | D1–D6 | 20 | |
| E. Design & accessibility | E1–E5 | 15 | |
| F. Publishing & memo | F1–F4 | 10 | |
| **Total** | | **100** | |

Grade bands: 85–100 distinction · 70–84 pass · 55–69 resubmit (one resubmission allowed within two weeks) · below 55 repeat the capstone after reviewing Modules 6–10.

Not scored but required in a cohort: the five-minute presentation and the peer review (see the deck).

---

## Self-check version (fill in before you submit; save as `Self-check.md`)

For each line, tick the level you believe you have reached and write one line of evidence a grader could verify in under a minute. Be honest: the point is to find gaps while you can still fix them.

```markdown
# Self-check: Meridian-L1-Capstone.twbx — <your name>, <date>

| # | Criterion | My level (E/P/D/M) | Evidence |
|---|---|---|---|
| A1 | One data source, right shape | | e.g. "Meridian Sales only; 4 relationships; no sales_all.csv left" |
| A2 | Relationship settings | | e.g. "Many-to-One set; 169,502 rows; $50,613,219.96" |
| A3 | Field hygiene | | |
| A4 | Hierarchies and groups | | |
| A5 | Extract and verified totals | | e.g. "2025 = $11,815,659.61" |
| B1 | Count, home and use | | e.g. "15 fields in Calculations folder; all on dashboards" |
| B2 | Level 1 fields correct | | e.g. "Margin % 46.02%; AOV $465.64" |
| B3 | New fields written | | e.g. "Online Revenue Share 43.24%; Revenue per Store $1,265,330.50; Avg Units per Order 1.93" |
| B4 | Parameters | | e.g. "Top N and Select Measure shown on Products & brands" |
| B5 | Level 1 scope | | e.g. "no { in any formula" |
| C1 | Chart choice | | |
| C2 | Three table calcs present and correct | | e.g. "Store Rank in Region: Specific Dimensions → Store Name; Grand Rapids = 1" |
| C3 | Table calc robustness | | e.g. "filtered to 2025, % of Total still sums to 100%" |
| C4 | Dates handled correctly | | e.g. "2026 (Jan–Oct) in the trend title" |
| C5 | Sort and Top N | | |
| D1 | Three named dashboards | | |
| D2 | Executive summary content | | |
| D3 | Products & brands and Stores & customers content | | |
| D4 | Actions | | e.g. "Filter by Category; Highlight Region; Go to Products button" |
| D5 | Layout, size and device layout | | e.g. "1200×800; Phone layout checked in Device Preview" |
| D6 | Filters and parameter controls | | |
| E1 | Meridian palette and fonts | | |
| E2 | Number formats | | |
| E3 | Titles, tooltips and captions | | |
| E4 | Accessibility | | |
| E5 | Clarity and restraint | | |
| F1 | Published and reachable | | URL: |
| F2 | Packaged workbook | | |
| F3 | Memo: five insights with numbers | | |
| F4 | Memo: form and caveat | | |

Predicted score: ___ / 100
Three things I would fix with one more hour:
1.
2.
3.
```

Students who submit a self-check that is within 10 points of the graded score, in either direction, have shown they can evaluate their own work; instructors may note this in feedback.
