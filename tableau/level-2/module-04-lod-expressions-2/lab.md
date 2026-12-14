# Lab 04: Level of Detail expressions II

**Course:** Tableau · Level 2 · Module 04
**Time:** 80–90 minutes (Parts A–D ≈ 45 min; Parts E–G ≈ 35 min; stretch goals optional)
**Stakeholder request:** Tomás Reyes, Merchandising Director, asks: "How loyal are our customers, really? I want the repeat-purchase rate, how much revenue comes from new versus returning customers each year, how big a basket is, and which product leads each subcategory." Priya Natarajan, Head of E-commerce, adds: "And when I filter to Online, I need to know whether a share is of the whole company or of the online channel. Also, who are our high-value customers, and how many have ever returned something?"
**You will build:** nine worksheets driven by LOD expressions: a repeat-rate KPI and histogram, a new-vs-returning stacked bar, a basket-size diagnostic, a share-of-category view that behaves correctly under a Region filter, a nested-LOD top-product list, lifetime value bands with a parameter-driven threshold, and a cross-fact returns metric.
**Start from:** `Meridian-L2-M03.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M04.twbx`

> **Sheet names matter.** Module 5 opens `Meridian-L2-M04.twbx` and expects the calculated fields **Orders per Customer**, **Customer Lifetime Revenue** and **CLV Band**, and the parameter **CLV Threshold**, named exactly as written here.

## Before you start

- Files needed: nothing new if you have `Meridian-L2-M03.twbx`. It already contains the Module 1 model (Sales related to Products, Stores, Customers, Dates; Returns as a second base table related to Products, Stores, Customers and Dates, not to Sales; Targets, Inventory, Employees and the Category table) and the Module 3 calculations. Work in the **Meridian Sales** source; the Module 2 Prep outputs are not used.
- Field names: this lab writes the renamed fields with spaces: `[Order ID]`, `[Order Line ID]`, `[Order Date]`, `[Customer ID]`, `[Line Total]`, `[Quantity]`, `[Category]`, `[Subcategory]`, `[Product Name]`, `[Region]`, `[Return ID]`. If your fields are unrenamed (`OrderID`, `LineTotal`, …) use those instead.
- Module 3 fields this lab reuses: **First Order Date** `{FIXED [Customer ID] : MIN([Order Date])}`, **Cohort Year** `YEAR([First Order Date])`, **Order Value** `{FIXED [Order ID] : SUM([Line Total])}`.
- Concepts from the lecture this lab exercises, in deck order: nested LODs and multi-dimension FIXED (slides "Nested LOD: the max-of-sums pattern", "How Tableau evaluates a nested LOD", "LOD with multiple dimensions"; Part E); the LOD vs table calc decision and the three-numbers example ("The decision table", "One question, three numbers: Kayaks' share of Water Sports with Region = Online"; Part D); the pattern cookbook ("Pattern 1: repeat purchase rate" to "Pattern 6: customers who bought X and Y"; Parts A, B, C, F and stretch 1); LODs across relationships and parameters inside LODs ("An LOD aggregates the table that owns the measure", "The unrelated case and other relationship rules", "Parameters and sets inside LODs"; Parts F and G); the diagnostic crosstab ("Debugging an LOD that returns the wrong number"; used in Parts A and C).
- Tableau Public users: everything in this lab works in Tableau Public. Save to your profile as "Meridian L2 M04" and hide it from your gallery.
- All formulas are also in `snippets/lod2.txt`.

### Expected values: how they were computed

Every checkpoint number below is either quoted from `shared-data/REFERENCE_NUMBERS.md` or computed with Python (pandas) over `shared-data/data/L1-core/sales_all.csv` (169,502 rows) joined to `products.csv` on ProductID and `stores.csv` on StoreID, and over `shared-data/data/L2-analyst/returns.csv` (12,937 rows). The method is stated beside each number, for example "COUNTD of OrderID per CustomerID, then count of customers with ≥ 2".

