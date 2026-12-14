# Level 3 starter: rebuild the Level 2 end state in 30 minutes

Use this if you are joining Tableau Level 3 without `Meridian-L2-Capstone.twbx`, or if your Level 2 file is lost. It rebuilds the **Meridian Sales** data source as Level 2 left it: the multi-fact model (Sales, Returns, Targets with a Category bridge, Inventory, Employees, the four dimensions), the entitlement table cross-joined to Stores, the `RLS Allowed` data source filter, and the handful of calculated fields Level 3 labs refer to. It does **not** rebuild the Level 2 dashboards; no Level 3 lab needs them.

**Needs:** Tableau Desktop 2024.2 or later (Creator), signed in to a Tableau Cloud site for the RLS test. Files from `shared-data/data/L1-core/` and `shared-data/data/L2-analyst/`.
**Produces:** `Meridian-L2-Capstone.twbx` (one data source, ten logical tables, RLS filter, core calcs). Lab 1 of Level 3 opens this file.
**Time:** 20 minutes for the Level 2 starter (step 0) plus the 30 minutes below.

## 0. The Level 1 base (≈20 min, separate recipe)

Follow `tableau/level-2/starter/README.md` sections 1–5: the 58-file wildcard union named `Sales`, the four dimensions related to it (Products, Stores, Customers, Dates), fields renamed with spaces, the data source named **Meridian Sales**, extract on, and the three calculations `Gross Margin`, `Margin %`, `Average Order Value`. Stop before its step 6 (saving) and continue here.

Checkpoint: Sales 169,502 rows · SUM(Line Total) **$50,613,219.96** · Products 343 · Stores 40 · Customers 24,000 · Dates 1,826.

## 1. Returns, the second fact (≈4 min)

1. On the Data Source page, **Add** a connection → **Text file** → `shared-data/data/L2-analyst/returns.csv`.
2. Drag **returns.csv** onto **Sales** on the logical canvas (a relationship, not a join). Relationship: **OrderLineID** (returns) = **Order Line ID** (Sales). **Performance Options**: Cardinality **One** (Returns) to **One** (Sales); referential integrity **Some records match** on both sides. Rename the table `Returns`.
3. Rename fields with spaces: `Return ID`, `Order Line ID` (Returns), `Return Date`, `Return Quantity`, `Refund Amount`. `Reason` and `Condition` keep their names.

Checkpoint: on a sheet, `COUNT(Return ID)` = **12,937**, `SUM(Refund Amount)` = **$2,828,135.51**, and `SUM(Line Total)` on the same sheet is still **$50,613,219.96** (a join would have changed it).

## 2. Targets and the Category bridge (≈7 min)

Targets are store × category × month; Sales has no category column of its own, so a seven-row Category table bridges Products and Targets.

4. Create `category.csv` anywhere on your disk with this exact content (one column, seven distinct categories from `products.csv`):
   ```text
   Category
   Camping
   Hiking
   Climbing
   Water Sports
   Apparel
   Footwear
   Accessories
   ```
5. **Add** connection → **Text file** → `category.csv`. Drag it onto **Products**: relationship **Category = Category**, Many (Products) to One (Category). Rename the table `Category`.
6. **Add** connection → **Text file** → `shared-data/data/L2-analyst/targets_monthly.csv`. This is a second fact table with its own dimensions, so it needs the multi-fact relationships introduced in Tableau 2024.2 (Level 2 Module 01). Drag **targets_monthly.csv** onto **Stores** on the canvas: **StoreID = Store ID**, Many (Targets) to One (Stores). Then drag from the Targets table onto **Dates**: **TargetDate = Date**, Many to One. Then drag from Targets onto **Category**: **Category = Category**, Many to One. Each relationship is a separate drag from Targets to the dimension; Tableau shows Sales and Targets as two base tables and marks pairs that are unrelated (Targets–Products, Targets–Customers) with an asterisk in views that mix them. Rename the table `Targets` and its fields `Target Date`, `Store ID`, `Target Revenue`.

Checkpoint: `SUM(Target Revenue)` = **$57,267,737** (16,800 rows). A sheet with `Year` (Dates) on Rows, `SUM(Target Revenue)` and `SUM(Line Total)` side by side gives 2025: 12,578,883 and 11,815,659.61, Attainment = **93.93%**; `SUM(Line Total)` on the same sheet totals **$50,613,219.96** (Targets must not duplicate Sales).

