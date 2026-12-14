# Level 2 starter: rebuild the Level 1 data source in 20 minutes

Use this if you are joining Tableau Level 2 without `Meridian-L1-Capstone.twbx`, or if your Level 1 file is lost. It rebuilds the **Meridian Sales** data source and the handful of calculated fields that Level 2 labs rely on. It does not rebuild the Level 1 dashboards. Two Level 2 labs reuse small pieces of them: Lab 07 needs the **Store Map** sheet and a **Products** dashboard (its *Rejoining* steps 3–4 rebuild both in five minutes), and Lab 11 subscribes to the **Sales Overview** dashboard (any dashboard will do, for example Module 7's **Drill-into-set**).

**Needs:** Tableau Desktop 2024.2 or later, or Tableau Public (auto-updated). Files from `shared-data/data/L1-core/`.
**Produces:** `Meridian-L1-Capstone.twbx` (one data source, five tables, three core calcs). Lab 1 of Level 2 opens this file.

## 1. The Sales union (≈6 min)

1. Open Tableau. Under **To a File**, choose **Text file**, browse to `shared-data/data/L1-core/sales_monthly/sales_2022-01.csv`, **Open**.
2. On the Data Source page, right-click the `sales_2022-01.csv` table on the canvas → **Convert to Union…**. Choose the **Wildcard (automatic)** tab, type `sales_*.csv` in the files **Include** box, leave both *Expand search* boxes unticked, **OK**.
3. Right-click the union table → **Rename** → `Sales`.
4. Switch to the metadata grid (grid icon at the left of the data grid) and **Hide** the generated `Path` and `Table Name` fields (and `File Paths` if present).

Checkpoint: on a worksheet, **Sales (Count)** = **169,502**; SUM(LineTotal) = **50,613,219.96**.

## 2. The four dimension tables (≈5 min)

5. In the left pane click **Add** next to Connections → **Text file** → `shared-data/data/L1-core/products.csv`. The same connection lists the other files in that folder.
6. Drag **products.csv** onto **Sales** on the canvas. Accept **ProductID = ProductID**. Open **Performance Options**: **Many** (Sales) to **One** (products), referential integrity **Some records match**. Rename the table `Products`.
7. Drag **stores.csv** onto **Sales**: **StoreID = StoreID**; Many → One; Some records match. Rename `Stores`.
8. Drag **customers.csv** onto **Sales**: **CustomerID = CustomerID**; Many → One. Rename `Customers`.
9. Drag **dates.csv** onto **Sales**: choose **OrderDate** on the left and **Date** on the right; Many → One. Rename `Dates`.

Checkpoint: four noodles, all from Sales. A sheet with the five **(Count)** fields reads Sales 169,502 · Products 343 · Stores 40 · Customers 24,000 · Dates 1,826.

## 3. Rename fields with spaces (≈4 min)

Level 1 renamed every field to words with spaces; Level 2 labs use those names. In the data grid, rename at least these (header dropdown → **Rename**):

| Table | Rename |
|---|---|
| Sales | `Order ID`, `Order Line ID`, `Order Date`, `Ship Date`, `Customer ID`, `Product ID`, `Store ID`, `Unit Price`, `Line Total`, `Line Cost`, `Promo Code` |
| Products | `Product ID`, `Product Name`, `Unit Cost`, `List Price`, `Launch Date` |
| Stores | `Store ID`, `Store Name`, `Open Date`, `Square Feet` |
| Customers | `Customer ID`, `First Name`, `Last Name`, `Birth Date`, `Join Date`, `Loyalty Tier`, `Marketing Opt In` |
| Dates | `Date Key`, `Year Quarter`, `Month Number`, `Month Name`, `Month Short`, `Year Month`, `Day Of Week`, `Day Name`, `Is Weekend`, `Fiscal Year`, `Fiscal Quarter` |

Quantity, Discount, Category, Subcategory, Brand, Color, Size, Status, Channel, Format, City, State, Region, Country, Latitude, Longitude, Email, Gender, Segment, Date, Year, Quarter keep their names.

Set geographic roles if Tableau has not: right-click **City** → Geographic Role → City; **State** → State/Province; Latitude/Longitude → Latitude/Longitude.

## 4. Name the data source, extract, hierarchies (≈2 min)

10. Click the data source name (top left) and rename it **Meridian Sales**.
11. Choose **Extract** (top right). Tableau creates the `.hyper` when you open a sheet.
12. Optional but used by some Level 2 sheets: in the Data pane, drag **Subcategory** onto **Category** to create a hierarchy, add **Product Name** below it, and name it `Product Hierarchy`. Drag **State** onto **Region**, add **City**, name it `Geography`.

## 5. The three core calculated fields (≈3 min)

**Analysis → Create Calculated Field** for each. Set default number formats afterwards (right-click field → Default Properties → Number Format).

```text
// Gross Margin  — Currency, 2 dp
SUM([Line Total]) - SUM([Line Cost])

// Margin %  — Percentage, 2 dp
[Gross Margin] / SUM([Line Total])

// Average Order Value  — Currency, 2 dp
SUM([Line Total]) / COUNTD([Order ID])
```

Checkpoint (REFERENCE_NUMBERS grand totals): Gross Margin **$23,292,778.06**, Margin % **46.02%**, Average Order Value **$465.64**. Optional extras from Level 1 Module 7, if a later lab mentions them: `Is Online` = `[Store ID] = "WEB"`; `Order Lead Time` = `DATEDIFF('day', [Order Date], [Ship Date])`.

Right-click the three calcs → **Group by Folder** / move them into a folder named `Calculations`.

## 6. Save

**File → Save As** → `Meridian-L1-Capstone.twbx` (packaged workbook, so the extract travels with it). Also right-click **Meridian Sales** in the Data pane → **Add to Saved Data Sources** → `Meridian Sales.tdsx`.

**Tableau Public:** save to your profile as *Meridian L1 Capstone* and hide it from the gallery; everything above works in Public.

You are ready for `tableau/level-2/module-01-data-model-deep-dive/lab.md`.
