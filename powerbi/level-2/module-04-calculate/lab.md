# Lab 04: Marcus's share-and-rank pack

**Course:** Power BI · Level 2 · Module 04
**Time:** 85 minutes (Part A–B ≈ 35 min, Part C–E ≈ 50 min; split across two sittings if needed)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Give me shares, ranks and a top-ten number that still make sense when I click a slicer, and tell me how the stores alone are doing against target."
**You will build:** about eighteen measures using CALCULATE with ALL, ALLEXCEPT, ALLSELECTED, REMOVEFILTERS, KEEPFILTERS, boolean filters, USERELATIONSHIP, CROSSFILTER, RANKX and TOPN, plus the matrices that prove each one.
**Start from:** `Meridian-L2-M03.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M04.pbix`

## Before you start

- Files needed: none to load. All formulas are in `snippets/measures.dax` for copying; type them if you can, the typos are where the learning happens.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): the four steps of CALCULATE and overwrite ("The four steps of CALCULATE", "Your first CALCULATE, read with the four steps", "A boolean filter is sugar for FILTER ( ALL ( column ), condition )", "Several filter arguments at once"), the modifier family and KEEPFILTERS ("The six modifiers", "Which filters survive?", "KEEPFILTERS: intersect instead of overwrite", "Table filters: FILTER over a table vs over VALUES or ALL of a column"), the % of total family ("Three denominators, three measures", "Worked matrix: Year by Category", "Build the share matrix live", "ALLSELECTED: powerful, and easy to misuse"), USERELATIONSHIP and CROSSFILTER ("One Dates table, five roles", "USERELATIONSHIP: activate the ShipDate path for one measure", "CROSSFILTER: change a relationship's direction for one measure"), RANKX and TOPN ("RANKX and TOPN on the Meridian model", "RANKX and TOPN: the details that bite", "'Ignore the slicer' patterns"), common mistakes ("Five common mistakes").
- Every percentage measure in this lab is formatted **Measure tools → Format → Percentage**, 2 decimal places. Every currency measure is Currency, 2 decimals. Ranks are Whole number.
- Create every measure with the `_Measures` table selected in the Data pane, then **Table tools → New measure**.

### Rejoining if you don't have the previous file

