# Capstone rubric: Meridian Executive Analytics (100 points)

**Course:** Power BI · Level 2 · Module 12 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 30% of the Level 2 grade (quizzes 20%, labs 40%, practice exam 10%)

Seven areas, 28 criteria, four performance levels each. Points per level are in each cell; graders award intermediate values only where a descriptor says "per …". Reference values come from `shared-data/REFERENCE_NUMBERS.md` and the computed values in `solution-walkthrough.md`, which also contains the 20-minute grading walkthrough.

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, and shows judgement beyond the minimum |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, inconsistent or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

---

## A. Model (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. Tables and grain** (5) | 5: Exactly the tables in brief 2.1; each fact at its documented grain; row counts 169,502 / 12,937 / 16,800 / 147,320; no stray or duplicate tables | 4: Correct set; one leftover table (e.g. `dates.csv` or a scratch table) still loaded | 2: One fact missing or one fact flattened into another (e.g. Returns merged into Sales) | 0: Two or more facts missing |
| **A2. Relationships** (5) | 5: All many-to-one, single direction, active except Sales[ShipDate]; Targets reaches Products via Category; Returns related to Products, Stores, Customers and Dates only (never to Sales); Security Region Access unrelated; **zero** bidirectional | 4: Correct, but one relationship inactive/active status is wrong or one key relates to the wrong column (e.g. Returns to Dates on OrderDate) | 2: One bidirectional relationship, a Returns → Sales relationship, or one native many-to-many without the Category bridge | 0: Multiple wrong cardinalities or directions; auto-detected relationships unchecked |
| **A3. Date table** (3) | 3: DAX Dates marked; auto date/time off; fiscal year/quarter columns correct (FY starts 1 Oct); MonthName sorted; contiguous 2022-01-01 → 2026-12-31 | 2: Marked and sorted; fiscal columns present but FY labelled by start year, or range stops at 2026-10-31 (breaks Nov–Dec targets) | 1: Date table present, not marked, or auto date/time hierarchies used in visuals | 0: No date table |
| **A4. Hygiene** (3) | 3: Keys and technical columns hidden; `_Measures` is the only measure home; `Security Region Access` and parameter tables hidden where appropriate; no new calculated columns on facts beyond the Module 8 `Was Returned`/`Discount Band` columns; display folders or descriptions used | 2: Keys hidden; a few measures live outside `_Measures`, or one unnecessary calculated column on a fact | 1: Several keys visible; measures scattered across tables | 0: Nothing hidden |
| **A5. Verified totals** (4) | 4: Unfiltered Total Revenue $50,613,219.96; Return Count 12,937; Target Revenue $57,267,737.00; Units On Hand 134,219 all match | 3: Three of four match | 1: Two match | 0: Fewer than two |

