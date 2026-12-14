# Lab 07: Lena's time calculations, Dana's selectors

**Course:** Power BI · Level 2 · Module 07
**Time:** 90 minutes (Parts A–E; stretch goals extra)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "Your Module 6 pack gives me prior year, YTD and rolling 12 for revenue. Marcus wants the same five views of units and Tomás wants them for returns. I don't want forty-five measures; I want one switch." Dana Whitfield, CEO, adds: "And on my page, let me choose the measure and the breakdown myself."
**You will build:** a calculation group `Time Calculations` (6 items with a dynamic format string), two field parameters (`Measure Selector`, `Dimension Selector`), a what-if parameter `Discount Scenario` driving `Projected Revenue`, a disconnected `Region Selector` table used through TREATAS, and three table-function queries in DAX query view plus a `Top 10 Products` calculated table.
**Start from:** `Meridian-L2-M06.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M07.pbix`

## Before you start

- Files needed: none to load if you have `Meridian-L2-M06.pbix`. All formulas are in `snippets/` for copying:
  `snippets/calculation-group.dax`, `snippets/field-parameters.dax`, `snippets/what-if.dax`, `snippets/treatas.dax`, `snippets/table-functions.dax`, `snippets/stretch.dax`, `snippets/expected_values.py`.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): calculation groups ("What a calculation group is", "Authoring in Power BI Desktop", "The Time Calculations group", "Format string expressions", "Pitfalls", "Building the group live"), field parameters ("Field parameters, step by step", "How a field parameter is stored"), what-if parameters ("What-if parameters"), disconnected tables and TREATAS ("Three calculated tables for Meridian", "Dimension tables from DAX", "TREATAS: a virtual relationship", "TREATAS in a measure", "Physical relationship or TREATAS?"), table functions in DAX query view ("Where a table expression can live", "The four you already know", "SUMMARIZE groups; ADDCOLUMNS adds", "SUMMARIZECOLUMNS: the query engine's workhorse", "The rest of the toolbox", "CALCULATETABLE and TOPN together", "Reading tables in DAX query view").
- Measures you will reuse from earlier modules: `Total Revenue`, `Gross Margin`, `Margin %`, `Units Sold`, `Order Count`, `Return Count`, and the Module 6 pack (`Revenue PY`, `Revenue YoY %`, `Revenue YTD`, `Revenue FYTD`, `Revenue Rolling 12M`).
- Your `Dates` table must be marked as a date table and run at least to 2026-10-31. The Module 6 file's `Dates` runs to 2026-12-31 (the Level 1 and starter table does too); two checkpoints below say what that changes, and Module 6's Checkpoint C4 explained the same effect for `Revenue Rolling 12M`.

### Rejoining if you don't have the previous file

1. **Home → Get data → Text/CSV**: load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv` from `shared-data/data/L1-core/` and `returns.csv` from `shared-data/data/L2-analyst/`. Rename queries `Products`, `Stores`, `Customers`, `Dates`, `Sales`, `Returns`.
2. **Model view**: relationships `Sales[ProductID]→Products[ProductID]`, `Sales[StoreID]→Stores[StoreID]`, `Sales[CustomerID]→Customers[CustomerID]`, `Sales[OrderDate]→Dates[Date]`, `Returns[ProductID]→Products[ProductID]`, `Returns[ReturnDate]→Dates[Date]`. Single direction.
3. Select `Dates` → **Table tools → Mark as date table** → `Date`. **File → Options and settings → Options → Current file → Data Load**: untick **Auto date/time**.
4. **Home → Enter data**, name `_Measures`, **Load**. Select `_Measures` and create:

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Return Count = COUNTROWS ( Returns )
Revenue PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
Revenue YoY % = DIVIDE ( [Total Revenue] - [Revenue PY], [Revenue PY] )
Revenue YTD = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date] ) )
Revenue FYTD = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date], "9/30" ) )
Revenue Rolling 12M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)
```

