# Lab 04: Lena's and Tomás's advanced patterns pack

**Course:** Power BI · Level 3 · Module 04
**Time:** 90 minutes (Parts A–G; the stretch goals are extra)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "Report 2025 revenue in euros using the daily rates, and tell me how far off the average-rate shortcut is." Tomás Reyes, Merchandising Director, asks: "Give me ABC classes for the catalogue, revenue by price band, and what people buy together with our best kayak." Priya Natarajan adds a cohort retention matrix and a daily count of open online orders; Marcus Oyelaran wants revenue rolled up his management chain.
**You will build:** a cohort retention matrix (Part A), static and dynamic ABC classification (Part B), dynamic price-band segmentation (Part C), a basket-affinity measure (Part D), currency conversion with a selector and a daily-vs-average comparison (Part E), the Employees ragged hierarchy with `Revenue by Manager` (Part F) and an events-in-progress measure for open WEB orders (Part G).
**Start from:** `Meridian-L3-M03.pbip` (the Module 1 model with incremental refresh on `Sales`, `fnGetPages` and `StoreEvents` from Module 3; or see *Rejoining* below)
**Save as:** `Meridian-L3-M04.pbip`

## Before you start

- Files needed: `shared-data/data/L3-enterprise/exchange_rates.csv` (Part E). If your `Stores` table has no `ManagerEmployeeID` column, also `shared-data/data/L2-analyst/stores_with_managers.csv` (Part F).
- All formulas are in `snippets/patterns.dax`, in lab order. `snippets/expected_values.py` recomputes every checkpoint number with pandas; run it from the repo root with `python3 powerbi/level-3/module-04-advanced-dax-patterns/snippets/expected_values.py` if you want to see the method.
- Concepts from the lecture this lab exercises, in order: cohort retention ("Pattern: cohort retention matrix", "Cohort retention: column and measures", "The 2024-01 cohort, verified with Python"), ABC static vs dynamic and the running total without a date ("Pattern: ABC (Pareto) classification" through "Pattern: running total without a date"), dynamic segmentation ("Pattern: dynamic segmentation", "Dynamic segmentation: Revenue by Band"), basket analysis ("Pattern: basket analysis (products bought together)", "Basket analysis: Products Also Bought", "Demo: Tomás's companion products"), currency conversion ("Pattern: currency conversion, two ways to reach the rate", "Currency conversion: Revenue (Selected Currency)", "Average rate vs daily rate: 2025 revenue"), parent-child hierarchies ("Pattern: parent-child hierarchies, the PATH family", "Flattening Employees: Level columns", "Revenue by Manager: PATHCONTAINS + ISINSCOPE"), events in progress ("Pattern: events in progress (open orders)"), new/returning/lost customers ("Pattern: new, returning and lost customers", "New, returning and lost: the measures"; stretch).
- Measures reused from earlier modules: `Total Revenue`, `Order Count`, and Lena's time-intelligence pack (`Revenue PY`, `Revenue Rolling 12M`, `Revenue FYTD`).
- Your `Dates` table must be marked as a date table. Several measures rely on that (DATESBETWEEN, SAMEPERIODLASTYEAR).
- **How the expected values were computed.** Every number in a checkpoint comes from pandas over the CSVs in `shared-data/data/`, using the same definitions as the DAX: revenue = SUM(LineTotal); a customer's cohort = calendar month of their MIN(OrderDate); "months since" = whole calendar months between order month and cohort month; ABC = products sorted by revenue descending, cumulative share ≤ 0.70 → A, ≤ 0.90 → B, else C; price bands on `Sales[UnitPrice]`, lower bound inclusive, upper bound exclusive; basket companions = distinct OrderIDs containing both products; daily conversion = Σ over days of (day's revenue × that day's rate), average-rate = year revenue × mean of that year's daily rates; `Revenue by Manager` = sum of revenue of stores whose manager's path contains the employee; open orders on day d = order lines with OrderDate ≤ d and ShipDate > d.

### Rejoining if you don't have the previous file

1. **Home → Get data → Text/CSV**: load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv` from `shared-data/data/L1-core/`, `employees.csv` and `stores_with_managers.csv` from `shared-data/data/L2-analyst/`. Rename the queries `Products`, `Stores`, `Customers`, `Dates`, `Sales`, `Employees`, `StoresWithManagers`. (Use `stores_with_managers.csv` *as* your `Stores` table instead if you prefer; it is `stores.csv` plus `ManagerEmployeeID`.)
2. **Model view**: `Sales[ProductID]→Products[ProductID]`, `Sales[StoreID]→Stores[StoreID]`, `Sales[CustomerID]→Customers[CustomerID]`, `Sales[OrderDate]→Dates[Date]`, all many-to-one, single direction. Do not relate `Employees` to anything for this lab.
3. Select `Dates` → **Table tools → Mark as date table** → `Date`. **File → Options and settings → Options → Current file → Data Load**: untick **Auto date/time**.
4. **Home → Enter data**, name the table `_Measures`, **Load**. Select it and create:

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Revenue PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
Revenue Rolling 12M =
CALCULATE ( [Total Revenue], DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH ) )
Revenue FYTD = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date], "9/30" ) )
```

5. Select `Employees` → **Table tools → New column**: `Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )`.
6. Check: a card with `Total Revenue` reads **$50,613,219.96**. **File → Save as**, choose *Power BI project files (*.pbip)*, name it `Meridian-L3-M03.pbip`.

---

## Part A: Cohort retention matrix (≈15 min)

### A1. The cohort column

1. In **Report view**, open the **Data** pane and select the `Customers` table.
2. **Table tools → New column**. Enter:

```dax
Cohort Month =
VAR FirstOrder = CALCULATE ( MIN ( Sales[OrderDate] ) )
RETURN
    IF (
        NOT ISBLANK ( FirstOrder ),
        DATE ( YEAR ( FirstOrder ), MONTH ( FirstOrder ), 1 )
    )
```

