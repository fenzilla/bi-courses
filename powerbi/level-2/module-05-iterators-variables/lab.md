# Lab 05: Lena's and Priya's measure pack — iterators and variables

**Course:** Power BI · Level 2 · Module 05
**Time:** 90 minutes (Part A–C ≈ 50 min, Part D–E ≈ 30 min, wrap-up ≈ 10 min)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "How many dollars of list price do we give away in discounts, and what is that as a share of gross? And I want our existing ratios rewritten so an auditor can read them." Priya Natarajan, Head of E-commerce, adds: "What does a typical order look like: average, median, largest, lines per basket, and how much of our revenue sits in orders over $1,000?"
**You will build:** fourteen measures using SUMX, AVERAGEX, MEDIANX, MAXX, COUNTROWS + FILTER, CONCATENATEX and DIVIDE; refactor three existing measures with VAR/RETURN; and diagnose one deliberately broken measure.
**Start from:** `Meridian-L2-M04.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M05.pbix`

## Before you start

- Files needed: none to load. Every formula is in `snippets/measures.dax` for copying.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): iterators and SUMX ("How an iterator evaluates", "The X family", "SUM is just SUMX in disguise", "Which table do you iterate?"), context transition inside AVERAGEX/MAXX and the FILTER-over-VALUES pattern ("AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] ), step by step", "Inside the row expression: column vs measure", "Filtering the iterated table: the FILTER-over-VALUES pattern", "Demo: building Average Order Value with AVERAGEX"), weighted averages and AVERAGEX skipping blanks ("Weighted average: SUMX ( value x weight ) / SUM ( weight )", "Calculated column vs SUMX for Discount Amount", "Safe division and error handling" and the big idea "AVERAGEX skips blanks"), VAR/RETURN and the VAR-outside-CALCULATE trap ("VAR / RETURN syntax: refactoring Margin %", "Scoping: variables are evaluated once, where they are defined", "The trap: a VAR outside CALCULATE does not respond to the filter", "Debugging by returning an intermediate VAR"), formatting ("Formatting conventions: the DAX Formatter long style").
- Measures you rely on from earlier labs, all in `_Measures`: `Total Revenue`, `Total Cost`, `Gross Margin`, `Margin %`, `Order Count`, `Line Count`, `Average Order Value`, `Average Discount` (Level 1 Lab 07) and `Store Revenue` (Module 04). If `Line Count` is missing, create it in Part B. The new iterator version of AOV is named `Average Order Value (X)` so that it can sit next to the Level 1 DIVIDE version; Module 09 and the capstone use that name.
- Typing tip: **Shift+Enter** inserts a line break in the formula bar; **Enter** commits. Type `[` for measure IntelliSense.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop. **Home → Get data → Text/CSV**, and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` from `shared-data/data/L1-core/`. Rename the queries `Products`, `Stores`, `Customers`, `Dates`, `Sales`. Click **Close & Apply**.
2. In **Model view**, create one-to-many, single-direction relationships: `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`.
3. Select `Dates`, **Table tools → Mark as date table**, column `Date`. **File → Options and settings → Options → Current file → Data Load**, untick **Auto date/time**.
4. **Home → Enter data**, name the table `_Measures`, click **Load**. Hide `Column1`. With `_Measures` selected, create these base measures (all from Level 1 Lab 07; also in `snippets/measures.dax` under *Rejoining*):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Line Count = COUNTROWS ( Sales )
Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )
Average Discount = AVERAGE ( Sales[Discount] )
```

Check: `Sales` shows 169,502 rows in Table view; a card with `Total Revenue` reads **$50,613,219.96**. The Module 4 measures (`% of Total Revenue`, `Category Rank`, etc.) are not needed today.

---

## Part A: Lena's discount measures with SUMX (≈15 min)

Work in **Report view** on a new page named `Lab 05`. Select `_Measures` in the Data pane before each **Home → New measure** so the measure lands in the right table.

1. Create the first iterator. If you already built `Discount Amount` as a Level 1 stretch goal, select it and confirm the formula matches; otherwise create it.

```dax
Discount Amount =
SUMX (
    Sales,
    Sales[Quantity] * Sales[UnitPrice] * Sales[Discount]
)
```

