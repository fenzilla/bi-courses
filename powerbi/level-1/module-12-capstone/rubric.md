# Capstone rubric: Meridian Sales Performance report (100 points)

**Course:** Power BI · Level 1 · Module 12 (capstone)
**Passing:** 70 · **Distinction:** 85 · **Weight:** 40% of the Level 1 grade

Six areas, 25 criteria. Every criterion has four performance levels. Points for each level are shown in the header of each table; graders may award an intermediate value only where the descriptor says "per …". Reference values come from `shared-data/REFERENCE_NUMBERS.md`; the grading walkthrough in `solution-walkthrough.md` shows how to check each line in about 15 minutes.

Level names used throughout:

| Level | Meaning |
|---|---|
| **Exemplary** | Complete, correct, and shows judgement beyond the minimum |
| **Proficient** | Complete and correct; meets the brief |
| **Developing** | Present but incomplete, inconsistent or with a correctable error |
| **Missing** | Absent, or so wrong it does not serve its purpose |

---

## A. Data & model (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **A1. Star schema** (6) | 6: Sales fact with Products, Stores, Customers, Dates dimensions; no extra or duplicate tables; `_Measures` is the only non-data table | 5: Correct star; one leftover table (e.g. an unused dates.csv) still loaded | 3: Star present but one relationship missing or one dimension flattened into Sales | 0: Flat table, or relationships absent |
| **A2. Relationships** (5) | 5: All four are many-to-one, single direction, active; ShipDate relationship inactive if present | 4: Correct, but one relationship is Both direction with no justification | 2: One relationship has wrong cardinality (e.g. many-to-many) or filters the wrong way | 0: Two or more wrong, or auto-detected relationships left unchecked |
| **A3. Date table** (4) | 4: DAX Dates table marked as date table; auto date/time off; MonthName sorted by MonthNumber; `Calendar` hierarchy present | 3: Marked and sorted; auto date/time left on or hierarchy missing | 2: Date table present but not marked, or auto date/time hidden tables used in visuals | 0: No date table; visuals use Sales[OrderDate] hierarchy from auto date/time |
| **A4. Hygiene** (3) | 3: All foreign keys and technical columns hidden; currency columns formatted; Status/Channel etc. have sensible summarization (none) | 2: Keys hidden; one or two numeric columns default to Sum where they should not | 1: Some keys visible in the Data pane | 0: Nothing hidden or formatted |
| **A5. Verified totals** (2) | 2: Total Revenue $50,613,219.96 and 2025 revenue $11,815,659.61 both match; row count 169,502 | 1: One of the two matches | 1: Totals match but only after the grader removes a stray filter | 0: Totals do not match the reference |

## B. Measures (20 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **B1. Count and home** (4) | 4: ≥18 explicit measures in `_Measures` (the 12 from Module 7, the 5 carried from Modules 9–10 and ≥4 new, or 15 + ≥3 new when rejoining), table shows the calculator icon, no implicit measures used in visuals | 3: 15–17 explicit measures in `_Measures` | 2: 15+ measures but some live in Sales or other tables, or one visual uses an implicit Sum | 0: Fewer than 12 explicit measures, or visuals rely mainly on implicit aggregations |
| **B2. The 12 Module 7 measures** (5) | 5: All 12 present, all return the reference value unfiltered (Order Count 108,695; AOV $465.64; Lines per Order 1.56; Margin % 46.02%; Customer Count 22,726) | 4: 12 present, one returns a wrong value (e.g. AOV uses COUNT not DISTINCTCOUNT) | 2: 10–11 present and correct, or 12 present with 2–3 wrong | 0: Fewer than 10, or most wrong |
| **B3. New measures written** (6) | 6: ≥4 new measures (not counting `Selected Store`, `Online Revenue`, `Online Share`, `Overview Title` and `Channel Title`, which Modules 9–10 built), each using at least two functions or measure references, each returning the reference value (e.g. Revenue per Store $1,265,330.50; Avg Units per Order 1.93; House Brand Revenue % 31.59%) | 5: Exactly 3 new, all correct | 3: 3 new, one wrong value or one that is trivially a renamed SUM | 0: Fewer than 2 new measures, or new measures copied verbatim from the solution with no verification evidence |
| **B4. Level 1 scope** (2) | 2: No time-intelligence or Level 2 functions; CALCULATE used only in the single-filter form | 2: Same | 1: One YoY-style measure present (points lost here even if correct) | 0: Multiple Level 2 techniques used |
| **B5. Formatting and naming** (3) | 3: Every measure has a format (currency, whole number, percent 1–2 dp); names are Title Case nouns; descriptions set on the new measures | 2: All formatted; one inconsistent name or decimal setting | 1: Several measures unformatted (e.g. Margin % shows 0.4602) | 0: No formatting applied |