### Rejoining if you don't have the previous file

1. Open Tableau Desktop and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` onto the canvas to create relationships (Sales–Products on ProductID; Sales–Stores on StoreID; Sales–Customers on CustomerID). Then drag `shared-data/data/L2-analyst/returns.csv` onto **Customers** (not onto Sales) and accept CustomerID = CustomerID, then drag the Returns table onto **Products** (ProductID) and **Stores** (StoreID), so Returns is a second base table related to the dimensions, as in Module 1. Dates, Targets, Inventory and Employees are not needed.
3. Rename the fields used above (right-click → **Rename**): `OrderID` → **Order ID**, `OrderLineID` → **Order Line ID**, `OrderDate` → **Order Date**, `CustomerID` (Sales) → **Customer ID**, `LineTotal` → **Line Total**, `ProductName` → **Product Name**, `ReturnID` → **Return ID**.
4. Create an extract (**Data Source page → Extract**, then **Sheet 1** and save the extract when prompted). LODs run much faster on Hyper.
5. Recreate the three Module 3 fields listed under *Before you start* (**Analysis → Create Calculated Field**). You can now start Part A.

---

## Part A: Repeat purchase rate (≈12 min)

Tomás's first question: what share of customers who ever bought came back for a second order?

1. Create a new worksheet and rename it **Repeat Rate**.
2. **Analysis → Create Calculated Field**. Name it **Orders per Customer** and enter:

```text
{FIXED [Customer ID] : COUNTD([Order ID])}
```

3. Click **OK**. The new field lands under Measures because it is numeric. Hover it in the Data pane: the tooltip shows the formula.
4. Create **Is Repeat Customer**:

```text
[Orders per Customer] >= 2
```

5. Create **Repeat Purchase Rate**:

```text
COUNTD(IF [Is Repeat Customer] THEN [Customer ID] END) / COUNTD([Customer ID])
```

6. Drag **Repeat Purchase Rate** to **Text** on the Marks card. Right-click the pill → **Format…** → Numbers → Percentage, 1 decimal.
7. Before trusting the number, build the diagnostic crosstab from the lecture: new worksheet **Diag Orders per Customer**; drag **Customer ID** to Rows, **Orders per Customer** to Text, then **Order ID** to Text as well and change its aggregation to **COUNTD** (right-click the pill → Measure → Count (Distinct)). The two columns must be identical on every row. Scroll to any customer and check. Keep this sheet; you can hide it later (right-click the tab → **Hide Sheet**).

> 📷 _Screenshot: the Repeat Rate sheet showing a single text mark reading 92.2%; the Diag sheet beside it with matching Orders per Customer and CNTD(Order ID) columns._

> ✅ **Checkpoint A1:** **Repeat Purchase Rate = 92.2%** (REFERENCE_NUMBERS: customers with ≥2 orders = 20,959 of 22,726 buyers, 92.2%). Method: COUNTD of OrderID per CustomerID; count customers with ≥ 2; divide by customers with ≥ 1. If you see 100%, you have Customer ID on the view. If you see a higher number, you used COUNT instead of COUNTD.

Now the distribution of customers by how many orders they placed.

8. New worksheet **Orders Histogram**. Drag **Orders per Customer** to **Columns**. It arrives as SUM. Right-click the pill → **Dimension**, then right-click again → **Discrete**. You get one header per order count, 1 to 17.
9. Drag **Customer ID** to **Rows** and change it to **Count (Distinct)** (right-click → Measure → Count (Distinct)).
10. Drag **Is Repeat Customer** to **Color**. The "1" bar is False, every other bar True.

> ✅ **Checkpoint A2:** Bar heights (method: customers grouped by distinct order count): **1 order = 1,767**, 2 = 2,466, 3 = 3,181, **4 = 3,612** (the peak), 5 = 3,527, 6 = 2,977, 7 = 2,159, 8 = 1,405, 9 = 830, 10 = 415, 11 = 213, 12 = 106, 13 = 47, 14 = 13, 15 = 3, 16 = 3, **17 = 2**. The bars sum to 22,726 buyers. Average orders per buyer = 4.78 (REFERENCE_NUMBERS).

## Part B: New vs returning revenue by year (≈10 min)

A customer is *New* in the year of their first order and *Returning* in every later year. The status belongs to the order, not to the customer.

1. New worksheet **Customer Status by Year** (Module 3 already has a sheet named *New vs Returning*; Tableau needs a different name).
2. Create **Customer Status**:

```text
IF YEAR([Order Date]) = [Cohort Year] THEN "New" ELSE "Returning" END
```

(If **Cohort Year** is missing, create it first as `YEAR({FIXED [Customer ID] : MIN([Order Date])})`.)

3. Drag **Order Date** to **Columns**; keep the default discrete **YEAR(Order Date)**.
4. Drag **Line Total** to **Rows** and **Customer Status** to **Color**. You have stacked bars by year.
5. To read the New share per year, right-click **SUM(Line Total)** on Rows → **Quick Table Calculation → Percent of Total**, then right-click the Δ pill → **Compute Using → Customer Status** so each year's two segments sum to 100%. (This is a case from the decision table where a table calc is the simplest tool: the dimension is in the view and the result should follow the view.) Note the values, then right-click the pill → **Clear Table Calculation** to return to dollars.
6. Drag **Line Total** to **Label** so the bars show their values.

> 📷 _Screenshot: five stacked bars; 2022 is entirely one colour (New); the New segment shrinks every year while Returning grows._

> ✅ **Checkpoint B:** Method: SUM of LineTotal by YEAR(OrderDate) × status, where status compares the order's year with the customer's first-order year.
>
> | Year | New | Returning | Total | New % |
> |---|---|---|---|---|
> | 2022 | $8,207,620.96 | $0.00 | $8,207,620.96 | 100.0% |
> | 2023 | $3,804,289.00 | $5,562,663.25 | $9,366,952.25 | 40.6% |
> | 2024 | $2,146,906.17 | $8,318,940.77 | $10,465,846.94 | 20.5% |
> | 2025 | $1,448,347.65 | $10,367,311.96 | $11,815,659.61 | 12.3% |
> | 2026 | $954,223.29 | $9,802,916.91 | $10,757,140.20 | 8.9% |
>
> The totals match REFERENCE_NUMBERS "Revenue by year". New customers per year (COUNTD of Customer ID where status = New): 11,410 / 5,288 / 2,853 / **1,892** (REFERENCE_NUMBERS: customers whose first order was in 2025) / 1,283.

## Part C: Basket size and the AVG trap (≈10 min)

1. New worksheet **Basket Size**.
2. Create **Lines per Order**:

```text
{FIXED [Order ID] : COUNT([Order Line ID])}
```

3. Drag **Lines per Order** to **Text** and change the aggregation to **AVG** (right-click → Measure → Average). Read the value: about **1.98**. This is the AVG trap from the lecture: Tableau averages across 169,502 lines, so a four-line order counts four times.
4. Remove it. Create **Avg Lines per Order** (the COUNTD trick: divide by the number of orders):

```text
COUNT([Order Line ID]) / COUNTD([Order ID])
```

5. Create **Avg Items per Order**:

```text
SUM([Quantity]) / COUNTD([Order ID])
```

6. Drag both to the view (double-click each; they stack under **Measure Values**). Format to 2 decimals.
7. Optional proof of the reciprocal trick: create **Order Count via LOD** as `SUM(1 / [Lines per Order])` and add it to the view. It equals COUNTD([Order ID]).
8. Histogram: new worksheet **Lines per Order Dist**. Drag **Lines per Order** to Columns (convert to Dimension, Discrete) and **Order ID** to Rows as Count (Distinct).

> ✅ **Checkpoint C:** **Avg Lines per Order = 1.56** (169,502 lines / 108,695 orders; REFERENCE_NUMBERS: average basket size 1.56). **Avg Items per Order = 1.93** (210,224 units / 108,695 orders). The wrong AVG([Lines per Order]) reads **1.98** (method: mean of the per-order line count repeated on each line). **Order Count via LOD = 108,695**. Histogram: 1 line = 65,521 orders, 2 = 29,999, 3 = 8,717, 4 = 4,458.

## Part D: Share of category inside a filtered view (≈13 min)

Priya's question. Build Kayaks' share of Water Sports two ways and watch what a Region filter does to each.

1. New worksheet **Category Share**.
2. Drag **Category** to **Filters**, choose only **Water Sports**. Drag **Subcategory** to Rows and **Line Total** to Columns. Five bars: Dry Bags, Kayaks, PFDs, Paddleboards, Paddles.
3. Create **Category Revenue (FIXED)**:

```text
{FIXED [Category] : SUM([Line Total])}
```

4. Create **% of Category (FIXED)**:

```text
SUM([Line Total]) / SUM([Category Revenue (FIXED)])
```

5. Create **% of Category (EXCLUDE)**:

```text
SUM([Line Total]) / SUM({EXCLUDE [Subcategory] : SUM([Line Total])})
```

6. Drag **% of Category (FIXED)** and **% of Category (EXCLUDE)** to **Label** (hold Ctrl while dropping the second, or use Measure Values). Format both as percentages with 2 decimals. With no Region filter they agree.

> ✅ **Checkpoint D1 (no Region filter):** Kayaks = **$4,903,817.80** of Water Sports **$19,838,886.94** (REFERENCE_NUMBERS: Water Sports revenue) → **24.72%** by both formulas. Method: SUM of LineTotal where Subcategory = Kayaks over SUM where Category = Water Sports.

7. Drag **Region** to **Filters** and choose only **Online**. Show the filter card (right-click the pill → **Show Filter**) so you can toggle it later.
8. Read the two labels on the Kayaks bar. They now differ. The FIXED version still divides by all Water Sports because FIXED is evaluated before the Region dimension filter; the EXCLUDE version divides by *online* Water Sports because EXCLUDE is evaluated after it.
9. Right-click the **Region** pill on Filters → **Add to Context**. The pill turns grey. The FIXED label now matches the EXCLUDE label, because context filters run before FIXED. Remove it from context again (right-click → **Remove from Context**) so the sheet demonstrates the difference.
10. Write one sentence in the sheet caption (**Worksheet → Show Caption**) saying which number answers "share of total Water Sports" and which answers "share of online Water Sports".

> 📷 _Screenshot: five horizontal bars for Water Sports subcategories with the Region filter set to Online; the Kayaks bar carries two labels, 10.57% and 24.73%._

> ✅ **Checkpoint D2 (Region = Online, not in context):** Kayaks online = **$2,097,088.10**. **% of Category (FIXED) = 10.57%** (2,097,088.10 / 19,838,886.94: online Kayaks as a share of all Water Sports). **% of Category (EXCLUDE) = 24.73%** (2,097,088.10 / 8,479,866.43: online Kayaks as a share of online Water Sports). With Region in context, both read 24.73%. Method: SUM of LineTotal filtered by Subcategory, Category and Region (via stores.csv) as described.

## Part E: Nested LOD: top product per subcategory (≈12 min)

Tomás wants the leading product in each of the 35 subcategories, as a filterable list.

1. New worksheet **Top Product per Subcategory**.
2. Create **Product Revenue in Subcategory** (the inner LOD; saving it as its own field makes the next step readable and lets Tableau reuse one query):

```text
{FIXED [Subcategory], [Product Name] : SUM([Line Total])}
```

3. Create **Top Product Revenue in Subcategory** (the outer LOD). Write it in full as the course curriculum states it, so you can see the nesting:

```text
{FIXED [Subcategory] : MAX({FIXED [Subcategory], [Product Name] : SUM([Line Total])})}
```

4. Create **Is Top Product**:

```text
{FIXED [Subcategory], [Product Name] : SUM([Line Total])} = [Top Product Revenue in Subcategory]
```

5. Drag **Category**, **Subcategory** and **Product Name** to Rows, in that order. Drag **Line Total** to Text. You see 343 products.
6. Drag **Is Top Product** to **Filters** and tick **True**. The list collapses to one product per subcategory.
7. Add **Top Product Revenue in Subcategory** to Text (as **MIN**, so Tableau does not sum the repeated value) and confirm it equals SUM(Line Total) on every row.
8. Right-click the **Line Total** text and sort the rows descending to find the overall leader.

> 📷 _Screenshot: a text table of 35 rows, one per subcategory, with Category, Subcategory and the winning Product Name; Paddles → Expedition Paddle 330 at the top when sorted._

> ✅ **Checkpoint E:** Exactly **35 rows** (one per subcategory; no ties in this data). **Kayaks → Expedition Kayak 960, $662,568.73**. **Jackets → Ultralight Jacket 520, $168,851.21**. Overall leader: **Paddles → Expedition Paddle 330, $803,626.14** (REFERENCE_NUMBERS: top product). Also: Dry Bags → Thermal Dry Bag 270 ($760,446.93), PFDs → Summit PFD 410 ($682,404.39), Tents → Trail Tent 690 ($290,181.63), Hiking Boots → Classic Hiking Boot 250 ($91,993.97, the smallest winner). The 35 winners total **$9,363,829.40** (Analysis → Totals → Show Column Grand Totals). Method: SUM of LineTotal by Subcategory × ProductName; keep the max row per Subcategory.

## Part F: Customer lifetime value bands and a threshold parameter (≈12 min)

1. New worksheet **CLV Bands**.
2. Create **Customer Lifetime Revenue**:

```text
{FIXED [Customer ID] : SUM([Line Total])}
```

3. Create **CLV Band**:

```text
IF [Customer Lifetime Revenue] < 500 THEN "<$500"
ELSEIF [Customer Lifetime Revenue] < 2000 THEN "$500-2k"
ELSEIF [Customer Lifetime Revenue] < 5000 THEN "$2k-5k"
ELSE "$5k+" END
```

4. Drag **CLV Band** to Rows. Drag **Customer ID** to Text as **Count (Distinct)** and **Line Total** to Text (it joins Measure Values). Sort the bands manually (right-click **CLV Band** → **Sort… → Manual**) into the order <$500, $500-2k, $2k-5k, $5k+.
5. Create the parameter: right-click in the Data pane → **Create Parameter…**. Name **CLV Threshold**, Data type **Float**, Current value **5000**, Allowable values **Range**, Minimum 500, Maximum 10000, Step size 500. Click **OK**, then right-click the parameter → **Show Parameter**.
6. Create **High Value**:

```text
[Customer Lifetime Revenue] >= [CLV Threshold]
```

7. New worksheet **High Value Customers**. Drag **High Value** to Rows and **Customer ID** (Count (Distinct)) to Text. Move the parameter slider and watch the True count change.
8. The parameter can also live *inside* the braces. Create **High Value Lines** to prove it:

```text
{FIXED [Customer ID] : SUM(IF [Line Total] >= [CLV Threshold] / 10 THEN 1 END)}
```

Drag it to the Diag sheet next to Customer ID and change the parameter: the values re-query. A parameter is a constant at query time, so it is legal anywhere inside an LOD.

9. Optional: right-click **High Value** → **Create → Set** to get a set you can reuse in Module 7's set actions.

> ✅ **Checkpoint F:** Method: SUM of LineTotal per CustomerID, binned with the band boundaries above (lower bound inclusive).
>
> | Band | Customers | Revenue |
> |---|---|---|
> | <$500 | 2,338 | $648,744.79 |
> | $500-2k | 9,515 | $11,906,063.47 |
> | $2k-5k | 9,510 | $29,625,640.81 |
> | $5k+ | 1,363 | $8,432,770.89 |
>
> Totals: 22,726 customers, $50,613,219.96. **High Value = True at 5,000 → 1,363 customers**; at 2,500 → 8,181; at 10,000 → 12. Largest lifetime revenue = $12,636.23; median = $1,922.77.

## Part G: Cross-fact LOD: who has ever returned? (≈8 min)

Return ID lives in the **Returns** table, a second base table related to Customers, Products, Stores and Dates (Module 1), not to Sales. An LOD that counts it must fix on a key that Returns can reach: the **Customers** table's Customer ID, which Sales reaches too.

1. New worksheet **Returners**.
2. Create **Returns per Customer**:

```text
{FIXED [Customer ID (Customers)] : COUNT([Return ID])}
```

Use the **Customer ID** from the **Customers** table: drag it from the Customers group of the Data pane into the editor (when two tables carry the same field name, Tableau writes the second as `[Customer ID (Customers)]`; if your Customers key is still called `CustomerID`, use that). The Sales copy of Customer ID has no relationship path to Returns and would return one repeated value for every customer (the unrelated case from the lecture); the Returns table's own `CustomerID (Returns)` counts returns but has no path to Sales.

3. Create **Ever Returned**:

```text
[Returns per Customer] > 0
```

4. Create **Share Who Ever Returned**:

```text
COUNTD(IF [Ever Returned] THEN [Customer ID] END) / COUNTD([Customer ID])
```

5. Drag **Share Who Ever Returned** to Text; format as a percentage.
6. Now the denominator trap: duplicate the sheet and, in the copy, replace `[Customer ID]` in the denominator with the **Customers** table's CustomerID field (create **Share Who Ever Returned (all customers)**). The share drops, because the dimension table contributes all 24,000 customers, including 1,274 who never bought.
7. Drag **Returns per Customer** to the Diag sheet: customers with no returns show **Null**, not 0. Wrap it in `ZN()` if you ever chart the count.

> ✅ **Checkpoint G:** **9,483 customers** have at least one return (method: distinct CustomerID in returns.csv; every one also appears in sales). **Share Who Ever Returned = 41.7%** (9,483 / 22,726 buyers). **Share (all customers) = 39.5%** (9,483 / 24,000). Returns per Customer ranges 1–7 among returners. Tomás wants the share of *buyers*, 41.7%; say so in the sheet caption.

## Wrap-up

- Save as `Meridian-L2-M04.twbx` (**File → Save As**, type Packaged Workbook).
- What you built: nine LOD-driven sheets plus two diagnostics; the reusable fields Orders per Customer, Lines per Order, Customer Lifetime Revenue, CLV Band, Is Top Product; the parameter CLV Threshold.
- What you learned: a FIXED value is a row-level value and AVG of it is weighted by rows; FIXED ignores dimension filters while EXCLUDE respects them; nesting computes the inner LOD first; across relationships the measure's table sets the grain and two copies of a key give two denominators.
- What's next: Module 5 opens this file and builds advanced table calculations (WINDOW functions, LOOKUP, RANK variants) on top of these fields.

## Stretch goals

1. **Bought both Camping and Water Sports.** Create `Bought Camping = {FIXED [Customer ID] : SUM(IF [Category] = "Camping" THEN 1 END)} > 0`, the same for Water Sports, and `Bought Both = [Bought Camping] AND [Bought Water Sports]`. Count customers where Bought Both is true. — *Answer:* **8,513** customers (37.5% of 22,726 buyers). 13,709 bought Camping and 13,248 bought Water Sports at least once. Method: set intersection of distinct CustomerID per category in sales_all.csv joined to products.csv.
2. **Average days between orders.** Create `Customer Span Days = DATEDIFF('day', {FIXED [Customer ID] : MIN([Order Date])}, {FIXED [Customer ID] : MAX([Order Date])})` and `Avg Gap per Customer = [Customer Span Days] / ([Orders per Customer] - 1)` (NULL for one-order customers because of division by zero handled with `IF [Orders per Customer] > 1 THEN … END`). To average it across customers rather than lines, build a sheet with Customer ID on Rows and MIN(Avg Gap per Customer) on Text, then **Analysis → Totals → Show Column Grand Totals** with the total set to Average; or compute `SUM([Avg Gap per Customer] / {FIXED [Customer ID] : COUNT([Order Line ID])}) / COUNTD(IF [Is Repeat Customer] THEN [Customer ID] END)`. — *Answer:* **294.8 days** (mean over the 20,959 repeat customers of (last order − first order) / (orders − 1)). Note: the mean of all individual consecutive gaps is 249.4 days (median 177); that version needs a LOOKUP table calc on a customer × order-date sheet, not an LOD, which is a good example for the decision table.
3. **Top product per subcategory in 2025 only.** Add a YEAR(Order Date) filter to Part E. The list changes because FIXED ignores the filter. — *Answer:* make YEAR(Order Date) a context filter (right-click → Add to Context), or add `YEAR([Order Date])` to both FIXED dimension lists; either way the flag is then evaluated per year.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Repeat Purchase Rate shows 100% | Customer ID (or another customer-level field) is on the view, so each mark is one customer | Remove it; the KPI needs a single mark |
| "Cannot mix aggregate and non-aggregate arguments" when comparing an LOD to SUM(Line Total) | A FIXED result is row-level | Wrap the LOD in SUM/MIN/ATTR, or compare row-level to row-level as in Is Top Product |
| AVG([Lines per Order]) reads 1.98 | AVG over lines weights multi-line orders | Use COUNT([Order Line ID]) / COUNTD([Order ID]) |
| % of Category (FIXED) does not change when Region is filtered | Expected: FIXED runs before dimension filters | Add Region to context, or use the EXCLUDE version |
| Part E shows 343 rows after filtering Is Top Product | The filter is on False or on both values | Edit the filter and tick True only |
| Returns per Customer is the same number for every customer | The LOD is fixed on the Sales copy of Customer ID, which has no path to Returns (the unrelated case), or built on a blended secondary source | Fix on the **Customers** table's Customer ID, the dimension both base tables share; relate, do not blend |
| Share Who Ever Returned = 39.5% instead of 41.7% | Denominator uses the Customers table's key (24,000) | Use the Sales table's Customer ID for "share of buyers" |
| Parameter change does nothing | The calc references a literal 5000, not the parameter | Replace the literal with [CLV Threshold] |

## Answer key

All formulas used in this lab, in order:

```text
// Part A
Orders per Customer      = {FIXED [Customer ID] : COUNTD([Order ID])}
Is Repeat Customer       = [Orders per Customer] >= 2
Repeat Purchase Rate     = COUNTD(IF [Is Repeat Customer] THEN [Customer ID] END) / COUNTD([Customer ID])

