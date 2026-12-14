# Level 2 starter: rebuild the Level 1 model in 20 minutes

Use this if you are joining at Level 2, or you do not have `Meridian-L1-Capstone.pbix`. It produces a file with exactly the model that every Level 2 lab assumes: five tables in a star, a DAX date table marked as a date table with Meridian's October fiscal year, an inactive ShipDate relationship, and the core measures in a `_Measures` table. It does not rebuild the Level 1 report pages; no Level 2 lab needs them.

**Save as:** `Meridian-L1-Capstone.pbix` (so that Lab 1's "Start from" line is true), then follow Lab 1.
**Files:** `shared-data/data/L1-core/products.csv`, `stores.csv`, `customers.csv`, `sales_all.csv`. (`dates.csv` is not needed; we build Dates in DAX.)

## Step 1: Load the four source tables (≈5 min)

1. Open Power BI Desktop, **File → New**.
2. **File → Options and settings → Options → Current file → Data Load**: untick **Auto date/time**. (Also untick it under **Global → Data Load** so future files start clean.) Click **OK**.
3. **Home → Get data → Text/CSV** → `products.csv` → **Load**. Repeat for `stores.csv`, `customers.csv`, `sales_all.csv`. Pressing **Load** instead of Transform is fine; the files are clean.
4. In the Data pane, rename the four tables (right-click → **Rename**) to **Products**, **Stores**, **Customers**, **Sales**.
5. **Home → Transform data** and check the data types by the icon in each column header, then **Close & Apply**:
   - `Sales[OrderDate]`, `Sales[ShipDate]`, `Products[LaunchDate]`, `Stores[OpenDate]`, `Customers[BirthDate]`, `Customers[JoinDate]`: **Date**
   - `Sales[ProductID]`, `Products[ProductID]`, `Sales[Quantity]`: **Whole Number**
   - `Sales[UnitPrice]`, `Sales[Discount]`, `Sales[LineTotal]`, `Sales[LineCost]`, `Products[UnitCost]`, `Products[ListPrice]`: **Decimal Number**
   - `StoreID`, `CustomerID`, `OrderID`, `OrderLineID`, `PromoCode`: **Text**

> ✅ **Checkpoint 1:** Table view row counts: Products **343**, Stores **40**, Customers **24,000**, Sales **169,502**.

## Step 2: The Dates table in DAX (≈4 min)

6. **Modeling → New table**, paste, press Enter:

```dax
Dates =
ADDCOLUMNS (
    CALENDAR ( DATE ( 2022, 1, 1 ), DATE ( 2026, 12, 31 ) ),
    "Year", YEAR ( [Date] ),
    "Quarter", "Q" & ROUNDUP ( MONTH ( [Date] ) / 3, 0 ),
    "YearQuarter", YEAR ( [Date] ) & "-Q" & ROUNDUP ( MONTH ( [Date] ) / 3, 0 ),
    "MonthNumber", MONTH ( [Date] ),
    "MonthName", FORMAT ( [Date], "MMMM" ),
    "MonthShort", FORMAT ( [Date], "MMM" ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" ),
    "DayOfWeek", WEEKDAY ( [Date], 2 ),
    "DayName", FORMAT ( [Date], "dddd" ),
    "IsWeekend", WEEKDAY ( [Date], 2 ) >= 6,
    "FiscalYear", IF ( MONTH ( [Date] ) >= 10, YEAR ( [Date] ) + 1, YEAR ( [Date] ) ),
    "FiscalQuarter", "FQ" & ( INT ( MOD ( MONTH ( [Date] ) + 2, 12 ) / 3 ) + 1 ),
    "FiscalYearLabel", "FY" & IF ( MONTH ( [Date] ) >= 10, YEAR ( [Date] ) + 1, YEAR ( [Date] ) )
)
```

7. With Dates selected in the Data pane: **Table tools → Mark as date table** → choose **Date** → **OK**.
8. Select `Dates[MonthName]` → **Column tools → Sort by column → MonthNumber**. Repeat: `DayName` sorted by `DayOfWeek`, `FiscalYearLabel` sorted by `FiscalYear`.
9. Optional: in the Data pane right-click `Dates[Year]` → **Create hierarchy**, then add `Quarter` and `MonthName` to it (right-click each → **Add to hierarchy**). Rename it **Calendar**.

> ✅ **Checkpoint 2:** Dates has **1,826** rows (2022-01-01 to 2026-12-31). FY2026 runs 2025-10-01 to 2026-09-30.

## Step 3: Relationships (≈4 min)

10. Open **Model view**. **Home → Manage relationships** and delete anything Power BI autodetected, so that you create every relationship yourself.
11. Drag the many-side column onto the one-side column for each row below (or **New relationship** in the dialog). Check that each shows **Many to one (*:1)** and **Cross-filter direction: Single**.

| From (many) | To (one) | Active |
|---|---|---|
| `Sales[ProductID]` | `Products[ProductID]` | Yes |
| `Sales[StoreID]` | `Stores[StoreID]` | Yes |
| `Sales[CustomerID]` | `Customers[CustomerID]` | Yes |
| `Sales[OrderDate]` | `Dates[Date]` | Yes |
| `Sales[ShipDate]` | `Dates[Date]` | **No** (untick "Make this relationship active") |

12. Hide the foreign keys in Sales: right-click `ProductID`, `StoreID`, `CustomerID` → **Hide in report view**. Leave `OrderID`, `OrderLineID`, `OrderDate`, `ShipDate` visible.

> ✅ **Checkpoint 3:** Model view shows four solid lines and one dashed line (ShipDate) from Sales. A table visual of `Products[Category]` and `Sales[LineTotal]` shows **Water Sports 19,838,886.94** at the top, not the same number on every row.

## Step 4: The `_Measures` table and core measures (≈6 min)

13. **Home → Enter data**. Leave the single empty column, name the table **_Measures**, click **Load**.
14. Select `_Measures` in the Data pane. For each measure below: **Table tools → New measure**, paste, press Enter, then set the format in **Measure tools** (Currency 2 dp for money, Percentage 2 dp for ratios, Whole number with thousands separator for counts, Decimal 2 dp for Lines per Order).

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Units Sold = SUM ( Sales[Quantity] )
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Line Count = COUNTROWS ( Sales )
Customer Count = DISTINCTCOUNT ( Sales[CustomerID] )
Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )
Lines per Order = DIVIDE ( [Line Count], [Order Count] )
Average Discount = AVERAGE ( Sales[Discount] )
Revenue per Customer = DIVIDE ( [Total Revenue], [Customer Count] )
```

   (Enter them one at a time; the DAX editor takes one measure per **New measure**.)

15. After the first measure exists, delete the empty `Column1` from `_Measures` (right-click → **Delete from model**). The table moves to the top of the Data pane with a calculator icon.

> ✅ **Checkpoint 4:** Cards with no filters read **Total Revenue $50,613,219.96**, **Total Cost $27,320,441.90**, **Gross Margin $23,292,778.06**, **Margin % 46.02%**, **Units Sold 210,224**, **Order Count 108,695**, **Line Count 169,502**, **Customer Count 22,726**, **Average Order Value $465.64**, **Lines per Order 1.56**, **Average Discount 7.29%**, **Revenue per Customer $2,227.11**. A table of `Dates[Year]` and Total Revenue shows **2025 = $11,815,659.61**; a table of `Dates[FiscalYearLabel]` shows **FY2026 = $12,961,664.15**.

## Step 5: Save (≈1 min)

16. **File → Save as** → `Meridian-L1-Capstone.pbix`. Open `powerbi/level-2/module-01-modeling-advanced/lab.md`.

## What you do not have (and do not need)

- The Level 1 report pages, theme, bookmarks and drill-through pages. Level 2 labs build their own pages.
- The `DataFolder` parameter from Level 1 Module 04. Module 02 of Level 2 creates the `RangeStart`/`RangeEnd` parameters from scratch, and Module 11's Rejoining section shows how to add `DataFolder` (two minutes) before the deployment-rule exercise.
- `Products[Category Manager]` (a Level 1 Module 04 merge). Nothing in Level 2 uses it.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Every category shows $50,613,219.96 | Missing Sales → Products relationship | Step 11 |
| Date columns show a hierarchy icon and a Year/Quarter/Month drill | Auto date/time still on | Untick it (step 2); the hidden auto date tables disappear on their own |
| "Mark as date table" is greyed out | `Dates[Date]` is not a Date type or has gaps/duplicates | It cannot happen with the CALENDAR formula; check you pasted all of it |
| Relationship dialog offers only Many to many | A key column has duplicates on the "one" side, or you dragged the wrong way | Drag from the Sales column to the dimension column; check Products has 343 distinct ProductIDs |
