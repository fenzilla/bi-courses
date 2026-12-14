# Lab 05: Build the Meridian star schema

**Course:** Power BI · Level 1 · Module 05
**Time:** 60–75 minutes
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "I want to slice revenue by store, region, category and year and trust that the numbers add up. Right now every category shows the same total."
**You will build:** a star-schema model with Sales as the fact table related to Products, Stores, Customers and Dates, tidied up in Model view so that report building in Module 8 is fast and error-free.
**Start from:** `Meridian-L1-M04.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M05.pbix`

## Before you start

- Files needed: `Meridian-L1-M04.pbix`. If rejoining: `shared-data/data/L1-core/products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv`.
- Concepts from the lecture this lab exercises, in the same order:
  - Why a flat table double-counts (deck section 1, the double-count demo)
  - Facts, dimensions, grain (section 2)
  - Relationships: cardinality, cross-filter direction, active/inactive, autodetect, the relationship checklist (section 3)
  - Model view: hide, summarization, format strings, data categories, sort by column, display folders (section 4)
- Your Module 4 file contains these tables: **Products** (343 rows, with the merged Category Manager column), **Stores** (40), **Customers** (24,000), **Dates** (1,826), **Sales** (169,502), **StoreBudget2026** (480), **CategoryManager** (7, unless you already disabled its load in Lab 4), and the **DataFolder** parameter. The load-disabled queries from Modules 3–4 (`Products_Original`, `Customers_West/Central/East`, `SalesByStore`) are not tables and do not appear in Model view. There are no deliberately created relationships yet, but Power BI may have autodetected some.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop, **File → New**.
2. **Home → Get data → Text/CSV**, load each of `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv` with **Load** (not Transform). Rename the queries to **Products**, **Stores**, **Customers**, **Dates**, **Sales** (right-click the table in the Data pane → **Rename**).
3. Check the row counts in **Table view**: Products 343, Stores 40, Customers 24,000, Dates 1,826, Sales 169,502.
4. Confirm data types in Power Query (**Home → Transform data**): `Sales[OrderDate]`, `Sales[ShipDate]` and `Dates[Date]` must be **Date** (calendar icon), `Sales[ProductID]` and `Products[ProductID]` must be **Whole Number**, `LineTotal`, `LineCost`, `UnitPrice`, `Discount` must be **Decimal Number**. **Close & Apply**.
5. You will not have StoreBudget2026 or CategoryManager; skip the steps that mention them. Everything else works identically.

---

## Part A: See the problem (≈10 min)

### A1. Clear whatever Power BI guessed

1. Open `Meridian-L1-M04.pbix`. **File → Save as** → `Meridian-L1-M05.pbix` so the Module 4 file stays untouched.
2. Click the **Model view** icon (third icon on the left edge of the window). Look at the lines between the tables. Any line you see was created by autodetection, not by you.
3. **Home → Manage relationships**. The dialog lists every relationship in the model.
4. Select each row in turn and click **Delete** (confirm when asked). Repeat until the list is empty. If the list is already empty, nothing was detected; carry on.
5. Click **Close**. Model view should show the tables with no connecting lines.

> 📷 _Screenshot: Model view with seven table cards and no relationship lines._

### A2. Reproduce the double count

6. Switch to **Report view** (first icon on the left edge). On Page 1, insert a **Table** visual from the Visualizations pane.
7. In the Data pane, expand **Products** and tick **Category**. Expand **Sales** and tick **LineTotal**.
8. Read the table. There are seven category rows and a Total row.

> ✅ **Checkpoint A:** Every one of the seven categories shows **$50,613,219.96** (it may display without the currency symbol yet, as 50613219.96), and the Total row shows the same figure. This is the double-count problem: with no relationship, Category cannot filter Sales, so each row sums all 169,502 lines. If some rows differ, a relationship still exists; go back to **Manage relationships** and delete it.

9. Leave this table on the page. Do not touch it; it will correct itself in Part B.
10. Rename Page 1 to **Verify** (double-click the page tab).

---

## Part B: Build the star (≈20 min)

### B1. Remove the CategoryManager query from the model