// Part B (Cohort Year from Module 3 = YEAR({FIXED [Customer ID] : MIN([Order Date])}))
Customer Status          = IF YEAR([Order Date]) = [Cohort Year] THEN "New" ELSE "Returning" END

// Part C
Lines per Order          = {FIXED [Order ID] : COUNT([Order Line ID])}
Avg Lines per Order      = COUNT([Order Line ID]) / COUNTD([Order ID])
Avg Items per Order      = SUM([Quantity]) / COUNTD([Order ID])
Order Count via LOD      = SUM(1 / [Lines per Order])

// Part D
Category Revenue (FIXED) = {FIXED [Category] : SUM([Line Total])}
% of Category (FIXED)    = SUM([Line Total]) / SUM([Category Revenue (FIXED)])
% of Category (EXCLUDE)  = SUM([Line Total]) / SUM({EXCLUDE [Subcategory] : SUM([Line Total])})

// Part E
Product Revenue in Subcategory     = {FIXED [Subcategory], [Product Name] : SUM([Line Total])}
Top Product Revenue in Subcategory = {FIXED [Subcategory] : MAX({FIXED [Subcategory], [Product Name] : SUM([Line Total])})}
Is Top Product                     = {FIXED [Subcategory], [Product Name] : SUM([Line Total])} = [Top Product Revenue in Subcategory]

