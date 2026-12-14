# Lab 01: Multiple facts and tricky relationships

**Course:** Power BI · Level 2 · Module 01
**Time:** 90 minutes (Part A + B ≈ 50 min, Part C + D ≈ 40 min; split across two sessions if needed)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "I want returns, monthly targets, stock on hand and the store org chart in the same report as revenue, so that one Region slicer moves everything. Finance says target attainment for 2025 was about 94%; prove it."
**You will build:** a four-fact model (Sales, Returns, Targets, Inventory) sharing the Products, Stores, Customers and Dates dimensions, plus a seven-row Category dimension that bridges Products and Targets, an Employees table with a flattened parent-child hierarchy, and the first measures on each new fact.
**Start from:** `Meridian-L1-Capstone.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M01.pbix`

## Before you start

- Files needed (all in `shared-data/data/L2-analyst/`): `returns.csv` (12,937 rows), `targets_monthly.csv` (16,800), `employees.csv` (255), `stores_with_managers.csv` (40), `inventory_snapshots.csv` (147,320).
- Concepts from the lecture this lab exercises, in the same order:
  - Multi-fact star, conformed dimensions, facts never relate to facts (deck section 1) → Part A
  - Grain, the Targets problem, the Category bridge (sections 1–2) → Part B
  - Role-playing dates, parent-child hierarchy with PATH / PATHLENGTH (section 4) → Parts A and C
  - The blank row (section 3) → Part C and Stretch goal 1
  - Semi-additive preview and model documentation (section 5) → Part D
- Your capstone file contains **Sales** (169,502 rows) related many-to-one, single direction, to **Products** (343), **Stores** (40), **Customers** (24,000) and **Dates** (DAX calculated table, 2022-01-01 to 2026-12-31, marked as date table, fiscal year starting 1 October); an inactive `Sales[ShipDate] → Dates[Date]` relationship; and a `_Measures` table with at least Total Revenue, Total Cost, Gross Margin, Margin %, Units Sold, Order Count, Average Order Value and Customer Count. Part A also needs **Line Count**; step A9 tells you how to add it if it is missing.

### Rejoining if you don't have the previous file

Follow `powerbi/level-2/starter/README.md` (about 20 minutes): it loads the five Level 1 tables, creates the four relationships, pastes the DAX date table and marks it, and creates the core measures with their DAX. Then come back here. Nothing in this lab depends on the capstone's report pages.

---

## Part A: Returns, the second fact (≈20 min)

### A1. Load and inspect

1. Open `Meridian-L1-Capstone.pbix`. **File → Save as** → `Meridian-L2-M01.pbix`.
2. **Home → Get data → Text/CSV**. Browse to `shared-data/data/L2-analyst/returns.csv`, click **Open**, then **Transform Data** (not Load).
3. In the Power Query editor, rename the query **Returns** (Query Settings pane on the right → Name).
4. Check data types by the icon in each column header: `ReturnDate` must be **Date** (calendar icon), `ProductID` **Whole Number**, `ReturnQuantity` **Whole Number**, `RefundAmount` **Decimal Number**, everything else **Text**. Fix any that differ by clicking the icon and choosing the type.
5. **Home → Close & Apply**.
6. In **Table view**, select Returns and read the row count in the status bar.

> 📷 _Screenshot: Table view with Returns selected and "12,937 rows" in the status bar._

### A2. Relate Returns to the four dimensions, not to Sales