2. With the measure selected, **Measure tools → Format → Currency**, 2 decimals.
3. Create the gross figure (revenue before any discount). Format: Currency, 2 decimals.

```dax
Gross Revenue =
SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] )
```

4. Create the ratio. Format: **Percentage**, 2 decimals.

```dax
Discount % =
DIVIDE ( [Discount Amount], [Gross Revenue] )
```

5. Add three **Card** visuals (**Visualizations → Card**) for `Discount Amount`, `Gross Revenue` and `Discount %`.
6. Add a **Matrix** with `Dates[Year]` on Rows and `Gross Revenue`, `Discount Amount`, `Total Revenue` in Values. Notice `Gross Revenue − Discount Amount` is about $121 more than `Total Revenue` in total. That is because `LineTotal` was rounded to cents per line in the source system; the iterator recomputes from unrounded components. Lena wants the SUMX figure, and the note belongs in the measure's **Description** (Properties pane in Model view).

> 📷 _Screenshot: three cards reading $3,982,066.65, $54,595,408.07 and 7.29%, with a Year matrix beneath._

> ✅ **Checkpoint A:** `Discount Amount` = **$3,982,066.65**; `Gross Revenue` = **$54,595,408.07**; `Discount %` = **7.29%**. By year, `Discount Amount` reads 2022 $658,845.00 · 2023 $748,543.15 · 2024 $818,369.01 · 2025 $922,864.11 · 2026 $833,445.38. (Method: Python over `sales_all.csv`, `sum(Quantity × UnitPrice × Discount)` and `sum(Quantity × UnitPrice)`, grouped by year of `OrderDate`.)

## Part B: Priya's order profile with AVERAGEX, MEDIANX, MAXX (≈20 min)

These measures iterate **orders**, not lines, so the table argument is `VALUES ( Sales[OrderID] )` and the row expression is a **measure**, which triggers context transition (lecture slide "AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] ), step by step").

7. Create the average order value as an iterator. Format: Currency, 2 decimals.

```dax
Average Order Value (X) =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )
```

8. Put `Average Order Value (X)` and the Level 1 `Average Order Value` side by side on cards. They must match: $465.64. They agree because every order has non-blank revenue, so "average of per-order totals" equals "total ÷ number of orders".
9. Repeat the lecture demo to see the trap. Edit `Average Order Value (X)`, replace `[Total Revenue]` with `SUM ( Sales[LineTotal] )` and press **Enter**. The card jumps to $50,613,219.96: with no CALCULATE there is no context transition, every row returns the grand total, and the average of identical values is that value. Wrap it as `CALCULATE ( SUM ( Sales[LineTotal] ) )` and the correct number returns. Finally restore `[Total Revenue]`.
10. Create the median and maximum. Format both as Currency, 2 decimals.

```dax
Median Order Value =
MEDIANX ( VALUES ( Sales[OrderID] ), [Total Revenue] )
```

```dax
Max Order Value =
MAXX ( VALUES ( Sales[OrderID] ), [Total Revenue] )
```

11. If `Line Count` does not exist, create it: `Line Count = COUNTROWS ( Sales )`. Then create the basket measure. Format: Decimal number, 2 decimals.

```dax
Average Basket Lines =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Line Count] )
```

12. Build a **Table** visual with `Dates[Year]` and the four new measures. Add a **Slicer** on `Stores[Channel]` and click **Online**, then **Store**, and watch every value move: the table argument `VALUES ( Sales[OrderID] )` is filtered *before* the iteration starts.

> 📷 _Screenshot: table by Year showing Average Order Value (X), Median Order Value, Max Order Value and Average Basket Lines, with a Channel slicer._

> ✅ **Checkpoint B:** With no slicer selection: `Average Order Value (X)` = **$465.64**; `Median Order Value` = **$294.98**; `Max Order Value` = **$7,229.94** (order SO-168464, 2025); `Average Basket Lines` = **1.56**. By year, Average Order Value (X) reads 2022 $457.58 · 2023 $457.66 · 2024 $457.82 · 2025 $463.63 · 2026 $490.16. (Method: Python, group `sales_all.csv` by `OrderID`, sum `LineTotal` and count lines per order, then take mean / median / max of the per-order values.)

