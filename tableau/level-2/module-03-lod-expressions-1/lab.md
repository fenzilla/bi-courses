# Lab 03: Level of Detail expressions I

**Course:** Tableau · Level 2 · Module 03
**Time:** 80–90 minutes (Parts A–B ≈ 40 min; Parts C–E ≈ 40 min; stretch goals optional)
**Stakeholder request:** Dana Whitfield, CEO, asks: "How many customers do we acquire each year, and how much of our revenue comes from new customers versus returning ones?" Tomás Reyes adds: "How big are our orders, and how much revenue rides on orders over $1,000?" Marcus Oyelaran wants average store revenue inside each region bar and each category's share of its region, and Lena Okafor wants a share-of-company figure that does not change when a viewer filters the dashboard.
**You will build:** four reusable FIXED fields (First Order Date, Cohort Year, Order Value, Order Value Band), an INCLUDE average, an EXCLUDE share of region, and a FIXED percent of total whose behaviour you change with a context filter.
**Start from:** `Meridian-L2-M02.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M03.twbx`

> **Field names matter.** Module 4 opens `Meridian-L2-M03.twbx` and expects calculated fields named exactly **First Order Date**, **Cohort Year**, **Order Value** and **Order Value Band**. Name them as you go.

## Before you start

- Files needed: nothing new. `Meridian-L2-M02.twbx` contains the "Meridian Sales" data source (Sales related to Products, Stores, Customers, Dates, Returns, Targets, Inventory, Employees, Category). This lab uses only Sales, Products and Stores. The Module 2 data sources Products Clean, Customers Clean and Store Month are not used; leave them in place and make sure **Meridian Sales** is the selected source in the Data pane.
- Field names: this lab writes `[Line Total]`, `[Order Date]`, `[Customer ID]`, `[Order ID]`, `[Store ID]`, `[Category]`, `[Region]`. If your fields were never renamed they are `LineTotal`, `OrderDate`, `CustomerID`, `OrderID`, `StoreID`; use those instead.
- Concepts from the lecture this lab exercises, in deck order: the view's level of detail vs the question's (slides "What 'level of detail' means in Tableau", "Worked example: Dana wants average order value by category", "Four levels of detail in one dataset"); LOD syntax and FIXED ("The syntax, dissected", "Three keywords, three relationships to the view", "FIXED: the view does not matter"); INCLUDE ("INCLUDE: go finer, then come back") and EXCLUDE ("EXCLUDE: go coarser, repeat on every row"); order of operations and the context-filter trick ("LODs in the order of operations (top runs first)", "The percent of total that refuses to re-base", "The context-filter trick, step by step", "Table-scoped LOD and the share-of-company calculation"); FIXED results as dimensions, bins and filters ("What you can do with a FIXED result", "Order Value and Order Value Band", "The classic FIXED patterns").
- Tableau Public users: everything in this lab works in Tableau Public. Save to your profile as "Meridian L2 M03" and hide it from your gallery.
- All formulas are also in `snippets/lod.txt`.
- **How the checkpoint values were computed.** Every number below was produced with Python (pandas) over `shared-data/data/L1-core/sales_all.csv` joined to `products.csv` (Category) and `stores.csv` (Region), using the same grouping the LOD performs: first order date = `groupby(CustomerID).OrderDate.min()`; order value = `groupby(OrderID).LineTotal.sum()`; store revenue = `groupby([Region, StoreID]).LineTotal.sum()`; region and category totals = plain sums. Grand totals, region totals and the 2025 cohort count (1,892) are also in `shared-data/REFERENCE_NUMBERS.md`.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv` and `stores.csv` from the left pane onto the canvas to create relationships. Confirm the relationship fields: Sales–Products on **ProductID**; Sales–Stores on **StoreID**. Rename the data source **Meridian Sales** (double-click its name).
3. Rename the fields you will use (right-click → **Rename**): `LineTotal` → **Line Total**, `OrderDate` → **Order Date**, `CustomerID` → **Customer ID**, `OrderID` → **Order ID**, `StoreID` → **Store ID**.
4. Optionally create an extract (**Data Source page → Extract**). Go to Sheet 1. The Module 1–2 tables (Returns, Targets, Inventory, Employees) are not needed for this lab.

---

## Part A: First Order Date and cohorts (≈20 min)

Dana's question lives at the **customer** level: when did each customer first buy? Nothing on the shelves can produce that, so you fix a calculation there.

1. Open `Meridian-L2-M02.twbx`. Create a new worksheet (**Worksheet → New Worksheet**) and name it **Cohorts**.
2. **Analysis → Create Calculated Field…**. Name it **First Order Date** and enter:

```text
{FIXED [Customer ID] : MIN([Order Date])}
```

3. Click **OK**. The field appears in the Data pane under the Sales table with a date (calendar) icon, in the dimensions area, because a FIXED result is a row-level value.
4. Check it before trusting it. Drag **Customer ID** to Rows, then **Order Date** to Rows (right-click the pill → choose **Exact Date** so each order appears), then **First Order Date** to Rows (right-click → **Exact Date**). Scroll to customer **C000001**: seven orders from 2022-03-04 to 2026-07-10, and the same **2022-03-04** on every row.
5. Now remove **Customer ID** and **Order Date** from Rows. Add **First Order Date** to Rows as **Year** (right-click → **Year**, the discrete option). Five rows, 2022 to 2026. The LOD did not change when the view changed: that is FIXED ignoring the view.
6. Clear the sheet (**Worksheet → Clear → Sheet**). Create a second calculated field, **Cohort Year**:

```text
YEAR([First Order Date])
```

7. Cohort Year lands in the Data pane as a number, probably in the measures area. Drag it up into the dimensions area (above the line), or right-click it → **Convert to Dimension**. It must be a discrete (blue) dimension.
8. Drag **Cohort Year** to Columns. Drag **Customer ID** to Rows; the pill is a dimension, so right-click it → **Measure → Count (Distinct)**. It becomes **CNTD(Customer ID)** and the view becomes a bar chart of distinct customers by the year of their first order. If Tableau shows a text table instead, open **Show Me** and choose the vertical bar.
9. Right-click the **CNTD(Customer ID)** pill → **Show Mark Labels** (or click **Label** on the Marks card → **Show mark labels**).

> 📷 _Screenshot: five bars descending from 2022 to 2026, labelled 11,410 · 5,288 · 2,853 · 1,892 · 1,283._

> ✅ **Checkpoint A1:** Customers acquired per year (COUNTD of Customer ID by Cohort Year): **2022 = 11,410**, **2023 = 5,288**, **2024 = 2,853**, **2025 = 1,892**, **2026 = 1,283**. The 2025 value matches REFERENCE_NUMBERS "customers whose first order was in 2025 = 1,892". The five bars sum to **22,726**, the number of customers who ever purchased. Method: `sales.groupby('CustomerID').OrderDate.min().dt.year.value_counts()`.

Now new versus returning revenue.

10. New worksheet named **New vs Returning**. Create a calculated field **Is New Customer**:

```text
YEAR([Order Date]) = [Cohort Year]
```

A row is "new" when the order falls in the same year as the customer's first order. Because Cohort Year is row-level (it came from FIXED), this is an ordinary row-level boolean; no aggregates needed.

11. Drag **Order Date** to Columns (keep the default discrete **YEAR**). Drag **Line Total** to Rows. Drag **Is New Customer** to **Color**. You have stacked bars: True (new) and False (returning) per year.
12. Right-click the **SUM(Line Total)** pill → **Quick Table Calculation → Percent of Total**. The default Table (across) gives each segment's share of all five years; you want the share within each year, so right-click the pill again → **Compute Using → Table (down)**. Hover the True segment of 2025.

> ✅ **Checkpoint A2:** Revenue by year and customer status (SUM of Line Total grouped by order year and by whether order year = first-order year):
>
> | Year | New customers | Returning customers | New % |
> |---|---|---|---|
> | 2022 | $8,207,620.96 | — | 100% |
> | 2023 | $3,804,289.00 | $5,562,663.25 | 40.61% |
> | 2024 | $2,146,906.17 | $8,318,940.77 | 20.51% |
> | 2025 | $1,448,347.65 | $10,367,311.96 | 12.26% |
> | 2026 | $954,223.29 | $9,802,916.91 | 8.87% |
>
> In 2022 every customer is new by definition (the data starts 2022-01-01). The shrinking new share is Dana's answer: Meridian's revenue is increasingly carried by returning customers.

13. Remove the table calculation (right-click the pill → **Clear Table Calculation**) so the sheet shows dollars, and save the workbook (**File → Save As…** `Meridian-L2-M03.twbx`, packaged workbook).

## Part B: Order Value, bins and bands (≈20 min)

Tomás's question lives at the **order** level. The data is at line level, so the order total does not exist until you fix it.

1. New worksheet named **Order Value Histogram**. Create a calculated field **Order Value**:

```text
{FIXED [Order ID] : SUM([Line Total])}
```

2. Order Value is a row-level number: every line of an order carries the order's total. Verify on C000001 if you like: order SO-101778 has four lines (18.72, 94.99, 224.99, 139.99) and each shows Order Value **478.69**.
3. In the Data pane, right-click **Order Value** → **Create → Bins…**. Set **Size of bins** to **100** and click **OK**. A new field **Order Value (bin)** appears in the dimensions area. (If **Bins** is missing from the menu, the calculation is not FIXED; INCLUDE and EXCLUDE results cannot be binned.)
4. Drag **Order Value (bin)** to Columns and **Order ID** to Rows; right-click the Order ID pill → **Measure → Count (Distinct)**. You have a histogram of orders by $100 band.
5. Right-click the **Order Value (bin)** pill on Columns and make sure **Show Missing Values** is ticked, so an empty bin shows as a gap rather than disappearing. Hover the tallest bar.

> 📷 _Screenshot: a right-skewed histogram; the second bar (100–199) is tallest at 20,962; a long thin tail reaches 7,200._

> ✅ **Checkpoint B1:** The tallest bin is **100** (orders from $100.00 to $199.99) with **20,962** orders; the first bin (0) has **17,279**, then **17,072**, **12,385**, **8,296**, **6,393**, **4,641**, **3,849**, **3,031**, **2,420**, **1,874** (bin 1000). There are **59** non-empty bins and the last is **7,200** (largest order SO-168464 = $7,229.94, three lines). Method: `(order_value // 100 * 100).value_counts()`.

6. New worksheet named **Order Value Bands**. Create a calculated field **Order Value Band**:

```text
IF [Order Value] < 100 THEN 'Under $100'
ELSEIF [Order Value] < 500 THEN '$100-500'
ELSEIF [Order Value] < 1000 THEN '$500-1,000'
ELSE '$1,000+' END
```

7. Drag **Order Value Band** to Rows and **Order ID** to Text; change the pill to **Count (Distinct)**. Drag **Line Total** to Text as well (drop it on the Marks card; Tableau adds **Measure Names/Measure Values**). Sort the rows in a sensible order by dragging the headers: Under $100, $100-500, $500-1,000, $1,000+.
8. Right-click **SUM(Line Total)** in the Measure Values card → **Add Table Calculation → Percent of Total**, Compute Using **Table (down)**.

> ✅ **Checkpoint B2:** Orders and revenue by band (one order counted once; revenue = SUM of Line Total):
>
> | Band | Orders | Revenue | % of revenue |
> |---|---|---|---|
> | Under $100 | 17,279 | $1,079,838.61 | 2.13% |
> | $100-500 | 58,715 | $15,430,410.66 | 30.49% |
> | $500-1,000 | 20,334 | $14,310,918.24 | 28.28% |
> | $1,000+ | 12,367 | $19,792,052.45 | 39.10% |
> | Total | 108,695 | $50,613,219.96 | 100% |
>
> Tomás's answer: **12,367 orders over $1,000** (11.38% of orders) produce **39.10% of revenue**. No order totals exactly $1,000.00, so `> 1000` and `>= 1000` give the same count.

9. Prove the filter use. On a fresh sheet, drag **Order Value** to the **Filters** shelf → **All values** → set **At least 1000** → OK; then drag **Order ID** to Text as Count (Distinct). It reads **12,367**. Add **Line Total** to Text: **$19,792,052.45**. The filter kept every line of every large order because each line carries the order's total. Delete this scratch sheet or keep it as **Large Orders**.

Now the trap the lecture warned about.

10. New worksheet (scratch). Drag **Order Value** to Text. Tableau wraps it as **SUM(Order Value)**; right-click → **Measure → Average**. It reads **$590.85**.
11. Drag **Line Total** to Text and **Order ID** to Text (Count Distinct), then drag the Level 1 calculated field **Average Order Value** onto Text as well (it exists from Level 1 Module 7 or the Level 2 starter; create it only if your workbook lacks it):

```text
SUM([Line Total]) / COUNTD([Order ID])
```

> ✅ **Checkpoint B3:** **AVG(Order Value) = $590.85** but **Average Order Value = $465.64** (REFERENCE_NUMBERS). Why: the FIXED result is repeated on every line of the order, so AVG over 169,502 lines counts a three-line order three times and over-weights big multi-line orders. The true average order value is revenue divided by distinct orders. Method: `order_value.mean()` = 465.6444 vs `sales.join(order_value).OrderValue.mean()` = 590.85. If you put **Order ID** on Detail so that each mark is one order, `AVG(Order Value)` would be right, but you would have 108,695 marks; divide by COUNTD instead.

12. Save.

## Part C: INCLUDE, the average store inside a region (≈15 min)

Marcus wants a bar per region showing the **average store**, not the region total. The view is too coarse; INCLUDE goes one level finer and comes back.

1. New worksheet named **Avg Store per Region**. Create a calculated field **Store Revenue (INCLUDE)**:

```text
{INCLUDE [Store ID] : SUM([Line Total])}
```

2. Drag **Region** to Columns and **Store Revenue (INCLUDE)** to Rows. Tableau wraps it as **SUM(...)**. Right-click the pill → **Measure → Average**. Show mark labels.
3. Hover Online: one store (WEB), so the average store equals the region total.

> ✅ **Checkpoint C1:** AVG of the INCLUDE expression per region (region revenue ÷ number of stores with sales): **Central $766,296.14** (8 stores), **East $670,834.97** (13), **Mountain $775,337.02** (6), **Online $21,886,208.83** (1), **West $768,647.10** (12). Method: `groupby(['Region','StoreID']).LineTotal.sum().groupby('Region').mean()`. These equal the REFERENCE_NUMBERS "Revenue per physical store by region".

4. Change the aggregation to **Maximum**: the best store in each region (Central $823,480.17 Grand Rapids; East $802,016.83 Boston; Mountain $811,368.66 Colorado Springs; West $784,552.54 Flagstaff). Change it to **Minimum**: East drops to $242,526.19 (Portland, opened 2025).
5. Change it to **Sum**. Now drag **Line Total** to Rows next to it.

> ✅ **Checkpoint C2:** With SUM, the INCLUDE bars are identical to SUM(Line Total): Central **$6,130,369.16**, East **$8,720,854.58**, Mountain **$4,652,022.13**, Online **$21,886,208.83**, West **$9,223,765.26** (REFERENCE_NUMBERS: revenue by region). Summing the store totals back up gives the region total; the outer aggregate is what makes INCLUDE useful.

6. Set the aggregation back to **Average**, remove the SUM(Line Total) pill, and save.

## Part D: EXCLUDE, each category's share of its region (≈15 min)

Marcus's second request is a Region × Category table where each cell shows the category's share of that region. The view is too fine; EXCLUDE removes Category to get the region total on every row.

1. New worksheet named **% of Region**. Drag **Region** to Columns and **Category** to Rows. Drag **Line Total** to Text.
2. Create a calculated field **Region Total (EXCLUDE)**:

```text
{EXCLUDE [Category] : SUM([Line Total])}
```

3. Drag it onto Text as well (Measure Values appears). Tableau wraps it as **SUM(...)**. Read the Online column: every category row shows **$21,886,208.83**, the Online total. Each mark maps to exactly one coarser value, so SUM, MIN, AVG or ATTR of this field all give the same number; try switching the aggregation to Minimum and back.

> ✅ **Checkpoint D1:** `SUM({EXCLUDE [Category] : SUM([Line Total])})` shows the region total on every category row: **Online $21,886,208.83**, **West $9,223,765.26**, **East $8,720,854.58**, **Central $6,130,369.16**, **Mountain $4,652,022.13**.

4. Create a calculated field **% of Region**:

```text
SUM([Line Total]) / SUM({EXCLUDE [Category] : SUM([Line Total])})
```

5. Remove the two existing text fields and drag **% of Region** to Text. Right-click the pill → **Format…** → Numbers → **Percentage, 2 decimals**. Right-click the **Category** header → **Sort → Descending by % of Region**.

> 📷 _Screenshot: a 7 × 5 text table of percentages; Water Sports is the top row at roughly 39–40% in every region; each column adds to 100%._

> ✅ **Checkpoint D2:** **Water Sports share within Online = 38.75%** ($8,479,866.43 ÷ $21,886,208.83). Other regions: Central 40.17%, East 39.96%, Mountain 39.70%, West 38.65%. Each region column sums to 100%. Method: pivot of SUM(LineTotal) by Category × Region divided by column totals. Compare with the Level 1 table calculation `SUM([Line Total]) / TOTAL(SUM([Line Total]))` computed Table (down): the same numbers, but the LOD version keeps working if you move Region to a filter or a different shelf.

6. Save.

## Part E: FIXED and the order of operations (≈15 min)

Lena wants a percent of company total that does not change when a regional manager filters the dashboard to their region. Then you will make it change on purpose.

1. New worksheet named **% of Total (fixed)**. Create a calculated field **% of Total (fixed)**:

```text
SUM([Line Total]) / SUM({FIXED : SUM([Line Total])})
```

`{FIXED : SUM([Line Total])}` has no dimensions, so it is one number for the whole data source; `{SUM([Line Total])}` is an accepted shorthand for the same thing.

2. Drag **Region** to Rows and **% of Total (fixed)** to Text; format as percentage with 2 decimals. Also drag **Line Total** to Text. The percentages read Online 43.24%, West 18.22%, East 17.23%, Central 12.11%, Mountain 9.19%, and sum to 100%.
3. Drag **Region** to the **Filters** shelf and keep only **Online**. Click OK.

> ✅ **Checkpoint E1:** With an ordinary Region filter set to Online, the single remaining row still reads **43.24%**: $21,886,208.83 ÷ **$50,613,219.96**. The denominator did not change because FIXED is computed *before* dimension filters in the order of operations. (The Level 1 table-calc version would show 100% here; try it on a copy of the sheet if you want to see the difference.)

4. Right-click the **Region** filter pill → **Add to Context**. The pill turns grey.

> ✅ **Checkpoint E2:** The row now reads **100.00%**. Context filters are applied *before* FIXED, so the denominator became the Online total, $21,886,208.83. Remove the filter from context (right-click → **Remove from Context**) and it returns to 43.24%.

5. Make it more visible. Drag **Category** to Rows below Region (filter still Online, not in context). Water Sports reads **16.75%** ($8,479,866.43 ÷ $50,613,219.96: share of the whole company). Add the filter to context again: Water Sports reads **38.75%**, the same share-of-region you computed with EXCLUDE in Part D.
6. Decide which Lena wants. Her dashboard shows a regional manager "your region's share of the company", so the filter stays **out** of context. Write that decision in the sheet's caption (**Worksheet → Show Caption**) so the next analyst knows it is deliberate.
7. Remove the filter from context, keep it on the shelf, and save as `Meridian-L2-M03.twbx`.

## Wrap-up

- Save as `Meridian-L2-M03.twbx` (**File → Save As…**, type Tableau Packaged Workbook).
- What you built: four FIXED fields that Module 4 reuses (First Order Date, Cohort Year, Order Value, Order Value Band); a cohort chart whose 2025 bar is 1,892; a histogram and band table of order values; an INCLUDE average-store bar; an EXCLUDE share-of-region table; and a FIXED percent of total whose denominator you controlled with a context filter.
- What's next: Module 4 opens this file and nests LODs (top product per subcategory), computes repeat-purchase rate (92.2%) and new vs returning customers over time, and combines LODs with dates, relationships, sets and parameters.

## Stretch goals

1. **Customer Lifetime Revenue, banded.** Create `Customer Lifetime Revenue = {FIXED [Customer ID] : SUM([Line Total])}` and a band calculation (Under $500 / $500–2,000 / $2,000–5,000 / $5,000+). Show COUNTD(Customer ID) and SUM(Line Total) per band. — *Answer:* Under $500: **2,338** customers, $648,744.79 · $500–2,000: **9,515**, $11,906,063.47 · $2,000–5,000: **9,510**, $29,625,640.81 · $5,000+: **1,363**, $8,432,770.89. Total 22,726. Average lifetime revenue per buyer $2,227.11; the largest customer $12,636.23. Method: `groupby('CustomerID').LineTotal.sum()` then `pd.cut`-style banding.
2. **Days Since First Order at order level.** Create `Days Since First Order = DATEDIFF('day', [First Order Date], [Order Date])`. It is row-level, so you can filter on it. How many orders were placed on the customer's first day (0 days)? — *Answer:* **22,759** orders (COUNTD of Order ID where Days Since First Order = 0). That is 33 more than 22,726 customers because 33 customers placed two separate orders on their first day. Orders within 365 days of the first order: **46,083**. Maximum: **1,763** days. For C000001, order SO-199431 on 2026-07-10 is 1,589 days after 2022-03-04.
3. **Revenue of the 2025 cohort.** Filter **Cohort Year = 2025** on the New vs Returning sheet. — *Answer:* the 1,892 customers acquired in 2025 spent **$1,448,347.65** in 2025 (12.26% of that year's revenue) and **$844,583.90** in 2026 so far. Because Cohort Year is FIXED, this filter is an ordinary dimension filter and does not alter the First Order Date values themselves.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| *Cannot mix aggregate and non-aggregate arguments with this function* when writing `% of Region` or `% of Total (fixed)` | One side of the division is row-level (`[Line Total]`) and the other is an LOD/aggregate | Aggregate both sides: `SUM([Line Total]) / SUM({...})` |
| *The calculation contains errors*: `{FIXED [Order ID] : [Line Total]}` | The expression after the colon must be an aggregate | Use `SUM([Line Total])` |
| Cohort chart shows a continuous axis or one bar | Cohort Year is a measure / continuous | Drag it into the dimensions area or right-click → Convert to Dimension, then → Convert to Discrete |
| **Create → Bins** missing on the field | The field is INCLUDE/EXCLUDE (or an aggregate), not a row-level FIXED result | Rewrite as `{FIXED [Order ID] : SUM([Line Total])}` |
| AVG(Order Value) ≠ $465.64 | Row-level FIXED values are repeated per line; AVG is line-weighted | Use `SUM([Line Total]) / COUNTD([Order ID])` |
| *Cannot blend the secondary data source because one or more fields use an unsupported aggregation* | An LOD written against a blended (paperclip) secondary source | Relate or join the tables into one data source (Module 1); LODs are not supported on blended secondaries |
| Checkpoint E1 shows 100% instead of 43.24% | The Region filter is already in context (grey pill), or you used `TOTAL()` | Right-click the pill → Remove from Context; check the formula uses `{FIXED : ...}` |

## Answer key

All calculated fields used in this lab, in order:

```text
// First Order Date
{FIXED [Customer ID] : MIN([Order Date])}

// Cohort Year (convert to a discrete dimension)
YEAR([First Order Date])

// Is New Customer
YEAR([Order Date]) = [Cohort Year]

// Order Value
{FIXED [Order ID] : SUM([Line Total])}

// Order Value (bin): right-click Order Value → Create → Bins, size 100

// Order Value Band
IF [Order Value] < 100 THEN 'Under $100'
ELSEIF [Order Value] < 500 THEN '$100-500'
ELSEIF [Order Value] < 1000 THEN '$500-1,000'
ELSE '$1,000+' END

// Average Order Value
SUM([Line Total]) / COUNTD([Order ID])

// Store Revenue (INCLUDE)   -> wrap in AVG on the shelf
{INCLUDE [Store ID] : SUM([Line Total])}

// Region Total (EXCLUDE)
{EXCLUDE [Category] : SUM([Line Total])}

// % of Region
SUM([Line Total]) / SUM({EXCLUDE [Category] : SUM([Line Total])})

// % of Total (fixed)
SUM([Line Total]) / SUM({FIXED : SUM([Line Total])})

// Stretch: Customer Lifetime Revenue
{FIXED [Customer ID] : SUM([Line Total])}

// Stretch: Customer Lifetime Band
IF [Customer Lifetime Revenue] < 500 THEN 'Under $500'
ELSEIF [Customer Lifetime Revenue] < 2000 THEN '$500-2,000'
ELSEIF [Customer Lifetime Revenue] < 5000 THEN '$2,000-5,000'
ELSE '$5,000+' END

// Stretch: Days Since First Order
DATEDIFF('day', [First Order Date], [Order Date])
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | Customers by Cohort Year: 11,410 · 5,288 · 2,853 · **1,892** · 1,283 (sum 22,726) |
| A2 | 2025 new $1,448,347.65 (12.26%) vs returning $10,367,311.96; 2023 new share 40.61%, 2024 20.51%, 2026 8.87% |
| B1 | Tallest bin 100 = 20,962 orders; bin 0 = 17,279; 59 bins; last bin 7,200 |
| B2 | Under $100 17,279 · $100-500 58,715 · $500-1,000 20,334 · $1,000+ 12,367 = 39.10% of revenue ($19,792,052.45) |
| B3 | AVG(Order Value) $590.85 vs SUM/COUNTD $465.64 |
| C1 | Avg store: Central $766,296.14 · East $670,834.97 · Mountain $775,337.02 · Online $21,886,208.83 · West $768,647.10 |
| C2 | SUM wrapper = region revenue (Online $21,886,208.83 … Mountain $4,652,022.13) |
| D1 | Region total on every category row (Online $21,886,208.83) |
| D2 | Water Sports in Online 38.75%; Central 40.17 · East 39.96 · Mountain 39.70 · West 38.65 |
| E1 | Online filtered (not context): 43.24%, denominator $50,613,219.96 |
| E2 | Online filter in context: 100.00%; Water Sports row 16.75% → 38.75% |