## 3. Inventory and Employees (≈4 min)

7. **Add** → `inventory_snapshots.csv`. Relate to **Stores** (StoreID = Store ID) and **Products** (ProductID = Product ID) as separate drags from the inventory table; 2024.2+ also relate to **Dates** (SnapshotDate = Date). Rename `Inventory`; fields `Snapshot Date`, `Units On Hand`, `Reorder Point`.
8. **Add** → `employees.csv`. Drag onto **Stores**: `StoreID = Store ID`, Many (Employees) to One (Stores). Rename `Employees`; fields `Employee ID`, `Full Name`, `Manager ID`, `Hire Date`.

Checkpoint: `COUNT(Employee ID)` = **255**; Inventory rows = **147,320**; `{FIXED : MAX([Snapshot Date])}` = 2026-10-31 and units on hand at that date = **134,219** (never SUM across snapshots: that gives 9,892,629).

## 4. The entitlement table and the RLS filter (≈8 min)

9. Double-click **Stores** on the logical canvas to open its physical layer. **Add** connection → `shared-data/data/L2-analyst/security_region_access.csv` and drag it next to `stores.csv` inside the Stores table. In the join dialog, set both sides of the single clause to a **Join Calculation** that returns the same constant: type `"X"` on the left and `"X"` on the right (Inner join). This is a deliberate cross join: 40 stores × 7 entitlement rows = 280 rows inside Stores.
10. Rename the entitlement fields `Security Email` and `Security Region`. Close the physical layer (X top right).
11. **Analysis → Create Calculated Field**:
    ```text
    // RLS Allowed
    USERNAME() = [Security Email]
    AND ([Security Region] = [Region] OR [Security Region] = "All")
    ```
12. Data Source page → **Filters: Add** → `RLS Allowed` → tick **True** → OK.
13. **Server → Sign In** to your Tableau Cloud site so **Filter as User** appears in the status bar. The seven people from `security_region_access.csv` must exist as site users (Users → Add Users, Viewer role).

Checkpoint: Region on Rows, `SUM(Line Total)` on Text. **Filter as User** = catherine.king@… → **West $9,223,765.26**; luis.brown@… → **East $8,720,854.58**; marcus.oyelaran@… → all regions **$50,613,219.96**. Without Filter as User (you are not in the table) the sheet is empty, which is correct.

## 5. Calculations Level 3 refers to (≈5 min)

Create these in the Data pane (names exact), then move them into a folder `LOD` or `Table calcs` as labelled. Default formats: currency 2 dp unless stated.

```text
// LOD folder
First Order Date      {FIXED [Customer ID] : MIN([Order Date])}
Cohort Year           YEAR([First Order Date])
Order Value           {FIXED [Order ID] : SUM([Line Total])}
Latest Snapshot       {FIXED : MAX([Snapshot Date])}
Store Target Attainment   SUM([Line Total]) / SUM([Target Revenue])        // Percentage 2 dp

// Table calcs folder
Rolling 12M Revenue   WINDOW_SUM(SUM([Line Total]), -11, 0)
YoY Monthly %         (SUM([Line Total]) - LOOKUP(SUM([Line Total]), -12)) / LOOKUP(SUM([Line Total]), -12)
```

Checkpoint: customers whose first order was in 2025 = **1,892**; orders over $1,000 (Order Value ≥ 1,000, COUNTD Order ID) = **12,367**; Rolling 12M on a MONTH(Order Date) axis at Oct 2026 = **$13,068,366.99**.

## 6. Hide, name, save (≈2 min)

14. Hide `Path` and `Table Name` from the union if still visible. Keep `Security Email` and `Security Region` visible for now; Level 3 Lab 1 hides them.
15. Data source name **Meridian Sales**; **Extract** on (Logical Tables). Let the extract build.
16. **File → Save As** → `Meridian-L2-Capstone.twbx`.

You are ready for `tableau/level-3/module-01-enterprise-data-architecture/lab.md`. Its Part A also needs the `Meridian Analytics` → `Dev` / `Prod` projects on your site; create them if you skipped Level 2 Module 11.