Format `Total Revenue`, `Total Cost`, `Gross Margin` and the time measures as Currency, 2 decimals; `Margin %` and `Revenue YoY %` as Percentage, 2 decimals; counts as Whole number. Check: a card with `Total Revenue` reads **$50,613,219.96** and `Return Count` reads **12,937**.

---

## Part A: The `Time Calculations` calculation group (≈30 min)

### A1. Create the group

1. Switch to **Model view** (left rail).
2. In the **Data** pane, open the **Model** tab (the Model explorer). You see headings such as *Calculation groups*, *Measures*, *Tables*. (If *Calculation groups* is missing, check **File → Options and settings → Options → Preview features** and enable the calculation groups authoring option, then restart Desktop.)
3. Right-click **Calculation groups → New calculation group**.
4. Desktop warns that it will set the model's **Discourage implicit measures** property to *Yes*. Click **Yes**. From now on, dragging a bare numeric column such as `Sales[LineTotal]` into a visual gives an error; use explicit measures.
5. A new table appears with one column and one default calculation item. In the **Properties** pane rename the table to `Time Calculations` and its column to `Time Calculation`.

> 📷 _Screenshot: Model explorer with "Time Calculations" under Calculation groups, expanded to show Calculation items._

### A2. Add the six items

6. Expand `Time Calculations` in the Model explorer. Select the default item, rename it `Current` in the Properties pane, and in the formula bar replace its expression with:

```dax
SELECTEDMEASURE ()
```

7. Right-click **Calculation items → New calculation item**. Name it `PY` and enter:

```dax
CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )
```

8. New calculation item `YoY %`:

```dax
VAR Cur  = SELECTEDMEASURE ()
VAR Prev = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )
RETURN
    DIVIDE ( Cur - Prev, Prev )
```

9. With `YoY %` selected, find **Dynamic format string** in the Properties pane (it may be labelled *Format string expression*). Turn it on and enter the expression (including the quotes):

```dax
"0.0%"
```

10. New calculation item `YTD`:

```dax
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date] ) )
```

11. New calculation item `Rolling 12M`:

```dax
CALCULATE (
    SELECTEDMEASURE (),
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)
```