## C. Visuals & interactivity (25 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **C1. Four named pages** (3) | 3: Pages named exactly *Executive summary*, *Sales trends*, *Products & brands*, *Stores & customers*, in order; Store detail and tooltip hidden | 2: All four present, one name differs or hidden pages visible | 1: Three of four pages present | 0: Fewer than three |
| **C2. Executive summary** (4) | 4: 4–6 KPI cards, one trend, one composition, one store/region visual, Year slicer; a CEO can read Q1, Q2 and Q4 in 30 seconds | 3: All elements present but crowded or one KPI duplicated | 2: Missing one element type (e.g. no trend) | 0: Page is a dump of tables or has fewer than three visuals |
| **C3. Sales trends** (3) | 3: Month × Year line (seasonality visible), Online Share by year, Year × Category matrix or clustered columns; growth readable without a YoY measure | 2: Two of the three visuals | 1: One trend visual, or years not comparable side by side | 0: No trend visual |
| **C4. Products & brands** (3) | 3: Category revenue and Margin %, brand share, Top 10 products (Top N filter), Category/Subcategory matrix | 2: Three of the four | 1: Two of the four | 0: Page missing or shows only a table |
| **C5. Stores & customers** (3) | 3: Store ranking, region map or bar, Revenue per Store, LoyaltyTier, Segment, Customer Count; new stores identifiable | 2: Five of the six | 1: Three or four | 0: Page missing |
| **C6. Chart choice** (2) | 2: Every chart type suits its question (trend → line, composition → bar/donut with ≤8 slices, ranking → sorted bar, part-to-whole over time → 100% stacked or line of %) | 2: Same | 1: One misuse (e.g. pie of 35 subcategories; line chart of categories) | 0: Repeated misuse |
| **C7. Drill-through** (2) | 2: Right-click any store → Store detail; page shows the store name and ≥4 measures; Back button works | 2: Same | 1: Drill-through exists but Back button missing or page shows wrong store context | 0: No drill-through |
| **C8. Bookmarks and buttons** (2) | 2: ≥2 bookmarks, each wired to a button, each does what its label says after the grader changes slicers | 2: Same | 1: Bookmarks exist but one button is unwired or captures a stale state | 0: No bookmarks |
| **C9. Tooltip page** (1) | 1: Tooltip page (hidden, tooltip size) shows on hover over ≥1 Products visual with ≥2 measures | 1: Same | 0.5: Tooltip page exists but not attached | 0: None |
| **C10. Slicers and interactions** (2) | 2: Year slicer synced on all four pages; interactions edited deliberately (e.g. all-years card unaffected); slicers labelled | 2: Same | 1: Slicer present on each page but not synced, or an interaction obviously wrong | 0: No slicers |

## D. Design & accessibility (15 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **D1. Theme and consistency** (3) | 3: Meridian theme applied; fonts, colours and card styles identical across pages; category colours consistent across all visuals | 2: Theme applied; one visual overrides colours inconsistently | 1: Theme applied but default colours left on several visuals | 0: Default Power BI theme |
| **D2. Layout** (3) | 3: Grid alignment, Z-pattern (KPIs top-left, detail bottom-right), consistent margins, no overlapping visuals, nav bar in the same place on every page | 2: Aligned; one page crowded | 1: Noticeable misalignment or overlap | 0: Visuals scattered |
| **D3. Insight titles** (3) | 3: Every chart title states a finding with a number ("Online is 49% of 2026 revenue, up from 36% in 2022") | 2: Every chart has a sentence title; a few lack numbers | 1: Mix of insight titles and field-name titles | 0: Default titles |
| **D4. Alt text and accessibility** (3) | 3: Alt text on every visual describes the insight; tab order sensible; contrast adequate; no colour-only encoding without labels | 2: Alt text on every visual, some generic ("bar chart of revenue") | 1: Alt text on some visuals | 0: None |
| **D5. Number formats and mobile** (3) | 3: Formats consistent per the brief; mobile layout on all four pages with KPIs at top | 2: Formats consistent; mobile layout on Executive summary only | 1: Mobile layout present but formats inconsistent, or vice versa | 0: Neither |

## E. Publishing (10 points)

Score **either** the Service column **or** the offline column for E1–E3, never both.

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **E1. Published / documented** (3) | 3: Report in *Meridian Analytics (Dev)*; semantic model and report both present; **or** offline: PDF export of all four pages plus notes with exact paths | 3: Same | 1: Published to My workspace instead, or PDF without notes | 0: Not published and no PDF |
| **E2. Dashboard** (3) | 3: Dashboard with ≥4 tiles from ≥2 pages, titled, tiles sized sensibly; **or** offline: four tiles named with source page and reason | 2: 4 tiles, all from one page, or untitled | 1: 1–3 tiles, or notes list tiles without source | 0: No dashboard / no tile notes |
| **E3. App** (2) | 2: App published with report and dashboard, Executive summary as landing page, link submitted; **or** offline: app name, landing page, audience and paths described | 2: Same | 1: App created but report or dashboard missing, or link not submitted | 0: No app / no notes |
| **E4. Submission completeness** (2) | 2: All checklist items present, correctly named, self-check included | 2: Same | 1: One item missing or misnamed (self-check missing = this level) | 0: Two or more missing |

