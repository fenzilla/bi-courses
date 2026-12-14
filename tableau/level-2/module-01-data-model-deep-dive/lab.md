# Lab 01: Marcus's four new tables — a multi-fact model

**Course:** Tableau · Level 2 · Module 01
**Time:** 90 minutes (Parts A–E plus wrap-up; stretch goals extra)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Sales alone does not tell me how stores are doing. I need returns, the monthly targets Finance set, month-end stock and who works where, all in the same workbook, and I need the revenue numbers to stay exactly what they were."
**You will build:** the **Meridian Sales** data source extended into a multi-fact model: Returns, Targets (through a seven-row Category table), Inventory and Employees related to the Level 1 dimensions, with Return Rate, Attainment % and headcount sheets; a throwaway data source that shows what a join would have done; and a blended sheet comparing 2026 revenue to the budget spreadsheet.
**Start from:** `Meridian-L1-Capstone.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M01.twbx` (and re-save `Meridian Sales.tdsx`)

## Before you start

- Files needed:
  - `shared-data/data/L2-analyst/returns.csv` (12,937 rows), `targets_monthly.csv` (16,800), `inventory_snapshots.csv` (147,320), `employees.csv` (255)
  - `shared-data/data/L1-core/products.csv` (to make `category.csv` in Part B) and `L1-core/messy/store_budget_2026_wide.csv` (Part E)
  - Your Level 1 data source already contains Sales (169,502), Products (343), Stores (40), Customers (24,000), Dates (1,826)
- **Version:** Parts B–D use multi-fact relationships, which need **Tableau Desktop 2024.2 or later**. Tableau Public updates itself and has them. Part A can be done in older versions by relating Returns to Sales on Order Line ID instead (see Troubleshooting), but the rest of Level 2 assumes the multi-fact shape.
- **Tableau Public users:** everything in this lab works in Public. Notes marked **[Public]** cover the two differences: saving goes to your Public profile ("Meridian L2 M01", hidden) rather than a `.twbx`, and you cannot save a separate `.tdsx`.
- Concepts from the lecture this lab exercises, in order: the two layers and the decision tree (slides "The two layers of a Tableau data source", "Three ways to combine tables", "Decision tree: which one do I use?"); base tables, shared dimensions and the asterisk ("What changed in 2024.2", "Marcus's multi-fact model", "How unrelated fields behave in a viz"); performance options and the grain arithmetic ("Cardinality and referential integrity", "The SQL behind a relationship (simplified)", "The grain problem: what a join to Targets would do"); blending with the paperclip ("Data blending in four ideas", "When to blend, when to relate", demo "Blending the 2026 budget onto store revenue"); the verification routine and documentation ("The verification routine", "Row counts you should be able to recite", "Naming and documenting the data source").

### Rejoining if you don't have the previous file

Follow `tableau/level-2/starter/README.md` (about 20 minutes). It rebuilds the **Meridian Sales** data source (wildcard union of `sales_monthly/`, related to Products, Stores, Customers, Dates, fields renamed with spaces) and the calculations this lab relies on: **Gross Margin**, **Margin %** and **Average Order Value**. Save the result as `Meridian-L1-Capstone.twbx` and continue here.

---

## Part A: Returns as a second base table (≈25 min)

### A1. Relate Returns to the dimensions