1. **Home → Get data → Text/CSV**: load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv` from `shared-data/data/L1-core/` and `returns.csv`, `targets_monthly.csv` from `shared-data/data/L2-analyst/`. Rename the queries `Products`, `Stores`, `Customers`, `Dates`, `Sales`, `Returns`, `Targets`.
2. **Modeling → New table**: `Category = DISTINCT ( Products[Category] )`.
3. In **Model view** create single-direction, one-to-many relationships: `Sales[ProductID] → Products[ProductID]`, `Sales[StoreID] → Stores[StoreID]`, `Sales[CustomerID] → Customers[CustomerID]`, `Sales[OrderDate] → Dates[Date]` (active), `Sales[ShipDate] → Dates[Date]` (**untick Make this relationship active**), `Returns[ProductID] → Products[ProductID]`, `Returns[StoreID] → Stores[StoreID]`, `Returns[CustomerID] → Customers[CustomerID]`, `Returns[ReturnDate] → Dates[Date]` (never Returns → Sales: facts relate only to dimensions, as in Module 01), `Targets[StoreID] → Stores[StoreID]`, `Targets[TargetDate] → Dates[Date]`, `Targets[Category] → Category[Category]`, `Products[Category] → Category[Category]`.
4. Select `Dates`, **Table tools → Mark as date table** on `Date`. Turn off Auto date/time (**File → Options and settings → Options → Current file → Data Load**).
5. **Home → Enter data**, name the table `_Measures`, load, hide `Column1`. Create: `Total Revenue = SUM ( Sales[LineTotal] )`, `Line Count = COUNTROWS ( Sales )`, `Order Count = DISTINCTCOUNT ( Sales[OrderID] )`, `Return Count = COUNTROWS ( Returns )`, `Target Revenue = SUM ( Targets[TargetRevenue] )`, `Attainment % = DIVIDE ( [Total Revenue], [Target Revenue] )`.

Check: a card with `Total Revenue` reads $50,613,219.96, `Return Count` 12,937, `Target Revenue` $57,267,737.00. Inventory and Employees are not used in this lab, so you can skip them when rejoining.

---

## Part A: The % of total family (≈20 min)

Marcus's first page is a Category → Subcategory matrix with three different "share" columns. Each one is `[Total Revenue]` divided by `[Total Revenue]` with some filters removed; the whole exercise is choosing which.

1. Add a new report page named **Shares**. Insert a **Matrix**. Drag `Products[Category]` then `Products[Subcategory]` onto **Rows** (two levels), and `Total Revenue` onto **Values**. Sort by Total Revenue descending (click the column header).
2. Create the warm-up measure. Put it in the matrix: it reads the same number on every row because the Category filter is removed and nothing else is filtered.

```dax
Revenue All Categories =
CALCULATE ( [Total Revenue], ALL ( Products[Category] ) )
```

3. Expand the Water Sports row (click the **+** or use the "Expand all down one level" arrows at the top of the matrix). On the Subcategory rows `Revenue All Categories` is **not** the grand total: ALL removed only the Category filter, and the Subcategory filter still restricts Sales. This is the "ALL on the wrong column" lesson in miniature.
4. Create the share of grand total. `REMOVEFILTERS ()` with no arguments removes every filter in the model, so this percentage never moves when a slicer is clicked.

```dax
% of Total Revenue =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], REMOVEFILTERS () )
)
```

5. Format it as Percentage, 2 decimals, and add it to the matrix.
6. Create the share of parent. On a Subcategory row the filter context holds both Category and Subcategory (and any other Products column the visual uses). `ALLEXCEPT ( Products, Products[Category] )` removes every Products filter except Category, so the denominator is the category total.

```dax
% of Category (parent) =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], ALLEXCEPT ( Products, Products[Category] ) )
)
```

7. Format and add it. Collapse and expand rows: on Category rows it reads 100.00% (numerator and denominator are the same), on Subcategory rows the five subcategories of each category sum to 100.00%.
8. Create the share of visual total:

```dax
% of Visual Total =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], ALLSELECTED () )
)
```

9. Format and add it. With no slicer on the page it equals `% of Total Revenue` on Category rows; the next steps make them differ.
10. Insert a **Slicer** on `Products[Category]`. Hold Ctrl and select **Camping**, **Hiking** and **Climbing**.
11. Read the three Category rows that remain. `% of Total Revenue` still shows each category's share of the whole company. `% of Visual Total` now shows each category's share of the three selected, and the three add to 100.00%. `% of Category (parent)` still reads 100.00% on Category rows.

> 📷 _Screenshot: the Shares matrix with three categories visible; the % of Total Revenue column reads 14.77%, 11.01%, 9.63% and the % of Visual Total column reads 41.71%, 31.09%, 27.19%._

12. Clear the slicer (the eraser icon) before moving on.

> ✅ **Checkpoint A:** With no slicer, the Water Sports row reads **Total Revenue $19,838,886.94**, **Revenue All Categories $50,613,219.96**, **% of Total Revenue 39.20%**, **% of Category (parent) 100.00%**, **% of Visual Total 39.20%**. Expanded: **Kayaks** reads **% of Category (parent) 24.72%** and **Sleeping Bags** (under Camping) **22.26%**. With Camping, Hiking and Climbing selected in the slicer, `% of Visual Total` reads **Camping 41.71%, Climbing 31.09%, Hiking 27.19%**, while `% of Total Revenue` stays at **14.77%, 11.01%, 9.63%**.
> Method: category revenue and shares are from `REFERENCE_NUMBERS.md`. Subcategory shares were computed in Python by joining `sales_all.csv` to `products.csv` on ProductID and summing `LineTotal` by Category and Subcategory: Kayaks $4,903,817.80 ÷ Water Sports $19,838,886.94 = 24.72%; Sleeping Bags $1,664,000.88 ÷ Camping $7,476,682.82 = 22.26%. Visual-total shares divide each category by the sum of the three, $17,923,261.33.

## Part B: Boolean filters and KEEPFILTERS (≈15 min)

13. Add a page named **Channel**. Create the two channel measures. Each boolean filter argument is shorthand for `FILTER ( ALL ( Stores[Channel] ), Stores[Channel] = "..." )`: one column, compared with a constant, replacing any existing Channel filter. If your file came from the Level 1 capstone it already has `Online Revenue` (Level 1 Module 10) with exactly this formula: keep it and create only `Store Revenue`. Module 05 and Module 09 use both names.

```dax
Online Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )
```

```dax
Store Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Store" )
```

14. Create the share and format it as Percentage, 2 decimals. (Level 1's `Online Share = DIVIDE ( [Online Revenue], [Total Revenue] )`, if you have it, gives the same number; this version makes the two channels explicit and is the one the Level 2 capstone names.)

```dax
Online Share % =
DIVIDE ( [Online Revenue], [Online Revenue] + [Store Revenue] )
```

15. Insert three **Card** visuals for the three measures, then a **Matrix** with `Dates[Year]` on Rows and `Online Revenue`, `Store Revenue`, `Online Share %` in Values. The Year filter on each row is on `Dates`, a different column from the one the boolean filter replaces, so it is kept and combined with AND.
16. Now the KEEPFILTERS comparison. Create the overwrite version first:

```dax
Water Sports Revenue =
CALCULATE ( [Total Revenue], Products[Category] = "Water Sports" )
```

17. And the intersect version:

```dax
Water Sports Revenue (Keep) =
CALCULATE (
    [Total Revenue],
    KEEPFILTERS ( Products[Category] = "Water Sports" )
)
```

18. Add two cards, one per measure, and a **Slicer** on `Products[Category]`. With nothing selected both cards read $19,838,886.94.
19. Select **Camping** in the slicer. The first card does not move: its filter argument replaced the slicer's filter on the same column. The second card goes **(Blank)**: KEEPFILTERS intersected Camping with Water Sports and nothing was left.
20. Ctrl-click to add **Water Sports** to the selection. Both cards read $19,838,886.94 again: the intersection of {Camping, Water Sports} and {Water Sports} is Water Sports.

> 📷 _Screenshot: the Channel page with the Category slicer on Camping; the Water Sports Revenue card reads $19,838,886.94 and the (Keep) card reads (Blank)._

> ✅ **Checkpoint B:** Cards read **Online Revenue $21,886,208.83**, **Store Revenue $28,727,011.13**, **Online Share % 43.24%**. The Year matrix reads **Online Share % 36.04% (2022), 39.77% (2023), 43.37% (2024), 45.65% (2025), 49.00% (2026)**. With the Category slicer on Camping: **Water Sports Revenue $19,838,886.94**, **Water Sports Revenue (Keep) (Blank)**.
> Method: Online and Store revenue and the yearly Online % are the "Revenue by channel and year" table in `REFERENCE_NUMBERS.md` (Online = the WEB store = Region Online). 43.24% = 21,886,208.83 ÷ 50,613,219.96. Store Revenue = 50,613,219.96 − 21,886,208.83.

## Part C: USERELATIONSHIP and CROSSFILTER (≈15 min)

Priya's team wants revenue by the month goods shipped. The data dictionary tells you what to expect: store sales ship the same day, WEB orders ship 0–7 days later (average lag 2.29 days), so only the WEB store will differ.

21. Add a page named **Ship date**. Create the role-playing measure. `USERELATIONSHIP` activates the inactive `Sales[ShipDate] → Dates[Date]` relationship for this CALCULATE only and suspends the OrderDate one.

```dax
Revenue by Ship Date =
CALCULATE (
    [Total Revenue],
    USERELATIONSHIP ( Sales[ShipDate], Dates[Date] )
)
```

22. Create the difference measure (Currency, 2 decimals):

```dax
Ship vs Order Difference =
[Revenue by Ship Date] - [Total Revenue]
```

23. Insert a **Matrix** with `Dates[Year]` then `Dates[MonthName]` on Rows (if your Dates table has `YearMonth`, use that single column instead), and `Total Revenue`, `Revenue by Ship Date`, `Ship vs Order Difference` in Values. Sort `MonthName` by `MonthNumber` if the months appear alphabetically (**select the column in the Data pane → Column tools → Sort by column**).
24. Add a **Slicer** on `Stores[StoreID]` and select **WEB**. Every month now shows a non-zero difference. Scroll to 2026: September 2026 has the largest gap of all 58 months, and **November 2026** shows shipped revenue with no order revenue, because late-October orders shipped in November.
25. Change the slicer to any physical store, for example **S025**. The difference column is 0.00 on every row: same-day shipping.

> 📷 _Screenshot: the Ship date matrix filtered to WEB; the Sep 2026 row shows $601,959.21, $648,018.47 and $46,059.26._

26. Now CROSSFILTER. Add a **Matrix** with `Products[Category]` on Rows and `Total Revenue`, `Target Revenue` in Values. `Target Revenue` shows **$57,267,737.00 on every row**: the filter is on `Products`, and the single-direction `Products → Category` relationship does not let it climb to the `Category` table that `Targets` is related to. (If you set that relationship to Both in Module 01, it already works; set it back to Single in Model view to see the problem, because the ambiguity risk is why we avoid Both in the model.)
27. Fix it in a measure, not in the model. `CROSSFILTER` makes the relationship bidirectional for this CALCULATE only. Adjust the table and column names if your Module 01 Category table is named differently.

```dax
Target Revenue via Products =
CALCULATE (
    [Target Revenue],
    CROSSFILTER ( Products[Category], 'Category'[Category], Both )
)
```

28. Add it to the matrix. Each category now shows its own target. Then add the "switch it off" variant, which returns company revenue on every row because the Sales → Products relationship is ignored:

```dax
Revenue Ignoring Products =
CALCULATE (
    [Total Revenue],
    CROSSFILTER ( Sales[ProductID], Products[ProductID], None )
)
```

> ✅ **Checkpoint C:** With the StoreID slicer on WEB, the **Sep 2026** row reads **Total Revenue $601,959.21**, **Revenue by Ship Date $648,018.47**, **Ship vs Order Difference $46,059.26** (the largest monthly difference in `REFERENCE_NUMBERS.md`); **Nov 2026** reads **(Blank), $34,992.01, $34,992.01**. With a physical store selected, every difference is **$0.00**. On the Category matrix: `Target Revenue` **$57,267,737.00** on every row; `Target Revenue via Products` **Water Sports $22,656,032.00, Camping $8,439,453.00, Accessories $3,158,291.00**; `Revenue Ignoring Products` **$50,613,219.96** on every row.
> Method: WEB monthly revenue was summed in Python from `sales_all.csv` (StoreID = WEB) once by month of `OrderDate` and once by month of `ShipDate`; the September 2026 gap of $46,059.26 matches the reference file, and the average lag of 2.29 days is from `REFERENCE_NUMBERS.md`. Targets by category are SUM of `TargetRevenue` in `targets_monthly.csv` grouped by Category.

## Part D: Ranking and top N (≈20 min)

29. Add a page named **Ranks**. Create the category rank. The first argument must be `ALL ( Products[Category] )`: in a Category row only one category is visible, and RANKX needs the other six to rank against.

```dax
Category Rank =
RANKX ( ALL ( Products[Category] ), [Total Revenue] )
```

30. Format as Whole number. Insert a **Table** visual with `Products[Category]`, `Total Revenue`, `Category Rank`. Sort by `Category Rank`. Note that the Total row also shows a rank of 1; stretch goal 3 fixes that.
31. Create the in-region rank. `ALLEXCEPT ( Stores, Stores[Region] )` removes the Store filter but keeps Region, so each store competes only with the stores in its own region.

```dax
Store Rank in Region =
RANKX ( ALLEXCEPT ( Stores, Stores[Region] ), [Total Revenue] )
```

32. Insert a **Matrix** with `Stores[Region]` then `Stores[StoreName]` on Rows and `Total Revenue`, `Store Rank in Region` in Values. Expand all. Each region has its own 1, 2, 3…; the Online region has a single store ranked 1.
33. Create the top-ten measure. `TOPN` returns a 10-row table of products; CALCULATE accepts that table as a filter on `Products`.

```dax
Top 10 Products Revenue =
CALCULATE (
    [Total Revenue],
    TOPN ( 10, ALL ( Products ), [Total Revenue] )
)
```

34. Create its share of company revenue:

```dax
Top 10 Products Share % =
DIVIDE ( [Top 10 Products Revenue], CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products ) ) )
```

35. Add two cards. Then add a **Table** with `Products[ProductName]` and `Total Revenue`, sorted descending, and check the first ten names against the "Top 10 products by revenue" table in `REFERENCE_NUMBERS.md`; their total is the card value.
36. *If time:* make N adjustable. **Modeling → New parameter → Numeric range**. Name **Top N**, Data type Whole number, Minimum 1, Maximum 20, Increment 1, Default 10, tick **Add slicer to this page**. Power BI creates a `Top N` table and a `[Top N Value]` measure. Then:

```dax
Top N Products Revenue =
CALCULATE (
    [Total Revenue],
    TOPN ( [Top N Value], ALL ( Products ), [Total Revenue] )
)
```

37. Add a card for it and move the slicer to 5, 10 and 20.

> 📷 _Screenshot: the Ranks page; the Category table shows Water Sports 1 through Accessories 7; the Top 10 Products Revenue card reads $6,881,731.20._

> ✅ **Checkpoint D:** `Category Rank`: **Water Sports 1, Camping 2, Climbing 3, Apparel 4, Hiking 5, Footwear 6, Accessories 7**. `Store Rank in Region` #1 per region: **Central = Meridian Grand Rapids ($823,480.17), Mountain = Meridian Colorado Springs ($811,368.66), East = Meridian Boston ($802,016.83), West = Meridian Flagstaff ($784,552.54), Online = meridianoutfitters.com**. **Top 10 Products Revenue $6,881,731.20**, **Top 10 Products Share % 13.60%**. `Top N Products Revenue`: **N = 5 → $3,660,872.27; N = 20 → $12,040,102.87**.
> Method: category order is the "Revenue by category" table in `REFERENCE_NUMBERS.md` (Hiking beats Footwear by $857.62). Store leaders were computed in Python by summing `LineTotal` per StoreID in `sales_all.csv`, joining to `stores.csv` for Region and taking the maximum per Region; Grand Rapids, Colorado Springs, Boston and Flagstaff also appear in the reference "Top 10 stores" table. Top 10 sum = the ten values in "Top 10 products by revenue" added together (803,626.14 + 760,446.93 + … + 615,770.19); top 5 and top 20 sums were computed the same way from the full product ranking.

## Part E: Target attainment for physical stores (≈10 min)

Marcus wants attainment for the stores he runs, excluding WEB. Both numerator and denominator need the same boolean filter; `Stores[Channel]` reaches `Sales` and `Targets` through their relationships to `Stores`.

38. Add a page named **Attainment**. The overall measure already exists from Module 01 (Percentage, 2 decimals); select it in the Data pane and confirm the formula. Create it only if you rejoined without it:

```dax
Attainment % =
DIVIDE ( [Total Revenue], [Target Revenue] )
```

39. Then the stores-only version:

```dax
Attainment % (Stores only) =
DIVIDE (
    CALCULATE ( [Total Revenue], Stores[Channel] = "Store" ),
    CALCULATE ( [Target Revenue], Stores[Channel] = "Store" )
)
```

40. Insert a **Matrix** with `Dates[Year]` on Rows and `Attainment %`, `Attainment % (Stores only)` in Values. The 2026 row is low in both: actuals stop at October 2026 while targets run to December.
41. Add a slicer on `Stores[Channel]` and select **Online**. `Attainment %` changes to the online figure; `Attainment % (Stores only)` does **not** change, because its boolean filters replace the slicer's filter on the same column. That is the "ignore the slicer" pattern from the deck, and it is exactly what Marcus asked for.

> ✅ **Checkpoint E:** The Total row reads **Attainment % 88.38%** and **Attainment % (Stores only) 85.51%**. By year, `Attainment %` reads **86.97%, 88.85%, 91.36%, 93.93%, 81.17%** (from `REFERENCE_NUMBERS.md`) and `Attainment % (Stores only)` reads **83.16%, 85.04%, 88.28%, 91.85%, 79.03%**.
> Method: `targets_monthly.csv` joined to `stores.csv` on StoreID, filtered to Channel = Store, SUM of `TargetRevenue` = $33,595,199.00; store revenue = $28,727,011.13; 28,727,011.13 ÷ 33,595,199.00 = 85.51%. Yearly values use the same filter per Year. Overall 88.38% = 50,613,219.96 ÷ 57,267,737.00 (all targets including Nov–Dec 2026).

## Wrap-up

- **File → Save as** `Meridian-L2-M04.pbix`.
- What you built: the three % of total measures and the matrix that shows why they differ; boolean-filter channel measures and the KEEPFILTERS pair; Revenue by Ship Date with USERELATIONSHIP and two CROSSFILTER measures; Category Rank, Store Rank in Region, Top 10 (and Top N) Products Revenue; store-only attainment.
- What's next: Module 05 opens this file and goes deeper into the iterators that RANKX and TOPN belong to (SUMX, AVERAGEX, CONCATENATEX) and into VAR/RETURN. Keep the measure names exactly as written here.

## Stretch goals

1. **% of Region Total, two ways.** On a new page add a matrix with `Stores[Region]` on Rows, `Total Revenue`, and a slicer on `Stores[Channel]` set to **Store**. Create two measures and explain why West reads differently in each.
   *Answer:*
   ```dax
   % of Region Total (keep other Stores filters) =
   DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Stores[Region] ) ) )

   % of Region Total (all Stores filters removed) =
   DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Stores ) ) )
   ```
   With the slicer on Store, the first reads **West 32.11%, East 30.36%, Central 21.34%, Mountain 16.19%** (denominator = store revenue $28,727,011.13: `ALL ( Stores[Region] )` removes only Region, so the Channel slicer survives). The second reads **West 18.22%, East 17.23%, Central 12.11%, Mountain 9.19%** (denominator = $50,613,219.96: `ALL ( Stores )` removes every filter on every Stores column, Channel included). Name the column when the other filters on the same table must survive; name the table when they must not. Method: region revenue from `REFERENCE_NUMBERS.md` divided by each denominator.

2. **A CALCULATETABLE.** Build a calculated table of the categories sold online, then a measure that counts them.
   *Answer:* **Modeling → New table**:
   ```dax
   Online Categories =
   CALCULATETABLE ( VALUES ( Products[Category] ), Stores[Channel] = "Online" )
   ```
   The table has **7 rows** (every category sells online). As a measure, `Online Category Count = COUNTROWS ( CALCULATETABLE ( VALUES ( Products[Category] ), Stores[Channel] = "Online" ) )` returns **7**. Same filter semantics as CALCULATE; it just returns a table.

3. **Blank the rank on the total row.** `Category Rank` shows 1 on the Total row of the table visual.
   *Answer:*
   ```dax
   Category Rank (safe) =
   IF ( ISINSCOPE ( Products[Category] ), RANKX ( ALL ( Products[Category] ), [Total Revenue] ) )
   ```
   `ISINSCOPE` is true only on rows where `Products[Category]` is the grouping level, so the Total row returns BLANK. `HASONEVALUE ( Products[Category] )` also works here but behaves differently when a slicer leaves a single category.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `% of Total Revenue` changes when a slicer is clicked | Denominator uses `ALL ( Products[Category] )` or `ALLSELECTED ()` instead of `REMOVEFILTERS ()` | Use `REMOVEFILTERS ()` with no arguments for a true grand total |
| `% of Category (parent)` reads 100% on Subcategory rows | Denominator uses `ALL ( Products[Subcategory] )` while the matrix also filters other Products columns, or ALLEXCEPT lists the wrong column | Use `ALLEXCEPT ( Products, Products[Category] )` |
| `Category Rank` shows 1 on every row | RANKX's table is `VALUES ( Products[Category] )` or the bare column | First argument must be `ALL ( Products[Category] )` |
| Error: "The USERELATIONSHIP function can only use the two columns references participating in relationship" | The ShipDate relationship was never created, or columns are swapped with a different Dates column | In Model view create `Sales[ShipDate] → Dates[Date]` and leave it inactive |
| `Revenue by Ship Date` equals `Total Revenue` for WEB too | The ShipDate relationship is active and the OrderDate one inactive (or both point to OrderDate) | Check the dashed line is on ShipDate; the measure name tells you which should be active |
| `Target Revenue via Products` still shows one number on every row | Category table or column named differently from `'Category'[Category]`, or the relationship Products → Category is missing | Match the names in your Module 01 file; confirm the relationship exists in Model view |
| Error on `CALCULATE ( [Total Revenue], [Total Revenue] > ... )` style filters | A measure inside a boolean filter argument | Write `FILTER ( VALUES ( ... ), [measure] > ... )` instead |
| `Water Sports Revenue (Keep)` never goes blank | KEEPFILTERS omitted, or the slicer is on `Category[Category]` (the Category table) instead of `Products[Category]` | Slice on `Products[Category]`, the same column the filter argument uses |

## Answer key

All formulas used in this lab, in order (also in `snippets/measures.dax`):

```dax
// Part A: % of total family
Revenue All Categories =
CALCULATE ( [Total Revenue], ALL ( Products[Category] ) )

