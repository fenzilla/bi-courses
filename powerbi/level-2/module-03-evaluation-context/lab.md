# Lab 03: Predict, build, inspect — evaluation context in practice

**Course:** Power BI · Level 2 · Module 03
**Time:** 90 minutes (Part A 25 · Part B 15 · Part C 15 · Part D 15 · Part E 5, plus reading)
**Stakeholder request:** Tomás Reyes, Merchandising Director, asks: "I want lifetime revenue on every product and a first-order date on every customer as attributes I can slice by, and I want to know why the last analyst's 'product revenue' column showed fifty million dollars on every row."
**You will build:** five calculated columns (two of them deliberately wrong, then deleted), a four-measure context inspector, two AVERAGEX comparison measures, and two DAX queries in DAX query view.
**Start from:** `Meridian-L2-M02.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M03.pbix`

## Before you start

- Files needed: none to load. All formulas are in `snippets/calculated_columns.dax`, `snippets/measures.dax` and `snippets/queries.dax`.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): row context in calculated columns and why SUM ignores it ("Row context: what it is and is not", "Prediction 1: SUM in a calculated column"), RELATED and RELATEDTABLE ("Reaching across relationships from a row"), context transition with CALCULATE ("CALCULATE turns the current row into filters", "Context transition, step by step"), the hidden CALCULATE around measures inside iterators ("The hidden CALCULATE around every measure" and the quiz that follows "Expanded tables, lightly"), the context inspector ("The context inspector: four measures", "Demo: watching context move"), DAX query view ("DAX query view: EVALUATE and DEFINE MEASURE"), EARLIER vs VAR ("EARLIER vs VAR for the same ranking", "Ranking products two ways"; stretch only).
- **The rule of this lab:** every step marked ✍️ asks you to write a prediction *before* you press Enter. Write it in a text file or on paper. The checkpoints tell you whether you were right. A wrong prediction you can explain afterwards is worth more than a right one you cannot.
- The model already has `_Measures` with `Total Revenue = SUM ( Sales[LineTotal] )` from Level 1. If it does not, create it first (Rejoining, step 4).

### Rejoining if you don't have the previous file