1. Open `Meridian-L1-Capstone.twbx`. Click the **Data Source** tab at the bottom left. Confirm the data source is named **Meridian Sales** and the canvas shows **Sales** with four noodles to **Products**, **Stores**, **Customers** and **Dates**.
2. In the left pane, click **Add** next to **Connections**, choose **Text file**, browse to `shared-data/data/L2-analyst/returns.csv` and click **Open**. A new connection appears in the left pane with the five L2 files listed.
3. Drag **returns.csv** from the left pane and drop it **onto the Products table** on the canvas (not onto Sales, and not into empty space). The relationship editor opens with **ProductID = ProductID** proposed, because the names match. Accept it.
4. Expand **Performance Options**. Set cardinality to **Many** on the `returns.csv` side and **One** on the Products side. Leave referential integrity at **Some records match** on both sides.
5. Right-click the `returns.csv` table on the canvas and **Rename** it `Returns`.
6. Hover over **Returns** on the canvas. Tableau highlights it, and the canvas marks Sales and Returns as the model's two **base tables** (tables with no incoming relationship); Products is now shared between them.
7. Now add the other three relationships. Drag the **Returns** table that is already on the canvas and drop it **onto Stores**. The relationship editor opens; accept **StoreID = StoreID**, set **Many** (Returns) to **One** (Stores), **Some records match**.
8. Drag **Returns** onto **Customers**. Accept **CustomerID = CustomerID**; **Many** to **One**; **Some records match**.
9. Drag **Returns** onto **Dates**. No pair is proposed because the names differ. Choose **ReturnDate** on the left and **Date** on the right; **Many** to **One**; **Some records match**.
10. Click the Returns table once to select it, then in the data grid rename its fields with spaces, as Level 1 did for Sales: `Return ID`, `Order Line ID`, `Return Date`, `Return Quantity`, `Refund Amount`. (Hover a column header, click the dropdown arrow, **Rename**.) Leave `Reason` and `Condition` as they are. The three key fields from Returns appear in the Data pane as `StoreID (Returns)`, `ProductID (Returns)`, `CustomerID (Returns)`; leave them for now.

> 📷 _Screenshot: the logical canvas with Sales and Returns both connected to Products, Stores, Customers and Dates (eight noodles), no noodle between Sales and Returns; the relationship editor shows ReturnDate = Date._

> ✅ **Checkpoint A1:** Eight noodles. Click each noodle from Returns and confirm: ProductID = ProductID, StoreID = StoreID, CustomerID = CustomerID, ReturnDate = Date. There must be **no** noodle between Sales and Returns. If Returns hangs off Sales (one noodle, OrderLineID = OrderLineID), see Troubleshooting.

### A2. Count and refund sheets

11. Go to a new worksheet (**Worksheet → New Worksheet**) and rename it `Returns check`.
12. In the Data pane, tables are listed as groups. Under **Returns**, double-click **Returns (Count)**. Under **Sales**, double-click **Sales (Count)**. Under Returns, double-click **Refund Amount**. Tableau builds a Measure Names / Measure Values text table.
13. Read the three values.

> ✅ **Checkpoint A2:** Returns (Count) = **12,937**; Sales (Count) = **169,502**; SUM(Refund Amount) = **2,828,135.51** (REFERENCE_NUMBERS: total returns and total refunds). Sales did not change when Returns was added. That is the point of a relationship.

14. Drag **Year** from **Dates** onto Rows. Each year now shows its own three values (returns 2022 = 1,991 … 2025 = 2,982; refunds 2025 = $635,939.99; computed with pandas, `returns.groupby(ReturnDate.year)`). Both facts are sliced by the same Dates table through different date fields (Order Date and Return Date).

### A3. Return Rate by Category

