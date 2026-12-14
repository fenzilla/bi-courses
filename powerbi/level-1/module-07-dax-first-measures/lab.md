# Lab 07: Meridian's first twelve measures

**Course:** Power BI · Level 1 · Module 07
**Time:** 75 minutes
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "I need Gross Margin and Margin % I can trust, defined once, named properly, and the same in every report, not a 'Sum of' something that every analyst calculates differently."
**You will build:** a `_Measures` table holding twelve explicit, formatted measures; one calculated column for comparison; and two verification matrices (by Year, by Category).
**Start from:** `Meridian-L1-M06.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M07.pbix`

## Before you start

- Files needed: none to load. All formulas are in `snippets/measures.dax` for copying.
- Concepts from the lecture this lab exercises, in order: where DAX lives (the "What DAX is", "Three places DAX lives" and "Your first measure" slides), calculated column vs measure (the "Calculated column vs measure", "A calculated column, for comparison" and "Implicit vs explicit measures" slides), the aggregation family and DIVIDE (the "The aggregation functions", the three "Measure group" slides and "DIVIDE vs the slash operator"), filter context (the "How a single cell gets its number" and "Worked example: Total Revenue and Margin % by Year" slides), measure tables, formatting and naming (the "Creating a measure table", "Format every measure the moment you create it" and "Naming conventions for measures" slides).
- Typing tip: in the formula bar, **Shift+Enter** inserts a line break; **Enter** commits the measure. Type `[` to get IntelliSense for measures and `'` or a table name for columns.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop, **Home → Get data → Text/CSV**, and load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` from `shared-data/data/L1-core/`. Rename the queries to `Products`, `Stores`, `Customers`, `Dates`, `Sales`.
2. In **Model view**, create one-to-many relationships from `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`. Leave all as single direction.
3. Select `Dates`, then **Table tools → Mark as date table**, choosing the `Date` column.
4. **File → Options and settings → Options → Current file → Data Load**, untick **Auto date/time**.

The `dates.csv` fallback has `Year`, `MonthName`, `FiscalYear` columns with the same names the lab uses. Check: `Sales` has 169,502 rows in Table view.

---

## Part A: Create the `_Measures` table (≈10 min)

1. In **Report view**, click **Home → Enter data**.
2. In the dialog, leave the single cell empty. In the **Name** box type `_Measures` (leading underscore, capital M). Click **Load** (not Transform data).
3. In the **Data** pane on the right, expand `_Measures`. You see one column, `Column1`.
4. Right-click `Column1` → **Hide in report view**. Do not delete it yet; a table needs at least one column until it has a measure.
5. Select `_Measures` in the Data pane so it is highlighted. Any measure you create while a table is selected gets that table as its *home table*.

> 📷 _Screenshot: the Data pane with `_Measures` listed among the tables and `Column1` greyed out (hidden)._

> ✅ **Checkpoint A:** The Data pane shows a table named `_Measures` with a hidden `Column1`. After you create the first measure in Part B and refresh the pane (collapse and expand it), `_Measures` shows a calculator icon and moves to the top of the list.

## Part B: Totals — Total Revenue, Total Cost, Gross Margin, Margin % (≈15 min)

Create each measure with `_Measures` selected, then **Table tools → New measure** (or **Home → New measure**). After typing a formula, press **Enter**, then set the format in the **Measure tools** ribbon while the measure is still selected.

6. Create the first measure:

```dax
Total Revenue =
SUM ( Sales[LineTotal] )
```

7. With `Total Revenue` selected, **Measure tools → Format → Currency**, decimal places **2**.
8. Collapse and expand the Data pane. `_Measures` now shows a calculator icon at the top of the list. If it still lists `Column1` as visible, hide it again.
9. Create the cost measure and format it the same way (Currency, 2 decimals):

```dax
Total Cost =
SUM ( Sales[LineCost] )
```

10. Create Gross Margin. Type `[` and pick the measures from IntelliSense rather than retyping the SUMs. Format: Currency, 2 decimals.

```dax
Gross Margin =
[Total Revenue] - [Total Cost]
```

11. Create Margin %. Format: **Percentage**, decimal places **2**. Without this format it shows as 0.46.

```dax
Margin % =
DIVIDE ( [Gross Margin], [Total Revenue] )
```

12. Insert a **Card** visual (Visualizations pane) and drag `Total Revenue` onto it. Add three more cards for `Total Cost`, `Gross Margin` and `Margin %`.

> 📷 _Screenshot: four cards reading $50,613,219.96, $27,320,441.90, $23,292,778.06 and 46.02%._

> ✅ **Checkpoint B:** With no slicers on the page, the four cards read **Total Revenue $50,613,219.96**, **Total Cost $27,320,441.90**, **Gross Margin $23,292,778.06**, **Margin % 46.02%**. Method: SUM of `LineTotal` and SUM of `LineCost` over all 169,502 rows; margin = revenue − cost; Margin % = margin ÷ revenue.

## Part C: Counts — Units Sold, Order Count, Line Count, Customer Count (≈15 min)

13. Create Units Sold. Format: **Whole number**, tick the thousands separator (the `,` button in Measure tools).

```dax
Units Sold =
SUM ( Sales[Quantity] )
```

14. Create Order Count. An order has 1–4 lines, so `OrderID` repeats; `DISTINCTCOUNT` counts each order once. Format: Whole number, thousands separator.

```dax
Order Count =
DISTINCTCOUNT ( Sales[OrderID] )
```

15. Create Line Count. `COUNTROWS` takes a **table**, not a column. Format: Whole number, thousands separator.

```dax
Line Count =
COUNTROWS ( Sales )
```

16. Create Customer Count. Format: Whole number, thousands separator.

```dax
Customer Count =
DISTINCTCOUNT ( Sales[CustomerID] )
```

17. Add four more cards, one per new measure. Compare `Order Count` with `Line Count`: the difference is the point of `DISTINCTCOUNT`.

> ✅ **Checkpoint C:** Cards read **Units Sold 210,224**, **Order Count 108,695**, **Line Count 169,502**, **Customer Count 22,726**. Method: SUM of `Quantity`; count of distinct `OrderID`; row count of `Sales`; count of distinct `CustomerID`. Note that `Customers` has 24,000 rows, so 1,274 customers never ordered; a COUNTROWS of `Customers` would be the wrong answer to "how many customers bought".

## Part D: Ratios with DIVIDE — Average Order Value, Lines per Order, Average Discount, Revenue per Customer (≈15 min)

Every division in a measure uses `DIVIDE ( numerator, denominator )`, which returns BLANK instead of an error when the denominator is zero or blank.

18. Create Average Order Value. Format: Currency, 2 decimals.

```dax
Average Order Value =
DIVIDE ( [Total Revenue], [Order Count] )
```

19. Create Lines per Order. Format: **Decimal number**, decimal places **2**.

```dax
Lines per Order =
DIVIDE ( [Line Count], [Order Count] )
```

20. Create Average Discount. This is the one ratio that is *not* a DIVIDE of two measures: Lena wants the plain average of the per-line discount fraction. Format: Percentage, 2 decimals.

```dax
Average Discount =
AVERAGE ( Sales[Discount] )
```

21. Create Revenue per Customer. Format: Currency, 2 decimals.

```dax
Revenue per Customer =
DIVIDE ( [Total Revenue], [Customer Count] )
```

22. Add four cards. You now have twelve cards on the page; arrange them in three rows of four.

> 📷 _Screenshot: twelve cards in a 3 × 4 grid; the Data pane shows `_Measures` at the top with twelve measures and no visible columns._

> ✅ **Checkpoint D:** **Average Order Value $465.64**, **Lines per Order 1.56**, **Average Discount 7.29%**, **Revenue per Customer $2,227.11**. Method: 50,613,219.96 ÷ 108,695 = 465.64; 169,502 ÷ 108,695 = 1.5594; mean of the `Discount` column = 0.072868; 50,613,219.96 ÷ 22,726 = 2,227.11.

23. Hide the raw numeric columns so nobody drags them into a visual by accident: in the Data pane, right-click `Sales[LineTotal]` → **Hide in report view**; repeat for `Sales[LineCost]`, `Sales[Quantity]`, `Sales[UnitPrice]`, `Sales[Discount]`. (Hidden columns still work inside measures.)

## Part E: A calculated column, and why the measure wins (≈10 min)

24. Switch to **Table view** (the grid icon on the left). In the Data pane select the `Sales` table.
25. **Table tools → New column**. Type:

```dax
Line Margin =
Sales[LineTotal] - Sales[LineCost]
```

26. Press Enter. A new column appears at the right of the grid with a value on every row. Scroll: every one of the 169,502 rows has its own margin. This is **row context**: the formula ran once per row, at refresh, and the results are stored.
27. Format the column: **Column tools → Format → Currency**, 2 decimals.
28. Back in **Report view**, add a card and drag `Line Margin` onto it. Power BI aggregates it as **Sum of Line Margin**, an implicit measure.
29. **Discussion step.** Compare the new card to the `Gross Margin` card and answer in a sentence or two each (model answers in the Answer key):
    - (a) Do the two cards agree? Why?
    - (b) What does the calculated column cost that the measure does not?
    - (c) Could you build `Margin %` as a calculated column? Try to say why not before testing.
    - (d) Try it: create a measure `Bad Margin = Sales[LineTotal] - Sales[LineCost]` (no aggregation). Read the error message, then delete the measure.
30. Delete the `Sum of Line Margin` card. You may keep the column or delete it (right-click `Line Margin` in the Data pane → **Delete from model**): nothing later in Level 1 uses it, and no later module removes it for you. The reference files in this course keep it.

> ✅ **Checkpoint E:** The `Sum of Line Margin` card reads **$23,292,778.06**, identical to `Gross Margin`. The `Bad Margin` measure fails with a message that a single value for column 'LineTotal' in table 'Sales' cannot be determined.

## Part F: Verify by Year and by Category (≈10 min)

31. Add a new page (the **+** at the bottom). Insert a **Matrix** visual.
32. Drag `Dates[Year]` to **Rows**. Drag `Total Revenue`, `Total Cost`, `Gross Margin`, `Margin %`, `Order Count` and `Average Order Value` to **Values**.
33. Read the 2025 row. Its filter context is `Dates[Year] = 2025`, flowing down the Dates → Sales relationship, so every measure is evaluated on 2025 rows only.

> ✅ **Checkpoint F1 (by Year):**

| Year | Total Revenue | Total Cost | Gross Margin | Margin % | Order Count | Average Order Value |
|---|---|---|---|---|---|---|
| 2022 | $8,207,620.96 | $4,438,423.07 | $3,769,197.89 | 45.92% | 17,937 | $457.58 |
| 2023 | $9,366,952.25 | $5,064,807.41 | $4,302,144.84 | 45.93% | 20,467 | $457.66 |
| 2024 | $10,465,846.94 | $5,650,220.33 | $4,815,626.61 | 46.01% | 22,860 | $457.82 |
| 2025 | $11,815,659.61 | $6,370,355.47 | $5,445,304.14 | 46.09% | 25,485 | $463.63 |
| 2026 (Jan–Oct) | $10,757,140.20 | $5,796,635.62 | $4,960,504.58 | 46.11% | 21,946 | $490.16 |
| **Total** | **$50,613,219.96** | **$27,320,441.90** | **$23,292,778.06** | **46.02%** | **108,695** | **$465.64** |

Notice that the Total row for `Margin %` (46.02%) is not an average of the yearly percentages: it is total margin ÷ total revenue with no year filter. Revenue, cost, margin and order counts by year are from `REFERENCE_NUMBERS.md`; Gross Margin and Average Order Value are computed from them (revenue − cost; revenue ÷ orders).

34. Insert a second matrix. Drag `Products[Category]` to **Rows** and `Total Revenue`, `Margin %`, `Units Sold`, `Line Count` to **Values**. Sort by `Total Revenue` descending (click the column header).

> ✅ **Checkpoint F2 (by Category):**

| Category | Total Revenue | Margin % | Units Sold | Line Count |
|---|---|---|---|---|
| Water Sports | $19,838,886.94 | 46.51% | 27,084 | 21,808 |
| Camping | $7,476,682.82 | 44.71% | 28,418 | 22,893 |
| Climbing | $5,572,667.55 | 46.99% | 29,462 | 23,744 |
| Apparel | $5,172,548.28 | 45.73% | 34,451 | 27,737 |
| Hiking | $4,873,910.96 | 45.43% | 29,264 | 23,671 |
| Footwear | $4,873,053.34 | 45.89% | 30,697 | 24,763 |
| Accessories | $2,805,470.07 | 45.93% | 30,848 | 24,886 |

Revenue, units and lines by category are from `REFERENCE_NUMBERS.md`. Category Margin % was computed by the same method (SUM of `LineCost` per category from `sales_all.csv` joined to `products.csv`; margin ÷ revenue) and is included here so you can check that the ratio re-aggregates per row.

35. Add a **Slicer** on `Stores[Channel]` and select **Online**. Every cell in both matrices changes; the Year matrix total becomes **$21,886,208.83** (Online revenue from the reference numbers). Clear the slicer.

> 📷 _Screenshot: the Year matrix with the Channel slicer set to Online, total revenue $21,886,208.83._

## Wrap-up

- **File → Save as** `Meridian-L1-M07.pbix`.
- What you built: a `_Measures` table with twelve explicit, formatted, Title Case measures; a calculated column `Sales[Line Margin]` for comparison; two verification matrices and a page of cards.
- What's next: Module 08 opens this file and builds Marcus's two-page Sales Overview from these measures. It expects the twelve names exactly as written here, the `Dates` table with its `Calendar` hierarchy from Module 06, and the hidden raw columns from step 23.

## Stretch goals

1. **Average Unit Price.** Add a measure for revenue per unit sold, formatted as Currency.
   *Answer:*
   ```dax
   Average Unit Price =
   DIVIDE ( [Total Revenue], [Units Sold] )
   ```
   Expected: **$240.76** (50,613,219.96 ÷ 210,224 = 240.7585).

2. **Discount Amount with SUMX (preview of Level 2).** Lena wants the total dollars given away in discounts. There is no stored column for it, and `SUM ( Sales[Quantity] * Sales[UnitPrice] * Sales[Discount] )` is not valid because SUM takes a single column. `SUMX ( table, expression )` walks the table row by row, evaluates the expression in a row context, then sums the results.
   *Answer:*
   ```dax
   Discount Amount =
   SUMX (
       Sales,
       Sales[Quantity] * Sales[UnitPrice] * Sales[Discount]
   )
   ```
   Expected: **$3,982,066.65**. Method: computed in Python over `sales_all.csv` as the exact decimal sum of `Quantity × UnitPrice × Discount` across all 169,502 rows = 3,982,066.6455, displayed as $3,982,066.65 with Currency format. (Floating-point in DAX may differ in the last sub-cent digit; the formatted value is the same.) Cross-check: `SUMX ( Sales, Sales[Quantity] * Sales[UnitPrice] ) - [Total Revenue]` (gross list-price value minus net revenue) gives **$3,982,188.11**, about $121 more, because every stored `LineTotal` was rounded to the cent before it was summed. Both are correct answers to slightly different questions; the course uses the SUMX value.

3. **Discount as a share of list value.** Using the two stretch measures above, write `Discount %` = Discount Amount ÷ (Total Revenue + Discount Amount), formatted as a percentage.
   *Answer:*
   ```dax
   Discount % =
   DIVIDE ( [Discount Amount], [Total Revenue] + [Discount Amount] )
   ```
   Expected: **7.29%** (3,982,066.65 ÷ 54,595,286.61 = 0.07294). It happens to round to the same two decimals as `Average Discount` (7.2868%), but the two measures answer different questions: one is a per-line average, the other is dollar-weighted.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Order Count` reads 169,502 | Used `COUNT` or `COUNTA` instead of `DISTINCTCOUNT` | Rewrite with `DISTINCTCOUNT ( Sales[OrderID] )` |
| `Margin %` reads 0.46 or `Average Discount` reads 0.07 | Format not set | Select the measure, **Measure tools → Format → Percentage**, 2 decimals |
| Error: "A single value for column 'LineTotal' in table 'Sales' cannot be determined" | A bare column reference in a measure (no aggregation) | Wrap the column: `SUM ( Sales[LineTotal] )`, or reference a measure |
| Error: "Cannot find table 'Sales'" or red squiggle under a name | Table was renamed differently when rejoining, or a typo | Check the exact table name in the Data pane; use IntelliSense |
| New measure landed in `Sales` or `Dates`, not `_Measures` | Wrong table selected when you clicked New measure | Select the measure; **Measure tools → Home table → `_Measures`** |
| `_Measures` has no calculator icon and sits among the other tables | `Column1` is still visible, or there are no measures yet | Hide `Column1`, create at least one measure, collapse and expand the Data pane |
| Checkpoint totals are off by a few dollars | Rejoined with `sales_all.csv` but a row filter remained in Power Query, or `Discount` loaded as text | In Table view confirm `Sales` has 169,502 rows and `Discount`, `LineTotal`, `LineCost` are Decimal number |

## Answer key

All formulas used in this lab, in order (also in `snippets/measures.dax`):

```dax
// Part B: totals
Total Revenue =
SUM ( Sales[LineTotal] )

Total Cost =
SUM ( Sales[LineCost] )

Gross Margin =
[Total Revenue] - [Total Cost]

Margin % =
DIVIDE ( [Gross Margin], [Total Revenue] )

// Part C: counts
Units Sold =
SUM ( Sales[Quantity] )

Order Count =
DISTINCTCOUNT ( Sales[OrderID] )

Line Count =
COUNTROWS ( Sales )

Customer Count =
DISTINCTCOUNT ( Sales[CustomerID] )

// Part D: ratios
Average Order Value =
DIVIDE ( [Total Revenue], [Order Count] )

Lines per Order =
DIVIDE ( [Line Count], [Order Count] )

Average Discount =
AVERAGE ( Sales[Discount] )

Revenue per Customer =
DIVIDE ( [Total Revenue], [Customer Count] )

// Part E: calculated column on the Sales table (Table tools -> New column)
Line Margin =
Sales[LineTotal] - Sales[LineCost]

// Stretch
Average Unit Price =
DIVIDE ( [Total Revenue], [Units Sold] )

Discount Amount =
SUMX (
    Sales,
    Sales[Quantity] * Sales[UnitPrice] * Sales[Discount]
)

Discount % =
DIVIDE ( [Discount Amount], [Total Revenue] + [Discount Amount] )
```

Formats: Currency 2 dp for Total Revenue, Total Cost, Gross Margin, Average Order Value, Revenue per Customer, Line Margin, Average Unit Price, Discount Amount. Percentage 2 dp for Margin %, Average Discount, Discount %. Whole number with thousands separator for Units Sold, Order Count, Line Count, Customer Count. Decimal number 2 dp for Lines per Order.

**Discussion step (Part E) model answers:**

- (a) Yes, both read $23,292,778.06. Summing per-row margins is the same as subtracting the two sums, because addition and subtraction distribute: Σ(revenue − cost) = Σrevenue − Σcost.
- (b) Memory and refresh time: the column stores 169,502 values that are recomputed at every refresh and grow with the data. The measure stores only its formula and is computed on demand. The column also cannot be redefined in one place if the business definition of cost changes; the measure can.
- (c) No. Margin % is a ratio of totals. A per-row column `(LineTotal − LineCost) / LineTotal` gives a percentage per line, and summing or averaging those does not equal total margin ÷ total revenue (the matrix total row in Part F shows the same effect across years). Ratios must be measures that re-aggregate in each filter context.
- (d) The message is that a single value for column 'LineTotal' in table 'Sales' cannot be determined. In a measure there is no "current row" (no row context), so a bare column reference has no meaning; it must be aggregated.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | `_Measures` table with hidden `Column1`; calculator icon after the first measure |
| B | $50,613,219.96 · $27,320,441.90 · $23,292,778.06 · 46.02% |
| C | 210,224 · 108,695 · 169,502 · 22,726 |
| D | $465.64 · 1.56 · 7.29% · $2,227.11 |
| E | Sum of Line Margin = $23,292,778.06 = Gross Margin; `Bad Margin` errors |
| F1 | 2025 row: $11,815,659.61 · 46.09% · 25,485 orders; Total 46.02% |
| F2 | Water Sports $19,838,886.94 · 46.51%; Online slicer total $21,886,208.83 |