## B. DAX measures (25 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Count, home, format** (4) | 4: ≥28 explicit measures in `_Measures`, every one formatted, names Title Case, descriptions on the new ones | 3: 25–27 measures, all formatted | 2: ≥25 but several unformatted or some outside `_Measures` | 0: Fewer than 20 |
| **B2. Base and returns measures** (5) | 5: All 13 (brief groups *Base* and *Returns*) present and correct: Net Revenue $47,785,084.45; Return Rate 7.63%; Refund % 5.59%; Net Margin % 40.43% | 4: All present, one wrong value (e.g. Return Rate divides by orders not lines) | 2: Net Revenue correct but two or more of the ratios wrong or missing | 0: No returns measures, or Net Revenue wrong |
| **B3. Targets** (4) | 4: Target Revenue, Attainment %, Target Revenue To Date, Attainment % To Date all correct (2025 93.93%; 2026 to date 94.03%; overall to date 91.27%); To Date logic explained in the model doc | 3: All four present; To Date variant off because it uses the Dates maximum instead of the last sales date (shows 88.38% for all years) | 2: Attainment % correct; no To Date variant | 0: Attainment uses a many-to-many or returns blanks for categories |
| **B4. % of total, ranking, iterator** (4) | 4: % of Total Revenue correct in a category visual (Water Sports 39.20%) and still correct with a Year slicer; Category Rank uses `RANKX ( ALL … )` correctly (1–7, no ties); Average Order Value (X) via `AVERAGEX ( VALUES ( Sales[OrderID] ) … )` = $465.64 (Level 1's DIVIDE version alongside is fine) | 3: All three correct; % of Total uses `ALL ( Products )` so it breaks under a Brand slicer (acceptable, noted) | 2: One of the three wrong (e.g. AOV = SUM/COUNT of lines $298.60) | 0: Two or more wrong |
| **B5. Channel, promo, customers** (4) | 4: Online Share % 43.24% (2026: 49.00%); Promo Revenue % 47.13%; Discount Amount $3,982,066.65 (SUMX; gross − net $3,982,188.11 also accepted); New Customers 2025 = 1,892 and Returning = 13,341 | 3: Four of five correct | 2: Three of five, or New Customers counts first *orders* not first *customers* | 0: Fewer than three |
| **B6. Calculation group and parameters** (4) | 4: *Time Calculations* (≥5 items) applied to ≥3 base measures in one visual; dynamic format string makes YoY % a percentage; field parameter switches ≥4 measures; Discount Scenario drives Projected Revenue ($49,135,867.26 at 10%) | 3: All present; YoY % shows as currency (no format string) or the field parameter has fewer than 4 measures | 2: Calculation group present but applied to only one measure, or what-if parameter not wired to a measure | 0: No calculation group, or no parameters |

## C. Time intelligence & semi-additive (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Time-intelligence measures** (4) | 4: ≥4 TI measures correct: Revenue PY (2026: $11,815,659.61), YoY % (2025: 12.90%), YTD (Jun 2025: $4,921,695.53), Rolling 12M (Oct 2026: $13,068,366.99); consistent naming | 3: Four present, one wrong (typically Rolling 12M using `-365, DAY` or `LASTDATE` on the fact) | 2: Two or three present and correct | 0: Fewer than two, or TI built without the marked date table |
| **C2. Fiscal and like-for-like** (3) | 3: FYTD with `"9/30"` (FY2026 = $12,961,664.15; FYTD at 30 Jun 2026 = $8,664,314.23); Revenue PY (to date) for 2026 = $9,504,432.82 (Jan–Oct 2025) and YoY % (to date) 13.18% | 2: FYTD correct; like-for-like missing or compares to full PY | 1: FYTD uses the calendar year end | 0: Neither |
| **C3. Semi-additive inventory** (3) | 3: Units On Hand uses `LASTNONBLANK`/`LASTNONBLANKVALUE` (or `LASTDATE` with a documented caveat): 134,219 overall, 100,816 for 2025, 109,641 for Jan 2026; by Region and Category totals sum to 134,219; Inventory Value at Cost $17,816,788.44; Lines Below Reorder Point 69 | 2: Units On Hand correct at the grand total but 2025 shows blank (LASTDATE on Dates with no snapshot on 2025-12-31 — note: there is one, so this usually means LASTDATE on a date with no data such as 2026-12-31) | 1: Closing balance wrong at one level, or one of the two companion measures missing | 0: SUM of UnitsOnHand (9,892,629) shown anywhere |

## D. Visuals & analytics (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Five named pages** (2) | 2: Pages named exactly and in order; hidden tooltip/drill-through pages hidden | 2: Same | 1: One name differs or one page missing | 0: Two or more missing |
| **D2. Executive summary and Sales vs target** (4) | 4: Both pages meet the brief minimums; calculation group visible on the summary; attainment compares like with like (To Date measures); store table shows a visual-calc RANK that changes with the Year slicer | 3: Both meet minimums; rank is a DAX measure instead of a visual calc (acceptable, noted) | 2: One page incomplete, or attainment shows 81.17% for 2026 without the To Date version | 0: Either page missing |
| **D3. Products & returns and Inventory** (4) | 4: Both meet minimums; decomposition tree present; Inventory page uses a month slicer and the line visual shows the closing-balance pattern (peak 236,141 in Jun 2026) | 3: Both meet minimums; one required visual missing | 2: One page incomplete | 0: Either page missing |
| **D4. Customers page, visual calcs, analytics** (3) | 3: ≥2 visual calculations working; what-if slicer and Projected Revenue card; New vs Returning 2025; ≥2 Module 8 analytics features across the report | 2: One visual calc missing or one analytics feature | 1: Page present without the what-if or without visual calcs | 0: Page missing |
| **D5. Design carry-over** (2) | 2: Insight titles with numbers, alt text on every visual, Meridian theme, nav buttons, synced slicers, consistent formats | 1: Theme and titles present; alt text incomplete or slicers unsynced | 1: Same | 0: Default theme, default titles |

## E. Security (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Dynamic roles** (4) | 4: Module 10's three roles present by name: *Region Manager* dynamic via `USERPRINCIPALNAME()` and the hidden `Security Region Access` table with "All" handled; *Store Manager* filters Employees **and** Stores through `PATHCONTAINS`; *Executive* unfiltered; every filter sits on Stores so all four facts and Employees follow; unknown user sees nothing | 3: Region Manager and Executive correct; Store Manager filters Employees only, or "All" handled through the Executive role rather than in Region Manager (documented) | 2: One dynamic role; or filter placed on Sales only so Returns/Inventory leak | 0: Static roles only, or no RLS |
| **E2. Test matrix** (4) | 4: All 8 users tested with View as; Total Revenue, Net Revenue and Units On Hand recorded; values match (West $9,223,765.26 / Mountain $4,652,022.13 / Central $6,130,369.16 / East $8,720,854.58 / Online $21,886,208.83 / All $50,613,219.96 / unknown blank); grader's three re-tests agree | 3: All 8 tested; one value off | 2: Fewer than 6 users tested, or only Total Revenue recorded | 0: No test matrix |
| **E3. Security hygiene** (2) | 2: Security table hidden; no visual exposes it; RLS limitations noted in the doc (Desktop does not enforce; workspace Admins/Members/Contributors bypass; export) | 1: Table hidden; limitations not noted | 1: Same | 0: Security table visible in the report |

## F. Performance & lifecycle (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. Performance budget** (3) | 3: Performance Analyzer evidence for all 5 pages; max visual ≤ 1,500 ms and max DAX query ≤ 1,000 ms; model size stated ≤ 40 MB; 0 bidirectional; any exception explained | 2: Evidence for all pages; one visual 1,500–2,500 ms with a fix attempted and described | 1: Evidence for some pages, or a visual over budget with no explanation | 0: No evidence |
| **F2. Git history** (3) | 3: PBIP in Git; ≥5 descriptive commits that track the build order; `.gitignore` excludes `cache.abf` and `localSettings.json`; `git-log.txt` submitted | 2: ≥5 commits; cache committed or messages generic ("update") | 1: Fewer than 5 commits, or a `.pbix` instead of `.pbip` | 0: No repository |
| **F3. Pipeline (or notes)** (2) | 2: Dev → Test pipeline with the `DataFolder` rule on Test, evidence submitted; **or** offline notes with exact paths and the rule value | 2: Same | 1: Pipeline without a rule, or notes without paths | 0: Neither |
| **F4. Submission completeness** (2) | 2: Every checklist item present and correctly named; self-check included | 2: Same | 1: One item missing or misnamed (self-check missing = this level) | 0: Two or more missing |

## G. Memo & documentation (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **G1. Six insights, correct numbers** (4) | 4: Six insights, ≥1 per stakeholder; every number matches reference or computed values; each visible in the report | 3: Six insights; one number off by rounding or filter | 2: Four or five insights, or two wrong numbers | 0: Fewer than four, or numbers mostly wrong |
| **G2. Insight, not description** (2) | 2: Each is a claim someone could act on ("Footwear's net margin is 32% after refunds, 14 points below Climbing") | 1: Mostly claims; one or two descriptions | 1: Same | 0: Descriptions only |
| **G3. Audience, length, caveats** (2) | 2: One page, ≤500 words, no tool jargon, all five caveats | 1: Over length, or jargon, or caveats incomplete | 1: Same | 0: Missing |
| **G4. Model documentation** (2) | 2: One page with tables (grain, rows), relationships (with the Category reasoning), measure dictionary (every measure, one-line definition, format), RLS matrix, size, PA maximum | 1: Two of the three sections, or measure dictionary lists names without definitions | 1: Same | 0: Missing |

---

## Score sheet

| Area | Max | Score |
|---|---|---|
| A. Model | 20 | |
| B. DAX measures | 25 | |
| C. Time intelligence & semi-additive | 10 | |
| D. Visuals & analytics | 15 | |
| E. Security | 10 | |
| F. Performance & lifecycle | 10 | |
| G. Memo & documentation | 10 | |
| **Total** | **100** | |

Grader comments (three specific fixes, ranked by points gained):

1.
2.
3.

---

# Self-check (students: fill this in and submit it as `Self-check.md`)

Be honest; the self-check is not graded for accuracy, but it is required. For each line, tick the level you believe you reached and write the evidence a grader would use. No evidence usually means Developing.

| Line | What I checked | My level (E / P / D / M) | Evidence (number, page, visual, commit) |
|---|---|---|---|
| A1 | Model view shows exactly the tables in brief 2.1; row counts ___ / ___ / ___ / ___ | | |
| A2 | Every relationship many-to-one, single; Targets → Category ← Products; 0 bidirectional | | |
| A3 | Dates marked; auto date/time off; FY2026 = Oct 2025–Sep 2026; range to 2026-12-31 | | |
| A4 | Keys hidden; all measures in `_Measures`; Security hidden | | |
| A5 | Total Revenue $50,613,219.96 · Return Count 12,937 · Target Revenue $57,267,737.00 · Units On Hand 134,219 | | |
| B1 | Number of explicit measures: ___; all formatted | | |
| B2 | Net Revenue $47,785,084.45 · Return Rate 7.63% · Refund % 5.59% · Net Margin % 40.43% | | |
| B3 | Attainment 2025 93.93% · To Date 2026 94.03% · overall To Date 91.27% | | |
| B4 | Water Sports 39.20% / rank 1 · AOV $465.64 | | |
| B5 | Online % 43.24% · Promo % 47.13% · Discount $3,982,066.65 · New 2025 1,892 · Returning 13,341 | | |
| B6 | Calc group on measures: ___, ___, ___; field parameter measures: ___; Projected Revenue at 10% = $49,135,867.26 | | |
| C1 | PY 2026 $11,815,659.61 · YoY 2025 12.90% · YTD Jun 2025 $4,921,695.53 · R12M Oct 2026 $13,068,366.99 | | |
| C2 | FY2026 $12,961,664.15 · FYTD Jun 2026 $8,664,314.23 · PY (to date) 2026 $9,504,432.82 (13.18%) | | |
| C3 | Units On Hand 134,219 / 2025: 100,816 / Jan 2026: 109,641 · Value $17,816,788.44 · Below reorder 69 | | |
| D1 | Page names exact and in order | | |
| D2 | Executive summary: cards ___, calc-group matrix ___, field parameter ___; Sales vs target: RANK visual calc ___ | | |
| D3 | Products & returns: decomposition tree ___; Inventory: month slicer ___, closing-balance line ___ | | |
| D4 | Visual calcs: ___ and ___; what-if wired; New vs Returning; analytics features: ___, ___ | | |
| D5 | Insight titles, alt text (___ of ___ visuals), theme, nav, synced slicers | | |
| E1 | Roles: Region Manager ___, Store Manager ___, Executive ___; filters on Stores | | |
| E2 | View as tested for 8 users; three values each recorded in the model doc | | |
| E3 | Security table hidden; limitations noted | | |
| F1 | Max visual ___ ms on page ___; max DAX query ___ ms; model size ___ MB; bidirectional 0 | | |
| F2 | Commits: ___; `.gitignore` excludes cache; `git-log.txt` included | | |
| F3 | Pipeline Dev → Test with `DataFolder` rule / `pipeline-notes.md` | | |
| F4 | Checklist complete; this self-check included | | |
| G1 | Six insights with numbers; one each for Dana, Marcus, Lena, Priya | | |
| G2 | Each insight is a claim | | |
| G3 | One page, ≤500 words, no jargon, five caveats | | |
| G4 | Model doc: tables, relationships, measure dictionary, RLS matrix, size, PA maximum | | |

**My predicted score:** ___ / 100
**The one thing I would fix with another hour:** ___
**The PL-300 domain I am least confident in:** ___