1. Open Power BI Desktop, **Home → Get data → Text/CSV**, and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` from `shared-data/data/L1-core/`. Rename the queries `Products`, `Stores`, `Customers`, `Dates`, `Sales`. (The Returns, Targets, Employees and Inventory tables from Modules 01–02 are not used in this lab; load them only if you want the full chain.)
2. In **Model view**, create one-to-many, single-direction relationships: `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`.
3. Select `Dates`, **Table tools → Mark as date table**, column `Date`. **File → Options and settings → Options → Current file → Data Load**, untick **Auto date/time**.
4. **Home → Enter data**, name the table `_Measures`, **Load**. Select it, **Table tools → New measure**: `Total Revenue = SUM ( Sales[LineTotal] )`, format Currency, 2 decimals. Hide `Column1`.

Check: a card with `Total Revenue` reads **$50,613,219.96** and `Sales` has 169,502 rows in Table view.

---

## Part A: Row context in calculated columns, predicted (≈25 min)

Work in **Table view** (the grid icon on the left). Select a table in the **Data** pane, then **Table tools → New column**. Each column's formula goes in the formula bar; press **Enter** to commit.

### A1. The wrong way, on purpose

1. Select the `Sales` table. **Table tools → New column**.
2. ✍️ **Predict:** you are about to create `All Revenue Wrong = SUM ( Sales[LineTotal] )` as a column on Sales. What will the first row show? What will the last row show? Write both down.
3. Enter the formula:

```dax
All Revenue Wrong =
SUM ( Sales[LineTotal] )
```

4. Scroll the grid. Look at ten rows at random, then scroll to the bottom.

> 📷 _Screenshot: Table view of Sales with the All Revenue Wrong column showing 50,613,219.96 on every visible row._

> ✅ **Checkpoint A1:** Every one of the 169,502 rows shows **50,613,219.96**. Method: SUM of LineTotal over the entire Sales table, because a calculated column has a row context (the current row) but no filter context, and SUM aggregates whatever is in the filter context, which is everything. If your prediction was "this line's revenue", that is the mistake the lecture warned about; write one sentence on why it is wrong before continuing.

### A2. Reaching the one side with RELATED

5. Still on `Sales`, **Table tools → New column**.
6. ✍️ **Predict:** `Sales[Category] = RELATED ( Products[Category] )`. Will each row show one category, all seven, or an error? Why can a bare RELATED work here when SUM could not?
7. Enter:

```dax
Category =
RELATED ( Products[Category] )
```

8. Click the column header's drop-down arrow and look at the filter list of distinct values.

> ✅ **Checkpoint A2:** Each row shows exactly one category; the header filter lists **7** distinct values. RELATED follows the many-to-one relationship from the current Sales row to its single matching Products row. Row context does cross a relationship, but only when you ask it to with RELATED.

### A3. Three ways to get product revenue, two of them right

9. Select the `Products` table. **Table tools → New column**.
10. ✍️ **Predict** all three results before building any of them:
    - `Product Revenue Wrong = SUM ( Sales[LineTotal] )`
    - `Product Revenue = CALCULATE ( SUM ( Sales[LineTotal] ) )`
    - `Product Revenue X = SUMX ( RELATEDTABLE ( Sales ), Sales[LineTotal] )`
    Which two will agree? What will the third show?
11. Create the first column:

```dax
Product Revenue Wrong =
SUM ( Sales[LineTotal] )
```

12. Create the second. With `Products` still selected, **Table tools → New column**:

```dax
Product Revenue =
CALCULATE ( SUM ( Sales[LineTotal] ) )
```

13. Create the third:

```dax
Product Revenue X =
SUMX ( RELATEDTABLE ( Sales ), Sales[LineTotal] )
```

14. Select `Product Revenue` and `Product Revenue X`; in the **Column tools** ribbon set **Format → Currency**, 2 decimals.
15. Click the `Product Revenue` column header to sort; click again so the largest value is on top (the arrow in the header points down).
16. Compare the three columns across the first ten rows.

> 📷 _Screenshot: Products sorted by Product Revenue descending; Expedition Paddle 330 on top at $803,626.14, with Product Revenue X equal on every row and Product Revenue Wrong reading 50,613,219.96 throughout._

> ✅ **Checkpoint A3:** `Product Revenue Wrong` = **50,613,219.96** on all 343 rows (same reason as A1). `Product Revenue` and `Product Revenue X` agree on every row; the top product is **Expedition Paddle 330** at **$803,626.14**, followed by Thermal Dry Bag 270 ($760,446.93) and Storm Paddle 160 ($751,826.08), matching REFERENCE_NUMBERS. Method: CALCULATE performs context transition, turning the current Products row into a filter on Products that flows to Sales; RELATEDTABLE does the same because it is CALCULATETABLE in disguise.

### A4. Customer attributes with context transition

17. Select the `Customers` table. **Table tools → New column**.
18. ✍️ **Predict:** `First Order Date = CALCULATE ( MIN ( Sales[OrderDate] ) )`. What will a customer who has never ordered show? What would the column show without CALCULATE?
19. Enter:

```dax
First Order Date =
CALCULATE ( MIN ( Sales[OrderDate] ) )
```

20. Set **Column tools → Format → Date** (any short date format).
21. **Table tools → New column** again:

```dax
Order Count =
CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ) )
```

22. Verify with a visual. Switch to **Report view** and add a new page named `Lab 3`. Select `_Measures` in the Data pane and create a helper measure:

```dax
Customer Rows =
COUNTROWS ( Customers )
```

23. Insert a **Card** visual and drop `Customer Rows` onto it (it reads 24,000). With the card selected, drag `Customers[First Order Date]` into the **Filters pane** under *Filters on this visual*, change the filter type to **Advanced filtering**, and set *is on or after* `1/1/2025` **And** *is before* `1/1/2026`. Click **Apply filter**.
24. Insert a second **Card** with `Customer Rows`. In the Filters pane, drag `Customers[Order Count]` onto this visual, **Advanced filtering**, *is greater than or equal to* `2`, **Apply filter**.
25. Insert a third **Card** with `Customer Rows` and a visual-level filter on `Customers[First Order Date]` of type **Advanced filtering**, *is blank*.

> ✅ **Checkpoint A4:** Customers whose `First Order Date` falls in 2025 = **1,892**. Customers with `Order Count` ≥ 2 = **20,959**. Both are in REFERENCE_NUMBERS (Customer analytics). Also: **1,274** customers show a blank `First Order Date` and a blank `Order Count` (24,000 − 22,726 buyers); a blank, not zero, because the transitioned filter leaves no Sales rows and MIN or DISTINCTCOUNT of nothing is blank. Without CALCULATE, `First Order Date` would read **2022-01-01** on every row (the MIN of the whole Sales table).

The filters are visual-level, so they do not affect Part B. Build Part B on a fresh page anyway.

## Part B: Making filter context visible (≈15 min)

Now the other context. Measures have no row context; they live in whatever filter context the visual gives them. You will build four tiny measures that *report* that context.

26. In **Report view**, select `_Measures` in the Data pane. **Table tools → New measure**, four times:

```dax
Rows In Context =
COUNTROWS ( Sales )
```

```dax
Categories In Context =
COUNTROWS ( VALUES ( Products[Category] ) )
```

```dax
Is Category Filtered =
ISFILTERED ( Products[Category] )
```

```dax
Selected Year =
SELECTEDVALUE ( Dates[Year], "Multiple" )
```

27. Add a new page named `Inspector`. Insert a **Matrix**: `Products[Category]` on **Rows**, `Dates[Year]` on **Columns**, and all four measures in **Values**. (If Year shows a hierarchy, pick the plain `Year` column.)
28. ✍️ **Predict** the four values in the cell Camping × 2025, and the four values in the bottom-right grand total, before reading them.
29. Read the Camping × 2025 cell and the grand total cell.

> 📷 _Screenshot: the inspector matrix; the Camping / 2025 cell reads 5,277 · 1 · True · 2025 and the grand total reads 169,502 · 7 · False · Multiple._

> ✅ **Checkpoint B1:** Camping × 2025: **Rows In Context 5,277**, **Categories In Context 1**, **Is Category Filtered True**, **Selected Year 2025**. Grand total: **169,502 · 7 · False · Multiple**. Method: the cell's filter context (Category = Camping, Year = 2025) flows to Sales and leaves 5,277 lines (the count of 2025 Camping order lines); the total cell has no matrix filters at all. Cross-check: `Total Revenue` in the same cell is $1,718,974.56 (REFERENCE_NUMBERS year × category).

30. Add a **Slicer** on `Stores[Region]` and select **West**. ✍️ **Predict** which of the four measures change in the Camping × 2025 cell and which do not.
31. Observe. `Rows In Context` falls in every cell. `Is Category Filtered` and `Selected Year` are unchanged.
32. Add a second **Slicer** on `Products[Category]` and select **Camping**. ✍️ **Predict** `Categories In Context` and `Is Category Filtered` in the Total row.
33. Observe: the Total row now shows one category and `Is Category Filtered` = True, because the filter now comes from the slicer rather than from the matrix row.

> ✅ **Checkpoint B2:** With only the Region = West slicer, the grand total `Rows In Context` equals the number of Sales lines sold in West stores and `Is Category Filtered` is still **False** in the grand total (a filter on Stores flows to Sales but not up to Products). With Category = Camping also selected, every cell including totals shows `Is Category Filtered` = **True** and `Categories In Context` = **1**. Clear both slicers before Part C.

## Part C: The context transition trap (≈15 min)

A measure reference inside an iterator carries a hidden CALCULATE. Here that is harmless; next it is not.

34. In `_Measures`, create two measures (format both Currency, 2 decimals):

```dax
Avg Line Revenue Wrong =
AVERAGEX ( Sales, [Total Revenue] )
```

```dax
Avg Line Revenue =
AVERAGEX ( Sales, Sales[LineTotal] )
```

35. ✍️ **Predict:** on a card with no filters, are the two equal? Think about what `[Total Revenue]` does on each iterated Sales row.
36. Add two **Card** visuals with the two measures.

> ✅ **Checkpoint C1:** Both read **$298.60**. Method: total revenue $50,613,219.96 ÷ 169,502 lines. They agree because `[Total Revenue]` transitions each Sales row into a filter on *all* its columns, including `OrderLineID`, which is unique; the filter therefore matches exactly one Sales row, and SUM of one row's LineTotal is that row's LineTotal. The "Wrong" one is not numerically wrong here, only slower and needlessly indirect. If Sales had duplicate rows (no unique key), the measure version would double-count them (lecture table "The trap: context transition on duplicate rows").

37. Now a case where the hidden CALCULATE changes everything. Create:

```dax
Avg Product Revenue =
AVERAGEX ( Products, [Total Revenue] )
```

```dax
Avg Product Revenue No Transition =
AVERAGEX ( Products, SUM ( Sales[LineTotal] ) )
```

38. ✍️ **Predict** both before adding them to cards. Hint: there are 343 products.
39. Add two cards.

> ✅ **Checkpoint C2:** `Avg Product Revenue` = **$147,560.41**. `Avg Product Revenue No Transition` = **$50,613,219.96**. Method for the first: `[Total Revenue]` is a measure, so each Products row transitions into a filter and returns that product's lifetime revenue; AVERAGEX averages the non-blank results. All 343 Meridian products have at least one sale (verified in Python: `sales.groupby("ProductID").LineTotal.sum()` has 343 rows), so the average is $50,613,219.96 ÷ 343 = $147,560.41. **Caution:** AVERAGEX skips blanks, so if any product had no sales the divisor would be smaller than 343; always check the count of non-blank values before dividing by the table's row count. Method for the second: with a raw SUM there is no CALCULATE, no transition, so all 343 iterations return the grand total and their average is the grand total.

40. One more, to see the blank-skipping rule bite: create and card it.

```dax
Avg Customer Revenue =
AVERAGEX ( Customers, [Total Revenue] )
```

> ✅ **Checkpoint C3:** **$2,227.11**, which is $50,613,219.96 ÷ **22,726** buyers, not ÷ 24,000 customers ($2,108.88). The 1,274 customers with no orders return blank from `[Total Revenue]` and AVERAGEX ignores them. This is the same number as Level 1's `Revenue per Customer`, reached by a different route.

## Part D: DAX query view (≈15 min)

41. Click the **DAX query view** icon in the left-hand view bar (fourth icon, below Model view). If it is missing, **File → Options and settings → Options → Preview features** and enable it, then restart Power BI Desktop (it has been generally available since 2024, so this is rarely needed).
42. In the query editor, replace any sample text with:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Products[Category],
    "Revenue", [Total Revenue]
)
ORDER BY [Revenue] DESC
```

