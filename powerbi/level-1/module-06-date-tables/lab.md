# Lab 06: Lena's fiscal-year request

**Course:** Power BI · Level 1 · Module 06
**Time:** 75 minutes (Part A 10 · Part B 30 · Part C 10 · Part D 15 · wrap-up 10)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "Every number I get is by calendar year. Meridian's fiscal year starts 1 October. I need revenue by fiscal year and fiscal quarter, and I need it to stay right when the data refreshes."
**You will build:** a DAX calculated date table named `Dates` covering 2022–2026 with calendar and fiscal columns, marked as the model's date table, sorted correctly, with a Year > Quarter > Month hierarchy, plus an inactive ShipDate relationship, in a file with auto date/time switched off.
**Start from:** `Meridian-L1-M05.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M06.pbix`

## Before you start

- Files needed: `Meridian-L1-M05.pbix`; `snippets/dates.dax` and `snippets/dates.m` from this module folder (you can type the code from this lab instead).
- Concepts from the lecture this lab exercises, in order: the auto date/time trap (deck section 2), building a date table in DAX with CALENDAR and ADDCOLUMNS (section 3), Mark as date table, sort by column and hierarchies (section 4), fiscal columns (section 5), role-playing dates and the inactive relationship (section 6), the date-table checklist.
- Vocabulary: a **calculated table** is a table defined by a DAX expression inside the model rather than loaded by Power Query. An **inactive relationship** is one Power BI stores but does not use unless a measure asks for it.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop and create a new blank report.
2. **Home → Get data → Text/CSV** and load, one at a time, from `shared-data/data/L1-core/`: `products.csv`, `stores.csv`, `customers.csv`, `sales_all.csv` (169,502 rows), and `dates.csv` (1,826 rows). Load them as-is; do not transform.
3. In **Model view**, create four relationships by dragging: `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`. Each should be Many-to-one, single direction.
4. Select `Sales[LineTotal]` and, on the ribbon's **Column tools** tab, set the format to Currency with 2 decimals.
5. Save as `Meridian-L1-M05.pbix`. You now have what Module 5 produced, minus the hidden columns and cosmetic settings, which do not affect this lab.

---

## Part A: Turn off auto date/time (≈10 min)

Power BI Desktop quietly builds a hidden date table for every date column in the model. You are about to build one real date table, so switch the automatic ones off first.

1. Open `Meridian-L1-M05.pbix`.
2. In **Report view**, on a blank page, drag `Sales[OrderDate]` from the Data pane onto the canvas. A table visual appears showing **Year, Quarter, Month, Day** rather than dates. That hierarchy comes from a hidden table, not from your model. Note the small hierarchy icon beside `OrderDate` in the Data pane.
3. **File → Options and settings → Options**.
4. In the left list, under **CURRENT FILE**, click **Data load**.
5. Under **Time intelligence**, clear the **Auto date/time** checkbox.
6. Still in the Options dialog, under **GLOBAL**, click **Data load** and clear **Auto date/time** there too. This makes every *new* file you create start with the feature off. It does not change other existing files.
7. Click **OK**.
8. Look at the Data pane: the hierarchy icon beside `Sales[OrderDate]` (and beside `ShipDate`, `Products[LaunchDate]`, `Stores[OpenDate]`, `Customers[BirthDate]` and `Customers[JoinDate]`) is gone. The visual you created in step 2 now shows plain dates.
9. Delete that test visual.
10. **File → Save**. Then look at the file in File Explorer: the size has dropped. You cannot see the hidden tables disappear in Model view because they were never shown there, but the smaller file is the evidence they are gone.

> 📷 _Screenshot: the Options dialog, Current file → Data load, with the Auto date/time checkbox cleared._

> ✅ **Checkpoint A:** No column in the Data pane shows a date-hierarchy icon any more, and dragging `Sales[OrderDate]` onto the canvas produces a list of dates, not Year/Quarter/Month/Day. The saved `.pbix` is smaller than it was before step 3 (the exact number of kilobytes depends on your Desktop version, so compare before and after rather than looking for a specific size).

## Part B: Build the DAX date table (≈30 min)

### B1. Retire the CSV-based Dates table

The model already has a table named `Dates` loaded from `dates.csv`. A calculated table cannot share that name, so rename the query and stop it loading.