## Part C: Patterns — weighted average, large orders, product average, top 3 (≈20 min)

13. Create the weighted average discount. Format: Percentage, **4** decimals for now.

```dax
Weighted Avg Discount =
DIVIDE (
    SUMX (
        Sales,
        Sales[Discount] * Sales[Quantity] * Sales[UnitPrice]
    ),
    [Gross Revenue]
)
```

14. Put `Weighted Avg Discount` and the Level 1 `Average Discount` (`AVERAGE ( Sales[Discount] )`) on two cards, both formatted to 4 decimals. You see **7.2938%** vs **7.2868%**. At 2 decimals both display 7.29%. The simple average treats a $10 line and a $900 line equally; the weighted average asks what share of list-price dollars was discounted. They nearly agree on the whole model because discount depth is not correlated with line value at Meridian. Add `Dates[Year]` in a matrix: in 2022 they separate to 7.33% simple vs 7.43% weighted. Set both back to 2 decimals when done.
15. Create Priya's large-order measures. `FILTER` iterates the orders, and `[Total Revenue]` inside it transitions into each order. Format the first as Currency, the second as Whole number.

```dax
Revenue of Orders over $1,000 =
SUMX (
    FILTER ( VALUES ( Sales[OrderID] ), [Total Revenue] > 1000 ),
    [Total Revenue]
)
```

```dax
Orders over $1,000 =
COUNTROWS (
    FILTER ( VALUES ( Sales[OrderID] ), [Total Revenue] > 1000 )
)
```

16. Add both to cards. Then try the wrong grain on purpose in a scratch measure: `CALCULATE ( [Total Revenue], Sales[LineTotal] > 1000 )`. It is smaller, because it keeps *lines* over $1,000 and drops a $1,200 order made of three $400 lines. Delete the scratch measure.
17. Create Tomás's product average. Format: Currency, 2 decimals.

```dax
Average Product Revenue =
AVERAGEX ( VALUES ( Products[ProductID] ), [Total Revenue] )
```

18. On the whole model all 343 products have sold, so this equals `Total Revenue ÷ 343`. To see AVERAGEX skip blanks, add a slicer on `Stores[StoreName]` and pick **Meridian Portland** (S038): only 308 products ever sold there. `Average Product Revenue` = $787.42 (revenue ÷ 308, blanks skipped), whereas `DIVIDE ( [Total Revenue], COUNTROWS ( Products ) )` would give $707.07 (÷ 343). Write which definition you used in the measure Description. Clear the slicer.
19. Create the dynamic title text. Format stays Text. CONCATENATEX's third argument is the delimiter; the fourth and fifth sort the pieces by revenue descending.

```dax
Top 3 Categories =
CONCATENATEX (
    TOPN ( 3, VALUES ( Products[Category] ), [Total Revenue] ),
    Products[Category],
    ", ",
    [Total Revenue], DESC
)
```

20. Put `Top 3 Categories` on a Card. Then select a visual (the Year table), open **Format visual → General → Title**, click the **fx** button next to **Text**, and choose `Top 3 Categories` as the title field. Slice by `Dates[Year]` = 2026 and confirm the order stays the same.

> 📷 _Screenshot: a card reading "Water Sports, Camping, Climbing" and cards reading 12,367 and $19,792,052.45._

> ✅ **Checkpoint C:** `Weighted Avg Discount` = **7.2938%** (vs `Average Discount` **7.2868%**); `Orders over $1,000` = **12,367**; `Revenue of Orders over $1,000` = **$19,792,052.45** (39.1% of revenue); `Average Product Revenue` = **$147,560.41** (all 343 products; for Meridian Portland $787.42); `Top 3 Categories` = **"Water Sports, Camping, Climbing"**. (Method: Python; weighted = `sum(Discount × Quantity × UnitPrice) / sum(Quantity × UnitPrice)`; large orders = per-order `LineTotal` sums > 1000; product average = mean of per-`ProductID` revenue sums; top 3 = category revenue sums sorted descending.)

## Part D: Refactor three measures with VAR/RETURN (≈15 min)

Edit each existing measure (select it in the Data pane, change the formula bar, press **Enter**). The result must not change.

21. Refactor `Margin %`:

```dax
Margin % =
VAR Revenue = [Total Revenue]
VAR Cost = [Total Cost]
VAR Margin = Revenue - Cost
RETURN
    DIVIDE ( Margin, Revenue )
```

22. Refactor `Discount %` so each step is named and can be inspected:

```dax
Discount % =
VAR DiscountDollars =
    SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )
VAR GrossDollars =
    SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] )
RETURN
    DIVIDE ( DiscountDollars, GrossDollars )
```

23. Debug by returning a step: temporarily change the last line to `RETURN DiscountDollars`. The card now reads $3,982,066.65 (and shows as a percentage until you reformat, which is expected). Change it back to the DIVIDE line.
24. Refactor `Average Order Value (X)` with a table variable:

```dax
Average Order Value (X) =
VAR Orders = VALUES ( Sales[OrderID] )
RETURN
    AVERAGEX ( Orders, [Total Revenue] )
```

25. Format all three in the long style: click in the formula bar, then use the **Format DAX** option (right-click the formula bar, or the formatting button at the right end of the formula bar). Compare the output with the snippets file.

> ✅ **Checkpoint D:** `Margin %` still reads **46.02%**, `Discount %` **7.29%**, `Average Order Value (X)` **$465.64**. Nothing moved; only the readability did.

## Part E: The measure that "doesn't respond" (≈10 min)

Marcus's analyst left this measure in the model. It is supposed to show revenue from physical stores only, but it shows the company total.

26. Create it exactly as written and put it on a card:

```dax
Store Revenue (wrong) =
VAR Revenue = [Total Revenue]
RETURN
    CALCULATE ( Revenue, Stores[Channel] = "Store" )
```

27. The card reads $50,613,219.96, not $28,727,011.13. Write one or two sentences explaining why before reading on. *Model answer:* a variable is evaluated once, in the context where it is declared. `Revenue` was computed on line 2 in the card's unfiltered context, before CALCULATE added `Channel = "Store"`. CALCULATE then received a constant, and a constant does not respond to filters. There is no error, which is why this bug survives.
28. Fix it by passing the measure into CALCULATE (or by declaring the VAR *inside* CALCULATE). Module 04 already has the correct measure under the name `Store Revenue`, so do not rename: select `Store Revenue` in the Data pane, confirm its formula is the one below, then delete `Store Revenue (wrong)`. (If you rejoined without Module 04, create `Store Revenue` now.)

```dax
Store Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Store" )
```

29. Add a slicer on `Dates[Year]`, select 2025, and confirm `Store Revenue` = $6,422,348.85 (REFERENCE_NUMBERS, revenue by channel and year).

> ✅ **Checkpoint E:** `Store Revenue (wrong)` = **$50,613,219.96**; `Store Revenue` = **$28,727,011.13** with no filters and **$6,422,348.85** for 2025. (Method: Python, join `stores.csv` on `StoreID`, sum `LineTotal` where `Channel = "Store"`.)

## Wrap-up

- Save as `Meridian-L2-M05.pbix`.
- What you built: 13 new iterator/DIVIDE measures (Discount Amount, Gross Revenue, Discount %, Average Order Value (X), Median Order Value, Max Order Value, Average Basket Lines, Weighted Avg Discount, Revenue of and count of Orders over $1,000, Average Product Revenue, Top 3 Categories) plus the Module 04 `Store Revenue` confirmed; three measures refactored with VAR/RETURN; one context bug diagnosed and fixed.
- What's next: Module 06 opens this file and adds time intelligence (Revenue PY, YoY %, YTD, Rolling 12M), every one written with VAR/RETURN.

## Stretch goals

1. **Revenue per Square Foot** for Marcus. Iterate stores and pick up each store's square footage via context transition; WEB has `SquareFeet = 0` so it adds nothing to the denominator, and `DIVIDE` returns blank for the Online region on its own.