7. Open **Model view**. If Power BI autodetected any relationship touching Returns, check it against the list below and delete anything else (**Home → Manage relationships** → select → **Delete**). In particular, delete any relationship between `Returns[OrderLineID]` and `Sales[OrderLineID]`.
8. Create four relationships by dragging the Returns column onto the dimension column (or **Home → Manage relationships → New relationship**):

   | From (many) | To (one) | Cardinality | Cross-filter | Active |
   |---|---|---|---|---|
   | `Returns[ProductID]` | `Products[ProductID]` | Many to one (*:1) | Single | Yes |
   | `Returns[StoreID]` | `Stores[StoreID]` | Many to one (*:1) | Single | Yes |
   | `Returns[CustomerID]` | `Customers[CustomerID]` | Many to one (*:1) | Single | Yes |
   | `Returns[ReturnDate]` | `Dates[Date]` | Many to one (*:1) | Single | Yes |

   The last one is active even though Sales already has a relationship to Dates: Returns is a different table, so it gets its own active path. Do **not** relate `Returns[OrderLineID]` to `Sales[OrderLineID]`. It would be a one-to-one relationship between two fact tables. It adds nothing the shared dimensions do not already provide, and it would let a filter on Returns silently filter Sales (and vice versa). Compare the two facts with measures instead.

9. Hide the keys on the many side: right-click each of `Returns[ProductID]`, `Returns[StoreID]`, `Returns[CustomerID]` → **Hide in report view**. Leave `OrderLineID` visible (it is a degenerate dimension: an identifier with no table of its own).

> 📷 _Screenshot: Model view with Returns below Sales, four solid lines from Returns to Products, Stores, Customers and Dates, each marked * and 1._

### A3. Measures

10. Select `_Measures` in the Data pane, then **Table tools → New measure** (or **Modeling → New measure**). Create each of the following, pressing Enter after each. Set the format in **Measure tools**: Whole number with thousands separator for counts, Currency 2 decimals for amounts, Percentage 2 decimals for rates. If **Line Count** is missing from your `_Measures` table, create it first.

```dax
Line Count =
COUNTROWS ( Sales )
```

```dax
Return Count =
COUNTROWS ( Returns )
```

```dax
Refund Amount =
SUM ( Returns[RefundAmount] )
```

```dax
Return Rate =
DIVIDE ( [Return Count], [Line Count] )
```

11. Keep the names exactly as written: Module 08 and Module 11 use `Refund Amount` by name (Module 11 adds `Net Revenue = [Total Revenue] - [Refund Amount]` on a Git branch, so do not create it today).
12. **Report view** → add a new page named **Returns**. Add three **Card** visuals: Return Count, Refund Amount, Return Rate.

> ✅ **Checkpoint A1:** Cards read **Return Count 12,937**, **Refund Amount $2,828,135.51**, **Return Rate 7.63%**. Method: row count of `returns.csv`; SUM of `RefundAmount`; 12,937 ÷ 169,502 = 0.076324.

### A4. Returns by category

13. Add a **Matrix**. Rows: `Products[Category]`. Values: `Return Count`, `Line Count`, `Return Rate`, `Refund Amount`. Sort by Return Rate descending (click the column header).

> ✅ **Checkpoint A2:** Matrix matches the "Returns by category" table in REFERENCE_NUMBERS:
>
> | Category | Return Count | Line Count | Return Rate | Refund Amount |
> |---|---|---|---|---|
> | Footwear | 3,836 | 24,763 | 15.49% | $668,830.25 |
> | Apparel | 3,785 | 27,737 | 13.65% | $624,662.79 |
> | Hiking | 1,369 | 23,671 | 5.78% | $252,531.22 |
> | Accessories | 1,285 | 24,886 | 5.16% | $130,615.96 |
> | Camping | 1,112 | 22,893 | 4.86% | $328,594.28 |
> | Water Sports | 836 | 21,808 | 3.83% | $669,341.16 |
> | Climbing | 714 | 23,744 | 3.01% | $153,559.85 |
> | **Total** | **12,937** | **169,502** | **7.63%** | **$2,828,135.51** |
>
> Category reaches Returns through Products and Sales through Products, so one Category row filters both facts. If Return Count shows 12,937 on every row, the Returns → Products relationship is missing.

14. Add a **Slicer** on `Dates[Year]` and select 2025. Return Count should read **2,982** and Return Rate **7.51%** (returns dated by ReturnDate in 2025 = 2,982; lines dated by OrderDate in 2025 = 39,694; computed with pandas). Note the subtlety: the two facts are filtered by different date columns. Clear the slicer.