// Part F  (parameter CLV Threshold: Float, current 5000, range 500-10000 step 500)
Customer Lifetime Revenue = {FIXED [Customer ID] : SUM([Line Total])}
CLV Band                  = IF [Customer Lifetime Revenue] < 500 THEN "<$500"
                            ELSEIF [Customer Lifetime Revenue] < 2000 THEN "$500-2k"
                            ELSEIF [Customer Lifetime Revenue] < 5000 THEN "$2k-5k"
                            ELSE "$5k+" END
High Value                = [Customer Lifetime Revenue] >= [CLV Threshold]
High Value Lines          = {FIXED [Customer ID] : SUM(IF [Line Total] >= [CLV Threshold] / 10 THEN 1 END)}

// Part G  (Customer ID from the Customers table, the dimension Sales and Returns share)
Returns per Customer      = {FIXED [Customer ID (Customers)] : COUNT([Return ID])}
Ever Returned             = [Returns per Customer] > 0
Share Who Ever Returned   = COUNTD(IF [Ever Returned] THEN [Customer ID] END) / COUNTD([Customer ID])

// Stretch
Bought Camping            = {FIXED [Customer ID] : SUM(IF [Category] = "Camping" THEN 1 END)} > 0
Bought Water Sports       = {FIXED [Customer ID] : SUM(IF [Category] = "Water Sports" THEN 1 END)} > 0
Bought Both               = [Bought Camping] AND [Bought Water Sports]
Customer Span Days        = DATEDIFF('day', {FIXED [Customer ID] : MIN([Order Date])}, {FIXED [Customer ID] : MAX([Order Date])})
Avg Gap per Customer      = IF [Orders per Customer] > 1 THEN [Customer Span Days] / ([Orders per Customer] - 1) END
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | Repeat Purchase Rate 92.2% (20,959 / 22,726) |
| A2 | Histogram: 1 order 1,767; peak 4 orders 3,612; max 17 orders (2 customers) |
| B | 2025: New $1,448,347.65, Returning $10,367,311.96 (12.3% New); 2023 40.6%, 2024 20.5%, 2026 8.9% New; 1,892 new customers in 2025 |
| C | 1.56 lines/order; 1.93 items/order; wrong AVG 1.98; 108,695 orders |
| D1 | Kayaks 24.72% of Water Sports ($4,903,817.80 / $19,838,886.94) |
| D2 | Region = Online: FIXED 10.57%, EXCLUDE 24.73% ($2,097,088.10 / $8,479,866.43) |
| E | 35 rows; Kayaks → Expedition Kayak 960 $662,568.73; Jackets → Ultralight Jacket 520 $168,851.21; winners total $9,363,829.40 |
| F | 2,338 / 9,515 / 9,510 / 1,363 customers; $648,744.79 / $11,906,063.47 / $29,625,640.81 / $8,432,770.89; High Value at 5,000 = 1,363 |
| G | 9,483 returners; 41.7% of buyers; 39.5% of all 24,000 customers |
| Stretch 1 | 8,513 customers bought both Camping and Water Sports |
| Stretch 2 | 294.8 days average gap per repeat customer (249.4 over all consecutive gaps) |