```dax
Revenue per Square Foot =
DIVIDE (
    CALCULATE ( [Total Revenue], Stores[Channel] = "Store" ),
    SUMX ( VALUES ( Stores[StoreID] ), CALCULATE ( MAX ( Stores[SquareFeet] ) ) )
)
```

   *Answer:* overall **$66.88** ($28,727,011.13 ÷ 429,554 sq ft). By `Stores[Region]`: Central $110.77, Mountain $95.42, West $56.91, East $53.38, Online blank. Meridian Seattle (S001): $150.30. (Method: Python, store-channel revenue by region ÷ sum of `SquareFeet` by region.) Why `SUMX ( VALUES ( Stores[StoreID] ), CALCULATE ( MAX ( ... ) ) )` rather than `SUM ( Stores[SquareFeet] )`? Here they agree because each StoreID has one row; the iterator form is the general pattern when the dimension could have several rows per key.

2. **Revenue from discounted lines**, three ways. Write `CALCULATE ( [Total Revenue], Sales[Discount] > 0 )` and `SUMX ( Sales, IF ( Sales[Discount] > 0, Sales[LineTotal] ) )`. Both return **$25,574,280.16** (91,627 lines carry a discount; 77,875 do not). Keep the CALCULATE version and delete the IF version, and say why in the Description. *Answer:* a boolean filter is applied by the storage engine in one scan; an IF inside the iterator is evaluated per row by the formula engine.

3. **Average Order Value by Category.** Drop `Average Order Value (X)` into a table by `Products[Category]`. Water Sports reads about **$984.12** and Accessories about **$121.33**. *Answer:* inside each category cell, `VALUES ( Sales[OrderID] )` returns only orders containing that category, and `[Total Revenue]` for each order is the category's share of that order, so this is "average spend on this category per order that contained it", not the average size of those orders. State that definition in the Description.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Sales[LineTotal]` inside `AVERAGEX ( VALUES ( Sales[OrderID] ), ... )` errors "cannot find column" | The iterated table has only the `OrderID` column | Reference a measure (`[Total Revenue]`) so context transition looks up the order's lines |
| `Average Order Value (X)` shows $50,613,219.96 | `SUM ( Sales[LineTotal] )` used without CALCULATE: no context transition | Use `[Total Revenue]` or `CALCULATE ( SUM ( Sales[LineTotal] ) )` |
| `Store Revenue` ignores the Channel filter | VAR declared above CALCULATE was snapshotted first | Pass the measure into CALCULATE, or declare the VAR inside it |
| `Discount %` shows 0.07 or 7.29 | Format not set to Percentage, or set to Whole number | **Measure tools → Format → Percentage**, 2 decimals |
| `Top 3 Categories` lists categories in the wrong order | Missing or wrong 4th/5th CONCATENATEX arguments | Pass `[Total Revenue], DESC` after the delimiter |
| Measure landed in `Sales` instead of `_Measures` | Wrong table selected when clicking New measure | Select the measure, **Measure tools → Home table → _Measures** |
| Checkpoint values differ slightly | A slicer or page filter is still active | Clear slicers; check the Filters pane for the page |

## Answer key

All formulas used in this lab, in order:

```dax
-- Part A
Discount Amount =
SUMX (
    Sales,
    Sales[Quantity] * Sales[UnitPrice] * Sales[Discount]
)

Gross Revenue =
SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] )

Discount % =
DIVIDE ( [Discount Amount], [Gross Revenue] )

-- Part B
Average Order Value (X) =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )

Median Order Value =
MEDIANX ( VALUES ( Sales[OrderID] ), [Total Revenue] )

Max Order Value =
MAXX ( VALUES ( Sales[OrderID] ), [Total Revenue] )

Line Count =
COUNTROWS ( Sales )

Average Basket Lines =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Line Count] )

-- Part C
Weighted Avg Discount =
DIVIDE (
    SUMX (
        Sales,
        Sales[Discount] * Sales[Quantity] * Sales[UnitPrice]
    ),
    [Gross Revenue]
)

Revenue of Orders over $1,000 =
SUMX (
    FILTER ( VALUES ( Sales[OrderID] ), [Total Revenue] > 1000 ),
    [Total Revenue]
)

Orders over $1,000 =
COUNTROWS (
    FILTER ( VALUES ( Sales[OrderID] ), [Total Revenue] > 1000 )
)

Average Product Revenue =
AVERAGEX ( VALUES ( Products[ProductID] ), [Total Revenue] )

Top 3 Categories =
CONCATENATEX (
    TOPN ( 3, VALUES ( Products[Category] ), [Total Revenue] ),
    Products[Category],
    ", ",
    [Total Revenue], DESC
)

-- Part D
Margin % =
VAR Revenue = [Total Revenue]
VAR Cost = [Total Cost]
VAR Margin = Revenue - Cost
RETURN
    DIVIDE ( Margin, Revenue )

Discount % =
VAR DiscountDollars =
    SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )
VAR GrossDollars =
    SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] )
RETURN
    DIVIDE ( DiscountDollars, GrossDollars )

Average Order Value (X) =
VAR Orders = VALUES ( Sales[OrderID] )
RETURN
    AVERAGEX ( Orders, [Total Revenue] )

-- Part E
Store Revenue (wrong) =
VAR Revenue = [Total Revenue]
RETURN
    CALCULATE ( Revenue, Stores[Channel] = "Store" )

-- already exists from Module 04; confirm, do not duplicate
Store Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Store" )

-- Stretch
Revenue per Square Foot =
DIVIDE (
    CALCULATE ( [Total Revenue], Stores[Channel] = "Store" ),
    SUMX ( VALUES ( Stores[StoreID] ), CALCULATE ( MAX ( Stores[SquareFeet] ) ) )
)

Discounted Lines Revenue =
CALCULATE ( [Total Revenue], Sales[Discount] > 0 )
```