---

## Part B: Targets and the Category bridge (≈30 min)

### B1. Load Targets

15. **Home → Get data → Text/CSV** → `targets_monthly.csv` → **Transform Data**. Rename the query **Targets**. Check types: `TargetDate` **Date**, `Year` and `Month` **Whole Number**, `TargetRevenue` **Decimal Number**, `StoreID` and `Category` **Text**. **Close & Apply**.
16. In Table view confirm **16,800 rows** (40 stores × 7 categories × 60 months, January 2022 to December 2026).

### B2. See the problem

17. Open **Model view**. Try to drag `Targets[Category]` onto `Products[Category]`. Power BI opens the relationship dialog with cardinality **Many to many (*:*)** and a warning, because Category repeats on both sides. Click **Cancel**. This is the grain mismatch from the lecture: Targets is at category grain, Products is at product grain, and there is no table at category grain.

### B3. Build the Category dimension

18. **Modeling → New table** (in Report or Table view; in Model view the button is on the Home tab). Paste and press Enter:

```dax
Category =
DISTINCT ( Products[Category] )
```

   A seven-row table named **Category** with one column, **Category**, appears in the Data pane. It is refreshed with the model, so a new category added to Products appears automatically.

   *Power Query alternative (same result):* in the Power Query editor right-click **Products → Reference**, rename it **Category**, right-click the Category column → **Remove Other Columns**, then **Home → Remove Rows → Remove Duplicates**, **Close & Apply**. Use this version if the model may later move to DirectQuery. Do one or the other, not both.

19. Model view: drag `Products[Category]` onto `Category[Category]`. Confirm **Many to one (*:1)**, from Products to Category, cross-filter **Single**, active. Now Category filters Products, and Products filters Sales.
20. Create the three Targets relationships:

   | From (many) | To (one) | Cardinality | Cross-filter | Active |
   |---|---|---|---|---|
   | `Targets[Category]` | `Category[Category]` | Many to one (*:1) | Single | Yes |
   | `Targets[StoreID]` | `Stores[StoreID]` | Many to one (*:1) | Single | Yes |
   | `Targets[TargetDate]` | `Dates[Date]` | Many to one (*:1) | Single | Yes |

21. Hide `Targets[StoreID]`, `Targets[Category]`, `Targets[Year]` and `Targets[Month]` (use `Dates` for years and months so that all facts share one axis). Hide `Products[Category]`? **No**: later modules write DAX against it and the capstone report uses it. Instead, select `Products[Category]` in Model view and in the **Properties** pane type this **Description**: "Attribute of Products. For visuals that mix Sales and Targets use Category[Category] instead."

> 📷 _Screenshot: Model view with the small Category table between Products and Targets, both lines pointing into it with the 1 on the Category side._

### B4. Measures and verification

22. In `_Measures`, create:

```dax
Target Revenue =
SUM ( Targets[TargetRevenue] )
```

```dax
Attainment % =
DIVIDE ( [Total Revenue], [Target Revenue] )
```

   Format Target Revenue as Currency 0 decimals (targets are whole dollars) and Attainment % as Percentage 2 decimals.

23. New page **Targets**. Add a **Table** visual: `Dates[Year]`, `Target Revenue`, `Total Revenue`, `Attainment %`.

> ✅ **Checkpoint B1:** Table matches "Target vs actual by year" in REFERENCE_NUMBERS:
>
> | Year | Target Revenue | Total Revenue | Attainment % |
> |---|---|---|---|
> | 2022 | $9,437,682 | $8,207,620.96 | 86.97% |
> | 2023 | $10,542,629 | $9,366,952.25 | 88.85% |
> | 2024 | $11,456,056 | $10,465,846.94 | 91.36% |
> | 2025 | $12,578,883 | $11,815,659.61 | 93.93% |
> | 2026 | $13,252,487 | $10,757,140.20 | 81.17% |
> | **Total** | **$57,267,737** | **$50,613,219.96** | **88.38%** |
>
> Marcus's "about 94%" for 2025 is confirmed. 2026 looks low only because targets run to December while sales stop at 31 October; January–October 2026 targets total $11,440,687, giving 94.03% (computed with pandas; Module 6 teaches the DAX for like-for-like comparison).

