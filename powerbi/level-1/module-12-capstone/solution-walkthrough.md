# Capstone solution walkthrough: Meridian Sales Performance report

**Course:** Power BI · Level 1 · Module 12 (capstone)
**Audience:** instructors and graders; students only after submission
**Reference file:** `Meridian-L1-Capstone.pbix` as described below (one good answer, not the only one)

This document has five parts: (1) the model as it should look, (2) every measure with its DAX and expected value, (3) the four pages visual by visual, (4) the five findings the memo should contain, (5) a 15-minute grading walkthrough mapped to `rubric.md`.

All numbers come from `shared-data/REFERENCE_NUMBERS.md` or were computed with the method stated, using pandas on `shared-data/data/L1-core/sales_all.csv` joined to `stores.csv` and `products.csv` on StoreID / ProductID. Revenue = SUM(LineTotal); Cost = SUM(LineCost).

---

## Part 1: The model

Unchanged from Module 11. Model view shows:

| Table | Rows | Role |
|---|---|---|
| Sales | 169,502 | Fact, order-line grain. Keys hidden: OrderLineID stays visible, OrderID visible (needed for DISTINCTCOUNT), ProductID / StoreID / CustomerID hidden; LineTotal, LineCost, Quantity, UnitPrice and Discount hidden since Module 7; the Module 7 calculated column `Line Margin` may still be present (harmless) |
| Products | 343 | Dimension |
| Stores | 40 | Dimension (39 physical + WEB) |
| Customers | 24,000 | Dimension |
| Dates | 1,826 | DAX table (CALENDAR 2022-01-01 → 2026-12-31), **marked as date table**, MonthName sorted by MonthNumber, `Calendar` hierarchy (Year > Quarter > MonthName) |
| StoreBudget2026 | 480 | Second fact from Module 3, unrelated and hidden; students may delete it or leave it (A1 does not penalise it, since Level 2 uses it) |
| _Measures | 0 | Measure home, calculator icon; 17 measures on arrival (12 from Module 7, 5 from Modules 9–10) |

Relationships: Sales[ProductID] → Products[ProductID], Sales[StoreID] → Stores[StoreID], Sales[CustomerID] → Customers[CustomerID], Sales[OrderDate] → Dates[Date]: all many-to-one, single direction, active. Sales[ShipDate] → Dates[Date] inactive (from Module 6; unused in Level 1). Auto date/time **off** (File → Options and settings → Options → Current file → Data Load).

Quick model check: an unfiltered card of Total Revenue reads **$50,613,219.96**; a table of Dates[Year] and Total Revenue shows 2025 = **$11,815,659.61**.

## Part 2: The measures

### 2.1 The 12 Module 7 measures

```dax
Total Revenue = SUM ( Sales[LineTotal] )

Total Cost = SUM ( Sales[LineCost] )

Gross Margin = [Total Revenue] - [Total Cost]

Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )

Units Sold = SUM ( Sales[Quantity] )

Order Count = DISTINCTCOUNT ( Sales[OrderID] )

Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )

Average Discount = AVERAGE ( Sales[Discount] )

Customer Count = DISTINCTCOUNT ( Sales[CustomerID] )

Revenue per Customer = DIVIDE ( [Total Revenue], [Customer Count] )

Line Count = COUNTROWS ( Sales )

Lines per Order = DIVIDE ( [Line Count], [Order Count] )
```

| Measure | Format | Expected, no filters | Source |
|---|---|---|---|
| Total Revenue | Currency, 2 dp | $50,613,219.96 | REFERENCE_NUMBERS grand totals |
| Total Cost | Currency, 2 dp | $27,320,441.90 | same |
| Gross Margin | Currency, 2 dp | $23,292,778.06 | same |
| Margin % | Percent, 2 dp | 46.02% | same |
| Units Sold | Whole number | 210,224 | same |
| Order Count | Whole number | 108,695 | same |
| Average Order Value | Currency, 2 dp | $465.64 | same |
| Average Discount | Percent, 2 dp | 7.29% | same ("average line discount") |
| Customer Count | Whole number | 22,726 | same ("customers who purchased") |
| Revenue per Customer | Currency, 2 dp | $2,227.11 | 50,613,219.96 / 22,726 (computed) |
| Line Count | Whole number | 169,502 | same ("order lines") |
| Lines per Order | Decimal, 2 dp | 1.56 | 169,502 / 108,695 = 1.5594 |

### 2.1b The five Module 9–10 measures (carried, not "new")