3. With the new column selected, **Column tools → Format** → choose a custom format `mmm yyyy` (type it into the Format box) so the column displays as *Jan 2024*. Leave the data type as Date.
4. In the Data pane, note that the 1,274 customers who never ordered have a blank `Cohort Month`. That is intended; the `IF` prevents them from forming a ghost "Dec 1899" cohort.

### A2. The Months Since table

5. **Modeling → New table**:

```dax
Months Since =
SELECTCOLUMNS ( GENERATESERIES ( 0, 24, 1 ), "Months Since", [Value] )
```

6. In **Model view**, confirm that `Months Since` has no relationship to any table. It must stay disconnected.

### A3. The measures

7. Select `_Measures` → **Table tools → New measure**, three times:

```dax
Cohort Size =
CALCULATE ( COUNTROWS ( Customers ), REMOVEFILTERS ( 'Months Since' ) )
```

```dax
Retained Customers =
VAR CohortStart = SELECTEDVALUE ( Customers[Cohort Month] )
VAR Offset = SELECTEDVALUE ( 'Months Since'[Months Since] )
VAR PeriodStart = EDATE ( CohortStart, Offset )
RETURN
    CALCULATE (
        DISTINCTCOUNT ( Sales[CustomerID] ),
        DATESBETWEEN ( Dates[Date], PeriodStart, EOMONTH ( PeriodStart, 0 ) )
    )
```

```dax
Retention % =
DIVIDE ( [Retained Customers], [Cohort Size] )
```

8. Format `Retention %` as Percentage, 2 decimals.

### A4. The matrix

9. Add a new report page named **Cohorts**. Insert a **Matrix**. Rows: `Customers[Cohort Month]`. Columns: `'Months Since'[Months Since]`. Values: `Retention %`.
10. The row header shows the date column; because `Cohort Month` is a date, the matrix may build a date hierarchy. If it does, click the field in the Rows well and choose the plain **Cohort Month** value rather than the hierarchy.
11. In the Filters pane, add `Customers[Cohort Month]` → **Advanced filtering → is not blank** so the never-ordered customers' blank row disappears.
12. Temporarily add `Retained Customers` to Values and read the row for **Jan 2024**.

> 📷 _Screenshot: matrix with cohort months on rows, 0–24 on columns, the Jan 2024 row showing 164 in column 0._

> ✅ **Checkpoint A:** For the **Jan 2024** cohort: column 0 = **164** (equals `Cohort Size`); month 1 = **9** (**5.49 %**); month 3 = **15** (**9.15 %**); month 6 = **17** (**10.37 %**); month 12 = **7** (**4.27 %**). Method: pandas, distinct CustomerID per (cohort month, whole months since cohort). There are 58 cohort rows; the largest cohort is Jul 2022 with 1,194 customers. If column 0 is not equal to Cohort Size, the EOMONTH argument is wrong (it must be `PeriodStart`, not `CohortStart`).

13. Remove `Retained Customers` from Values again, and apply **Conditional formatting → Background color** on `Retention %` (Format visual → Cell elements) to get the heat-map look. Add a text box: "Retention is the share of a cohort's customers who bought in month N after their first purchase."

## Part B: ABC classification, static and dynamic (≈20 min)

### B1. The static column

1. Select `Products` → **Table tools → New column**:

```dax
ABC Class =
VAR ProductRevenue = CALCULATE ( SUM ( Sales[LineTotal] ) )
VAR RevenueByProduct =
    GROUPBY (
        Sales,
        Sales[ProductID],
        "@Rev", SUMX ( CURRENTGROUP (), Sales[LineTotal] )
    )
VAR AllRevenue = SUMX ( RevenueByProduct, [@Rev] )
VAR Cumulated =
    SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ProductRevenue ), [@Rev] )
VAR Share = DIVIDE ( Cumulated, AllRevenue )
RETURN
    SWITCH ( TRUE (), Share <= 0.70, "A", Share <= 0.90, "B", "C" )
```

2. Why GROUPBY and not a measure inside an iterator: in a calculated column you are already in a row context on `Products`; iterating `Products` again and calling a measure would stack two row contexts on the same table, and context transition would intersect them. `GROUPBY` with `CURRENTGROUP` has no context transition, so the revenue-per-product table is built exactly once and cannot be affected by the outer row.
3. New page **ABC**. Insert a **Table** visual: `Products[ABC Class]`, `Products[ProductID]` (set to **Count**), `Total Revenue`. Sort by `ABC Class`.

> ✅ **Checkpoint B1:** **A = 130** products ($35,418,868.13), **B = 96** ($10,066,782.20), **C = 117** ($5,127,569.63). These match the ABC section of `REFERENCE_NUMBERS.md`. The 130th product by revenue (Classic Base Layer 510) closes class A at a cumulative 69.98 %; the 226th (Granite Winter Boot 720) closes B at 89.87 %. Method: products sorted by revenue descending; cumulative share thresholds 0.70 / 0.90.

4. Add a slicer on `Products[ABC Class]` to the page. Add a slicer on `Dates[Year]` and select **2025**. Note that the counts per class do **not** change: the column is static, computed over all data at refresh.

### B2. The what-if threshold

5. **Modeling → New parameter → Numeric range**. Name `ABC A Threshold`, Data type **Decimal number**, Minimum `0.5`, Maximum `0.9`, Increment `0.05`, Default `0.7`. Keep **Add slicer to this page** ticked. **Create**.
6. Desktop creates a table `ABC A Threshold` with a column of the same name and a measure `ABC A Threshold Value`. Open the measure and confirm it reads `SELECTEDVALUE ( 'ABC A Threshold'[ABC A Threshold], 0.7 )`.

### B3. The dynamic measure

7. Select `_Measures` → **New measure**:

```dax
ABC Class (Dynamic) =
VAR CutA = [ABC A Threshold Value]
VAR CutB = 0.90
VAR ThisRevenue = [Total Revenue]
VAR RevenueByProduct =
    CALCULATETABLE (
        ADDCOLUMNS ( VALUES ( Products[ProductID] ), "@Rev", [Total Revenue] ),
        ALLSELECTED ( Products )
    )
VAR AllRevenue = SUMX ( RevenueByProduct, [@Rev] )
VAR Cumulated =
    SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ThisRevenue ), [@Rev] )
VAR Share = DIVIDE ( Cumulated, AllRevenue )
RETURN
    IF (
        HASONEVALUE ( Products[ProductID] ),
        SWITCH ( TRUE (), Share <= CutA, "A", Share <= CutB, "B", "C" )
    )
```