1. **Home → Transform data** to open the Power Query editor.
2. In the Queries pane on the left, right-click the **Dates** query → **Rename**. Type `Dates_csv` and press Enter.
3. Right-click **Dates_csv** again and clear **Enable load**. The query name turns italic. (Alternative: right-click → **Delete**. Keeping it disabled means you can compare against it later and reload it if something goes wrong.)
4. **Home → Close & Apply**.
5. A dialog may warn that the table `Dates` will be removed from the model and visuals that use it will break. That is expected: click **OK** (or the equivalent confirmation). If any Module 5 visuals used `Dates[Year]` they now show errors; you will rebuild them in Part D.
6. Check **Model view**: the `Dates` table is gone and so is the relationship from `Sales[OrderDate]`.

### B2. Create the calculated table

7. Switch to **Table view** (the grid icon on the left edge of the window).
8. On the ribbon's **Table tools** tab (or the **Home** tab in Table view), click **New table**. A formula bar opens with `Table =`.
9. Delete the placeholder text and paste the full expression below. It is also in `snippets/dates.dax`.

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

   What each piece does:
   - `CALENDAR ( start, end )` returns a one-column table named `Date` with one row per day, no gaps.
   - `ADDCOLUMNS` adds columns in pairs: `"Name", expression`. Inside an expression, `[Date]` is the current row's date.
   - `ROUNDUP ( MONTH / 3, 0 )` gives the calendar quarter 1–4; `"Q" &` turns it into text like `Q4`.
   - `FORMAT ( [Date], "MMMM" )` returns the full month name; `"MMM"` the three-letter name; `"dddd"` the day name; `"YYYY-MM"` a sortable year-month like `2025-10`.
   - `WEEKDAY ( [Date], 2 )` counts Monday as 1 and Sunday as 7, so weekend is `>= 6`.
   - `FiscalYear`: Meridian's fiscal year starts 1 October, so October, November and December belong to the *next* year's fiscal year.
   - `FiscalQuarter`: `MOD ( MONTH + 2, 12 )` shifts October to 0 and September to 11; `INT ( / 3 ) + 1` turns that into FQ1–FQ4.
10. Press **Enter**. The table appears in the grid and in the Data pane with the name `Dates`.
11. Click the `Date` column header and confirm the data type (on the **Column tools** tab) is **Date**. If it shows Date/time, change it to **Date**; the time part is always midnight so nothing is lost.
12. Select the `FiscalYear` column and set **Summarization** (Column tools) to **Don't summarize**. Do the same for `Year`, `MonthNumber` and `DayOfWeek`. This stops Power BI adding up years when you drag them onto a visual.

> 📷 _Screenshot: Table view showing the Dates table with the Date, Year, Quarter, MonthName, FiscalYear and FiscalQuarter columns, and the row 2025-10-01 showing FiscalYear 2026 and FiscalQuarter FQ1._

### B3. Relate, mark, sort, build the hierarchy

13. Switch to **Model view**. Drag `Sales[OrderDate]` onto `Dates[Date]`. Double-click the new relationship line (or **Modeling → Manage relationships** and edit it) and confirm: Cardinality **Many to one (*:1)**, Cross-filter direction **Single**, **Make this relationship active** checked. Click **OK**.
14. Switch to **Table view** and select the `Dates` table in the Data pane.
15. On the ribbon's **Table tools** tab, click **Mark as date table** (it may be a drop-down; choose **Mark as date table**).
16. In the dialog, turn the option on and choose **Date** as the date column. Power BI validates the column (unique, no blanks, no gaps, Date type) and shows a green confirmation. Click **OK**.
17. Select the `MonthName` column. **Column tools → Sort by column → MonthNumber**.
18. Select `MonthShort`. **Column tools → Sort by column → MonthNumber**.
19. Select `DayName`. **Column tools → Sort by column → DayOfWeek**.
20. Select `FiscalYearLabel`. **Column tools → Sort by column → FiscalYear**.
21. In the Data pane, right-click `Dates[Year]` → **Create hierarchy**. A hierarchy named `Year Hierarchy` appears containing `Year`.
22. Right-click the new hierarchy → **Rename** → type `Calendar`.
23. Right-click `Dates[Quarter]` → **Add to hierarchy → Calendar**.
24. Right-click `Dates[MonthName]` → **Add to hierarchy → Calendar**. The hierarchy now reads Year > Quarter > MonthName.
25. Optional but useful for Lena: right-click `FiscalYearLabel` → **Create hierarchy**, rename it `Fiscal`, then add `FiscalQuarter` and `MonthName` to it.
26. **File → Save** (still as `Meridian-L1-M05.pbix` for now; you save under the new name at the end).