```dax
Selected Store = SELECTEDVALUE ( Stores[StoreName], "All stores" )          -- Module 9, Store detail title

Online Revenue = CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )  -- Module 10

Online Share = DIVIDE ( [Online Revenue], [Total Revenue] )                 -- Module 10, Percentage 1 dp

Overview Title = "Meridian revenue " & FORMAT ( [Total Revenue], "$#,0.0,,M" )

Channel Title = "Online is " & FORMAT ( [Online Share], "0.0%" ) & " of revenue in " & SELECTEDVALUE ( Dates[Year], "all years" )
```

`Online Revenue` = **$21,886,208.83** and `Online Share` = **43.2%** (43.24% at two decimals) with no filters. These five count toward the 15 but not toward B3; a student who rebuilt the file from scratch and lacks them loses nothing as long as the total reaches 15 with three genuinely new measures.

### 2.2 The new measures

The three the brief recommends, then three alternatives students may substitute. All values computed with pandas as stated.

A note on the online share first. Dana's question 4 is answered by `Online Share` from Module 10 (2.1b), which reads 43.2% unfiltered and, by year, 36.0% · 39.8% · 43.4% · 45.7% · 49.0% (matching the "Revenue by channel and year" table). Students who write a fresh `Online Revenue % = DIVIDE ( CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ), [Total Revenue] )` have simply duplicated it; accept it, but it does not count as new.

Why CALCULATE: the measure must compute online revenue *inside* a visual that is not filtered to Online. `CALCULATE` evaluates `[Total Revenue]` with Channel forced to "Online" while the denominator keeps the visual's own filters. In a visual sliced to Channel = Store the measure correctly returns 0%; in one sliced to Online it returns 100%. CALCULATE with one simple filter is the one Level 2 function we borrow; copy it exactly; Level 2 Module 4 explains it. Any other use of CALCULATE (two filters, FILTER, ALL, time intelligence) is scored under B4.

```dax
Revenue per Store =
DIVIDE ( [Total Revenue], DISTINCTCOUNT ( Sales[StoreID] ) )
```
Expected, no filters: **$1,265,330.50** = 50,613,219.96 / 40 (all 40 stores including WEB have sales). With a Channel = Store filter: **$736,590.03** = 28,727,011.13 / 39, where 28,727,011.13 = 50,613,219.96 − 21,886,208.83. By year, physical stores only: 2022 $145,817.13 (36 stores) · 2023 $156,722.10 (36) · 2024 $155,978.08 (38) · 2025 $164,675.61 (39) · 2026 $140,668.79 (39, Jan–Oct). Note the denominator counts stores *with sales in the current filter context*, which is why 2022 divides by 36 physical stores (S037–S039 had not opened). Students should be able to explain that in their walkthrough; a version using `COUNTROWS ( Stores )` instead gives 1,265,330.50 unfiltered too but divides by 40 in every year, overstating the drop in early years. Both are accepted at Proficient; the DISTINCTCOUNT version with the explanation is Exemplary.

```dax
Average Units per Order =
DIVIDE ( [Units Sold], [Order Count] )
```
Expected, no filters: **1.93** = 210,224 / 108,695 = 1.9341. Stable by year (1.93–1.94). Water Sports alone: 1.34 (big-ticket items, fewer per basket).

```dax
House Brand Revenue % =
DIVIDE (
    CALCULATE ( [Total Revenue], Products[Brand] = "Meridian" ),
    [Total Revenue]
)
```
Expected: **31.59%** = 15,987,709.41 / 50,613,219.96 (Meridian brand revenue from the "Revenue by brand" table). The same single-filter CALCULATE form as Module 10's `Online Revenue`, on a different column. House-brand Margin % is 45.08% vs 46.45% for other brands (computed): a slightly lower margin on the own brand, which is a reasonable sixth insight.

Alternatives (any three new measures of this difficulty satisfy B3):

```dax
Discount Amount =
SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )
```
Expected: **$3,982,066.65** (the Module 7 stretch-goal value; exact sum of Quantity × UnitPrice × Discount over 169,502 rows = 3,982,066.6455). A student who instead computes gross minus net, `SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] ) - [Total Revenue]`, gets **$3,982,188.11** (gross 54,595,408.07 − 50,613,219.96), about $121 higher because each stored LineTotal was rounded to the cent; accept either with the explanation. Discounts are 7.29% of gross list value, which happens to match Average Discount because discounting is uniform in the synthetic data, not as a general identity. Students who used a calculated column `Sales[DiscountAmt]` plus SUM get the SUMX number and are accepted.