```dax
A Products (Dynamic) =
COUNTROWS ( FILTER ( VALUES ( Products[ProductID] ), [ABC Class (Dynamic)] = "A" ) )
```

8. Insert a second **Table**: `Products[ProductName]`, `Products[ABC Class]`, `ABC Class (Dynamic)`, `Total Revenue`, sorted by `Total Revenue` descending. Insert a **Card** with `A Products (Dynamic)`.
9. Clear all slicers. The card reads **130** and the two class columns agree for every product.
10. Move the `ABC A Threshold` slider to **0.60**: the card reads **96**. At **0.80** it reads **171**. Put it back to 0.70.
11. Select **2025** in the Year slicer: the dynamic classes are now computed on 2025 revenue only; the static column does not move.

> ✅ **Checkpoint B2:** With the threshold at 0.70 and no other filters, `A Products (Dynamic)` = **130**. At 0.60 → **96**; at 0.80 → **171**. With a slicer on `Products[Category]` = Water Sports (threshold 0.70) the dynamic split of the 49 Water Sports products is **A 24, B 12, C 13**. With Year = 2025 and no category filter: **A 130, B 97, C 116**. Method: same cumulative-share rule applied to the filtered revenue.

### B4. The running total without a date

12. Three more measures on `_Measures`:

```dax
Product Rank =
RANKX ( ALLSELECTED ( Products[ProductID] ), [Total Revenue] )
```

```dax
Total Revenue All =
CALCULATE ( [Total Revenue], ALLSELECTED ( Products ) )
```

```dax
Cumulative Revenue by Rank =
VAR ThisRevenue = [Total Revenue]
VAR RevenueByProduct =
    CALCULATETABLE (
        ADDCOLUMNS ( VALUES ( Products[ProductID] ), "@Rev", [Total Revenue] ),
        ALLSELECTED ( Products )
    )
RETURN
    SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ThisRevenue ), [@Rev] )
```

```dax
Cumulative Share =
DIVIDE ( [Cumulative Revenue by Rank], [Total Revenue All] )
```