24. Add a second **Table**: `Category[Category]`, `Target Revenue`, `Total Revenue`, `Attainment %`.

> ✅ **Checkpoint B2:** Every category row shows its own target and actual (computed with pandas: SUM of TargetRevenue and SUM of LineTotal grouped by category):
>
> | Category | Target Revenue | Total Revenue | Attainment % |
> |---|---|---|---|
> | Accessories | $3,158,291 | $2,805,470.07 | 88.83% |
> | Apparel | $5,756,404 | $5,172,548.28 | 89.86% |
> | Camping | $8,439,453 | $7,476,682.82 | 88.59% |
> | Climbing | $6,288,292 | $5,572,667.55 | 88.62% |
> | Footwear | $5,480,534 | $4,873,053.34 | 88.92% |
> | Hiking | $5,488,731 | $4,873,910.96 | 88.80% |
> | Water Sports | $22,656,032 | $19,838,886.94 | 87.57% |

25. Now the demonstration from the lecture. Copy the second table (Ctrl+C, Ctrl+V), and in the copy replace `Category[Category]` with `Products[Category]` on the rows.

> ✅ **Checkpoint B3:** In the copy, Total Revenue still splits correctly by category, but **Target Revenue shows $57,267,737 on every row** and Attainment % is therefore wrong everywhere. Products can filter Sales but has no relationship path to Targets, so Targets is unfiltered. Keep this visual for a moment, then delete it so nobody copies it; the description you wrote in step 21 explains the rule to future report builders.

26. Add a **Slicer** on `Category[Category]`, select Water Sports, and watch both tables respond: Target Revenue $22,656,032 and Total Revenue $19,838,886.94. One slicer now drives two facts through the shared dimension. Clear the slicer.

---

## Part C: Employees and the store managers (≈20 min)

### C1. Replace Stores with the version that has managers

27. **Home → Transform data**. Select the **Stores** query. In **Applied Steps** click the gear icon next to **Source**. Change the file path to `shared-data/data/L2-analyst/stores_with_managers.csv` and click **OK**. The columns are identical to `stores.csv` plus **ManagerEmployeeID** at the end; every downstream step still applies. Check 40 rows and that ManagerEmployeeID is **Text**.

   *Alternative if your Stores query has heavy transformations you do not want to disturb:* load `stores_with_managers.csv` as a new query named **StoreManagers**, right-click it → untick **Enable load**, then in Stores use **Home → Merge Queries** on StoreID (Left Outer), expand only ManagerEmployeeID.

### C2. Load Employees and relate to Stores

28. **Home → New Source → Text/CSV** → `employees.csv`. Rename **Employees**. Types: `HireDate` **Date**, everything else **Text**. **Close & Apply**. Confirm **255 rows**.
29. Model view: drag `Employees[StoreID]` onto `Stores[StoreID]`. Confirm **Many to one (*:1)**, Single, active.
30. Do **not** relate `Stores[ManagerEmployeeID]` to `Employees[EmployeeID]`. It would be a second relationship between the same two tables; Power BI would make it inactive, and it would create an ambiguous path. Stretch goal 2 shows how to get the manager's name without it.
31. In `_Measures`:

```dax
Employee Count =
COUNTROWS ( Employees )
```

32. New page **Org**. Add a **Table**: `Stores[StoreName]`, `Employee Count`. Sort by Employee Count descending.

> ✅ **Checkpoint C1:** Total is **255**. The first row is labelled **(Blank)** with **7** employees. This is the blank row from the lecture: the CEO, the VP Retail Operations and the five regional managers have no StoreID, so Power BI adds a virtual blank row to Stores to hold them. It is correct and informative, not an error. Each real store has between 4 and 9 employees (computed with pandas: count of employees grouped by StoreID). Add a Description to Employees: "One row per employee. Seven head-office employees have no StoreID and appear under (Blank) store."