43. Click **Run** (or press F5). Compare the seven rows with REFERENCE_NUMBERS, *Revenue by category*.

> ✅ **Checkpoint D1:** Water Sports **19,838,886.94**, Camping **7,476,682.82**, Climbing **5,572,667.55**, Apparel **5,172,548.28**, Hiking **4,873,910.96**, Footwear **4,873,053.34**, Accessories **2,805,470.07**. SUMMARIZECOLUMNS evaluates the measure in one filter context per category, exactly as a matrix row does.

44. Prototype a measure without adding it to the model. Replace the query with:

```dax
DEFINE
    MEASURE _Measures[Revenue per Order] =
        DIVIDE ( [Total Revenue], DISTINCTCOUNT ( Sales[OrderID] ) )

EVALUATE
SUMMARIZECOLUMNS (
    Products[Category],
    "Revenue", [Total Revenue],
    "Revenue per Order", [Revenue per Order]
)
ORDER BY [Revenue] DESC
```

45. Run it. ✍️ **Predict** first: will the per-category values be above or below the overall $465.64, and why might *all* of them be below it?

> ✅ **Checkpoint D2:** Revenue per Order by category: Water Sports **984.12**, Camping **348.92**, Climbing **252.08**, Hiking **220.30**, Footwear **211.09**, Apparel **203.38**, Accessories **121.33**. Method (Python, same as the DAX): for each category, SUM of LineTotal ÷ distinct OrderID among that category's lines. Six of seven are below the overall $465.64 because an order containing lines from several categories is counted once in each category's order count, but each category only gets its own lines' revenue. Only Water Sports, with high-value items, exceeds the overall figure.