CategoryManager was a seven-row lookup you merged into Products in Module 4. Its columns now live in Products, so the standalone table has no job in the model. Rather than relate it, stop loading it.

11. **Home → Transform data** to open Power Query.
12. In the Queries pane, right-click **CategoryManager** and untick **Enable load**. Click **Continue** on the warning about removing the table from the report. The query name turns italic, meaning it still runs (Products' merge step depends on it) but no table is created.
13. **Home → Close & Apply**. CategoryManager disappears from the Data pane and Model view. Products still has 343 rows and still has its manager column.

> If you skipped Module 4's merge and have no CategoryManager query, skip steps 11–13.

### B2. Create the four relationships

Build them in Model view by dragging from the **fact** column to the **dimension** column, so you get used to thinking "many points to one".

14. In **Model view**, drag the table cards so **Sales** is in the middle and **Products**, **Stores**, **Customers** and **Dates** surround it. Put **StoreBudget2026** off to one side.
15. In the **Sales** card, find **ProductID**. Drag it and drop it on **ProductID** in the **Products** card. A line appears with **\*** at Sales and **1** at Products.
16. Double-click the new line to open **Edit relationship**. Confirm: Cardinality **Many to one (\*:1)**, Cross-filter direction **Single**, **Make this relationship active** ticked. Click **Save** (or **OK**).
17. Drag **Sales[StoreID]** onto **Stores[StoreID]**. Double-click the line and confirm the same three settings.
18. Drag **Sales[CustomerID]** onto **Customers[CustomerID]**. Confirm the same three settings.
19. Drag **Sales[OrderDate]** onto **Dates[Date]**. Confirm the same three settings. Note that the column names differ; that is fine, Power BI relates values, not names.
20. **Home → Manage relationships**. Compare the list with this checklist. There must be exactly four rows, all Active.

| From (many) | To (one) | Columns | Direction | Active |
|---|---|---|---|---|
| Sales | Products | ProductID → ProductID | Single | Yes |
| Sales | Stores | StoreID → StoreID | Single | Yes |
| Sales | Customers | CustomerID → CustomerID | Single | Yes |
| Sales | Dates | OrderDate → Date | Single | Yes |

> 📷 _Screenshot: Manage relationships dialog with the four rows above, all ticked Active._

21. **Why StoreBudget2026 stays unrelated.** StoreBudget2026 is a second fact table at the store × month grain (480 rows = 40 stores × 12 months). It could be related to Stores, but it has no daily date to relate to Dates, so a Category × Year matrix would show budget on rows where it does not belong and invite wrong budget-versus-actual comparisons. Level 2 teaches the proper pattern (a month-level relationship and measures). For now leave it with no relationships. Optionally right-click the **StoreBudget2026** card header in Model view and choose **Hide in report view** so it does not distract report builders.

### B3. Watch the table heal

22. Go back to **Report view**, page **Verify**. The table from Part A now shows seven different numbers.

> ✅ **Checkpoint B:** The row **Water Sports** reads **$19,838,886.94** and the Total row still reads **$50,613,219.96**. Water Sports is 19,838,886.94 ÷ 50,613,219.96 = **39.20%** of revenue. If the categories are still identical, one of the four relationships is missing or inactive. If a category shows blank, the data types on the two key columns do not match (see Troubleshooting).

---

## Part C: Tidy up in Model view (≈25 min)

Do all of Part C in **Model view**, using the **Properties** pane on the right. Click a column inside a table card to select it; the pane shows **General**, **Formatting** and **Advanced** sections. The same settings are on the ribbon's **Column tools** tab if you prefer.

### C1. Hide the foreign keys in Sales

23. In the **Sales** card, hover over **ProductID** and click the **eye** icon that appears (or right-click → **Hide in report view**). The column greys out.
24. Repeat for **Sales[StoreID]** and **Sales[CustomerID]**.
25. Switch to **Report view** briefly: these three columns no longer appear under Sales in the Data pane. The readable versions (ProductName, StoreName, customer names) live in the dimensions. Relationships keep working on hidden columns. Return to **Model view**.

### C2. Turn off default summarization on IDs and numeric labels

26. Select **Products[ProductID]**. In **Properties → Advanced**, set **Summarize by** to **None**.
27. Repeat for **Sales[ProductID]** (even though it is hidden), **Dates[DateKey]**, **Dates[Year]**, **Dates[Quarter]**, **Dates[MonthNumber]**, **Dates[DayOfWeek]**, **Dates[FiscalYear]**. Tip: hold **Ctrl** and click several columns in the same table, then set the property once.
28. Leave **Sum** on **Sales[Quantity]**, **Sales[UnitPrice]**, **Sales[Discount]**, **Sales[LineTotal]**, **Sales[LineCost]** and the Products price columns; those are genuine measures.

> ✅ **Checkpoint C2:** In Report view, the sigma (Σ) icon is gone from Dates[Year] and Products[ProductID] in the Data pane. Dragging Dates[Year] into a new table visual lists 2022, 2023, 2024, 2025, 2026 instead of a sum.

### C3. Format strings

29. Select **Sales[LineTotal]**. In **Properties → Formatting**, set **Format** to **Currency**, choose the **$** symbol (**Currency format → $ English (United States)** or your local dollar), and set **Decimal places** to **2**.
30. Repeat for **Sales[LineCost]**, **Sales[UnitPrice]**, **Products[ListPrice]** and **Products[UnitCost]**.
31. Select **Sales[Discount]**. Set **Format** to **Percentage**, **Decimal places** 2. (Discount is stored as a fraction, 0 to 0.30, so 0.0729 displays as 7.29%.)
32. Select **Sales[Quantity]**. Keep **Whole number** and turn on the **Thousands separator**.

> ✅ **Checkpoint C3:** The table on the **Verify** page now shows **$50,613,219.96** in the Total row with a dollar sign and two decimals. A card visual of Sales[Discount] with the aggregation changed to **Average** (click the dropdown arrow on the field in the Values well → **Average**) reads **7.29%**. Delete the card afterwards.

### C4. Data categories for geography

33. Select **Stores[City]**. In **Properties → Advanced**, set **Data category** to **City**.
34. **Stores[State]** → **State or Province**. **Stores[Country]** → **Country**. **Stores[Latitude]** → **Latitude**. **Stores[Longitude]** → **Longitude**.
35. Also set **Stores[Latitude]** and **Stores[Longitude]** to **Summarize by: None** (you never want to add coordinates).
36. Optional: set **Customers[City]** → City and **Customers[State]** → State or Province, for customer maps later.

> 📷 _Screenshot: Stores[City] selected in Model view with Data category showing City; a small globe icon appears next to City in the Data pane._

### C5. Sort by column

37. Select **Dates[MonthName]**. In **Properties → Advanced**, set **Sort by column** to **MonthNumber**.
38. Select **Dates[MonthShort]** → **Sort by column: MonthNumber**.
39. Select **Dates[DayName]** → **Sort by column: DayOfWeek** (1 = Monday in Meridian's data).

> ✅ **Checkpoint C5:** In Report view, a clustered column chart with **Dates[MonthName]** on the X-axis and **Sales[LineTotal]** on the Y-axis runs January to December and peaks in June and July (the summer Camping and Water Sports season). Delete the chart afterwards or keep it on a scratch page.

### C6. Display folders

40. In the **Dates** card, hold **Ctrl** and select **Year**, **Quarter**, **YearQuarter**, **MonthNumber**, **MonthName**, **MonthShort**, **YearMonth**, **DayOfWeek**, **DayName**, **IsWeekend**. In **Properties → General**, type **Calendar** into **Display folder** and press Enter.
41. Select **FiscalYear** and **FiscalQuarter**; display folder **Fiscal**.
42. In the **Stores** card, select **City**, **State**, **Region**, **Country**, **Latitude**, **Longitude**; display folder **Location**.
43. In **Report view**, expand Dates in the Data pane: the columns now sit inside **Calendar** and **Fiscal** folders, with Date and DateKey loose at the top.

### C7. Arrange the star

44. Back in **Model view**, arrange the cards as a star: **Sales** in the centre, **Products** top-left, **Stores** top-right, **Customers** bottom-left, **Dates** bottom-right, **StoreBudget2026** off to the far right. Collapse cards you do not need to read (the arrow in the card header) so the star is easy to see.

> 📷 _Screenshot: Model view showing Sales in the middle with four relationship lines radiating to the dimensions, each marked 1 and *._

---

## Part D: Verify the model (≈10 min)

45. **Report view**, page **Verify**. Delete the Part A table (or keep it; it is now correct). Insert a **Matrix** visual.
46. Rows: **Products[Category]**. Columns: **Dates[Year]**. Values: **Sales[LineTotal]**.
47. Read the column total for **2025** and the row total for **Water Sports**.

> ✅ **Checkpoint D1:** The 2025 column total is **$11,815,659.61**. The Water Sports row total is **$19,838,886.94**. The Water Sports × 2025 cell is **$4,634,831.55**. The grand total is **$50,613,219.96**.

48. Insert a **Table** visual next to the matrix. Fields: **Stores[Region]** and **Sales[LineTotal]**.

> ✅ **Checkpoint D2:** Five rows. **Online $21,886,208.83**, West $9,223,765.26, East $8,720,854.58, Central $6,130,369.16, Mountain $4,652,022.13. Total $50,613,219.96.

49. Add a **Slicer** with **Dates[Year]**, select **2025**. The matrix and table both shrink to 2025 values (Online 2025 = $5,393,310.76). Clear the slicer. This is filter propagation: the filter flows from Dates into Sales and nowhere else.
50. Click a Products slicer test: add a slicer on **Products[Category]**, select **Water Sports**, and note that the Region table changes (filter flows Products → Sales, and the Region table reads Sales) while a slicer on **Stores[Format]** would still list all four formats (Sales does not filter Stores back, because direction is Single). Clear the slicers.

---

## Wrap-up

- **File → Save**. Confirm the name is `Meridian-L1-M05.pbix`.
- What you built: a star schema with four many-to-one, single-direction relationships from Sales to Products, Stores, Customers and Dates; CategoryManager removed from load; StoreBudget2026 parked unrelated; foreign keys hidden; IDs and calendar labels set to Don't summarize; currency and percent formats; geography categories on Stores; MonthName, MonthShort and DayName sorted correctly; display folders on Dates and Stores; and a Verify page that matches the answer key.
- What's next: Module 6 opens this file to replace dates.csv with a DAX date table, mark it as the date table, build the `Calendar` hierarchy, turn off auto date/time and create the inactive ShipDate relationship.

## Stretch goals

1. **Create the inactive ShipDate relationship.** In Model view drag **Sales[ShipDate]** onto **Dates[Date]**. Power BI creates it as inactive (dashed line) because an active Sales–Dates relationship already exists. Open **Manage relationships** and confirm the new row is unticked. Look at the Verify page. — *Answer:* Nothing changes. An inactive relationship carries no filters until a DAX measure activates it with USERELATIONSHIP, which Module 6 teaches. If you tick Active, Power BI refuses or deactivates the OrderDate one, because only one active path between two tables is allowed. Leave it inactive and save.
2. **Prove single direction.** Put a slicer on **Products[Category]** and a table of **Customers[LoyaltyTier]** (no measure). Select Water Sports. — *Answer:* The LoyaltyTier table still shows all tiers (None, Bronze, Silver, Gold). The filter travels Products → Sales but cannot leave Sales to reach Customers, because the Sales→Customers relationship is single direction and Sales is the many side. Add Sales[LineTotal] to the table and now the numbers change, because the measure is computed in Sales, where the filter does arrive.
3. **Check what autodetect would have done.** **File → Options and settings → Options → Current File → Data Load** and look at the **Autodetect new relationships after data is loaded** setting. Untick it for this file. — *Answer:* With the setting off, any new table you load in later modules arrives with no relationships, and you create them deliberately, which is the habit this module teaches. Module 6 adds a new Dates table and this setting prevents a surprise relationship on it.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Dragging Sales[OrderDate] onto Dates[Date] offers **Many to many** or says the relationship cannot be created | The two columns have different data types (Date vs Date/Time, or text), or Dates[Date] has duplicates | In Power Query set both columns to **Date**. Check Dates has 1,826 rows with **Remove duplicates** showing no change |
| Category rows show **(Blank)** with a large value | Keys do not match: ProductID is text in one table and a whole number in the other, or stray spaces in StoreID | Match the types in Power Query; use **Trim** on text keys. All 169,502 Sales rows should find a product |
| All categories still show the grand total after Part B | A relationship is inactive, or you created it on the wrong columns (e.g. ProductID → SKU) | **Manage relationships**: compare to the checklist, delete and recreate |
| **Sort by column** errors with "cannot be sorted because more than one value..." | The sort column is not unique per text value (e.g. sorting YearMonth by MonthNumber) | Only sort MonthName/MonthShort by MonthNumber and DayName by DayOfWeek |
| CategoryManager still appears as a table | **Enable load** was not unticked, or Close & Apply was not run | Repeat steps 11–13 |
| Map in Module 8 later misplaces stores | Data categories not set, or Latitude/Longitude still summing | Redo steps 33–35 |
| Numbers show without $ or with many decimals | Format set on the wrong column, or set in the visual rather than the model | Select the column in Model view and set the format in Properties → Formatting |

## Answer key

This lab uses no DAX or M formulas. The specification is the relationship checklist:

| From (many) | To (one) | Columns | Cardinality | Direction | Active |
|---|---|---|---|---|---|
| Sales | Products | ProductID → ProductID | Many to one | Single | Yes |
| Sales | Stores | StoreID → StoreID | Many to one | Single | Yes |
| Sales | Customers | CustomerID → CustomerID | Many to one | Single | Yes |
| Sales | Dates | OrderDate → Date | Many to one | Single | Yes |
| Sales | Dates | ShipDate → Date | Many to one | Single | **No** (stretch goal 1) |
| StoreBudget2026 | — | none | — | — | — |

Model settings:

| Setting | Columns |
|---|---|
| Hidden in report view | Sales[ProductID], Sales[StoreID], Sales[CustomerID]; optionally the StoreBudget2026 table |
| Summarize by: None | Products[ProductID], Sales[ProductID], Dates[DateKey], Dates[Year], Dates[Quarter], Dates[MonthNumber], Dates[DayOfWeek], Dates[FiscalYear], Stores[Latitude], Stores[Longitude] |
| Currency, $, 2 decimals | Sales[LineTotal], Sales[LineCost], Sales[UnitPrice], Products[ListPrice], Products[UnitCost] |
| Percentage, 2 decimals | Sales[Discount] |
| Whole number, thousands separator | Sales[Quantity] |
| Data category | Stores[City]=City, Stores[State]=State or Province, Stores[Country]=Country, Stores[Latitude]=Latitude, Stores[Longitude]=Longitude |
| Sort by column | Dates[MonthName] by MonthNumber, Dates[MonthShort] by MonthNumber, Dates[DayName] by DayOfWeek |
| Display folders | Dates: Calendar, Fiscal. Stores: Location |
| Not loaded | CategoryManager (Enable load off) |

Checkpoint values (Revenue = SUM of Sales[LineTotal]):

| Checkpoint | Expected |
|---|---|
| A: every category, no relationships | $50,613,219.96 |
| B: Water Sports, all years | $19,838,886.94 (39.20% of total) |
| C2: Dates[Year] in a table | 2022, 2023, 2024, 2025, 2026 (a list, not a sum) |
| C3: Average of Sales[Discount] | 7.29% |
| C5: LineTotal by MonthName | January first, December last; peak in June–July |
| D1: matrix Category × Year, 2025 total | $11,815,659.61 |
| D1: Water Sports × 2025 | $4,634,831.55 |
| D1: grand total | $50,613,219.96 |
| D2: Region Online | $21,886,208.83 |
| D2: Region West / East / Central / Mountain | $9,223,765.26 / $8,720,854.58 / $6,130,369.16 / $4,652,022.13 |
| Slicer Year = 2025, Region Online | $5,393,310.76 |