15. New worksheet, rename it `Return rate by category`.
16. **Analysis → Create Calculated Field**. Name it `Return Rate` and enter:

    ```text
    COUNT([Returns]) / COUNT([Sales])
    ```

    Click **OK**. (`COUNT([Returns])` is the logical table's count field, the same thing as *Returns (Count)* in the Data pane.) Right-click the new field → **Default Properties → Number Format → Percentage**, 2 decimal places.
17. Drag **Category** from **Products** onto Rows. Drag **Return Rate** onto Text. Then double-click **Returns (Count)**, **Sales (Count)** and **Refund Amount** so all four measures show.
18. Sort descending by Return Rate (hover the Return Rate column header, click the sort icon).

> ✅ **Checkpoint A3:** Footwear **15.49%** (3,836 / 24,763), Apparel **13.65%** (3,785 / 27,737), Hiking **5.78%**, Accessories **5.16%**, Camping **4.86%**, Water Sports **3.83%**, Climbing **3.01%** (REFERENCE_NUMBERS "Returns by category"). Remove Category and the grand total reads **7.63%**. Category is a Products field, and Products is shared by both base tables, so it slices both counts correctly.

### A4. The join experiment (throwaway data source)

You will build a *second* data source so the join cannot damage the model, then close it.

19. **Data → New Data Source → Text file**, pick `shared-data/data/L1-core/sales_all.csv`, **Open**.
20. On the canvas, **double-click** the `sales_all.csv` table to open its **physical layer** (the canvas background changes and a join area appears).
21. Click **Add** next to Connections, **Text file**, choose `L2-analyst/returns.csv`. Drag **returns.csv** into the physical layer next to `sales_all.csv`. The join dialog opens. Tableau proposes **OrderLineID = OrderLineID**. Keep the join type **Left** (the Venn icon with the left circle filled).
22. Click **Sheet 1** of this new data source (or a new sheet with it selected). Double-click **sales_all.csv+ (Count)**, **LineTotal** and **RefundAmount**.
23. Write down the three numbers. Go back to the Data Source tab, click the Venn diagram in the physical layer and change the join to **Inner**. Return to the sheet and write down the numbers again.

> ✅ **Checkpoint A4:**
> - **Left join:** rows **169,502**, SUM(LineTotal) **50,613,219.96**, SUM(RefundAmount) **2,828,135.51**. Nothing duplicated *this time*, because each order line has at most one return (12,937 returns, 12,937 distinct Order Line IDs; checked with pandas `returns.OrderLineID.nunique()`). If a line could be returned twice, its revenue would appear twice.
> - **Inner join:** rows **12,937**, SUM(LineTotal) **3,203,965.94** (computed: revenue of the returned lines only). The inner join silently dropped **156,565** order lines and 94% of revenue, because only matched rows survive.
>
> A join fixes the grain at connect time: left keeps the Sales grain but risks duplication; inner keeps only matched rows. The relationship in A1 kept both tables whole.

24. Close the throwaway data source: on any of its sheets, right-click the data source name at the top of the Data pane → **Close**. Tableau asks about sheets that use it; delete them. Make sure **Meridian Sales** is the only data source left.

---

## Part B: Targets, the Category table and the asterisk (≈25 min)

### B1. Create category.csv

Targets are set per **Category**, but the only Category field in the model lives inside Products, which Targets cannot relate to without a cycle. You need a small lookup table that both Products and Targets can relate to.

25. Open a text editor (Notepad, TextEdit in plain-text mode, VS Code) or Excel. Create a file with one column, `Category`, and the seven categories from `products.csv` (they are the seven distinct values of its Category column, alphabetical):

    ```text
    Category
    Accessories
    Apparel
    Camping
    Climbing
    Footwear
    Hiking
    Water Sports
    ```

26. Save it as `category.csv` in `shared-data/data/L2-analyst/` (Excel: **Save As → CSV UTF-8**; make sure the extension is `.csv`, not `.csv.txt`).

### B2. Relate Products → Category, then Targets

27. Back on the **Data Source** tab, click the `returns` connection in the left pane; `category.csv` is now listed (click the refresh icon beside the connection if it is not).
28. Drag **category.csv** and drop it **onto Products**. Accept **Category = Category**. Performance Options: **Many** (Products) to **One** (category.csv), **Some records match**. Rename the table `Category`.
29. Drag **targets_monthly.csv** and drop it **onto Stores**. Accept **StoreID = StoreID**; **Many** (targets) to **One** (Stores); **Some records match**. Rename the table `Targets`. Hover it: Targets is now a third base table.
30. Drag **Targets** (on the canvas) onto **Category**. Accept **Category = Category**; **Many** to **One**; **Some records match**.
31. Drag **Targets** onto **Dates**. Choose **TargetDate** = **Date**; **Many** to **One**; **Some records match**. (Target Date is always the first of the month, so each target row matches exactly one row of Dates.)
32. Select the Targets table and rename its fields: `Target Date`, `Target Revenue`. Its `Year` and `Month` fields appear in the Data pane as `Year (Targets)` and `Month (Targets)`; hide both (header dropdown → **Hide**) so nobody confuses them with the Dates fields. Keep `Category (Targets)` visible for now; you will use it in B4 and hide it afterwards.

> 📷 _Screenshot: the canvas with Sales, Returns and Targets as base tables; Products → Category; Targets → Stores, Category, Dates. Hovering Category highlights Sales, Returns and Targets as its related base tables._

> ✅ **Checkpoint B2:** New sheet `Targets check`: **Targets (Count)** = **16,800** (40 stores × 7 categories × 60 months, Jan 2022–Dec 2026); **SUM(Target Revenue)** = **57,267,737** (computed: `targets.TargetRevenue.sum()`); **Category (Count)** = **7**; **Sales (Count)** still **169,502**.

### B3. Attainment % by year

33. New worksheet `Attainment by year`. **Analysis → Create Calculated Field**, name `Attainment %`:

    ```text
    SUM([Line Total]) / SUM([Target Revenue])
    ```

    Default number format Percentage, 2 dp.
34. Drag **Year** (from **Dates**) to Rows. Double-click **Line Total**, **Target Revenue**, **Attainment %**.

> ✅ **Checkpoint B3** (REFERENCE_NUMBERS "Target vs actual by year"):
>
> | Year | Target | Actual | Attainment % |
> |---|---|---|---|
> | 2022 | 9,437,682 | 8,207,620.96 | 86.97% |
> | 2023 | 10,542,629 | 9,366,952.25 | 88.85% |
> | 2024 | 11,456,056 | 10,465,846.94 | 91.36% |
> | 2025 | 12,578,883 | 11,815,659.61 | 93.93% |
> | 2026 | 13,252,487 | 10,757,140.20 | 81.17% |
>
> 2026 looks low because the targets run to December while sales stop at 31 October. Grand total attainment = **88.38%**. Each fact was aggregated to Year on its own and then matched through Dates, which is why the target total is exactly the file's total and not the 5.6-billion-dollar figure from the slide "The grain problem: what a join to Targets would do".

35. Add **Category** from the **Category** table to Rows, left of Year. Every category × year row shows a target and an actual: the Category table is shared by Sales (through Products) and Targets.

### B4. The asterisk experiment

36. Duplicate the sheet (right-click tab → **Duplicate**), rename it `Asterisk experiment`. Remove Year from Rows so only Category (Category) is on Rows with the three measures. Seven rows, all filled.
37. Now replace **Category (Category)** with **Category** from **Products** (drag the Products field onto the pill on Rows). Watch Target Revenue: it is no longer split by category. Depending on your version you see a single repeated value, an **asterisk** in the header, or blank cells for Target Revenue, while Line Total stays correctly split. Products has no relationship path to Targets, so Tableau refuses to invent one.
38. Replace it with **Subcategory** (Products). Same thing: Line Total splits into 35 rows, Target Revenue cannot.
39. Replace it with **Category (Targets)**, the raw field from the Targets table. Now Target Revenue splits and Line Total does not.
40. Put **Category** from the **Category** table back. Both split. Write one sentence in the sheet's caption (**Worksheet → Show Caption**) explaining what you saw.

> ✅ **Checkpoint B4:** Only the Category *lookup table* slices both facts. `Category (Products)` slices Sales only; `Category (Targets)` slices Targets only; Subcategory can never slice Targets because Targets has no subcategory grain. Unrelated combinations show as an asterisk or blank, never as a cross join and never as an error. Now hide `Category (Targets)` from the Data pane so future sheets use the shared table.

---

## Part C: Inventory snapshots (≈12 min)

41. On the Data Source tab, drag **inventory_snapshots.csv** onto **Stores**. Accept **StoreID = StoreID**; **Many** to **One**; **Some records match**. Rename the table `Inventory`.
42. Drag **Inventory** onto **Products**: **ProductID = ProductID**; **Many** to **One**.
43. Drag **Inventory** onto **Dates**: **SnapshotDate = Date**; **Many** to **One**.
44. Rename fields `Snapshot Date`, `Units On Hand`, `Reorder Point`.
45. New worksheet `Inventory naive`. Drag **Snapshot Date** to Rows; right-click the pill and choose the **discrete Month** that shows "May 2015"-style labels (the second *Month* entry). Drag **Units On Hand** to Text. Right-click Snapshot Date on Rows → **Filter**, keep **Years 2026** only.
46. Read the ten months and the grand total (**Analysis → Totals → Show Column Grand Totals**).

> ✅ **Checkpoint C:** **Inventory (Count)** = **147,320** (58 snapshots × 2,540 store-product pairs). 2026 by month: Jan **109,641**, Feb 134,232, Mar 169,210, Apr 202,053, May 226,651, Jun **236,141**, Jul 227,086, Aug 202,128, Sep 169,301, Oct **134,219**. Grand total **1,810,662**, and with the year filter removed **9,892,629** (REFERENCE_NUMBERS: "naive SUM over all snapshots = 9,892,629 (wrong, which is the point)"). Marcus's warehouse number is **134,219 units at 2026-10-31** (REFERENCE_NUMBERS), the *last* snapshot, not the sum.

47. For now, make the honest version: duplicate the sheet as `Inventory last snapshot`, change the Snapshot Date filter to the single date **31 October 2026**, and check the total reads **134,219**. Add **Region** (Stores) to Rows: Online **56,838** (42.3%), East 25,585, West 23,813, Central 15,990, Mountain 11,993 (computed: snapshot 2026-10-31 joined to stores on StoreID, grouped by Region). Module 3 replaces the hard-coded date with `{FIXED : MAX([Snapshot Date])}` and Module 5 does it with a table calculation.

---

## Part D: Employees (≈8 min)

48. Drag **employees.csv** onto **Stores**. Accept **StoreID = StoreID**; **Many** (employees) to **One** (Stores); **Some records match**. Rename the table `Employees`. Rename fields `Employee ID`, `Full Name`, `Manager ID`, `Hire Date`. Its `Region` becomes `Region (Employees)`; keep it.
49. New worksheet `Headcount by region`. Drag **Region** from **Stores** to Rows and **Employees (Count)** to Text. Show column grand totals.

> ✅ **Checkpoint D** (computed: `employees` left-joined to `stores` on StoreID, counted by the store's Region): East **91**, West **66**, Mountain **43**, Central **40**, Online **8**, **Null 7**, total **255**. The seven Null employees are head office: Dana (CEO), Marcus (VP) and the five regional managers, who have no Store ID. With **Region (Employees)** on Rows instead, the regional managers are counted in their own region (East 92, West 67, Mountain 44, Central 41, Online 9, All 2). Both are right; they answer different questions. Average store has **6.2** employees (min 4, max 9).

---

## Part E: Blending the 2026 budget (≈15 min)

Finance keeps the store budget in its own spreadsheet and will keep sending new versions, so Marcus wants it kept as a **separate data source**. That is the blend case from the slide "When to blend, when to relate".

50. **Data → New Data Source → Text file**, pick `shared-data/data/L1-core/messy/store_budget_2026_wide.csv`. The grid shows StoreID plus twelve columns `Budget Jan` … `Budget Dec` (40 rows).
51. Click the **Budget Jan** header, shift-click **Budget Dec** to select all twelve, then click the dropdown on any selected header and choose **Pivot**. You now have `Pivot Field Names` and `Pivot Field Values`; 480 rows.
52. Rename `Pivot Field Names` → `Month`, `Pivot Field Values` → `Budget`, and `StoreID` → `Store ID` (exactly the name used in Meridian Sales, so the blend links automatically).
53. Rename the data source (top left) `Store Budget 2026`.
54. New worksheet `Budget vs 2026 revenue`. In the Data pane, click **Meridian Sales** first so it becomes the **primary** source (blue check). Drag **Store ID** from **Stores** to Rows. Drag **Order Date** to Filters, choose **Years → 2026**. Drag **Line Total** to Text.
55. In the Data pane, click **Store Budget 2026**. Beside its **Store ID** field you see an **orange paperclip**: the linking field is active. (If it is grey, click it to activate; if there is no paperclip, use **Data → Edit Blend Relationships** and add Store ID = Store ID.)
56. Drag **Budget** onto the Measure Values card (or Text). It appears as **SUM(Budget)** with an orange check: the secondary source was aggregated to Store ID and matched.
57. Create a calculated field in the primary source, `Budget Attainment %`:

    ```text
    SUM([Line Total]) / SUM([Store Budget 2026].[Budget])
    ```

    Add it to the view.

> ✅ **Checkpoint E** (computed: budget pivoted and summed per store; 2026 revenue = `sales[OrderDate.year == 2026].groupby(StoreID).LineTotal.sum()`): S001 budget **1,528,000** vs revenue **134,965.97** (8.83%); S002 **1,291,000** vs **129,604.66**; WEB **1,276,000** vs **5,271,057.20** (413%). Grand totals: budget **50,881,000**, 2026 revenue **10,757,140.20**. The budget file is a planted exercise file for the pivot lesson and is not calibrated to sales, so the percentages are silly; the real targets are the Targets table. What matters: 40 rows, every store matched, no duplication, and the budget was summed *before* it met revenue.

58. Drag **Month** from the budget source onto Rows. It arrives as **ATTR(Month)** with an asterisk, because twelve months collapse into one Store ID row. Remove it. Secondary dimensions come through aggregated; if you needed Budget by month you would relate instead of blend, or make the budget source primary.

---

## Wrap-up: verify, document, save (≈5 min)

59. New worksheet `Model counts`. Double-click every **(Count)** field: Sales, Returns, Targets, Inventory, Employees, Products, Stores, Customers, Dates, Category.

> ✅ **Checkpoint F:** 169,502 · 12,937 · 16,800 · 147,320 · 255 · 343 · 40 · 24,000 · 1,826 · 7. Then add **Line Total** to the sheet: **50,613,219.96**, unchanged from Level 1.

60. Document: right-click **Return Rate**, **Attainment %** and **Budget Attainment %** in turn → **Default Properties → Comment** and write one sentence each (e.g. "Returns ÷ order lines; both counted at the view's level of detail"). Rename `Model counts` to `README` and add a caption listing the five base tables and their grains.
61. On the Data Source tab, confirm the data source is still named **Meridian Sales** and switch it to **Extract** if it is not already (the extract now includes all ten tables).
62. **File → Save As** → `Meridian-L2-M01.twbx`. Then right-click **Meridian Sales** in the Data pane → **Add to Saved Data Sources** → `Meridian Sales.tdsx` (overwrite the Level 1 version). **[Public]** Save to your profile as *Meridian L2 M01* and hide it from the gallery; skip the `.tdsx`.

- What you built: a four-base-table multi-fact model (Sales, Returns, Targets, Inventory) sharing Stores, Products, Dates, Customers and Category; Employees related to Stores; Return Rate, Attainment % and headcount sheets with verified numbers; a blended budget sheet.
- What's next: Module 2 builds a Tableau Prep flow from the raw product and customer files, then opens `Meridian-L2-M01.twbx`, adds the three Hyper outputs as extra data sources and saves it as `Meridian-L2-M02.twbx`. The model you built today is not changed again before the capstone.

## Stretch goals

1. **Reproduce the grain arithmetic.** In a throwaway data source, physically join `sales_all.csv` to `targets_monthly.csv` on StoreID = StoreID, a join calculation `DATETRUNC('month', [OrderDate])` = TargetDate, and Category (you will need products.csv joined first for Category). Show SUM(TargetRevenue) for StoreID S001, Camping, January 2022. — *Answer:* **694** (2 order lines × 347), against a true target of 347. Whole table: **5,616,111,731** vs 57,267,737 (98×). Close the data source afterwards.
2. **Refund % of revenue by category.** Create `Refund % = SUM([Refund Amount]) / SUM([Line Total])` and show it by Category (Products). — *Answer:* Footwear **13.73%**, Apparel **12.08%**, Hiking 5.18%, Accessories 4.66%, Camping 4.39%, Water Sports 3.37%, Climbing 2.76% (REFERENCE_NUMBERS).
3. **Most common return reason by Condition.** Reason on Rows, Condition on Columns, Returns (Count) on Text. — *Answer:* Wrong size is the top reason overall with **4,499** returns (REFERENCE_NUMBERS: "Most common reason = Wrong size"); Resellable is the most common condition, **7,743** (computed: `returns.Condition.value_counts()`).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Returns has one noodle to Sales (OrderLineID = OrderLineID) and no others | You dropped `returns.csv` onto Sales instead of Products | Drag Returns off the canvas, then drop it onto Products (step 3). Pre-2024.2 versions cannot make a second base table; relate Returns to Sales on Order Line ID and accept that Targets cannot be added until you upgrade |
| Dragging a canvas table onto another table moves it instead of adding a relationship | Older release behaviour, or you dropped into empty canvas | Undo (Ctrl+Z). Drop precisely on the target table until the drop zone highlights. In 2024.2+ a table already on the canvas gains a new noodle when dropped on another table |
| "This relationship would create a cycle" when relating Targets to Products | Targets already reaches Products through Category | Do not add it. Category is the shared table; Products.Category is a different column |
| Sales (Count) is not 169,502 after adding a table | A table was added in the physical layer (joined) rather than related | Double-click Sales, remove the joined table from the physical layer, drop it on the logical canvas instead |
| Target Revenue shows one repeated value or an asterisk | The dimension on the view comes from a table unrelated to Targets (Products) | Use Category from the Category table; this is the B4 experiment, not an error |
| No paperclip beside Store ID in the budget source | Field names differ (`StoreID` vs `Store ID`) | Rename the budget field to `Store ID`, or **Data → Edit Blend Relationships → Custom** and map the two |
| `category.csv` not listed in the connection | Saved as `.txt`, or the connection pane is stale | Check the extension; click the refresh icon beside the connection or reconnect |

## Answer key

All formulas used in this lab, in order:

```text
// Return Rate — aggregate; Percentage 2 dp
COUNT([Returns]) / COUNT([Sales])

// Attainment % — aggregate; Percentage 2 dp
SUM([Line Total]) / SUM([Target Revenue])

// Budget Attainment % — blended aggregate (secondary field qualified by data source)
SUM([Line Total]) / SUM([Store Budget 2026].[Budget])

// Stretch 2: Refund %
SUM([Refund Amount]) / SUM([Line Total])

// Stretch 1: join calculation for the Targets join experiment
DATETRUNC('month', [OrderDate])
```

Relationships to create (all **Many → One**, **Some records match**):

| Many side | One side | Keys |
|---|---|---|
| Returns | Products | ProductID = ProductID |
| Returns | Stores | StoreID = StoreID |
| Returns | Customers | CustomerID = CustomerID |
| Returns | Dates | ReturnDate = Date |
| Products | Category | Category = Category |
| Targets | Stores | StoreID = StoreID |
| Targets | Category | Category = Category |
| Targets | Dates | TargetDate = Date |
| Inventory | Stores | StoreID = StoreID |
| Inventory | Products | ProductID = ProductID |
| Inventory | Dates | SnapshotDate = Date |
| Employees | Stores | StoreID = StoreID |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A2 | Returns 12,937 · Sales 169,502 · Refunds $2,828,135.51 |
| A3 | Footwear 15.49% · Apparel 13.65% · overall 7.63% |
| A4 | Left join 169,502 rows, $50,613,219.96; inner join 12,937 rows, $3,203,965.94 |
| B2 | Targets 16,800 · SUM(Target Revenue) 57,267,737 · Category 7 |
| B3 | Attainment 2022 86.97% · 2023 88.85% · 2024 91.36% · 2025 93.93% · 2026 81.17% · all 88.38% |
| B4 | Only Category (Category table) slices both facts |
| C | Inventory 147,320 · 2026 naive SUM 1,810,662 · all-time 9,892,629 · 2026-10-31 = 134,219 (Online 56,838) |
| D | East 91 · West 66 · Mountain 43 · Central 40 · Online 8 · Null 7 · total 255 |
| E | S001 1,528,000 vs 134,965.97 · totals 50,881,000 vs 10,757,140.20 · 480 budget rows |
| F | Ten table counts as listed · Line Total $50,613,219.96 |