```dax
Average Unit Price = DIVIDE ( [Total Revenue], [Units Sold] )
```
Expected: **$240.76** = 50,613,219.96 / 210,224. (Not the same as AVERAGE(Sales[UnitPrice]) = $259.42, which ignores quantity and discount; a student who writes that version should name it "Average List Price" instead.)

```dax
Store Revenue % = 1 - [Online Share]
```
Expected: **56.76%**. Trivial, so it counts as a new measure only at Developing on its own; fine as a fourth.

**Not accepted (B4):** anything with `SAMEPERIODLASTYEAR`, `DATEADD`, `PARALLELPERIOD`, `TOTALYTD`, `DATESYTD`, `DATESINPERIOD`, `PREVIOUSYEAR`, or a "Prior Year Revenue" built with `CALCULATE ( ..., Dates[Year] = SELECTEDVALUE ( Dates[Year] ) - 1 )`. The last one is clever and correct, and it is still time intelligence by another name; mark it Developing on B4 and tell the student it is exactly the right instinct for Level 2.

## Part 3: The pages

Theme: Meridian theme JSON from Module 10 (forest green `#1F5F3F` accent, amber `#D9892B` and slate `#4A5A6A` as the next data colours, white background, dark grey `#333333` text, Segoe UI). Nav bar: five buttons top-left on every page (Summary · Trends · Products · Stores · Reset), **Action → Page navigation** for the first four, **Bookmark → Reset view** (the Module 9 bookmark, Current page unticked) for the last. Year slicer (Dates[Year], tile style, multi-select) top-right on every page, synced (**View → Sync slicers**, all four pages ticked for both Sync and Visible).

### Page 1: Executive summary (mobile layout required)

| Visual | Fields | Insight title (reference wording) | Alt text |
|---|---|---|---|
| Card × 5 (row across top) | Total Revenue · Gross Margin · Margin % · Order Count · Online Share | (cards use the measure name as title; Online Share can keep the Module 10 `Channel Title`) | "Total revenue since 2022 is $50.6 million" etc. |
| Line chart | X: Dates[Year] > Month hierarchy at Year level (or Dates[YearMonth]); Y: Total Revenue | "Revenue has grown roughly 12% a year since 2022; 2026 is a partial year to October" | "Line of monthly revenue 2022–2026 rising from about $0.3M to peaks above $1.5M each summer and December" |
| Bar chart (horizontal, sorted) | Y: Products[Category]; X: Total Revenue; data labels on | "Water Sports is 39% of revenue, more than the next three categories combined" | "Sorted bar: Water Sports $19.8M, Camping $7.5M, Climbing $5.6M, Apparel $5.2M, Hiking $4.9M, Footwear $4.9M, Accessories $2.8M" |
| 100% stacked column | X: Dates[Year]; Y: Total Revenue; Legend: Stores[Channel] | "Online has grown from 36% of revenue in 2022 to 49% in 2026" | "Stacked columns by year showing online share rising each year" |
| Map (bubble) or bar | Location: Stores[State] (or Latitude/Longitude); Size: Total Revenue; filter Channel = Store | "Store revenue is spread evenly: West $9.2M, East $8.7M, Central $6.1M, Mountain $4.7M" | "Map of US with bubbles per state sized by store revenue" |

Interactions: in this reference the five cards *do* respond to the Year slicer, because Dana wants to pick a year. One extra small card "All-years revenue" is placed under the slicer with interaction from the slicer set to None, as in Module 9, so the comparison point never moves. Either design is acceptable under C10 if deliberate.

Mobile layout (**View → Mobile layout**): cards in two columns at the top, then the line chart, then the category bar. The map is omitted from the phone layout.

### Page 2: Sales trends