13. Add `Product Rank` and `Cumulative Share` to the product table from step 8. Format `Cumulative Share` as Percentage, 2 decimals.
14. Insert a **Line chart**: X-axis `Products[ProductName]` (sorted by `Product Rank` ascending via the visual's **... → Sort axis**), Y-axis `Cumulative Share`. You get the Pareto curve.

> ✅ **Checkpoint B3:** Rank 1 is Expedition Paddle 330 ($803,626.14). The first **10** products accumulate **$6,881,731.20** = **13.60 %**. At rank **130** the cumulative share is **69.98 %**, at rank **226** it is **89.87 %**, which is exactly where classes A and B end.

## Part C: Dynamic price-band segmentation (≈10 min)

1. **Modeling → New table**:

```dax
Price Bands =
DATATABLE (
    "Band", STRING, "Min", DOUBLE, "Max", DOUBLE, "Sort", INTEGER,
    {
        { "Under $50", 0, 50, 1 },
        { "$50–150", 50, 150, 2 },
        { "$150–500", 150, 500, 3 },
        { "$500+", 500, 1000000, 4 }
    }
)
```

2. Select `'Price Bands'[Band]` → **Column tools → Sort by column → Sort**. Confirm in **Model view** that the table is disconnected.
3. Two measures on `_Measures`:

```dax
Revenue by Band =
SUMX (
    'Price Bands',
    CALCULATE (
        [Total Revenue],
        FILTER (
            VALUES ( Sales[UnitPrice] ),
            Sales[UnitPrice] >= 'Price Bands'[Min]
                && Sales[UnitPrice] < 'Price Bands'[Max]
        )
    )
)
```

```dax
Lines by Band =
SUMX (
    'Price Bands',
    CALCULATE (
        COUNTROWS ( Sales ),
        FILTER (
            VALUES ( Sales[UnitPrice] ),
            Sales[UnitPrice] >= 'Price Bands'[Min]
                && Sales[UnitPrice] < 'Price Bands'[Max]
        )
    )
)
```

4. New page **Price bands**. Insert a **Table**: `'Price Bands'[Band]`, `Lines by Band`, `Revenue by Band`. Turn on the **Total** row.
5. Add a slicer on `Dates[Year]`.

> 📷 _Screenshot: four-row table with a total of 169,502 lines and $50,613,219.96._

> ✅ **Checkpoint C:** All years: Under $50 = **19,217** lines / **$813,938.62**; $50–150 = **52,156** / **$6,241,532.23**; $150–500 = **80,341** / **$24,760,986.62**; $500+ = **17,788** / **$18,796,762.49**. Totals **169,502** and **$50,613,219.96**, proving the bands are complete and disjoint. With Year = 2025: $196,350.21 / $1,481,743.62 / $5,713,516.64 / $4,424,049.14 (total $11,815,659.61). Method: band test on `Sales[UnitPrice]` with lower bound inclusive, upper exclusive. `Sales[UnitPrice]` has only 126 distinct values, which is why this iterator is instant.

## Part D: Basket affinity (≈15 min)

1. **Modeling → New table**:

```dax
Products Filter =
SELECTCOLUMNS (
    Products,
    "ProductID", Products[ProductID],
    "ProductName", Products[ProductName],
    "Category", Products[Category],
    "Subcategory", Products[Subcategory]
)
```

2. **Model view**: if Desktop auto-created a relationship from `Products Filter` to anything, delete it. The table must be disconnected; it exists only to carry the slicer selection.
3. Two measures on `_Measures`:

```dax
Orders with Selected Product =
VAR Chosen = SELECTEDVALUE ( 'Products Filter'[ProductID] )
RETURN
    CALCULATE (
        DISTINCTCOUNT ( Sales[OrderID] ),
        REMOVEFILTERS ( Products ),
        Sales[ProductID] = Chosen
    )
```

```dax
Products Also Bought =
VAR Chosen = SELECTEDVALUE ( 'Products Filter'[ProductID] )
VAR OrdersWithChosen =
    CALCULATETABLE (
        VALUES ( Sales[OrderID] ),
        REMOVEFILTERS ( Products ),
        Sales[ProductID] = Chosen
    )
RETURN
    IF (
        NOT ISBLANK ( Chosen )
            && SELECTEDVALUE ( Products[ProductID] ) <> Chosen,
        CALCULATE (
            DISTINCTCOUNT ( Sales[OrderID] ),
            TREATAS ( OrdersWithChosen, Sales[OrderID] )
        )
    )
```

4. New page **Basket**. Insert a **Slicer** on `'Products Filter'[Category]` and a second slicer on `'Products Filter'[ProductName]` (the first narrows the second). Set both to single select (**Format → Slicer settings → Selection → Single select**).
5. Insert a **Card** with `Orders with Selected Product`.
6. Insert a **Table**: `Products[ProductName]`, `Products[Category]`, `Products Also Bought`. Sort by `Products Also Bought` descending.
7. In the slicers choose **Water Sports → Expedition Kayak 960**, Meridian's top kayak by revenue ($662,568.73).
8. In the Filters pane, on the table visual, set `Products[ProductName]` → **Top N → Top 5 by `Products Also Bought`**. Top N keeps ties, so you may see more than five rows; that is correct.
9. Open **View → Performance analyzer → Start recording → Refresh visuals** and note the DAX query time of the table (tens of milliseconds on this model). Stop recording.

> 📷 _Screenshot: slicer set to Expedition Kayak 960, card showing 433, table led by Ultralight Paddle 510 with 6._

> ✅ **Checkpoint D:** `Orders with Selected Product` = **433**. Companions: **Ultralight Paddle 510 = 6** orders, then **Alpine PFD 270, Classic Dry Bag 600, Classic Sandal 440 and Summit Winter Boot 760 tied at 5**. The selected kayak itself shows blank. In total 244 distinct products appear in a basket with it. Method: for each other product, count distinct OrderIDs that contain both ProductIDs. (Two product names in the catalogue are duplicated across different ProductIDs; if you happen to pick one of them, `SELECTEDVALUE` returns blank and the table empties. Slice on `ProductID` instead for those.)

10. Switch the product slicer to **Storm Paddle 160** and watch the table change. Then select **2025** in a `Dates[Year]` slicer: both the card and the companions recompute within 2025 only, because `VALUES ( Sales[OrderID] )` respects the date filter.

## Part E: Currency conversion with a selector (≈15 min)

### E1. Load the rates

1. **Home → Get data → Text/CSV** → `shared-data/data/L3-enterprise/exchange_rates.csv` → **Transform Data**. Rename the query `ExchangeRates`. Confirm types: `RateDate` Date, `FromCurrency` and `ToCurrency` Text, `Rate` Decimal Number. **Close & Apply**. The table has **8,825** rows (5 currencies × 1,765 days, 2022-01-01 to 2026-10-31, all from USD).
2. **Model view**: create the relationship `ExchangeRates[RateDate]` → `Dates[Date]` (many-to-one, single direction). This is needed by the average-rate measure; the daily measure uses LOOKUPVALUE and would work without it.

### E2. The selector

3. **Modeling → New table**:

```dax
Currency Selector =
DATATABLE ( "Currency", STRING, { { "USD" }, { "EUR" }, { "GBP" }, { "CAD" } } )
```

(Or **Home → Enter data** with the same four rows.) Keep it disconnected.

### E3. The measures

4. On `_Measures`, create:

```dax
Revenue (Selected Currency) =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
RETURN
    IF (
        Cur = "USD",
        [Total Revenue],
        SUMX (
            VALUES ( Dates[Date] ),
            [Total Revenue]
                * LOOKUPVALUE (
                    ExchangeRates[Rate],
                    ExchangeRates[RateDate], Dates[Date],
                    ExchangeRates[ToCurrency], Cur
                )
        )
    )
```

```dax
Revenue (Average Rate) =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
VAR AvgRate =
    CALCULATE ( AVERAGE ( ExchangeRates[Rate] ), ExchangeRates[ToCurrency] = Cur )
RETURN
    [Total Revenue] * IF ( Cur = "USD", 1, AvgRate )
```

```dax
Conversion Difference =
[Revenue (Selected Currency)] - [Revenue (Average Rate)]
```

```dax
Days Without Rate =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
RETURN
    IF (
        Cur <> "USD",
        COUNTROWS (
            FILTER (
                VALUES ( Dates[Date] ),
                NOT ISBLANK ( [Total Revenue] )
                    && ISBLANK (
                        LOOKUPVALUE (
                            ExchangeRates[Rate],
                            ExchangeRates[RateDate], Dates[Date],
                            ExchangeRates[ToCurrency], Cur
                        )
                    )
            )
        )
    )
```

5. USD has no row in the rates file (everything is *from* USD), which is why both measures handle it explicitly with a rate of 1.
6. Select `Revenue (Selected Currency)` → **Measure tools → Format → Dynamic** (the Format dropdown's *Dynamic* option) and paste this format-string expression, so the symbol follows the selector:

```dax
SWITCH (
    SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" ),
    "EUR", "€#,##0.00",
    "GBP", "£#,##0.00",
    "CAD", "C$#,##0.00",
    "$#,##0.00"
)
```

### E4. The page

7. New page **Currency**. Slicer on `'Currency Selector'[Currency]` (single select). Slicer on `Dates[Year]`. Four cards: `Revenue (Selected Currency)`, `Revenue (Average Rate)`, `Conversion Difference`, `Days Without Rate`.
8. Select **EUR** and **2025**.

> 📷 _Screenshot: cards reading €11,309,440.71, €11,276,473.83, €32,966.87 and 0._

> ✅ **Checkpoint E:** Year 2025, EUR: `Revenue (Selected Currency)` = **€11,309,440.71**; `Revenue (Average Rate)` = **€11,276,473.83** (2025 mean EUR rate 0.954367); `Conversion Difference` = **€32,966.87** (+0.29 %); `Days Without Rate` = **0**. GBP: **£10,097,207.28** vs **£10,074,516.96** (+£22,690.32). CAD: **C$15,101,308.74** vs **C$15,116,453.14** (−C$15,144.40). USD shows $11,815,659.61 in both. Method (pandas): daily = Σ over the 365 days of (that day's SUM(LineTotal) × that day's USD→EUR rate); average = 2025 USD revenue × mean of the 365 daily EUR rates. Expect agreement to the cent; a difference of a few cents is floating-point rounding. The sign of the difference depends on whether the rate was high on the heavy-revenue days (July, December).

9. Explain the result to Lena in a text box: "Daily conversion weights each day's rate by that day's revenue; the average rate weights every day equally. The gap is 0.29 % for 2025, €32,966.87."

## Part F: Employees ragged hierarchy (≈15 min)

### F1. Level columns

1. Select `Employees`. Confirm the `Path` column exists (Level 2 Module 01 created it and the Level 3 starter recreates it for the Store Manager role; if it is missing, create `Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )`). Create the following calculated columns one by one (**Table tools → New column**):

```dax
Depth =
PATHLENGTH ( Employees[Path] )
```

```dax
Level 1 =
LOOKUPVALUE ( Employees[FullName], Employees[EmployeeID], PATHITEM ( Employees[Path], 1 ) )
```

```dax
Level 2 =
VAR Node = PATHITEM ( Employees[Path], 2 )
RETURN
    IF (
        ISBLANK ( Node ),
        Employees[Level 1],
        LOOKUPVALUE ( Employees[FullName], Employees[EmployeeID], Node )
    )
```

Repeat for `Level 3`, `Level 4`, `Level 5`, changing the position number and the fallback (`Level 3` falls back to `Employees[Level 2]`, and so on). The full text is in `snippets/patterns.dax`.

2. Check in **Table view**: Dana Whitfield's row reads *Dana Whitfield* in all five levels; Heidi Lee (Store Manager, Seattle) reads *Dana Whitfield · Marcus Oyelaran · Catherine King · Heidi Lee · Heidi Lee*; an associate under her has five different names. `Depth` distribution: 1, 1, 5, 40, 208 employees at depths 1 to 5.
3. In the **Data** pane, drag `Level 2` onto `Level 1` to create a hierarchy; add `Level 3`, `Level 4`, `Level 5`. Rename the hierarchy **Org Hierarchy**.

### F2. The store's chain of command

4. Select `Stores`. If it has no `ManagerEmployeeID` column: **Home → Transform data**, select the `Stores` query, **Home → Merge queries** with `StoresWithManagers` (or load `stores_with_managers.csv` first) on `StoreID`, expand only `ManagerEmployeeID`, **Close & Apply**.
5. **New column** on `Stores`:

```dax
Manager Path =
LOOKUPVALUE ( Employees[Path], Employees[EmployeeID], Stores[ManagerEmployeeID] )
```

For WEB this is `E0001|E0002|E0007|E0248` (CEO → VP → Regional Manager Online → E-commerce Manager).

### F3. The measure

6. On `_Measures`:

```dax
Browse Depth =
ISINSCOPE ( Employees[Level 1] ) + ISINSCOPE ( Employees[Level 2] )
    + ISINSCOPE ( Employees[Level 3] ) + ISINSCOPE ( Employees[Level 4] )
    + ISINSCOPE ( Employees[Level 5] )
```

```dax
Revenue by Manager =
VAR BrowseDepth = [Browse Depth]
VAR NodeID =
    CALCULATE ( MIN ( Employees[EmployeeID] ), Employees[Depth] = BrowseDepth )
VAR Result =
    CALCULATE (
        [Total Revenue],
        REMOVEFILTERS ( Employees ),
        FILTER ( ALL ( Stores ), PATHCONTAINS ( Stores[Manager Path], NodeID ) )
    )
RETURN
    IF ( BrowseDepth = 0, [Total Revenue], IF ( ISBLANK ( NodeID ), BLANK (), Result ) )
```

How it works: in any matrix cell the Level columns filter `Employees` to one node and everything below it. Exactly one of those rows has `Depth` equal to the browse depth, the node itself, so `NodeID` is the node. If the user has expanded past the node's real depth (into the repeated names), no row matches, `NodeID` is blank and the measure returns BLANK, which hides the row. `REMOVEFILTERS ( Employees )` matters if your model relates `Employees[StoreID]` to `Stores`: without it the Level filter would also restrict `Stores`.

7. New page **Org**. Insert a **Matrix**: Rows = **Org Hierarchy**, Values = `Revenue by Manager`. Turn on **Row headers → +/- icons** and expand the CEO, then the VP.

> 📷 _Screenshot: matrix showing Dana Whitfield → Marcus Oyelaran → five regional managers with their totals, no repeated names._

> ✅ **Checkpoint F:** Dana Whitfield and Marcus Oyelaran (VP) = **$50,613,219.96**. Regional managers: Catherine King (West) **$9,223,765.26**, Luis Brown (East) **$8,720,854.58**, Stacie Ross (Central) **$6,130,369.16**, Kari Anderson (Mountain) **$4,652,022.13**, Benjamin Garcia (Online) **$21,886,208.83**; these are the region totals from `REFERENCE_NUMBERS.md`. One level down, Heidi Lee (Seattle, S001) = **$772,687.47** and Alyssa Melendez (E-commerce Manager, WEB) = **$21,886,208.83**. Expanding Dana's row does **not** show "Dana Whitfield" again underneath, and associates (who manage no store) do not appear. Method: sum of revenue of every store whose manager's path contains the employee.

8. Add `Depth` (**Max**) temporarily to Values to see that the hidden rows are exactly those where Browse Depth would exceed the node's depth. Remove it again.

## Part G: Events in progress, open WEB orders (≈10 min)

1. On `_Measures`:

```dax
Open Orders =
VAR AsOf = MAX ( Dates[Date] )
RETURN
    COUNTROWS (
        FILTER ( ALL ( Sales ), Sales[OrderDate] <= AsOf && Sales[ShipDate] > AsOf )
    )
```

```dax
Open Orders (Respects Slicers) =
VAR AsOf = MAX ( Dates[Date] )
RETURN
    CALCULATE (
        COUNTROWS ( Sales ),
        REMOVEFILTERS ( Dates ),
        Sales[OrderDate] <= AsOf,
        Sales[ShipDate] > AsOf
    )
```

```dax
Open Order Count =
VAR AsOf = MAX ( Dates[Date] )
RETURN
    CALCULATE (
        DISTINCTCOUNT ( Sales[OrderID] ),
        REMOVEFILTERS ( Dates ),
        Sales[OrderDate] <= AsOf,
        Sales[ShipDate] > AsOf
    )
```

2. New page **Open orders**. Slicer on `Stores[StoreID]` set to **WEB**. Slicer on `Dates[Year]` set to **2025**. **Line chart**: X-axis `Dates[Date]` (continuous, not the hierarchy), Y-axis `Open Orders (Respects Slicers)`.
3. Add a **Table**: `Dates[Date]`, `Open Orders`, `Open Orders (Respects Slicers)`, `Open Order Count`, sorted by `Open Orders (Respects Slicers)` descending.
4. Note that the two line-count measures agree. `ALL ( Sales )` ignores the WEB slicer, but store sales ship on the order date (`ShipDate = OrderDate`) and so are never "open"; the only open lines are WEB lines. On a dataset where stores also had ship lags, only the second measure would be correct for the WEB page.

> 📷 _Screenshot: line chart of 2025 with the spike in early December; table topped by 2025-12-07._

> ✅ **Checkpoint G:** Peak day **2025-12-07**: **353** open order lines (**207** distinct orders). For orientation: 2025-07-15 shows 132 lines / 87 orders; the average over 2022–2026 is 95.4 open lines per day. 7,265 of the 73,590 WEB lines ship the same day and never count as open. Method: for each day d, count WEB lines with OrderDate ≤ d and ShipDate > d.

## Wrap-up

- **File → Save as** → *Power BI project files (*.pbip)* → `Meridian-L3-M04.pbip`. Module 5 reads this project's TMDL files in Tabular Editor.
- What you built: a cohort retention matrix; static and dynamic ABC classes with a what-if threshold and a Pareto curve; price-band segmentation; a basket-affinity measure on a disconnected product copy; EUR/GBP/CAD conversion with daily and average rates and a gap check; the Employees `Org Hierarchy` with `Revenue by Manager`; and an open-orders measure.
- What's next: Module 05 opens `Meridian-L3-M04.pbip` in Tabular Editor 2 and DAX Studio, generates measure variants with a C# script, runs the Best Practice Analyzer and reads server timings for the measures you wrote today.

## Stretch goals

1. **New, returning and lost customers by year.** Create `Active Customers`, `New Customers`, `Returning Customers`, `Lost Customers` and `Lost Customers (vs Prior Year)` from `snippets/patterns.dax` (section *Stretch*) and put them in a table by `Dates[Year]`. — *Answer for 2025:* Active **15,233**; New **1,892** (matches "customers whose first order was in 2025" in `REFERENCE_NUMBERS.md`); Returning **13,341**; Lost (bought before 2025, not in 2025) **6,210**; Lost vs prior year only **4,341**. 2026 (Jan–Oct): 14,276 / 1,283 / 12,993 / 8,450 / 5,928. The total row is not the sum of the years: set measures are non-additive.
2. **Period selector.** Build `Period Selector` and `Revenue for Period` (the "Pattern: period comparison with a disconnected selector" slide; formulas at the end of `snippets/patterns.dax`) and drive one card from a slicer. — *Answer:* with Year = 2025 the card reads $11,815,659.61 for *Selected period*, $10,465,846.94 for *Previous year*, $11,815,659.61 for *Rolling 12 months* (Dec 2025 is the last month in context) and $2,990,922.43 for *Fiscal year to date* (Oct–Dec 2025 = Q4 2025 in FY2026).
3. **Second what-if for ABC.** Add a numeric-range parameter `ABC B Threshold` (0.80–0.95, step 0.05, default 0.90) and replace `VAR CutB = 0.90` with `[ABC B Threshold Value]`. — *Answer:* at A = 0.70, B = 0.80 the dynamic classes are A 130, B 41, C 172 (171 products reach 80 %).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Cohort matrix column 0 ≠ Cohort Size | `EOMONTH` was given `CohortStart`, or `Dates` is not marked as a date table | Use `EOMONTH ( PeriodStart, 0 )`; mark `Dates` as date table |
| A "Dec 1899" cohort row appears | `Cohort Month` without the `IF ( NOT ISBLANK ... )` guard | Add the guard; filter the matrix to `Cohort Month is not blank` |
| `ABC Class` column shows "A" for every product | Nested context transition (a measure called inside an iterator over `Products`) | Use the `GROUPBY` version from the lab, which has no context transition |
| `ABC Class (Dynamic)` is blank for all rows | `HASONEVALUE` false because the table shows `ProductName` without `ProductID` and two names are duplicated, or the what-if measure was deleted | Add `ProductID` to the visual or use `HASONEVALUE ( Products[ProductName] )`; recreate the parameter |
| `Revenue by Band` total ≠ $50,613,219.96 | Top band `Max` is BLANK (compares as 0) or band bounds overlap | Use a large number for the top `Max`; keep lower inclusive, upper exclusive |
| `Products Also Bought` is blank everywhere | `Products Filter` was auto-related to `Products`, or nothing is selected in the slicer | Delete the relationship in Model view; make the slicer single-select |
| `Revenue (Selected Currency)` lower than expected | Missing rate rows (check `Days Without Rate`), or `RateDate` loaded as Date/Time | Fix the type in Power Query; fill gaps with the previous day's rate |
| `Revenue (Average Rate)` equals revenue × the all-years average | The `ExchangeRates → Dates` relationship is missing or inactive | Create `ExchangeRates[RateDate] → Dates[Date]`, many-to-one, active |
| Org matrix shows "Dana Whitfield" again under Dana | `Revenue by Manager` missing the `ISBLANK ( NodeID )` branch | Use the full measure; check `Depth` exists |
| Regional managers show blank in the Org matrix | `Stores[Manager Path]` blank because `ManagerEmployeeID` is missing | Merge `stores_with_managers.csv` into `Stores` |
| Open Orders is identical on every day | `Dates[Date]` used as a hierarchy, so `MAX ( Dates[Date] )` is the whole year | Switch the axis field to the plain `Date` value |

## Answer key

All formulas used in this lab, in order (also in `snippets/patterns.dax`):

```dax
-- Part A
Cohort Month =                                    -- column on Customers
VAR FirstOrder = CALCULATE ( MIN ( Sales[OrderDate] ) )
RETURN IF ( NOT ISBLANK ( FirstOrder ), DATE ( YEAR ( FirstOrder ), MONTH ( FirstOrder ), 1 ) )

Months Since = SELECTCOLUMNS ( GENERATESERIES ( 0, 24, 1 ), "Months Since", [Value] )

Cohort Size = CALCULATE ( COUNTROWS ( Customers ), REMOVEFILTERS ( 'Months Since' ) )

Retained Customers =
VAR CohortStart = SELECTEDVALUE ( Customers[Cohort Month] )
VAR Offset = SELECTEDVALUE ( 'Months Since'[Months Since] )
VAR PeriodStart = EDATE ( CohortStart, Offset )
RETURN
    CALCULATE (
        DISTINCTCOUNT ( Sales[CustomerID] ),
        DATESBETWEEN ( Dates[Date], PeriodStart, EOMONTH ( PeriodStart, 0 ) )
    )

Retention % = DIVIDE ( [Retained Customers], [Cohort Size] )

-- Part B
ABC Class =                                       -- column on Products
VAR ProductRevenue = CALCULATE ( SUM ( Sales[LineTotal] ) )
VAR RevenueByProduct =
    GROUPBY ( Sales, Sales[ProductID], "@Rev", SUMX ( CURRENTGROUP (), Sales[LineTotal] ) )
VAR AllRevenue = SUMX ( RevenueByProduct, [@Rev] )
VAR Cumulated = SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ProductRevenue ), [@Rev] )
VAR Share = DIVIDE ( Cumulated, AllRevenue )
RETURN SWITCH ( TRUE (), Share <= 0.70, "A", Share <= 0.90, "B", "C" )

ABC A Threshold = GENERATESERIES ( 0.5, 0.9, 0.05 )                     -- generated by New parameter
ABC A Threshold Value = SELECTEDVALUE ( 'ABC A Threshold'[ABC A Threshold], 0.7 )

ABC Class (Dynamic) =
VAR CutA = [ABC A Threshold Value]
VAR CutB = 0.90
VAR ThisRevenue = [Total Revenue]
VAR RevenueByProduct =
    CALCULATETABLE (
        ADDCOLUMNS ( VALUES ( Products[ProductID] ), "@Rev", [Total Revenue] ),
        ALLSELECTED ( Products )
    )
VAR AllRevenue = SUMX ( RevenueByProduct, [@Rev] )
VAR Cumulated = SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ThisRevenue ), [@Rev] )
VAR Share = DIVIDE ( Cumulated, AllRevenue )
RETURN
    IF ( HASONEVALUE ( Products[ProductID] ),
        SWITCH ( TRUE (), Share <= CutA, "A", Share <= CutB, "B", "C" ) )

A Products (Dynamic) =
COUNTROWS ( FILTER ( VALUES ( Products[ProductID] ), [ABC Class (Dynamic)] = "A" ) )

Product Rank = RANKX ( ALLSELECTED ( Products[ProductID] ), [Total Revenue] )
Total Revenue All = CALCULATE ( [Total Revenue], ALLSELECTED ( Products ) )

Cumulative Revenue by Rank =
VAR ThisRevenue = [Total Revenue]
VAR RevenueByProduct =
    CALCULATETABLE (
        ADDCOLUMNS ( VALUES ( Products[ProductID] ), "@Rev", [Total Revenue] ),
        ALLSELECTED ( Products )
    )
RETURN SUMX ( FILTER ( RevenueByProduct, [@Rev] >= ThisRevenue ), [@Rev] )

Cumulative Share = DIVIDE ( [Cumulative Revenue by Rank], [Total Revenue All] )

-- Part C
Price Bands =
DATATABLE ( "Band", STRING, "Min", DOUBLE, "Max", DOUBLE, "Sort", INTEGER,
    { { "Under $50", 0, 50, 1 }, { "$50–150", 50, 150, 2 },
      { "$150–500", 150, 500, 3 }, { "$500+", 500, 1000000, 4 } } )

Revenue by Band =
SUMX ( 'Price Bands',
    CALCULATE ( [Total Revenue],
        FILTER ( VALUES ( Sales[UnitPrice] ),
            Sales[UnitPrice] >= 'Price Bands'[Min] && Sales[UnitPrice] < 'Price Bands'[Max] ) ) )

Lines by Band =
SUMX ( 'Price Bands',
    CALCULATE ( COUNTROWS ( Sales ),
        FILTER ( VALUES ( Sales[UnitPrice] ),
            Sales[UnitPrice] >= 'Price Bands'[Min] && Sales[UnitPrice] < 'Price Bands'[Max] ) ) )

-- Part D
Products Filter =
SELECTCOLUMNS ( Products, "ProductID", Products[ProductID], "ProductName", Products[ProductName],
    "Category", Products[Category], "Subcategory", Products[Subcategory] )

Orders with Selected Product =
VAR Chosen = SELECTEDVALUE ( 'Products Filter'[ProductID] )
RETURN CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ), REMOVEFILTERS ( Products ), Sales[ProductID] = Chosen )

Products Also Bought =
VAR Chosen = SELECTEDVALUE ( 'Products Filter'[ProductID] )
VAR OrdersWithChosen =
    CALCULATETABLE ( VALUES ( Sales[OrderID] ), REMOVEFILTERS ( Products ), Sales[ProductID] = Chosen )
RETURN
    IF ( NOT ISBLANK ( Chosen ) && SELECTEDVALUE ( Products[ProductID] ) <> Chosen,
        CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ), TREATAS ( OrdersWithChosen, Sales[OrderID] ) ) )

-- Part E
Currency Selector = DATATABLE ( "Currency", STRING, { { "USD" }, { "EUR" }, { "GBP" }, { "CAD" } } )

Revenue (Selected Currency) =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
RETURN
    IF ( Cur = "USD", [Total Revenue],
        SUMX ( VALUES ( Dates[Date] ),
            [Total Revenue]
                * LOOKUPVALUE ( ExchangeRates[Rate],
                    ExchangeRates[RateDate], Dates[Date], ExchangeRates[ToCurrency], Cur ) ) )

Revenue (Average Rate) =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
VAR AvgRate = CALCULATE ( AVERAGE ( ExchangeRates[Rate] ), ExchangeRates[ToCurrency] = Cur )
RETURN [Total Revenue] * IF ( Cur = "USD", 1, AvgRate )

Conversion Difference = [Revenue (Selected Currency)] - [Revenue (Average Rate)]

Days Without Rate =
VAR Cur = SELECTEDVALUE ( 'Currency Selector'[Currency], "USD" )
RETURN
    IF ( Cur <> "USD",
        COUNTROWS ( FILTER ( VALUES ( Dates[Date] ),
            NOT ISBLANK ( [Total Revenue] )
                && ISBLANK ( LOOKUPVALUE ( ExchangeRates[Rate],
                    ExchangeRates[RateDate], Dates[Date], ExchangeRates[ToCurrency], Cur ) ) ) ) )

-- Part F (columns on Employees, then Stores)
Depth = PATHLENGTH ( Employees[Path] )
Level 1 = LOOKUPVALUE ( Employees[FullName], Employees[EmployeeID], PATHITEM ( Employees[Path], 1 ) )
Level 2 =
VAR Node = PATHITEM ( Employees[Path], 2 )
RETURN IF ( ISBLANK ( Node ), Employees[Level 1],
    LOOKUPVALUE ( Employees[FullName], Employees[EmployeeID], Node ) )
-- Level 3, 4, 5: same with positions 3, 4, 5 and fallbacks Level 2, 3, 4
Manager Path = LOOKUPVALUE ( Employees[Path], Employees[EmployeeID], Stores[ManagerEmployeeID] )

Browse Depth =
ISINSCOPE ( Employees[Level 1] ) + ISINSCOPE ( Employees[Level 2] ) + ISINSCOPE ( Employees[Level 3] )
    + ISINSCOPE ( Employees[Level 4] ) + ISINSCOPE ( Employees[Level 5] )

Revenue by Manager =
VAR BrowseDepth = [Browse Depth]
VAR NodeID = CALCULATE ( MIN ( Employees[EmployeeID] ), Employees[Depth] = BrowseDepth )
VAR Result =
    CALCULATE ( [Total Revenue], REMOVEFILTERS ( Employees ),
        FILTER ( ALL ( Stores ), PATHCONTAINS ( Stores[Manager Path], NodeID ) ) )
RETURN IF ( BrowseDepth = 0, [Total Revenue], IF ( ISBLANK ( NodeID ), BLANK (), Result ) )

-- Part G
Open Orders =
VAR AsOf = MAX ( Dates[Date] )
RETURN COUNTROWS ( FILTER ( ALL ( Sales ), Sales[OrderDate] <= AsOf && Sales[ShipDate] > AsOf ) )

Open Orders (Respects Slicers) =
VAR AsOf = MAX ( Dates[Date] )
RETURN CALCULATE ( COUNTROWS ( Sales ), REMOVEFILTERS ( Dates ),
    Sales[OrderDate] <= AsOf, Sales[ShipDate] > AsOf )

Open Order Count =
VAR AsOf = MAX ( Dates[Date] )
RETURN CALCULATE ( DISTINCTCOUNT ( Sales[OrderID] ), REMOVEFILTERS ( Dates ),
    Sales[OrderDate] <= AsOf, Sales[ShipDate] > AsOf )
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Jan 2024 cohort: 164; month 1 = 9 (5.49 %), month 3 = 15 (9.15 %), month 6 = 17 (10.37 %), month 12 = 7 (4.27 %) |
| B1 | A 130 ($35,418,868.13) · B 96 ($10,066,782.20) · C 117 ($5,127,569.63) |
| B2 | Dynamic A count: 130 at 0.70, 96 at 0.60, 171 at 0.80; Water Sports A 24 / B 12 / C 13; 2025 only A 130 / B 97 / C 116 |
| B3 | Top 10 products = $6,881,731.20 = 13.60 %; cumulative share 69.98 % at rank 130, 89.87 % at rank 226 |
| C | Lines 19,217 / 52,156 / 80,341 / 17,788; revenue $813,938.62 / $6,241,532.23 / $24,760,986.62 / $18,796,762.49; totals 169,502 and $50,613,219.96 |
| D | Expedition Kayak 960: 433 orders; Ultralight Paddle 510 = 6; Alpine PFD 270, Classic Dry Bag 600, Classic Sandal 440, Summit Winter Boot 760 = 5 |
| E | 2025 EUR: daily €11,309,440.71 vs average-rate €11,276,473.83, difference €32,966.87; GBP £10,097,207.28 vs £10,074,516.96; CAD C$15,101,308.74 vs C$15,116,453.14; Days Without Rate = 0 |
| F | VP $50,613,219.96; West $9,223,765.26; East $8,720,854.58; Central $6,130,369.16; Mountain $4,652,022.13; Online $21,886,208.83; Heidi Lee $772,687.47 |
| G | Peak 2025-12-07: 353 open lines, 207 open orders |
| Stretch 1 | 2025: Active 15,233 · New 1,892 · Returning 13,341 · Lost 6,210 (vs prior year 4,341) |