Checkpoint values (all computed in Python/pandas over `shared-data/data/L1-core/sales_all.csv`, joined to `products.csv` and `stores.csv` where a dimension column is used; no filters unless stated):

| Checkpoint | Measure | Expected | Method |
|---|---|---|---|
| A | Discount Amount | $3,982,066.65 | sum(Quantity × UnitPrice × Discount) |
| A | Gross Revenue | $54,595,408.07 | sum(Quantity × UnitPrice) |
| A | Discount % | 7.29% (7.2938%) | Discount Amount ÷ Gross Revenue |
| A | Gross Revenue − Total Revenue | $3,982,188.11 | differs from Discount Amount by $121.46 of per-line cent rounding in LineTotal |
| B | Average Order Value (X) | $465.64 | mean of per-OrderID LineTotal sums (108,695 orders) |
| B | Median Order Value | $294.98 | median of per-order sums |
| B | Max Order Value | $7,229.94 | max of per-order sums (SO-168464) |
| B | Average Basket Lines | 1.56 (1.5594) | mean of lines per order |
| B | AOV (X) by year | 2022 $457.58 · 2023 $457.66 · 2024 $457.82 · 2025 $463.63 · 2026 $490.16 | same, grouped by year |
| C | Weighted Avg Discount | 7.2938% | sum(Discount × Qty × Price) ÷ sum(Qty × Price) |
| C | Average Discount | 7.2868% | mean(Discount) over 169,502 lines |
| C | Weighted vs simple, 2022 | 7.43% vs 7.33% | same, 2022 rows only |
| C | Orders over $1,000 | 12,367 | count of per-order sums > 1000 |
| C | Revenue of Orders over $1,000 | $19,792,052.45 (39.1%) | sum of those per-order sums |
| C | Average Product Revenue | $147,560.41 | mean of per-ProductID sums; all 343 products have sales |
| C | Average Product Revenue, Meridian Portland (S038) | $787.42 | 308 products sold; ÷ 343 would give $707.07 |
| C | Top 3 Categories | Water Sports, Camping, Climbing | category sums: 19,838,886.94 / 7,476,682.82 / 5,572,667.55 |
| D | Margin % | 46.02% | (50,613,219.96 − 27,320,441.90) ÷ 50,613,219.96 |
| E | Store Revenue (wrong) | $50,613,219.96 | grand total |
| E | Store Revenue | $28,727,011.13; 2025: $6,422,348.85 | sum LineTotal where Stores.Channel = "Store" |
| Stretch 1 | Revenue per Square Foot | $66.88 overall; Central 110.77, Mountain 95.42, West 56.91, East 53.38 | store revenue ÷ sum SquareFeet (429,554) |
| Stretch 2 | Discounted Lines Revenue | $25,574,280.16 | sum LineTotal where Discount > 0 (91,627 lines) |
| Stretch 3 | AOV (X) by Category | Water Sports $984.12; Accessories $121.33 | per-order category revenue, averaged over orders containing the category |