| Visual | Fields | Insight title | Note |
|---|---|---|---|
| Line chart | X: Dates[MonthName] (sorted by MonthNumber); Y: Total Revenue; Legend: Dates[Year] | "Every year peaks in July and December; February is the trough" | The seasonality view. 2025: Jul $1,590,105.83, Dec $1,526,538.22, Feb $387,884.28 (REFERENCE_NUMBERS monthly table). |
| Clustered column | X: Dates[Year]; Y: Total Revenue; data labels | "2023 +14%, 2024 +12%, 2025 +13%: steady growth; 2026 is Jan–Oct only" | The growth answer without a YoY measure. Values: 8,207,620.96 · 9,366,952.25 · 10,465,846.94 · 11,815,659.61 · 10,757,140.20. The percentages in the title are read from the visible values (9.37/8.21 − 1 = 14.13% etc.) and quoted in the memo. |
| Line chart | X: Dates[Year]; Y: Online Share; data labels, 1 dp | "Online share has risen every year: 36.0% → 39.8% → 43.4% → 45.7% → 49.0%" | Uses the Module 10 measure. |
| Matrix | Rows: Products[Category]; Columns: Dates[Year]; Values: Total Revenue; conditional formatting (background colour scale) | "Water Sports grew from $3.1M to $4.6M; every category grew every full year" | Values match the "Revenue by year × category" table. |
| Card | Average Units per Order | — | 1.93, flat by year |

### Page 3: Products & brands (tooltip page attached)

| Visual | Fields | Insight title | Note |
|---|---|---|---|
| Clustered bar + line (combo) or bar with Margin % as second visual | Y: Products[Category]; X: Total Revenue; line: Margin % | "Margins are 45–47% in every category; Climbing is highest at 47.0%, Camping lowest at 44.7%" | Category Margin % (computed): Climbing 46.99, Water Sports 46.51, Accessories 45.93, Footwear 45.89, Apparel 45.73, Hiking 45.43, Camping 44.71. |
| Donut (8 slices, acceptable) | Legend: Products[Brand]; Values: Total Revenue | "The Meridian house brand is 32% of revenue; NorthForge is the largest third-party brand at 15%" | Meridian 15,987,709.41; NorthForge 7,770,625.62 (15.35%). |
| Bar, Top N filter = 10 by Total Revenue | Y: Products[ProductName]; X: Total Revenue | "All ten best-selling products are Water Sports; the Expedition Paddle 330 leads at $804k" | Top 10 list in REFERENCE_NUMBERS; all are paddles, kayaks, PFDs and dry bags. |
| Matrix | Rows: Category > Subcategory; Values: Total Revenue, Units Sold, Margin % | "Water Sports sells fewer units (27k) than any other category but earns the most" | Water Sports units 27,084 is the lowest unit count of the seven categories; revenue per unit $732.49 vs $240.76 overall (computed). |
| Card | Average Unit Price or House Brand Revenue % | — | optional new-measure home |

Tooltip page `Product tooltip` (hidden, **Page information → Allow use as tooltip**, canvas type Tooltip): cards for Total Revenue, Units Sold, Margin %, Average Discount; attached to the Top 10 bar and the matrix via **Format visual → General → Tooltips → Type: Report page**.

### Page 4: Stores & customers (drill-through source)

| Visual | Fields | Insight title | Note |
|---|---|---|---|
| Bar, sorted, filtered Channel = Store | Y: Stores[StoreName]; X: Total Revenue | "Mature stores earn $680k–$823k; Grand Rapids leads at $823k. The three new East stores are below $420k" | Top: S025 Grand Rapids 823,480.17. Bottom three: S038 Portland 242,526.19 (opened 2025-06-19), S037 Burlington 413,917.02 (2024-06-02), S039 Tampa 417,733.66 (2024-07-19). Right-click → **Drill through → Store detail**. |
| Clustered bar | Y: Stores[Region]; X: Total Revenue and Revenue per Store (two bars or a table) | "Mountain has the fewest stores (6) but the highest revenue per store, $775k" | Revenue per Store by region, physical, all years (computed): Mountain 775,337.02 (6 stores), West 768,647.10 (12), Central 766,296.14 (8), East 670,834.97 (13, dragged down by the three new stores). |
| Column | X: Customers[LoyaltyTier]; Y: Total Revenue | "Bronze members generate $15.3M, nearly four times Gold's $4.0M" | Bronze 15,328,297.61 · Silver 8,576,615.81 · Gold 3,973,658.49; "None" tier customers appear as a blank/None bar for the remainder. |
| Bar | Y: Customers[Segment]; X: Total Revenue | "Weekend Warriors are 35% of revenue; Professional Guides under 5%" | 17,835,406.59 / 50,613,219.96 = 35.24%; Professional Guide 2,397,583.80 = 4.74%. |
| Cards | Customer Count · Revenue per Customer · Revenue per Store | — | 22,726 · $2,227.11 · $1,265,330.50 (or $736,590.03 if the page is filtered to Channel = Store; the reference filters the page to Store so it reads $736,590.03 and says so in the title) |