> ✅ **Checkpoint B:** In Table view the status bar for `Dates` shows **1,826 rows** (2022-01-01 to 2026-12-31). Build a quick table visual with `Dates[Date]` set to **Count** and `Dates[IsWeekend]`: the `True` row shows **522** weekend days and `False` shows **1,304**. The row for 2025-10-01 shows `FiscalYear` **2026**, `FiscalQuarter` **FQ1**, `FiscalYearLabel` **FY2026**; the row for 2026-09-30 shows **2026 / FQ4**; the row for 2026-10-01 shows **2027 / FQ1**. A column chart of `Sum of LineTotal` by `Dates[MonthName]` runs January to December, not alphabetically.

## Part C: The inactive ShipDate relationship (≈10 min)

Sales has a second date column, `ShipDate`. The same `Dates` table should describe it, but only one relationship between two tables can be active.

1. Switch to **Model view**.
2. Drag `Sales[ShipDate]` onto `Dates[Date]`.
3. Power BI creates the relationship as **inactive** because an active one already exists between `Sales` and `Dates`. It is drawn as a **dashed** line.
4. Double-click the dashed line to open the relationship dialog. Confirm: `Sales` (ShipDate) to `Dates` (Date), Cardinality **Many to one**, Cross-filter direction **Single**, and **Make this relationship active** is *cleared*. Do not tick it; if you did, Power BI would refuse because the OrderDate relationship is active. Click **OK** (or **Cancel** if you changed nothing).
5. **Modeling → Manage relationships**. You should see two rows for `Sales` ↔ `Dates`: `OrderDate` with the **Active** box checked, `ShipDate` with it cleared.
6. Close the dialog and save.

> 📷 _Screenshot: Model view with two lines between Sales and Dates, one solid (OrderDate) and one dashed (ShipDate)._

> ✅ **Checkpoint C:** Manage relationships lists five relationships: Sales→Products, Sales→Stores, Sales→Customers, Sales(OrderDate)→Dates (active) and Sales(ShipDate)→Dates (inactive). Nothing in any visual has changed, because the inactive relationship is not used until a measure asks for it (stretch goal 3 today; Level 2 properly).

## Part D: Verify with Lena's matrix (≈15 min)

1. Switch to **Report view** and add a new page; rename it `Fiscal check`.
2. Insert a **Matrix** visual (Visualizations pane).
3. Drag `Dates[FiscalYearLabel]` to **Rows**, `Dates[Quarter]` to **Columns**, and `Sales[LineTotal]` to **Values** (it summarizes as Sum).
4. Read the **FY2026** row total. It covers 1 October 2025 to 30 September 2026.
5. Read the cell at **FY2026 × Q4**. FY2026 contains exactly one calendar fourth quarter, October–December 2025, so this cell is calendar Q4 2025.
6. Notice the **FY2027** row: it holds only October 2026, the last month in the data, because Meridian's file ends on 2026-10-31. This is correct, not an error.
7. Insert a second matrix with `Dates[Year]` on Rows and `Sales[LineTotal]` in Values; read the **2025** row.
8. Insert a column chart with the **Calendar** hierarchy on the X-axis and `Sales[LineTotal]` on the Y-axis. Use the drill-down arrows at the top of the visual to go from years to quarters to months; months appear in calendar order.
9. If Module 5 visuals on other pages broke in Part B1, re-point them to the new `Dates` columns (click the broken field in the Visualizations pane and replace it).
10. **File → Save As → `Meridian-L1-M06.pbix`**.

> 📷 _Screenshot: the matrix with FiscalYearLabel rows FY2022–FY2027, Quarter columns Q1–Q4, and the FY2026 total of $12,961,664.15._