## F. Findings memo (10 points)

| Criterion | Exemplary | Proficient | Developing | Missing |
|---|---|---|---|---|
| **F1. Five insights, correct numbers** (4) | 4: Five insights; every number matches the reference data (within rounding); each number is visible in the report | 3: Five insights; one number off by a rounding or filter slip | 2: Three or four insights, or two wrong numbers | 0: Fewer than three insights, or numbers mostly wrong |
| **F2. Insight, not description** (3) | 3: Each is a claim Dana could act on or question ("the three new East stores average under $420k vs ~$800k for mature stores") | 2: Most are claims; one is a description ("the chart shows revenue by region") | 1: Mostly descriptions | 0: No findings, just a list of visuals |
| **F3. Audience and length** (2) | 2: One page, ≤450 words, addressed to Dana, no tool jargon (no "measure", "slicer", "DAX") | 2: Same | 1: Over one page, or jargon throughout | 0: Missing |
| **F4. Caveats** (1) | 1: States the date range, partial 2026, and that returns are not in the model | 1: Same | 0.5: One caveat | 0: None |

---

## Score sheet

| Area | Max | Score |
|---|---|---|
| A. Data & model | 20 | |
| B. Measures | 20 | |
| C. Visuals & interactivity | 25 | |
| D. Design & accessibility | 15 | |
| E. Publishing | 10 | |
| F. Findings memo | 10 | |
| **Total** | **100** | |

Grader comments (three specific fixes, ranked by points gained):

1.
2.
3.

---

# Self-check (students: fill this in and submit it as `Self-check.md`)

Be honest; the self-check is not graded for accuracy, but it is required. For each line, tick the level you believe you reached and write the number or evidence a grader would use. If you cannot write evidence, you are probably at Developing.

| Line | What I checked | My level (E / P / D / M) | Evidence (number, page, visual) |
|---|---|---|---|
| A1 | Model view shows Sales + 4 dimensions + `_Measures`, nothing else | | |
| A2 | Four relationships many-to-one, single, active | | |
| A3 | Dates marked; auto date/time off; MonthName sorted | | |
| A4 | Keys hidden; currency formatted | | |
| A5 | Unfiltered Total Revenue = $50,613,219.96; 2025 = $11,815,659.61 | | |
| B1 | Number of explicit measures in `_Measures`: ___ | | |
| B2 | Order Count 108,695 · AOV $465.64 · Lines per Order 1.56 · Margin % 46.02% | | |
| B3 | My new measures (beyond the 17 carried from Modules 7–10) and their unfiltered values: ___ | | |
| B4 | I searched for SAMEPERIODLASTYEAR / DATEADD / TOTALYTD and found none | | |
| B5 | Every measure has a format | | |
| C1 | Page names exact; Store detail and tooltip hidden | | |
| C2 | Executive summary: cards ___, trend ___, composition ___, store/region ___, slicer ___ | | |
| C3 | Sales trends: month × year line, Online Share by year, year × category | | |
| C4 | Products & brands: category, brand, top 10, matrix | | |
| C5 | Stores & customers: ranking, region, Revenue per Store, tier, segment, customers | | |
| C6 | I can name the question each chart answers | | |
| C7 | Drill-through tested from a store; Back works | | |
| C8 | Bookmarks: ___ and ___; both re-tested after my last change | | |
| C9 | Tooltip page attached to: ___ | | |
| C10 | Year slicer synced on 4 pages; interactions checked | | |
| D1 | Theme applied; colours consistent | | |
| D2 | Grid alignment; nav bar same place on every page | | |
| D3 | Every chart title is a sentence with a number | | |
| D4 | Alt text on every visual (count: ___ visuals, ___ with alt text) | | |
| D5 | Formats consistent; mobile layout on: ___ | | |
| E1 | Published to Meridian Analytics (Dev) / PDF + notes | | |
| E2 | Dashboard tiles: ___ (list) | | |
| E3 | App link / app notes: ___ | | |
| E4 | Checklist complete; this self-check included | | |
| F1 | Five insights with numbers; each number found in a visual | | |
| F2 | Each insight is a claim, not a description | | |
| F3 | One page, ≤450 words, no jargon | | |
| F4 | Caveats present | | |

**My predicted score:** ___ / 100
**The one thing I would fix with another hour:** ___