% of Total Revenue =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], REMOVEFILTERS () )
)

% of Category (parent) =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], ALLEXCEPT ( Products, Products[Category] ) )
)

% of Visual Total =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], ALLSELECTED () )
)

// Part B: boolean filters and KEEPFILTERS
Online Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )

Store Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Store" )

Online Share % =
DIVIDE ( [Online Revenue], [Online Revenue] + [Store Revenue] )

Water Sports Revenue =
CALCULATE ( [Total Revenue], Products[Category] = "Water Sports" )

Water Sports Revenue (Keep) =
CALCULATE (
    [Total Revenue],
    KEEPFILTERS ( Products[Category] = "Water Sports" )
)

// Part C: USERELATIONSHIP and CROSSFILTER
Revenue by Ship Date =
CALCULATE (
    [Total Revenue],
    USERELATIONSHIP ( Sales[ShipDate], Dates[Date] )
)

Ship vs Order Difference =
[Revenue by Ship Date] - [Total Revenue]

Target Revenue via Products =
CALCULATE (
    [Target Revenue],
    CROSSFILTER ( Products[Category], 'Category'[Category], Both )
)

Revenue Ignoring Products =
CALCULATE (
    [Total Revenue],
    CROSSFILTER ( Sales[ProductID], Products[ProductID], None )
)