> ✅ **Checkpoint D:** FY2026 total = **$12,961,664.15**. FY2026 × Q4 cell = **$2,990,922.43** (calendar Q4 2025). Calendar 2025 row in the second matrix = **$11,815,659.61**. FY2027 row = **$786,398.48** (October 2026 only; computed as SUM of LineTotal for OrderDate in October 2026). All four are SUM of `LineTotal` filtered through the active OrderDate relationship.

## Wrap-up

- Saved as `Meridian-L1-M06.pbix`.
- What you built: auto date/time is off for this file and for new files; a DAX calculated `Dates` table (2022–2026, 14 columns including FiscalYear, FiscalQuarter and FiscalYearLabel) marked as the date table, with month and day names sorted by number and a `Calendar` hierarchy; an active OrderDate and an inactive ShipDate relationship.
- What's next: Module 7 opens this file and builds Meridian's first twelve measures. Module 7 expects the table to be named exactly `Dates`, marked as a date table, with the `Calendar` hierarchy (Module 8 puts it on the X-axis of the revenue line chart), and with the inactive ShipDate relationship in place.

## Stretch goals

1. **Build the same table in Power Query M.** **Home → Transform data → Home → New source → Blank query**. **Home → Advanced Editor**, replace the contents with the code below (also in `snippets/dates.m`), click **Done**, rename the query `Dates_M`, right-click it and clear **Enable load**, then **Close & Apply**. Compare it in the editor with `Dates_csv`: same 1,826 rows, same columns. — *Answer:*

```m
let
    StartDate = #date(2022, 1, 1),
    EndDate = #date(2026, 12, 31),
    DayCount = Duration.Days(EndDate - StartDate) + 1,
    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    AsTable = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}),
    Typed = Table.TransformColumnTypes(AsTable, {{"Date", type date}}),
    Year = Table.AddColumn(Typed, "Year", each Date.Year([Date]), Int64.Type),
    Quarter = Table.AddColumn(Year, "Quarter", each "Q" & Text.From(Date.QuarterOfYear([Date])), type text),
    YearQuarter = Table.AddColumn(Quarter, "YearQuarter", each Text.From([Year]) & "-" & [Quarter], type text),
    MonthNumber = Table.AddColumn(YearQuarter, "MonthNumber", each Date.Month([Date]), Int64.Type),
    MonthName = Table.AddColumn(MonthNumber, "MonthName", each Date.MonthName([Date]), type text),
    MonthShort = Table.AddColumn(MonthName, "MonthShort", each Date.ToText([Date], "MMM"), type text),
    YearMonth = Table.AddColumn(MonthShort, "YearMonth", each Date.ToText([Date], "yyyy-MM"), type text),
    DayOfWeek = Table.AddColumn(YearMonth, "DayOfWeek", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
    DayName = Table.AddColumn(DayOfWeek, "DayName", each Date.DayOfWeekName([Date]), type text),
    IsWeekend = Table.AddColumn(DayName, "IsWeekend", each [DayOfWeek] >= 6, type logical),
    FiscalYear = Table.AddColumn(IsWeekend, "FiscalYear", each if [MonthNumber] >= 10 then [Year] + 1 else [Year], Int64.Type),
    FiscalQuarter = Table.AddColumn(FiscalYear, "FiscalQuarter", each "FQ" & Text.From(Number.IntegerDivide(Number.Mod([MonthNumber] + 2, 12), 3) + 1), type text),
    FiscalYearLabel = Table.AddColumn(FiscalQuarter, "FiscalYearLabel", each "FY" & Text.From([FiscalYear]), type text)
in
    FiscalYearLabel
```

   Key differences from the DAX version: `List.Dates` needs a *count* of days, so `Duration.Days ( EndDate - StartDate ) + 1`; `Date.DayOfWeek` with `Day.Monday` returns 0 for Monday, hence `+ 1`; `Number.Mod` and `Number.IntegerDivide` replace `MOD` and `INT`. In M, `"MM"` means month and `"mm"` means minutes, so the format strings are case-sensitive.

2. **Make the end date follow the data.** Change the first line inside `ADDCOLUMNS` so the table always ends on 31 December of the last year with sales. — *Answer:* replace `DATE ( 2026, 12, 31 )` with `DATE ( YEAR ( MAX ( Sales[OrderDate] ) ), 12, 31 )`. Today that still gives 2026-12-31; when 2027 data arrives the table grows by itself. Keep the fixed start date so the table does not follow `Customers[BirthDate]`.