12. New calculation item `FYTD` (Meridian's fiscal year ends 30 September):

```dax
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date], "9/30" ) )
```

13. Set the **Ordinal** of each item in the Properties pane: Current 0, PY 1, YoY % 2, YTD 3, Rolling 12M 4, FYTD 5.

### A3. Use the group in a matrix

14. **Report view**. Insert a new page named `Time Calculations`.
15. Add a **Matrix** visual. **Rows:** `Dates[Year]`. **Columns:** `'Time Calculations'[Time Calculation]`. **Values:** `Total Revenue`.
16. Read the 2025 row.

> 📷 _Screenshot: the matrix with Year rows and six Time Calculation columns; the YoY % column formatted as percentages while the others show currency._

> ✅ **Checkpoint A1:** 2025 row: Current **$11,815,659.61**, PY **$10,465,846.94**, YoY % **12.9%** (REFERENCE_NUMBERS: 12.90), YTD **$11,815,659.61** (at year level YTD is the full year), FYTD **$2,990,922.43** (Oct–Dec 2025 = Q4 2025, because at the 2025 row the last date in context is 31 Dec 2025 and the fiscal year restarted on 1 Oct). 2022 PY is blank (no 2021 data).
>
> If your `Dates` table ends on 2026-12-31 (the Module 6 file), the 2026 row shows YTD and Rolling 12M both equal to **$10,757,140.20**, because the last date in context is 31 Dec 2026 and both windows then cover all of 2026. That is correct behaviour, not a bug; step 17 shows the true rolling figure.

17. Add a slicer on `Dates[Date]` (slider, *Between*) to the page. Set it to **2025-01-01 → 2025-06-30**. The 2025 row's YTD column now reads **$4,921,695.53** and YoY % reads **9.3%** (YTD vs same period 2024 = $4,503,952.28 → 9.28 %). Then set the slicer to **2025-11-01 → 2026-10-31**: the 2026 row's Rolling 12M reads **$13,068,366.99**.
18. Clear the slicer (hover → eraser icon).

> ✅ **Checkpoint A2:** With the slicer at 2025-01-01 → 2025-06-30, 2025 YTD = **$4,921,695.53** and YoY % = **9.3%**. With the slicer at 2025-11-01 → 2026-10-31, 2026 Rolling 12M = **$13,068,366.99**. Method: SUM of LineTotal for OrderDate in the window.

### A4. Apply the group to other measures

19. Drag `Units Sold` into **Values** next to `Total Revenue`. Without writing any DAX, the matrix now shows PY, YoY %, YTD, Rolling 12M and FYTD for units too.
20. Read the 2025 row for Units Sold: Current **49,357**, PY **44,211**, YoY % **11.6%** (49,357 ÷ 44,211 − 1 = 11.64 %). Note the YoY % column is formatted as a percentage for both measures because the format string expression belongs to the item, while PY shows currency for revenue and a whole number for units because those items inherit the measure's format.
21. Replace `Units Sold` with `Margin %`. 2025 Current reads **46.09%**, PY **46.01%**, and YoY % reads **0.2%**: the *relative* change of a ratio (46.09 ÷ 46.01 − 1), not the 0.08-point difference Lena might expect. This is pitfall 4 from the lecture; if Lena wants points, that needs a separate "vs PY (pts)" item. Remove `Margin %` from the matrix when done.

> ✅ **Checkpoint A3:** Units Sold 2025 with the YoY % item = **11.6%** (REFERENCE_NUMBERS units 2025 = 49,357; 2024 = 44,211).

### A5. Which Module 6 measures can retire?

22. Build a second matrix next to the first: **Rows** `Dates[Year]`, **Values** `Revenue PY`, `Revenue YoY %`, `Revenue YTD`, `Revenue Rolling 12M`, `Revenue FYTD`. Every cell matches the calculation group matrix.
23. **Do not delete the Module 6 measures.** Discuss with your neighbour (or note in a text box on the page) why you might keep them:
    - A KPI card or a conditional-formatting rule needs a single value such as `Revenue YoY %`; a calculation group item has to be selected through a slicer or an axis.
    - A measure can be referenced inside other DAX directly; referencing an item means `CALCULATE ( [Total Revenue], 'Time Calculations'[Time Calculation] = "YoY %" )`, which hides logic in a string.
    - Existing reports and Module 8–12 labs use the measures by name.
    - The group wins when the *same* variant must exist for many measures. Lena's five variants × nine measures = 45 potential measures replaced by 6 items.

---

## Part B: Field parameters (≈15 min)

24. Insert a new page named `Dana`.
25. **Modeling → New parameter → Fields.**
26. In the dialog: **Name** `Measure Selector`. In the **Fields** list, expand `_Measures` and tick `Total Revenue`, `Gross Margin`, `Units Sold`, `Order Count`, `Return Count` (in that order; drag in the right-hand list to reorder if needed). Leave **Add slicer to this page** ticked. Click **Create**.
27. A slicer appears and a new table `Measure Selector` is in the Data pane. Select it and read its DAX in the formula bar; it looks like the first block in `snippets/field-parameters.dax` (three values per row, built with `NAMEOF`).
28. **Modeling → New parameter → Fields** again. **Name** `Dimension Selector`. Tick `Products[Category]`, `Stores[Region]`, `Products[Brand]`, `Customers[Segment]`. **Create**.
29. Add a **Clustered bar chart**. **Y-axis:** drag the `Dimension Selector` field (the column with the parameter icon). **X-axis:** drag the `Measure Selector` field.
30. In the `Measure Selector` slicer select *Total Revenue*; in the `Dimension Selector` slicer select *Region*. The chart shows Online **$21,886,208.83** at the top, then West **$9,223,765.26**.
31. Select *Return Count* and *Category*: Footwear **3,836** leads, then Apparel **3,785**.
32. Add groups: select the `Measure Selector` table and extend its DAX so every row has a fourth value, `"Sales"` for the first four and `"Returns"` for Return Count (second block in `snippets/field-parameters.dax`). Press Enter. A new column appears; rename it `Group` (right-click → Rename). In the slicer's **Field** well put `Group` above `Measure Selector`; the slicer now shows two expandable headings.

> 📷 _Screenshot: the bar chart with both slicers; Dimension Selector on Category, Measure Selector on Return Count, Footwear on top._

> ✅ **Checkpoint B:** Measure Selector = Total Revenue, Dimension Selector = Region → Online bar **$21,886,208.83**. Measure Selector = Return Count, Dimension Selector = Category → Footwear **3,836**, Apparel **3,785** (REFERENCE_NUMBERS, Returns by category).

---

## Part C: What-if parameter `Discount Scenario` (≈15 min)

33. Stay on the `Dana` page (or add a page `Scenario`). **Modeling → New parameter → Numeric range.**
34. **Name** `Discount Scenario`; **Data type** Decimal number; **Minimum** `0`; **Maximum** `0.3`; **Increment** `0.01`; **Default** `0.1`. Leave **Add slicer to this page** ticked. **Create**.
35. Select the `Discount Scenario` table in the Data pane and read the two generated objects (first two blocks in `snippets/what-if.dax`):

```dax
Discount Scenario = GENERATESERIES ( 0, 0.3, 0.01 )
```

```dax
Discount Scenario Value = SELECTEDVALUE ( 'Discount Scenario'[Discount Scenario], 0.1 )
```

36. Select the column `'Discount Scenario'[Discount Scenario]` → **Column tools → Format → Percentage**, 0 decimals. The slider now reads 0 % to 30 %.
37. Select `_Measures` and create:

```dax
Projected Revenue =
SUMX (
    Sales,
    Sales[Quantity] * Sales[UnitPrice] * ( 1 - [Discount Scenario Value] )
)
```

```dax
Revenue Delta vs Actual = [Projected Revenue] - [Total Revenue]
```

Format both as Currency, 2 decimals.

38. Add two cards: `Projected Revenue` and `Revenue Delta vs Actual`. Move the slider to **10 %**.
39. Verify the number independently. Open a terminal in the repo and run `python3 powerbi/level-2/module-07-table-functions-patterns/snippets/expected_values.py`, or type:

```python
import pandas as pd
s = pd.read_csv("shared-data/data/L1-core/sales_all.csv")
gross = (s.Quantity * s.UnitPrice).sum()        # 54,595,408.07
print(round(gross * 0.9, 2), round(gross * 0.9 - s.LineTotal.sum(), 2))
```

> ✅ **Checkpoint C:** Slider at 10 %: `Projected Revenue` = **$49,135,867.26**; `Revenue Delta vs Actual` = **−$1,477,352.70**. Method: SUM(Quantity × UnitPrice) over all 169,502 lines = $54,595,408.07 (gross, undiscounted), × 0.9; actual revenue (SUM of LineTotal) = $50,613,219.96. The projection is *below* actual because the real average line discount is 7.29 %, less than 10 %. At 0 % the projection equals the gross **$54,595,408.07**; at 30 % it is **$38,216,785.65**.

---

## Part D: TREATAS with a disconnected `Region Selector` (≈10 min)

40. **Modeling → New table**:

```dax
Region Selector = VALUES ( Stores[Region] )
```

41. **Model view**: confirm `Region Selector` has **no** relationship line. If Desktop auto-created a relationship to `Stores`, right-click the line → **Delete**. The table must stay disconnected.
42. Select `_Measures` and create:

```dax
Revenue for Selected Regions =
CALCULATE (
    [Total Revenue],
    TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] )
)
```

43. Insert a page `Regions`. Add a **slicer** on `'Region Selector'[Region]` (list style). Add two cards: `Total Revenue` and `Revenue for Selected Regions`.
44. Select **West** and **East** (Ctrl+click) in the slicer. `Total Revenue` does not move (the table is disconnected); `Revenue for Selected Regions` reads **$17,944,619.84**.
45. For comparison add a second slicer on `Stores[Region]` and a third card with `Total Revenue`. Select West and East in it: the card reads the same **$17,944,619.84**, but every other visual on the page using `Stores` or `Sales` also changes. That is the difference: a physical relationship filters everything; TREATAS filters only the measures that use it.

> ✅ **Checkpoint D:** West + East selected in `Region Selector` → `Revenue for Selected Regions` = **$17,944,619.84** ($9,223,765.26 + $8,720,854.58, REFERENCE_NUMBERS); `Total Revenue` still **$50,613,219.96**. With nothing selected both cards are equal.

---

## Part E: Table functions in DAX query view (≈15 min)

46. Click **DAX query view** in the left rail. Delete any sample text.
47. Type and run (**Run** or F5) the Category × Year grid:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Products[Category],
    Dates[Year],
    "Revenue", [Total Revenue]
)
ORDER BY Products[Category], Dates[Year]
```

The grid has 35 rows. Find Water Sports 2025: **4,634,831.55**; Accessories 2022: **461,713.59**.

48. Replace the query with the share table:

```dax
EVALUATE
ADDCOLUMNS (
    VALUES ( Products[Category] ),
    "Rev", [Total Revenue],
    "Share", DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Products ) ) )
)
ORDER BY [Rev] DESC
```

Seven rows; Water Sports Rev **19,838,886.94**, Share **0.3920** (39.20 %).

49. Replace with the top-ten query and run it:

```dax
EVALUATE
TOPN (
    10,
    ADDCOLUMNS ( VALUES ( Products[ProductName] ), "Rev", [Total Revenue] ),
    [Rev], DESC
)
ORDER BY [Rev] DESC
```

First row Expedition Paddle 330, **803,626.14**; tenth row Storm Kayak 710, **615,770.19**.

50. Make it a calculated table: **Report view → Modeling → New table** and enter:

```dax
Top 10 Products =
TOPN (
    10,
    ADDCOLUMNS ( VALUES ( Products[ProductName] ), "Rev", [Total Revenue] ),
    [Rev], DESC
)
```

51. Add a **Table** visual with `'Top 10 Products'[ProductName]` and `'Top 10 Products'[Rev]`, sorted by Rev descending. Note that a slicer on `Dates[Year]` does *not* change it: calculated tables are computed at refresh, outside any filter context. (Module 04's measure `Top 10 Products Revenue`, $6,881,731.20, is the same ten products summed and *does* respond to slicers; the capstone asks you to remove this teaching table from the model, so you may delete it after the checkpoint.)

> ✅ **Checkpoint E:** SUMMARIZECOLUMNS grid: 35 rows, Water Sports 2025 = **4,634,831.55**. Share query: Water Sports **39.20 %**. `Top 10 Products`: 10 rows, Expedition Paddle 330 **$803,626.14** first, Storm Kayak 710 **$615,770.19** tenth (REFERENCE_NUMBERS, Top 10 products).

---

## Wrap-up

- **File → Save as** `Meridian-L2-M07.pbix`.
- What you built: a six-item `Time Calculations` calculation group with a dynamic format string that replaces per-measure time-intelligence variants; `Measure Selector` and `Dimension Selector` field parameters driving one chart; a `Discount Scenario` what-if parameter with `Projected Revenue` and `Revenue Delta vs Actual`; a disconnected `Region Selector` applied through TREATAS; a `Top 10 Products` calculated table and two verified queries.
- What's next: Module 8 opens `Meridian-L2-M07.pbix` and adds visual calculations and advanced visuals to Marcus's analytics page; the calculation group and field parameters stay in use through the Level 2 capstone.

## Stretch goals

1. **A second calculation group and precedence.** Create a calculation group `Currency` with column `Unit` and two items: `USD` = `SELECTEDMEASURE ()` (ordinal 0) and `K` = `SELECTEDMEASURE () / 1000` (ordinal 1) with dynamic format string `"#,0.0 \K"`. Put a slicer on `'Currency'[Unit]` next to the Part A matrix and select `K`. Set `Currency` **Precedence** to 20 and `Time Calculations` to 10, then swap them and compare.
   *Answer:* with Currency at the higher precedence (applied first, as the inner transformation), 2025 Current reads **11,815.7 K** and YoY % still reads **12.9%**, because the ratio of two scaled values is unchanged. With Time Calculations at the higher precedence, YoY % is computed first and *then* divided by 1000, so the cell reads **0.0%** (0.0129 %). Whichever direction your build shows, the rule to remember is: scaling and currency conversion must be applied *inside* ratio calculations, so give that group the precedence that makes it run first. Formulas in `snippets/stretch.dax`.
2. **GROUPBY with CURRENTGROUP.** In DAX query view, run:

   ```dax
   EVALUATE
   GROUPBY (
       ADDCOLUMNS ( Sales, "Cat", RELATED ( Products[Category] ) ),
       [Cat],
       "Rev", SUMX ( CURRENTGROUP (), Sales[LineTotal] )
   )
   ORDER BY [Rev] DESC
   ```

   *Answer:* seven rows matching the Part E share query: Water Sports **19,838,886.94**, Camping **7,476,682.82**, …, Accessories **2,805,470.07**. GROUPBY is the right tool when the table you group only exists inside your expression (here, Sales with a category column added); SUMX over CURRENTGROUP () aggregates each group's rows.
3. **Top 3 products per category with GENERATE.** Run:

   ```dax
   EVALUATE
   GENERATE (
       VALUES ( Products[Category] ),
       TOPN ( 3,
           ADDCOLUMNS ( VALUES ( Products[ProductName] ), "Rev", [Total Revenue] ),
           [Rev], DESC )
   )
   ORDER BY Products[Category], [Rev] DESC
   ```

   *Answer:* 21 rows (7 categories × 3). For Water Sports the three are Expedition Paddle 330 (**803,626.14**), Thermal Dry Bag 270 (**760,446.93**) and Storm Paddle 160 (**751,826.08**), the top three overall. The second argument is evaluated once per category row of the first, which is what makes GENERATE a correlated join.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "Calculation groups" is not in the Model explorer | Older Desktop release, or the preview option is off | Update Desktop; check **Options → Preview features**; restart |
| A visual shows an error after Part A: implicit measure not allowed | Creating the group set *Discourage implicit measures* | Replace *Sum of LineTotal* (or any bare column) with the explicit measure |
| YoY % shows as currency, e.g. $0.13 | Format string expression not set on the item, or set without quotes | Select the `YoY %` item; dynamic format string = `"0.0%"` including the quotes |
| Matrix shows items in the wrong order | Ordinals not set | Set Ordinal 0–5 in the Properties pane for each item |
| `Revenue for Selected Regions` always equals `Total Revenue` | `Region Selector` got an auto-created relationship, or the slicer is on `Stores[Region]` | Delete the relationship in Model view; point the slicer at `'Region Selector'[Region]` |
| `Projected Revenue` does not move with the slider | Slider is a list slicer with multiple values, or the Value measure default is used | Slicer style *Single value*; check `Discount Scenario Value` returns the selection |
| SUMMARIZECOLUMNS error: "can't be used in this context" | Pasted inside a measure | Use it only in DAX query view or a calculated table |

## Answer key

All formulas used in this lab, in order:

```dax
-- Part A: calculation group "Time Calculations", column "Time Calculation"
-- Item Current (ordinal 0)
SELECTEDMEASURE ()