### C3. Flatten the parent-child hierarchy

33. In **Table view** select **Employees**, then **Table tools → New column**:

```dax
Path =
PATH ( Employees[EmployeeID], Employees[ManagerID] )
```

34. Scroll to Dana Whitfield (E0001): Path is `E0001`. Marcus Oyelaran (E0002): `E0001|E0002`. A store manager shows four IDs, an associate five.
35. Another new column:

```dax
Level =
PATHLENGTH ( Employees[Path] )
```

36. Set `Level` summarization to **Don't summarize** (Column tools → Summarization) so that it is not summed by accident.
37. On the Org page, add a **Table**: `Employees[Level]`, `Employee Count`. Add a **Card** with `Employees[Level]`; in the Values well change the aggregation to **Maximum** (click the dropdown arrow on the field).

> ✅ **Checkpoint C2:** Maximum Level = **5** (REFERENCE_NUMBERS: deepest hierarchy depth). Employee Count by level: **1, 1, 5, 40, 208** (computed with pandas by walking ManagerID to the root: CEO; VP; five regional managers; 39 store managers plus the E-commerce Manager; 208 associates, senior associates, gear specialists and assistant managers). The longest Path is 29 characters.

---

## Part D: Inventory snapshots, the semi-additive warning (≈15 min)

38. **Home → Get data → Text/CSV** → `inventory_snapshots.csv` → **Transform Data**. Rename **Inventory**. Types: `SnapshotDate` **Date**, `ProductID`, `UnitsOnHand`, `ReorderPoint` **Whole Number**, `StoreID` **Text**. **Close & Apply**. Confirm **147,320 rows** (2,540 store × product combinations × 58 month-ends).
39. Model view: relate `Inventory[StoreID] → Stores[StoreID]`, `Inventory[ProductID] → Products[ProductID]`, `Inventory[SnapshotDate] → Dates[Date]`, all Many to one, Single, active. Hide the three key columns.
40. In `_Measures`, create the naive measure with the warning in its name:

```dax
Units On Hand (naive, do not use) =
SUM ( Inventory[UnitsOnHand] )
```

41. New page **Inventory**. Add a **Matrix**: Rows `Dates[Year]` then `Dates[MonthName]` (two fields; expand to the next level with the forked-arrow icon in the visual header), Values the naive measure. If MonthName sorts alphabetically, select `Dates[MonthName]` in the Data pane → **Column tools → Sort by column → MonthNumber**.

> ✅ **Checkpoint D:** Month rows are right: **October 2026 = 134,219**, **January 2026 = 109,641** (REFERENCE_NUMBERS). But the **2026 subtotal = 1,810,662** and the **grand total = 9,892,629**, which is more units than Meridian has ever stocked (computed with pandas: SUM of UnitsOnHand grouped by year and overall; REFERENCE_NUMBERS gives the grand total). Units on hand is semi-additive: it adds across stores and products, not across time. Module 6 replaces this measure with a closing-balance pattern (LASTNONBLANKVALUE). Add a Description to the measure: "Wrong across time. Replaced in Module 6."

42. Prove the "adds across stores" half: add a **Bar chart** of the naive measure by `Stores[Region]` with a slicer on `Dates[YearMonth]` set to 2026-10. Online (WEB) holds about **42.3%** of the 134,219 units (REFERENCE_NUMBERS). Within one snapshot month the SUM is correct.

---

## Documentation (≈5 min)

43. In Model view, select each new table and write a one-sentence **Description** in the Properties pane stating its grain:
    - Returns: "One row per return event, dated by ReturnDate. Refers to a Sales order line but is not related to Sales."
    - Targets: "One row per store, category and month (TargetDate = 1st of month). Reaches Sales only through Category, Stores and Dates."
    - Category: "Shared dimension of 7 categories (DISTINCT of Products[Category]). Use this, not Products[Category], when a visual mixes Sales and Targets."
    - Inventory: "Month-end stock per store and product. Semi-additive: never sum across months."