3. **Preview the inactive relationship.** Create a measure (**Home → New measure**) and put it beside `Sum of LineTotal` in a matrix by `Dates[YearMonth]` filtered to 2026. — *Answer:*

```dax
Revenue by Ship Date =
CALCULATE (
    SUM ( Sales[LineTotal] ),
    USERELATIONSHIP ( Sales[ShipDate], Dates[Date] )
)
```

   The two columns differ only in months with online sales that shipped across a month boundary. In **2026-10** the order-date value is $786,398.48 and the ship-date value is $782,615.86; **2026-11** shows blank by order date but **$34,992.01** by ship date (October orders that shipped in November). CALCULATE with one simple filter is the one Level 2 function we borrow in Level 1 (Module 10 and the capstone use it); copy it exactly; Level 2 Module 4 explains it. USERELATIONSHIP is Level 2 only.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "A table with the name 'Dates' already exists" when pressing Enter on the new table | The CSV query is still loading under the name Dates | Part B1: rename the query to `Dates_csv` and clear Enable load, Close & Apply, then retry |
| Mark as date table shows a red validation error | The Date column is not of type Date, has blanks, or has gaps or duplicates | Check the column type (Column tools → Data type → Date); confirm you used `CALENDAR` with whole years; make sure you selected `Date`, not `DateKey` or `YearMonth` |
| Month chart runs April, August, December… | `MonthName` is text and sorts alphabetically | Select `MonthName` → Column tools → Sort by column → `MonthNumber` (step 17) |
| Month names appear in another language | `FORMAT` uses the model's locale | Acceptable for this course; to force English use `FORMAT ( [Date], "MMMM", "en-US" )` |
| The ShipDate relationship is solid and OrderDate is dashed | You created ShipDate first, or ticked Make this relationship active | Manage relationships → edit each one so OrderDate is Active and ShipDate is not |
| Matrix shows a blank row / wrong totals under FiscalYearLabel | OrderDate relationship missing or inactive after Part B1 | Model view: confirm a solid line from `Sales[OrderDate]` to `Dates[Date]`; recreate it if needed |
| FY2027 appears in the matrix | Expected: October 2026 belongs to FY2027 | Nothing to fix; its value is $786,398.48 |
| `Year` or `FiscalYear` sums to a huge number in a visual | Default summarization is Sum for whole numbers | Column tools → Summarization → Don't summarize (step 12) |

## Answer key

All formulas used in this lab, in order:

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

Stretch 2 (data-driven end date), first argument of `ADDCOLUMNS`:

```dax
CALENDAR ( DATE ( 2022, 1, 1 ), DATE ( YEAR ( MAX ( Sales[OrderDate] ) ), 12, 31 ) )
```

Stretch 3 (preview measure):

```dax
Revenue by Ship Date =
CALCULATE (
    SUM ( Sales[LineTotal] ),
    USERELATIONSHIP ( Sales[ShipDate], Dates[Date] )
)
```

Stretch 1 (Power Query M) is the `let … in` block shown under Stretch goals and in `snippets/dates.m`.

Model settings expected at the end:

| Setting | Expected |
|---|---|
| Auto date/time (Current file and Global) | Off |
| Table `Dates` | DAX calculated table, 1,826 rows, 14 columns, marked as date table on `Date` |
| Query `Dates_csv` | Load disabled (or deleted) |
| Sort by column | MonthName/MonthShort → MonthNumber; DayName → DayOfWeek; FiscalYearLabel → FiscalYear |
| Hierarchy `Calendar` | Year > Quarter > MonthName |
| Relationships Sales ↔ Dates | OrderDate → Date active; ShipDate → Date inactive; both Many-to-one, Single |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | No date-hierarchy icons in the Data pane; saved file smaller than before |
| B | 1,826 rows; 522 weekend days; 2025-10-01 → FiscalYear 2026, FQ1; months in calendar order |
| C | Five relationships; ShipDate → Date listed as not Active |
| D | FY2026 = $12,961,664.15; FY2026 × Q4 = $2,990,922.43; calendar 2025 = $11,815,659.61; FY2027 = $786,398.48 |