-- Item PY (ordinal 1)
CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )

-- Item YoY % (ordinal 2); dynamic format string:  "0.0%"
VAR Cur  = SELECTEDMEASURE ()
VAR Prev = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )
RETURN
    DIVIDE ( Cur - Prev, Prev )

-- Item YTD (ordinal 3)
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date] ) )

-- Item Rolling 12M (ordinal 4)
CALCULATE (
    SELECTEDMEASURE (),
    DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
)

-- Item FYTD (ordinal 5)
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date], "9/30" ) )

-- Part B: generated by Modeling → New parameter → Fields, then extended with a Group column
Measure Selector = {
    ( "Total Revenue", NAMEOF ( '_Measures'[Total Revenue] ), 0, "Sales" ),
    ( "Gross Margin",  NAMEOF ( '_Measures'[Gross Margin] ),  1, "Sales" ),
    ( "Units Sold",    NAMEOF ( '_Measures'[Units Sold] ),    2, "Sales" ),
    ( "Order Count",   NAMEOF ( '_Measures'[Order Count] ),   3, "Sales" ),
    ( "Return Count",  NAMEOF ( '_Measures'[Return Count] ),  4, "Returns" )
}

Dimension Selector = {
    ( "Category", NAMEOF ( 'Products'[Category] ), 0 ),
    ( "Region",   NAMEOF ( 'Stores'[Region] ),     1 ),
    ( "Brand",    NAMEOF ( 'Products'[Brand] ),    2 ),
    ( "Segment",  NAMEOF ( 'Customers'[Segment] ), 3 )
}