Drill-through page `Store detail` (hidden; **Drill through** well: Stores[StoreName], Keep all filters on): the Module 9 page extended. Module 9 built the `Selected Store` title card, Total Revenue and Order Count cards, the revenue-by-month line and the category bar; the reference adds cards for Average Order Value, Margin %, Units Sold and Customer Count so C7's "≥4 measures" is met. Back button (added automatically). Test: drill through on Grand Rapids → Total Revenue $823,480.17, Order Count 1,758 (Module 9's test store, Meridian Denver, reads $781,737.50 and 1,650).

Bookmarks (**View → Bookmarks**): `Reset view` (from Module 9, **Update**d after the capstone slicers exist) with all slicers cleared, Data ticked, Current page unticked (so one bookmark serves every page's Reset button); `Online only` captured on Stores & customers with a Channel slicer set to Online. Each wired to a button (**Button → Action → Bookmark**). Students using Selection-pane toggles (Show table / Show chart) instead are equally acceptable.

## Part 4: The five findings

A reference memo. Each finding: claim, numbers, what Dana might ask. All numbers from REFERENCE_NUMBERS unless marked *computed*.

**1. Water Sports is the business.** Water Sports earned $19,838,886.94 of $50,613,219.96 since 2022, 39.20% of revenue, more than Camping, Climbing and Apparel combined (36.00%). All ten best-selling products are Water Sports items, led by the Expedition Paddle 330 at $803,626.14. It does this on the *lowest* unit volume of any category (27,084 units), because its revenue per unit is about $732 against $241 overall (*computed*). → Ask: how exposed are we to a bad summer, and are we under-investing in the other six categories?

**2. Online is about to become the majority channel.** Online was 36.04% of revenue in 2022, 39.77% in 2023, 43.37% in 2024, 45.65% in 2025 and 49.00% in 2026 to date; 43.24% over the whole period. The website is already Meridian's largest single "store" at $21,886,208.83, 26 times the best physical store. → Ask: Priya's forecast of passing 50% in 2027 looks conservative; what does the store estate look like at 55% online?

**3. Growth is steady at about 12% a year, and 2026 is not down.** Revenue rose from $8,207,620.96 (2022) to $9,366,952.25 (+14.13%), $10,465,846.94 (+11.73%) and $11,815,659.61 in 2025 (+12.90%). 2026 shows $10,757,140.20 for January–October only; the same ten months of 2025 totalled about $9.50M (*computed from the monthly table: 11,815,659.61 − 784,688.57 − 1,526,538.22 = 9,504,432.82*), so 2026 is running roughly 13% ahead. Revenue peaks in July and December every year (July 2025 $1,590,105.83; December 2025 $1,526,538.22) and troughs in February ($387,884.28). → Ask: Lena's "2026 is down" reading comes from comparing a partial year with a full one; the leadership pack should show year-to-date like-for-like.

**4. Stores are remarkably even, and the new East stores are ramping, not failing.** The 36 mature stores each earned between $680,520.18 (Richmond) and $823,480.17 (Grand Rapids) over the period. The three stores opened in 2024–2025 sit below $420k because they have had less time: Burlington $413,917.02 (opened June 2024), Tampa $417,733.66 (July 2024), Portland $242,526.19 (June 2025). In 2025 alone Tampa was the highest-earning physical store at $197,521.51 (*computed*), so the ramp is working. Mountain has the fewest stores (6) but the highest revenue per store at $775k; East the most (13) and the lowest at $671k, entirely because of the three new stores (*computed*). → Ask: with stores this uniform, is the next dollar better spent on a 40th store or on the website?

**5. Margin is holding at 46%.** Gross margin was $23,292,778.06, 46.02% of revenue, and has moved only between 45.92% (2022) and 46.11% (2026). Every category sits between 44.71% (Camping) and 46.99% (Climbing) (*computed*). The house brand, Meridian, is 31.59% of revenue (*computed*: $15,987,709.41) and earns a slightly lower margin (45.08%) than third-party brands (46.45%) (*computed*). Discounts cost $3,982,066.65, 7.29% of list value, and half of all order lines carry a promo code (*computed*: 50.09%). → Ask: should the house brand be priced to earn at least the third-party margin?

Alternative acceptable findings: customers (Bronze tier $15.3M vs Gold $4.0M; 22,726 of 24,000 customers have bought; Weekend Warriors 35% of revenue); weekend lift (weekend days are 28.6% of the calendar but 35.26% of revenue, *computed*); basket (1.56 lines and 1.93 units per order, AOV $465.64). Any five correct, numbered, actionable claims satisfy F1–F2.

Caveats line: "Data covers 1 Jan 2022 – 31 Oct 2026; 2026 is ten months. Returns and refunds are not yet in the model, so revenue is gross of returns."

## Part 5: The 15-minute grading walkthrough

Open the pbix, the memo, and REFERENCE_NUMBERS.md side by side. Work top to bottom; write the three ranked fixes as you go.

| Min | Do this | Rubric lines | Pass looks like |
|---|---|---|---|
| 0–2 | **Model view.** Count tables, read the relationship lines, click each to see cardinality and direction. Check the Dates table icon shows it is marked (Table tools → Mark as date table is ticked). File → Options → Current file → Data Load: Auto date/time. | A1, A2, A3 | 5 data tables + `_Measures`; four 1:* single; marked; auto date/time off |
| 2–3 | **Data pane.** Expand Sales: are ProductID/StoreID/CustomerID hidden (View hidden on)? Expand `_Measures`: count measures. Expand Dates: MonthName sort check by dropping it on a quick visual. | A4, B1 | Keys hidden; ≥15 measures; months in calendar order |
| 3–6 | **Blank page scratch.** Add a new page, drop a table with Total Revenue, Margin %, Order Count, Average Order Value, Lines per Order, Customer Count, Online Share, Revenue per Store, Average Units per Order (and any other new measure). Compare: $50,613,219.96 · 46.02% · 108,695 · $465.64 · 1.56 · 22,726 · 43.2% · $1,265,330.50 · 1.93. Add Dates[Year] as rows: 2025 = $11,815,659.61, Online Share 2025 = 45.7%. Delete the scratch page. | A5, B2, B3 | All match within rounding |
| 6–7 | **DAX scan.** In `_Measures`, click each new measure to read its formula; search the formula bar text for SAMEPERIODLASTYEAR, DATEADD, TOTALYTD, DATESYTD, PREVIOUSYEAR. Check that CALCULATE appears only in the single-filter form. Check formats (Measure tools → Format). | B4, B5 | None found; every measure formatted |
| 7–10 | **Pages.** Read the page tabs. On each of the four pages: count visuals against the C2–C5 minimums, read every title (is it a sentence with a number?), hover one visual and open Format → General → Alt text, check the nav bar is in the same place. On Products, hover the Top 10 bar: tooltip page appears? Note chart-type misuse. | C1–C6, C9, D1–D3 | Names exact; minimums met; sentence titles; alt text; tooltip pops |
| 10–12 | **Interactivity.** Change the Year slicer to 2025 on Executive summary, go to Sales trends: still 2025? (sync). Set a slicer, press the Reset button: cleared? Press the second bookmark button: does what its label says? On Stores & customers right-click Grand Rapids → Drill through → Store detail: $823,480.17? Back button works? | C7, C8, C10 | All four behaviours work after *your* changes, not the author's saved state |
| 12–13 | **Design and mobile.** View → Mobile layout on Executive summary: populated with KPIs at top? Check number formats on one card, one table, one axis. | D4 (tab order optional), D5 | Mobile layout present; formats consistent |
| 13–14 | **Publishing.** Open the app link (or the PDF + notes). Dashboard: count tiles (≥4), note source pages. App: landing page is Executive summary? Check the submission folder against the checklist; self-check present? | E1–E4 | Published to Dev; ≥4 tiles; app opens on summary; all files present |
| 14–15 | **Memo.** Count insights (5), check each number against the reference or the student's own visual (spot-check two), check each is a claim not a description, length ≤ one page, caveats present. | F1–F4 | Five correct claims; caveats |

Total the score sheet. Typical distribution from pilot cohorts: model and measures are where strong students separate (a wrong AOV or a YoY measure); design is where everyone loses two or three points (alt text and insight titles); the memo is where students who read the rubric score full marks and students who did not score 5–6.

Feedback template for the three ranked fixes:

1. *(largest points gained)* e.g. "Alt text missing on 11 of 18 visuals (D4, +2) and six titles are field names (D3, +2): 20 minutes of work for four points."
2. e.g. "Revenue per Store divides by COUNTROWS(Stores) so 2022 reads $205k instead of $222k; use DISTINCTCOUNT(Sales[StoreID]) and explain the denominator (B3, +1)."
3. e.g. "Memo insight 3 says 2026 is down 9%: it compares ten months with twelve. Compare Jan–Oct 2025 ($9.50M) instead (F1, +1, and it changes the conclusion)."