44. Create display folders in `_Measures`: select a measure → Properties → **Display folder**: `Returns` (Return Count, Refund Amount, Return Rate), `Targets` (Target Revenue, Attainment %), `Org` (Employee Count), `Inventory` (the naive measure).

## Wrap-up

- Save as `Meridian-L2-M01.pbix`.
- What you built: a model with four fact tables sharing conformed dimensions; a Category bridge that lets one slicer drive Sales and Targets; a flattened Employees hierarchy (Path, Level); eight new measures with verified values; descriptions and display folders.
- What's next: Module 02 opens this file and goes back into Power Query for M functions, error handling and query folding. It expects Returns, Targets, Category, Employees and Inventory related exactly as in the Answer key relationship table.

## Stretch goals

1. **Force a (Blank) row.** In Power Query, select Products, click the filter arrow on `ProductName`, untick **Expedition Paddle 330** (ProductID 1166), **Close & Apply**. On the Returns page the category matrix now has an eighth row **(Blank)**. — *Answer:* with `Total Revenue` added to the matrix, the (Blank) row shows **$803,626.14** (REFERENCE_NUMBERS top-10 products), **13** returns and **455** sales lines (computed with pandas). Total Revenue's grand total is unchanged at $50,613,219.96: the orphan rows are still counted, only unlabelled. Remove the filter step afterwards and re-apply; the row disappears. Note that if you had used a native many-to-many relationship the orphan rows would have vanished with no (Blank) warning.
2. **Store manager name without a second relationship.** On Stores, create a calculated column. — *Answer:*

```dax
Store Manager =
LOOKUPVALUE (
    Employees[FullName],
    Employees[EmployeeID], Stores[ManagerEmployeeID]
)
```

   LOOKUPVALUE returns the FullName of the row whose EmployeeID matches, with no relationship involved. Add it to the Org page table. WEB's manager is the E-commerce Manager (E0248). Module 3 explains why this is a row-context calculation.
3. **Return rate by year.** Add a table of `Dates[Year]`, `Return Count`, `Line Count`, `Return Rate`. — *Answer:* 2022 7.13% (1,991 / 27,933), 2023 7.72% (2,466 / 31,924), 2024 7.71% (2,758 / 35,749), 2025 7.51% (2,982 / 39,694), 2026 8.01% (2,740 / 34,202); computed with pandas. Explain to Marcus why each year's rate mixes return-date returns with order-date lines, and what you would need (a Returns[OrderDate] column via merge plus an inactive relationship and USERELATIONSHIP) to align them.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Return Count shows 12,937 on every category row | Returns → Products relationship missing or inactive | Model view: create `Returns[ProductID] → Products[ProductID]`, Many to one, active |
| Dragging `Targets[Category]` to `Products[Category]` offers only Many to many | Expected: Category is not unique in Products | Cancel; build the Category table (step 18) and relate both tables to it |
| Target Revenue is the same on every row of a category table | Rows use `Products[Category]` instead of `Category[Category]` | Replace the row field with `Category[Category]` |
| "You can't create a relationship… because one of the columns must have unique values" | Trying to relate Returns to Sales on OrderLineID or Stores to Employees twice | Don't; use measures (Returns) or LOOKUPVALUE (manager name) |
| PATH returns an error about a parent that does not exist | ManagerID typed as number, or a trailing space, or the column was renamed | Both columns must be Text; check no cleaning step altered IDs; `employees.csv` itself is clean |
| An eighth (Blank) row appears in a Returns or Inventory visual by Category | A fact key has no match in Products (did you leave the stretch-goal filter on?) | Remove the Power Query filter on Products; otherwise investigate the key values |
| Attainment % shows blank for Nov and Dec 2026 | Expected: targets exist, sales do not | DIVIDE returns blank for 0 ÷ target; Module 6 handles partial-year comparison |

## Answer key