// Part D: ranking and top N
Category Rank =
RANKX ( ALL ( Products[Category] ), [Total Revenue] )

Store Rank in Region =
RANKX ( ALLEXCEPT ( Stores, Stores[Region] ), [Total Revenue] )

Top 10 Products Revenue =
CALCULATE (
    [Total Revenue],
    TOPN ( 10, ALL ( Products ), [Total Revenue] )
)

Top 10 Products Share % =
DIVIDE ( [Top 10 Products Revenue], CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products ) ) )

Top N Products Revenue =
CALCULATE (
    [Total Revenue],
    TOPN ( [Top N Value], ALL ( Products ), [Total Revenue] )
)

// Part E: target attainment (Attainment % exists from Module 01; shown for rejoiners)
Attainment % =
DIVIDE ( [Total Revenue], [Target Revenue] )

Attainment % (Stores only) =
DIVIDE (
    CALCULATE ( [Total Revenue], Stores[Channel] = "Store" ),
    CALCULATE ( [Target Revenue], Stores[Channel] = "Store" )
)

// Stretch
% of Region Total (keep other Stores filters) =
DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Stores[Region] ) ) )

% of Region Total (all Stores filters removed) =
DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Stores ) ) )

Online Categories =
CALCULATETABLE ( VALUES ( Products[Category] ), Stores[Channel] = "Online" )