-- Part C
Discount Scenario = GENERATESERIES ( 0, 0.3, 0.01 )

Discount Scenario Value = SELECTEDVALUE ( 'Discount Scenario'[Discount Scenario], 0.1 )

Projected Revenue =
SUMX (
    Sales,
    Sales[Quantity] * Sales[UnitPrice] * ( 1 - [Discount Scenario Value] )
)

Revenue Delta vs Actual = [Projected Revenue] - [Total Revenue]

-- Part D
Region Selector = VALUES ( Stores[Region] )

Revenue for Selected Regions =
CALCULATE (
    [Total Revenue],
    TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] )
)

-- Part E (DAX query view)
EVALUATE
SUMMARIZECOLUMNS ( Products[Category], Dates[Year], "Revenue", [Total Revenue] )
ORDER BY Products[Category], Dates[Year]

EVALUATE
ADDCOLUMNS (
    VALUES ( Products[Category] ),
    "Rev", [Total Revenue],
    "Share", DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Products ) ) )
)
ORDER BY [Rev] DESC

-- Part E (calculated table)
Top 10 Products =
TOPN (
    10,
    ADDCOLUMNS ( VALUES ( Products[ProductName] ), "Rev", [Total Revenue] ),
    [Rev], DESC
)
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | 2025: Current $11,815,659.61 · PY $10,465,846.94 · YoY % 12.9% · FYTD $2,990,922.43; 2022 PY blank |
| A2 | Slicer 2025-01-01→06-30: 2025 YTD $4,921,695.53, YoY % 9.3%; slicer 2025-11-01→2026-10-31: 2026 Rolling 12M $13,068,366.99 |
| A3 | Units Sold 2025 YoY % = 11.6% (49,357 vs 44,211) |
| B | Revenue × Region: Online $21,886,208.83; Return Count × Category: Footwear 3,836, Apparel 3,785 |
| C | 10 %: Projected Revenue $49,135,867.26; Delta −$1,477,352.70 (gross $54,595,408.07 × 0.9 − $50,613,219.96) |
| D | West + East: $17,944,619.84; Total Revenue unchanged at $50,613,219.96 |
| E | 35 rows; Water Sports 2025 4,634,831.55; share 39.20 %; Top 10 first $803,626.14, tenth $615,770.19 |
| Stretch 1 | 2025 Current 11,815.7 K; YoY % 12.9% when Currency has the higher precedence |
| Stretch 2 | Water Sports 19,838,886.94 … Accessories 2,805,470.07 |
