# Level 3 starter: reach the Level 2 end state in 30 minutes

Use this if you are joining at Level 3, or you do not have `Meridian-L2-Capstone.pbip`. It produces a Power BI Project with the model every Level 3 lab assumes: the Level 1 star schema plus the Level 2 facts (Returns, Targets, Inventory), the Employees and `Security Region Access` tables, a `Category` bridge, the `Time Calculations` calculation group, the three Level 2 RLS roles (**Region Manager**, **Store Manager**, **Executive**) and the core measures in `_Measures`. It does not rebuild the five capstone report pages, the field parameters or the what-if parameter; no Level 3 lab needs them.

**Save as:** `Meridian-L2-Capstone.pbip` (so that Lab 1's "Start from" line is true), then open `powerbi/level-3/module-01-enterprise-architecture/lab.md`.
**Files:** `shared-data/data/L1-core/` (`products.csv`, `stores.csv`, `customers.csv`, `sales_all.csv`) and `shared-data/data/L2-analyst/` (`returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`, `security_region_access.csv`).

Budget: Step 1 ≈ 12 min (it is the Level 2 starter), Steps 2–6 ≈ 18 min.

## Step 1: The Level 1 model (≈12 min)

Follow `powerbi/level-2/starter/README.md` Steps 1–4 exactly. You finish with Products, Stores, Customers, Sales, a DAX `Dates` table marked as a date table (fiscal year starting 1 October), five relationships (ShipDate inactive) and twelve measures in `_Measures`. Do **not** do its Step 5 (save as pbix); keep the file open and continue here.

> ✅ **Checkpoint 1:** Total Revenue **$50,613,219.96**, Order Count **108,695**, Dates **1,826** rows.

## Step 2: Level 2 tables (≈5 min)

1. **Home → Get data → Text/CSV** for each file in `shared-data/data/L2-analyst/`: `returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv`, `security_region_access.csv`. Click **Transform data** on the last one so the Power Query editor opens with all five queries.
2. Rename the queries **Returns**, **Targets**, **Inventory**, **Employees**, **Security Region Access** (the Level 2 name; Level 3 Modules 5, 6 and 10 look for it).
3. Check types: `Returns[ReturnDate]`, `Targets[TargetDate]`, `Inventory[SnapshotDate]`, `Employees[HireDate]` = **Date**; `Returns[RefundAmount]`, `Targets[TargetRevenue]` = **Decimal Number**; `Returns[ReturnQuantity]`, `Inventory[UnitsOnHand]`, `Inventory[ReorderPoint]`, `Employees[EmployeeID]`, `Employees[ManagerID]` = **Whole Number**. **Close & Apply**.
4. **Modeling → New table**:

```dax
Category = DISTINCT ( Products[Category] )
```

> ✅ **Checkpoint 2:** Row counts: Returns **12,937**, Targets **16,800**, Inventory **147,320**, Employees **255**, Security Region Access **7**, Category **7**.

## Step 3: Relationships (≈4 min)

In **Model view**, create each relationship below (drag the many-side column onto the one-side column). Every one is **Many to one**, **Single** direction, active unless stated. Delete anything Power BI autodetected that is not in this list, and make sure nothing is bidirectional.

| From (many) | To (one) |
|---|---|
| `Returns[ProductID]` | `Products[ProductID]` |
| `Returns[StoreID]` | `Stores[StoreID]` |
| `Returns[CustomerID]` | `Customers[CustomerID]` |
| `Returns[ReturnDate]` | `Dates[Date]` |
| `Targets[StoreID]` | `Stores[StoreID]` |
| `Targets[TargetDate]` | `Dates[Date]` |
| `Targets[Category]` | `Category[Category]` |
| `Products[Category]` | `Category[Category]` |
| `Inventory[StoreID]` | `Stores[StoreID]` |
| `Inventory[ProductID]` | `Products[ProductID]` |
| `Inventory[SnapshotDate]` | `Dates[Date]` |
| `Employees[StoreID]` | `Stores[StoreID]` |

`Security Region Access` relates to nothing, and **Returns is not related to Sales** (Level 2 Module 1's rule: facts never relate to facts; `Returns[OrderLineID]` stays as a lookup key for `LOOKUPVALUE`). Hide the foreign keys on Returns, Targets, Inventory and Employees (right-click → **Hide in report view**).

> ✅ **Checkpoint 3:** A table of `Category[Category]` with `SUM ( Targets[TargetRevenue] )` and `Total Revenue` shows different numbers per row (Water Sports revenue **19,838,886.94**), not the same total repeated.

## Step 4: Level 2 measures (≈5 min)

Select `_Measures`, then **Table tools → New measure** for each line (one at a time). Format money as Currency 2 dp, ratios as Percentage 2 dp, counts as Whole number.

```dax
Total Refunds = SUM ( Returns[RefundAmount] )
Return Count = COUNTROWS ( Returns )
Net Revenue = [Total Revenue] - [Total Refunds]
Return Rate % = DIVIDE ( [Return Count], [Line Count] )
Refund % of Revenue = DIVIDE ( [Total Refunds], [Total Revenue] )
Target Revenue = SUM ( Targets[TargetRevenue] )
Attainment % = DIVIDE ( [Total Revenue], [Target Revenue] )
Units On Hand =
    CALCULATE (
        SUM ( Inventory[UnitsOnHand] ),
        LASTNONBLANK ( Dates[Date], CALCULATE ( SUM ( Inventory[UnitsOnHand] ) ) )
    )
Revenue PY = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
Revenue YoY % = DIVIDE ( [Total Revenue] - [Revenue PY], [Revenue PY] )
Revenue YTD = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date] ) )
Revenue FY YTD = CALCULATE ( [Total Revenue], DATESYTD ( Dates[Date], "9/30" ) )
Revenue Rolling 12M =
    CALCULATE (
        [Total Revenue],
        DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
    )
Revenue % of Total = DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Products ) ) )
Online Revenue % = DIVIDE ( CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ), [Total Revenue] )
```

(Level 2 Module 11 called the first measure `Refund Amount`; either name is fine, but Level 3 labs use `Total Refunds`.)

> ✅ **Checkpoint 4:** Unfiltered cards: Total Refunds **$2,828,135.51**, Return Count **12,937**, Net Revenue **$47,785,084.45**, Return Rate % **7.63%**, Attainment % **88.38%** (2025: **93.93%**), Units On Hand **134,219**, Online Revenue % **43.24%**. A table by `Dates[Year]`: 2026 Revenue PY **$11,815,659.61**, Revenue YoY % **−8.96%**. Revenue Rolling 12M filtered to October 2026 = **$13,068,366.99**.

## Step 5: Calculation group and RLS roles (≈4 min)

1. **Model view → Calculation groups → New calculation group** (ribbon). Name it **Time Calculations**; name the column **Time Calculation**. Create five calculation items (right-click the group → New calculation item), each with the DAX below. On **YoY %** set the dynamic format string to `"0.0%"` in the Properties pane.

```dax
Current = SELECTEDMEASURE ()
PY = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )
YoY % =
    VAR _cur = SELECTEDMEASURE ()
    VAR _py = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( Dates[Date] ) )
    RETURN DIVIDE ( _cur - _py, _py )
YTD = CALCULATE ( SELECTEDMEASURE (), DATESYTD ( Dates[Date] ) )
Rolling 12M =
    CALCULATE (
        SELECTEDMEASURE (),
        DATESINPERIOD ( Dates[Date], MAX ( Dates[Date] ), -12, MONTH )
    )
```

2. **Modeling → Manage roles → New**. Role **Region Manager** (exactly this name; Level 2 Module 10 chose it and Level 3 Modules 5, 6, 7 and 10 look for it), table **Stores**, switch to the DAX editor and enter:

```dax
[Region]
    IN CALCULATETABLE (
        VALUES ( 'Security Region Access'[Region] ),
        'Security Region Access'[Email] = USERPRINCIPALNAME ()
    )
```

3. Role **Executive**, table **Stores**:

```dax
CALCULATE (
    COUNTROWS ( 'Security Region Access' ),
    'Security Region Access'[Email] = USERPRINCIPALNAME (),
    'Security Region Access'[Region] = "All"
) > 0
```

4. Role **Store Manager** (the Level 2 hierarchy role; Module 5 expects three roles). First add the column `Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )` to `Employees` (**Table tools → New column**), then give the role this filter on **Stores**:

```dax
VAR me =
    LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
RETURN
    Stores[StoreID]
        IN CALCULATETABLE (
            VALUES ( Employees[StoreID] ),
            FILTER ( ALL ( Employees ), PATHCONTAINS ( Employees[Path], me ) )
        )
```

5. Hide `Security Region Access` in report view. **Modeling → View as → Other user** `catherine.king@meridianoutfitters.example` with the Region Manager role: Total Revenue shows **$9,223,765.26** (West). With the Store Manager role and `heidi.lee@meridianoutfitters.example` it shows **$772,687.47** (Seattle, S001).

> ✅ **Checkpoint 5:** A matrix of `Dates[Year]` by `'Time Calculations'[Time Calculation]` with Total Revenue shows 2026 → PY $11,815,659.61 and YoY % −9.0% (formatted as a percentage). The three roles exist and View as filters correctly.

## Step 6: Save as a Power BI Project (≈1 min)

**File → Save as**, *Save as type* **Power BI project files (*.pbip)**, folder `C:\Meridian\L3\`, name `Meridian-L2-Capstone`. If the pbip option is missing, turn it on under **File → Options and settings → Options → Preview features** and restart Desktop (newer builds have it on by default). Untick nothing else. Open `powerbi/level-3/module-01-enterprise-architecture/lab.md`.

## What you do not have (and do not need)

- The five capstone report pages, theme, bookmarks, field parameters, Discount Scenario what-if parameter, visual calculations. Level 3 labs build their own pages, and Module 1 creates a thin report from scratch.
- The `DataFolder`, `RangeStart` and `RangeEnd` Power Query parameters from Level 2 Module 2. Level 3 Module 3 creates `RangeStart`/`RangeEnd` as its first step.
- Git history, the Level 2 workspaces and the deployment pipeline. Level 3 Module 1 Part C publishes to **Meridian Analytics (Dev)** (create it if you do not have it); Module 8 revisits pipelines.
- Level 2 Module 8's `Was Returned` flag column on Sales and the Level 2 Module 9 `Sales_Agg` stretch table. Module 1 builds a different aggregation table on web sessions.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Store Manager` shows everything | `Employees[Path]` missing or the role filter is on Employees instead of Stores | Add the `Path` column; put the filter on **Stores** (Step 5.4) |
| Targets show the same number for every category | `Targets[Category]` related to `Products[Category]` directly (many-to-many) instead of through `Category` | Delete it; relate both Targets and Products to the `Category` table (Step 3) |
| `Units On Hand` is 9,892,629 | Plain SUM over all snapshots | Use the LASTNONBLANK pattern in Step 4; the correct unfiltered value is 134,219 |
| Calculation group ribbon button missing | Older Desktop build | Update Desktop (calculation groups have been native in Model view since 2024), or create the group in Tabular Editor 2 |
| `USERPRINCIPALNAME()` returns your Windows login and View as shows everything | You are not signed in to Desktop, or you tested without "Other user" | Use **View as → Other user** with an email from `security_region_access.csv` |
| Save as does not offer `.pbip` | Preview option off | Options → Preview features → Power BI Project (.pbip) save option → restart |