Online Category Count =
COUNTROWS ( CALCULATETABLE ( VALUES ( Products[Category] ), Stores[Channel] = "Online" ) )

Category Rank (safe) =
IF ( ISINSCOPE ( Products[Category] ), RANKX ( ALL ( Products[Category] ), [Total Revenue] ) )
```

Formats: Percentage 2 dp for every `%` measure and both Attainment measures; Currency 2 dp for revenue, difference and target measures; Whole number for the two ranks.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Water Sports 39.20% · Kayaks 24.72% of Water Sports · Sleeping Bags 22.26% of Camping · visual total with 3 categories: 41.71% / 31.09% / 27.19% |
| B | $21,886,208.83 · $28,727,011.13 · 43.24% · by year 36.04 / 39.77 / 43.37 / 45.65 / 49.00% · (Keep) card blank on Camping |
| C | WEB Sep 2026: $601,959.21 vs $648,018.47, +$46,059.26 · Nov 2026 $34,992.01 · Water Sports target $22,656,032.00 · Revenue Ignoring Products $50,613,219.96 |
| D | Water Sports 1 … Accessories 7 · Grand Rapids / Colorado Springs / Boston / Flagstaff · $6,881,731.20 (13.60%) · N=5 $3,660,872.27, N=20 $12,040,102.87 |
| E | 88.38% overall · 85.51% stores only · stores by year 83.16 / 85.04 / 88.28 / 91.85 / 79.03% |