46. Optional: in the query editor, right-click the query-scoped measure name (or use the lightbulb / **Update model with changes** action that appears above the DEFINE block) to add `Revenue per Order` to the model. If you do, it lands in `_Measures`; format it as Currency.

## Part E: Clean up and save (≈5 min)

47. In **Table view**, select `Sales`. Right-click the `All Revenue Wrong` column header → **Delete**. Confirm.
48. Select `Products`. Delete `Product Revenue Wrong`. Keep `Product Revenue`; you may delete `Product Revenue X` if you prefer one column (no later module uses either column, but Module 09's VertiPaq Analyzer pass will show you what a calculated column costs).
49. Keep `Sales[Category]`, `Customers[First Order Date]`, `Customers[Order Count]`, and all measures from Parts B and C except `Avg Product Revenue No Transition`, which you should delete (it is a teaching artefact, and its name tells the next analyst nothing).
50. **File → Save as** → `Meridian-L2-M03.pbix`.

> ✅ **Checkpoint E:** The Data pane shows no column or measure with "Wrong" or "No Transition" in its name. A card with `Total Revenue` still reads **$50,613,219.96**.

## Wrap-up

- Save as `Meridian-L2-M03.pbix`.
- What you built: three correct calculated columns driven by context transition (`Products[Product Revenue]`, `Customers[First Order Date]`, `Customers[Order Count]`) plus `Sales[Category]` via RELATED; a four-measure context inspector you will reuse in Modules 04–07; AVERAGEX measures that show when the hidden CALCULATE matters; two DAX queries including a DEFINE MEASURE prototype.
- What's next: Module 04 opens this file and uses the inspector matrix to show what CALCULATE's filter arguments, ALL, ALLSELECTED and KEEPFILTERS do to the filter context you can now see.

## Stretch goals

51. **Rank products two ways.** On `Products`, add `Revenue Rank (EARLIER)` and `Revenue Rank` using the EARLIER and VAR formulas from `snippets/calculated_columns.dax` (lecture slide "Ranking products two ways"). Sort by `Revenue Rank`. — *Answer:* both columns agree on every row; Expedition Paddle 330 = 1, Thermal Dry Bag 270 = 2, Storm Paddle 160 = 3. There are no ties in product revenue (verified in Python), so there are no duplicate ranks. Then break the VAR version on purpose: replace `ThisRevenue` inside FILTER with `Products[Product Revenue]` and observe that every row turns blank (the lecture quiz after "Rules of thumb for row context": both references resolve to the inner row, the comparison is always false, FILTER returns no rows, COUNTROWS of an empty table is blank).
52. **A sliceable first-order year.** On `Customers`, add `First Order Year = YEAR ( Customers[First Order Date] )` and use it as a slicer against `Total Revenue`. — *Answer:* it works as a slicer because it is a stored column; the count of customers per first-order year is 2022: 11,410 · 2023: 5,288 · 2024: 2,853 · 2025: 1,892 · 2026: 1,283 (Python: `sales.groupby("CustomerID").OrderDate.min().dt.year.value_counts()`), and customers with no orders show a blank year. Note that `YEAR ( BLANK () )` returns 1899 in some DAX contexts; if you see 1899 rows, wrap the formula: `IF ( ISBLANK ( Customers[First Order Date] ), BLANK (), YEAR ( Customers[First Order Date] ) )`.
53. **Prove the hidden CALCULATE.** Create `Sum Of Product Revenue = SUMX ( Products, [Total Revenue] )` and `Sum Of Product Revenue No Transition = SUMX ( Products, SUM ( Sales[LineTotal] ) )`. — *Answer:* the first equals the grand total $50,613,219.96; the second equals 343 × $50,613,219.96 = **$17,360,334,446.28**. Delete both afterwards.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "A single value for column 'LineTotal' in table 'Sales' cannot be determined" | You referenced a bare column in a measure (no row context) | Wrap it in an aggregation (`SUM`) or iterate with `SUMX ( Sales, ... )` |
| `Product Revenue` shows 50,613,219.96 on every row | You typed `SUM` without `CALCULATE` (that is the Wrong column) | Add `CALCULATE ( ... )` around the SUM, or use `SUMX ( RELATEDTABLE ( Sales ), ... )` |
| `RELATED ( Products[Category] )` errors with "column cannot be found or may not be used" | No active relationship from Sales to Products, or you are on the wrong table | Check Model view: `Sales[ProductID]` → `Products[ProductID]` must be active; RELATED only works from the many side |
| Checkpoint A4 gives a count other than 1,892 or 20,959 | The Filters pane filter is on the wrong field, or an older slicer is still active on the page | Clear all slicers; the Advanced filter must be on `Customers[First Order Date]` (on or after 2025-01-01 and before 2026-01-01) or `Customers[Order Count]` ≥ 2 |
| Inspector grand total shows `Selected Year` = 2026 instead of Multiple | A page or report-level filter on Year, or a slicer, is active | Look at the Filters pane header for "filters applied" badges; clear them |
| DAX query view is not in the view bar | Older Desktop build, or the preview setting is off | Update Power BI Desktop (monthly release) or enable it under Options → Preview features, then restart |
| SUMMARIZECOLUMNS result shows an eighth, blank Category row | A Sales row has a ProductID not present in Products | Run `EVALUATE FILTER ( Sales, ISBLANK ( RELATED ( Products[ProductID] ) ) )`; with the shipped data this returns no rows |

## Answer key

All formulas used in this lab, in order:

```dax
-- Part A: calculated columns
-- Sales
All Revenue Wrong =
SUM ( Sales[LineTotal] )                              -- 50,613,219.96 on every row; deleted in Part E

Category =
RELATED ( Products[Category] )

-- Products
Product Revenue Wrong =
SUM ( Sales[LineTotal] )                              -- 50,613,219.96 on every row; deleted in Part E

Product Revenue =
CALCULATE ( SUM ( Sales[LineTotal] ) )               -- top: Expedition Paddle 330, 803,626.14

Product Revenue X =
SUMX ( RELATEDTABLE ( Sales ), Sales[LineTotal] )    -- identical to Product Revenue

-- Customers
First Order Date =
CALCULATE ( MIN ( Sales[OrderDate] ) )               -- 1,892 customers in 2025; 1,274 blank

Order Count =
CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ) )       -- 20,959 customers with >= 2

-- helper measure for the checks
Customer Rows =
COUNTROWS ( Customers )

-- Part B: context inspector (measures in _Measures)
Rows In Context =
COUNTROWS ( Sales )

Categories In Context =
COUNTROWS ( VALUES ( Products[Category] ) )

Is Category Filtered =
ISFILTERED ( Products[Category] )

Selected Year =
SELECTEDVALUE ( Dates[Year], "Multiple" )

-- Part C: context transition inside iterators
Avg Line Revenue Wrong =
AVERAGEX ( Sales, [Total Revenue] )                  -- 298.60

Avg Line Revenue =
AVERAGEX ( Sales, Sales[LineTotal] )                 -- 298.60

Avg Product Revenue =
AVERAGEX ( Products, [Total Revenue] )               -- 147,560.41

Avg Product Revenue No Transition =
AVERAGEX ( Products, SUM ( Sales[LineTotal] ) )      -- 50,613,219.96; deleted in Part E

Avg Customer Revenue =
AVERAGEX ( Customers, [Total Revenue] )              -- 2,227.11

-- Part D: DAX query view
EVALUATE
SUMMARIZECOLUMNS ( Products[Category], "Revenue", [Total Revenue] )
ORDER BY [Revenue] DESC

DEFINE
    MEASURE _Measures[Revenue per Order] =
        DIVIDE ( [Total Revenue], DISTINCTCOUNT ( Sales[OrderID] ) )
EVALUATE
SUMMARIZECOLUMNS (
    Products[Category],
    "Revenue", [Total Revenue],
    "Revenue per Order", [Revenue per Order]
)
ORDER BY [Revenue] DESC

-- Stretch 1
Revenue Rank (EARLIER) =
COUNTROWS (
    FILTER ( Products, Products[Product Revenue] > EARLIER ( Products[Product Revenue] ) )
) + 1

Revenue Rank =
VAR ThisRevenue = Products[Product Revenue]
RETURN
    COUNTROWS ( FILTER ( Products, Products[Product Revenue] > ThisRevenue ) ) + 1

-- Stretch 2
First Order Year =
IF ( ISBLANK ( Customers[First Order Date] ), BLANK (), YEAR ( Customers[First Order Date] ) )

-- Stretch 3
Sum Of Product Revenue =
SUMX ( Products, [Total Revenue] )                   -- 50,613,219.96

Sum Of Product Revenue No Transition =
SUMX ( Products, SUM ( Sales[LineTotal] ) )          -- 17,360,334,446.28
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | `All Revenue Wrong` = 50,613,219.96 on all 169,502 rows |
| A2 | 7 distinct values in `Sales[Category]` |
| A3 | `Product Revenue` = `Product Revenue X`; top Expedition Paddle 330 $803,626.14; `Product Revenue Wrong` = 50,613,219.96 everywhere |
| A4 | 1,892 customers with First Order Date in 2025; 20,959 with Order Count ≥ 2; 1,274 blank |
| B1 | Camping × 2025: 5,277 · 1 · True · 2025; grand total: 169,502 · 7 · False · Multiple |
| B2 | Region slicer: Is Category Filtered stays False in total; Category slicer: True everywhere, 1 category in total |
| C1 | Both $298.60 |
| C2 | $147,560.41 vs $50,613,219.96 |
| C3 | $2,227.11 (÷ 22,726 buyers, not ÷ 24,000) |
| D1 | Category revenues match REFERENCE_NUMBERS (Water Sports 19,838,886.94 … Accessories 2,805,470.07) |
| D2 | Revenue per Order: Water Sports 984.12 · Camping 348.92 · Climbing 252.08 · Hiking 220.30 · Footwear 211.09 · Apparel 203.38 · Accessories 121.33 |
| E | No "Wrong" or "No Transition" objects remain; Total Revenue $50,613,219.96 |