Relationships created in this lab (all Many to one, Single direction, active):

| From (many) | To (one) | Key |
|---|---|---|
| Returns | Products | ProductID |
| Returns | Stores | StoreID |
| Returns | Customers | CustomerID |
| Returns | Dates | ReturnDate → Date |
| Products | Category | Category |
| Targets | Category | Category |
| Targets | Stores | StoreID |
| Targets | Dates | TargetDate → Date |
| Employees | Stores | StoreID |
| Inventory | Stores | StoreID |
| Inventory | Products | ProductID |
| Inventory | Dates | SnapshotDate → Date |

Deliberately **not** created: Returns → Sales (OrderLineID), Stores → Employees (ManagerEmployeeID), Targets → Products (Category).

All formulas used in this lab, in order:

```dax
// Part A (in _Measures)
Line Count =
COUNTROWS ( Sales )

Return Count =
COUNTROWS ( Returns )

Refund Amount =
SUM ( Returns[RefundAmount] )

Return Rate =
DIVIDE ( [Return Count], [Line Count] )

// Part B: calculated table (Modeling → New table)
Category =
DISTINCT ( Products[Category] )

// Part B (in _Measures)
Target Revenue =
SUM ( Targets[TargetRevenue] )

Attainment % =
DIVIDE ( [Total Revenue], [Target Revenue] )

// Part C (in _Measures)
Employee Count =
COUNTROWS ( Employees )

// Part C: calculated columns on Employees
Path =
PATH ( Employees[EmployeeID], Employees[ManagerID] )

Level =
PATHLENGTH ( Employees[Path] )

// Part D (in _Measures)
Units On Hand (naive, do not use) =
SUM ( Inventory[UnitsOnHand] )

// Stretch goal 2: calculated column on Stores
Store Manager =
LOOKUPVALUE (
    Employees[FullName],
    Employees[EmployeeID], Stores[ManagerEmployeeID]
)
```

Checkpoint values:

| Checkpoint | Expected | Source / method |
|---|---|---|
| A1 Return Count | 12,937 | REFERENCE_NUMBERS |
| A1 Refund Amount | $2,828,135.51 | REFERENCE_NUMBERS |
| A1 Return Rate | 7.63% | 12,937 ÷ 169,502 |
| A2 Footwear return rate | 15.49% (3,836 / 24,763) | REFERENCE_NUMBERS returns by category |
| A2 Apparel refunds | $624,662.79 | REFERENCE_NUMBERS |
| A2 (2025 slicer) Return Count | 2,982; rate 7.51% | pandas: returns with ReturnDate in 2025 ÷ 39,694 lines |
| B1 Attainment 2025 | 93.93% ($11,815,659.61 / $12,578,883) | REFERENCE_NUMBERS |
| B1 Attainment 2026 | 81.17% (94.03% for Jan–Oct targets of $11,440,687) | REFERENCE_NUMBERS; pandas for Jan–Oct |
| B1 Target Revenue total | $57,267,737; overall attainment 88.38% | pandas: SUM of TargetRevenue |
| B2 Water Sports target / attainment | $22,656,032 / 87.57% | pandas |
| B3 Target Revenue via Products[Category] | $57,267,737 on every row | no filter path |
| C1 Employee Count | 255; (Blank) store = 7 | REFERENCE_NUMBERS; pandas: employees with empty StoreID |
| C2 Max Level | 5; counts 1 / 1 / 5 / 40 / 208 | REFERENCE_NUMBERS; pandas |
| D Units On Hand Oct 2026 / Jan 2026 | 134,219 / 109,641 | REFERENCE_NUMBERS |
| D naive 2026 subtotal / grand total | 1,810,662 / 9,892,629 | pandas / REFERENCE_NUMBERS |
| D WEB share of Oct 2026 units | 42.3% | REFERENCE_NUMBERS |
| Stretch 1 (Blank) revenue | $803,626.14; 13 returns; 455 lines | REFERENCE_NUMBERS top 10; pandas |
