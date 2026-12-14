# Lab 06: Filters, sorting and parameters

**Course:** Tableau · Level 1 · Module 06
**Time:** 75–90 minutes (Parts A–C ≈ 40 min, Parts D–F ≈ 35 min)
**Stakeholder request:** Priya Natarajan, Head of E-commerce, asks: "I want to pick a region, choose how many top products I see, and switch the chart between revenue, units and margin, without asking an analyst each time."
**You will build:** a workbook-wide Region filter card, a Top N Products sheet driven by a `Top N` parameter and protected by a context filter, a Margin % measure filter, a relative date filter, a `Select Measure` parameter that drives a CASE calculation, and a nested sort.
**Start from:** `Meridian-L1-M05.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M06.twbx`

## Before you start

- Files needed: none new. Everything is already in the extract inside `Meridian-L1-M05.twbx`. For rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`.
- Concepts from the lecture this lab exercises, in order:
  - Part A: filter cards, display modes, Apply to Worksheets (slides "Filter card display modes", "Apply to Worksheets: the scope of a filter", "Which values does the card list?")
  - Part B: Top filter, parameters, Top N by parameter pattern ("Dimension filters: the four tabs", "What a parameter is", "The Create Parameter dialog", "Pattern 2: Top N by parameter")
  - Part C: order of operations and context filters ("Tableau's order of operations (top runs first)", "Dimension filter vs context filter", "Fixing 'Top N ignores my filter'")
  - Part D: measure filters and relative date filters ("Measure and date filters")
  - Part E: Select Measure CASE pattern, Insert parameter in a title ("Pattern 1: Select Measure with CASE", "Demo: Top N and Select Measure, live")
  - Part F: nested sort ("Sorting a view with two dimensions", "Nested sort, step by step")
- Field names: Module 2 renamed every field with spaces (`Line Total`, `Line Cost`, `Product Name`, `Order Date`, `Store Name`), and this lab uses those names. If you rejoin, rename the fields the same way.
- Tableau Public users: everything in this lab works in Tableau Public. Save to your profile as "Meridian L1 M06" and hide it from your public gallery.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv`, `customers.csv` and `dates.csv` onto the canvas to create relationships: Sales–Products on `ProductID`, Sales–Stores on `StoreID`, Sales–Customers on `CustomerID`, Sales–Dates on `OrderDate` = `Date`.
3. Rename the data source **Meridian Sales**, rename the fields with spaces as in the Module 2 rename table (`Line Total`, `Line Cost`, `Product Name`, `Order Date`, `Store Name`, `Store ID`, `Customer ID`, `Order ID`), set the connection to **Extract** and go to Sheet 1.
4. Create the two Module 5 calculated fields (**Analysis → Create Calculated Field...**):

```tableau
// Gross Margin
SUM([Line Total]) - SUM([Line Cost])
```

```tableau
// Margin %
[Gross Margin] / SUM([Line Total])
```

5. Build two sheets: **Revenue by Category** (Category on Rows, SUM(Line Total) on Columns, sorted descending) and **Revenue Trend** (Order Date as a continuous **Month** on Columns, SUM(Line Total) on Rows, line mark). Those two sheets are all this lab needs from Module 5.

---

## Part A: A Region filter for every worksheet (≈10 min)

1. Open `Meridian-L1-M05.twbx` and go to the sheet **Revenue by Category**.
2. In the Data pane, find **Region** (from the Stores table) and drag it onto the **Filters** shelf.
3. In the Filter dialog, on the **General** tab, click **All**, then **OK**. All five regions are selected: Central, East, Mountain, Online, West.
4. Right-click the **Region** pill on the Filters shelf → **Show Filter**. A filter card appears on the right of the view.
5. Click the small triangle in the top right of the filter card. Under the display modes, choose **Multiple Values (List)**. (It is probably already selected; confirm it.)
6. Right-click the **Region** pill → **Apply to Worksheets** → **All Using This Data Source**. The pill now shows a small database icon.
7. Click through your other Module 5 sheets (**Revenue Trend** and the rest). Each one now has Region on its Filters shelf. The filter card is shown only where you chose Show Filter; that is fine.
8. Back on **Revenue by Category**, untick **(All)** and tick only **Online** in the card. The bars shrink. Tick **(All)** again.

> 📷 _Screenshot: Revenue by Category with the Region filter card on the right showing five ticked boxes, and the Region pill on the Filters shelf carrying the database icon._

> ✅ **Checkpoint A:** With all five regions ticked, the Water Sports bar reads **$19,838,886.94** and the seven bars total **$50,613,219.96**. With only **Online** ticked, the total is **$21,886,208.83** (REFERENCE_NUMBERS, revenue by region). If Online shows nothing, check that Region comes from the Stores table, not Customers.

## Part B: Top N Products with a parameter (≈15 min)

1. Right-click the sheet tab **Revenue by Category** → **Duplicate**, or click the **New Worksheet** icon at the bottom. Rename the new sheet **Top N Products** (double-click the tab).
2. Clear the sheet if you duplicated it (**Worksheet → Clear → Sheet**). Notice the **Region** pill is already on Filters: this is Apply to Worksheets at work.
3. Drag **Product Name** to **Rows** and **Line Total** to **Columns**. You get a 343-bar chart.
4. Click the **Sort descending** button on the toolbar (bars, longest first), or right-click the `SUM(Line Total)` axis and sort descending.
5. Create the parameter. Click the small triangle at the top of the Data pane → **Create Parameter...** Fill in:
   - **Name:** `Top N`
   - **Data type:** Integer
   - **Current value:** 10
   - **Value when workbook opens:** Current value
   - **Display format:** Automatic
   - **Allowable values:** **Range**. Minimum **5**, Maximum **25**, Step size **5**.
   Click **OK**. `Top N` appears in the **Parameters** area at the bottom of the Data pane.
6. Drag **Product Name** to the **Filters** shelf. In the Filter dialog click the **Top** tab.
7. Choose **By field**. In the first dropdown (which says 10), choose the parameter **Top N**. Leave **Top**. In the field dropdown choose **Line Total**, aggregation **Sum**. Click **OK**.
8. The view now shows ten bars. Right-click the **Top N** parameter in the Data pane → **Show Parameter**. A slider control appears on the right.
9. Slide **Top N** to **5**, then **25**, then back to **10**. The number of bars follows the parameter.

> 📷 _Screenshot: Top N Products with ten horizontal bars, the Region filter card and the Top N slider control on the right, Expedition Paddle 330 at the top._

> ✅ **Checkpoint B:** With Top N = 10 and all regions ticked, the ten bars are, in order (REFERENCE_NUMBERS, top 10 products by revenue):

| # | Product Name | SUM(Line Total) |
|---|---|---|
| 1 | Expedition Paddle 330 | $803,626.14 |
| 2 | Thermal Dry Bag 270 | $760,446.93 |
| 3 | Storm Paddle 160 | $751,826.08 |
| 4 | Summit PFD 410 | $682,404.39 |
| 5 | Expedition Kayak 960 | $662,568.73 |
| 6 | Expedition Kayak 220 | $660,685.28 |
| 7 | Storm Dry Bag 630 | $655,480.60 |
| 8 | Trail Kayak 330 | $644,974.96 |
| 9 | Alpine PFD 270 | $643,947.90 |
| 10 | Storm Kayak 710 | $615,770.19 |

The ten bars total **$6,881,731.20**.

## Part C: Why Top N ignores Region, and the context fix (≈15 min)

1. On **Top N Products**, set the **Top N** slider to **5**.
2. In the **Region** filter card, untick **(All)** and tick only **Mountain**.
3. Look at the five bars. Write down the five product names and ask: are these really Mountain's best sellers? You should see **Storm Paddle 160, Summit PFD 410, Expedition Kayak 960, Thermal Dry Bag 270, Expedition Paddle 330**, with Mountain revenue between about $60,000 and $83,000 each.
4. Compare with Checkpoint B. These are simply the overall top five (Expedition Paddle 330, Thermal Dry Bag 270, Storm Paddle 160, Summit PFD 410, Expedition Kayak 960), re-ordered by their Mountain revenue. Trail Kayak 330, which sells second-best in Mountain, is missing.
5. **Explain it before fixing it.** In Tableau's order of operations, a Top N filter (layer 4) runs *before* an ordinary dimension filter (layer 5). Tableau first chose the top five products across all of Meridian, and only then kept the Mountain rows. The chart shows "the overall top five, filtered to Mountain", not "Mountain's top five". If one of the overall top five had sold nothing in Mountain, you would see only four bars.
6. Fix: right-click the **Region** pill on the Filters shelf → **Add to Context**. The pill turns **grey** and moves to the top of the shelf.
7. The bars change. Region now runs in layer 3, before the Top N in layer 4, so the top five is computed within Mountain.
8. Slide **Top N** back to **10** and leave Region on Mountain for the checkpoint, then tick **(All)** in the Region card again before Part D.

> 📷 _Screenshot: the Filters shelf with a grey Region pill above a blue Product Name pill, Region card showing only Mountain ticked, and five bars led by Storm Paddle 160._

> ✅ **Checkpoint C:** With Region = Mountain (in context) and Top N = 5, the bars are:

| # | Product Name | SUM(Line Total), Mountain |
|---|---|---|
| 1 | Storm Paddle 160 | $83,201.40 |
| 2 | Trail Kayak 330 | $74,727.67 |
| 3 | Summit PFD 410 | $74,367.88 |
| 4 | Expedition Kayak 960 | $72,863.42 |
| 5 | Storm Kayak 710 | $69,551.35 |

Two of the five products differ from the pre-context view (Trail Kayak 330 and Storm Kayak 710 replace Thermal Dry Bag 270 and Expedition Paddle 330). With Top N = 10 in context, the additional five are Classic Dry Bag 600 ($68,586.14), Thermal Dry Bag 270 ($65,249.52), Expedition Paddle 330 ($60,372.32), Granite Kayak 470 ($58,015.38), Storm Paddle 190 ($54,813.99).

*Method:* computed in Python with pandas: join `sales_all.csv` to `stores.csv` on `StoreID`, keep rows where `Region == 'Mountain'`, join to `products.csv` on `ProductID`, group by `ProductName`, sum `LineTotal`, sort descending, take the first 5 (or 10). The all-regions Mountain total is $4,652,022.13 (REFERENCE_NUMBERS).

## Part D: A measure filter and a relative date filter (≈15 min)

**Measure filter on Margin %**

1. Make sure the Region card is back to **(All)**. Go to **Revenue by Category**.
2. Drag the calculated field **Margin %** (from Module 5) onto the **Filters** shelf. Because Margin % is already an aggregate calculation, Tableau skips the aggregation prompt.
3. In the Filter dialog choose the **At least** tab, type **0.45** and click **OK**.
4. Six of seven bars remain. **Camping** disappears: its margin is 44.71%, below the threshold.
5. Right-click the **Margin %** pill → **Show Filter** to see it as a slider card, then hide it again if you prefer (card menu → **Hide Card**). Leave the filter in place.

> ✅ **Checkpoint D1:** Six categories remain. Margin % by category (SUM(LineTotal) − SUM(LineCost)) / SUM(LineTotal), computed by the REFERENCE_NUMBERS method: Water Sports 46.51%, Climbing 46.99%, Apparel 45.73%, Hiking 45.43%, Footwear 45.89%, Accessories 45.93% pass; **Camping 44.71%** is filtered out. The six remaining bars total **$43,136,537.14** ($50,613,219.96 − $7,476,682.82). If Camping is still there, you probably typed 45 instead of 0.45: Margin % is a fraction.

**Relative date filter on Revenue Trend**

6. Go to **Revenue Trend**. Drag **Order Date** onto the **Filters** shelf.
7. In the first dialog choose **Relative dates** and click **Next**.
8. Choose **Months**, then **Last 12 months**.
9. Tick **Anchor relative to** at the bottom of the dialog and set the date to **31/10/2026** (31 October 2026). Without the anchor, "last 12 months" would move with today's date and your number would never match the key. Click **OK**.
10. The line now shows twelve points, November 2025 to October 2026. Right-click the **Order Date** pill → **Show Filter** to see the relative date card.

> 📷 _Screenshot: Revenue Trend showing twelve monthly points from Nov 2025 to Oct 2026, with the relative date filter card reading "Last 12 months"._

> ✅ **Checkpoint D2:** Add **Line Total** to the view's tooltip or drag it to **Label** on the Marks card and show the total, or temporarily show a grand total via **Analysis → Totals → Show Column Grand Totals** if your view is a crosstab. The twelve months sum to **$13,068,366.99** (REFERENCE_NUMBERS: rolling 12 months ending 2026-10-31). July 2026 is the highest point at $1,667,118.48; October 2026 reads $786,398.48. If your total is $10,757,140.20 you filtered to 2026 only; if it is larger than $13.07M, the anchor is not set.

## Part E: The Select Measure parameter (≈15 min)

1. Go to **Revenue by Category**. Click the triangle at the top of the Data pane → **Create Parameter...**
   - **Name:** `Select Measure`
   - **Data type:** String
   - **Allowable values:** **List**. Type three values, one per row: `Revenue`, `Units`, `Gross Margin`.
   - **Current value:** Revenue
   Click **OK**.
2. **Analysis → Create Calculated Field...** Name it **Selected Measure** and enter:

```tableau
// Selected Measure
CASE [Select Measure]
  WHEN "Revenue" THEN SUM([Line Total])
  WHEN "Units"   THEN SUM([Quantity])
  ELSE [Gross Margin]
END
```

   Click **OK**. The editor should say "The calculation is valid." If it complains about mixing aggregate and non-aggregate arguments, check that every branch uses SUM or the Gross Margin field.
3. Drag **Selected Measure** from the Data pane onto the **Columns** shelf, dropping it directly on top of the `SUM(Line Total)` pill to replace it. (Or drag `SUM(Line Total)` off the shelf and drop Selected Measure on Columns.)
4. Right-click the **Select Measure** parameter → **Show Parameter**. A dropdown appears on the right.
5. Switch it to **Units**, then **Gross Margin**, then back to **Revenue**. Bars and axis change each time. The Margin % filter from Part D is still active, so Camping stays hidden.
6. Put the parameter in the title. Double-click the sheet title (or right-click → **Edit Title...**). Delete the text, click **Insert** → **Parameters.Select Measure**, then type ` by Category` after it. Click **OK**. The title now reads *Revenue by Category*, *Units by Category* or *Gross Margin by Category* depending on the parameter.
7. Optional: with the Margin % filter temporarily removed, confirm the grand totals below, then put the filter back (or leave it off if Priya prefers; either is accepted).

> 📷 _Screenshot: the category bar chart titled "Gross Margin by Category", the Select Measure dropdown on the right showing Gross Margin, Camping absent because of the Margin % filter._

> ✅ **Checkpoint E:** With the Margin % filter **removed** and Region = (All), the grand total of the bars is **$50,613,219.96** for Revenue, **210,224** for Units and **$23,292,778.06** for Gross Margin (REFERENCE_NUMBERS grand totals). For Water Sports alone: 27,084 units and $9,226,741.09 gross margin ($19,838,886.94 − $10,612,145.85). If Gross Margin shows the same bars as Revenue, your ELSE branch is wrong or the list value is misspelled; CASE matches text exactly.

## Part F: Nested sort of Subcategory within Category (≈10 min)

1. Create a **New Worksheet** and rename it **Subcategory Ranking**. (Region is already on its Filters shelf; leave it at All.)
2. Drag **Category** to **Rows**, then drag **Subcategory** to **Rows** to the right of Category.
3. Drag **Line Total** to **Columns**. You get 35 bars grouped under 7 category headers.
4. Right-click the **Subcategory** pill on Rows → **Sort...**
5. Set **Sort By** to **Nested**, **Field name** to **Line Total**, **Aggregation** to **Sum**, **Sort Order** to **Descending**. Close the dialog.
6. Now sort the categories too: right-click the **Category** pill → **Sort...** → Sort By **Field**, Line Total, Sum, Descending. Water Sports moves to the top.
7. Read the view: within each category, subcategories run from highest to lowest revenue.

> ✅ **Checkpoint F:** Within **Water Sports** the order is Kayaks **$4,903,817.80**, Dry Bags $4,387,992.34, PFDs $3,799,266.50, Paddleboards $3,427,034.63, Paddles $3,320,775.67. Within **Camping**: Sleeping Bags **$1,664,000.88**, Tents $1,565,679.83, Lanterns & Lighting $1,450,993.99, Sleeping Pads $1,414,126.35, Camp Kitchen $1,381,881.77. Within **Hiking**: Navigation $1,237,137.21 first, Trekking Poles $753,136.17 last. (Method: SUM of LineTotal grouped by Category and Subcategory.)

## Wrap-up

- **File → Save As** → `Meridian-L1-M06.twbx` (Tableau Packaged Workbook). On Tableau Public, **File → Save to Tableau Public As...** → "Meridian L1 M06", then hide it from your profile.
- What you built:
  - A Region filter card (Multiple Values List) applied to all worksheets on the data source, promoted to a **context filter** so Top N respects it.
  - A **Top N Products** sheet with the integer `Top N` parameter (range 5–25) driving a Top filter.
  - A Margin % measure filter (at least 0.45) and a relative date filter (Last 12 months anchored to 2026-10-31).
  - The `Select Measure` parameter and the **Selected Measure** CASE calculation, used in the bars and the title.
  - A nested sort of Subcategory within Category.
- What's next: Module 7 opens `Meridian-L1-M06.twbx` and expects the `Top N` and `Select Measure` parameters, the Region filter on all sheets and the context filter. The Selected Measure calculation is Module 7's opening example of an aggregate calculation.

## Stretch goals

1. **Wildcard filter.** On a new sheet with Product Name on Rows and SUM(Line Total) on Columns, drag Product Name to Filters → **Wildcard** tab → **Contains** `Ultralight`. How many products match and what is their total revenue? — *Answer:* **18 products**, total **$2,582,315.70**. The largest is Ultralight Paddle 510 at $365,179.48; the smallest is Ultralight Rope 120 at $24,312.22. (Method: filter `products.csv` where ProductName contains "Ultralight", join to sales, group by product, sum LineTotal.)
2. **Condition filter.** On a new sheet with Store Name on Rows and SUM(Line Total) on Columns, drag Store Name to Filters → **Condition** tab → **By field** → Line Total, Sum, **>** `1000000`. How many stores pass? — *Answer:* **1**: the online store, whose Store Name is `meridianoutfitters.com`, at $21,886,208.83. No physical store reaches $1M; the best, Meridian Grand Rapids, is at $823,480.17. (Method: join sales to stores on StoreID, group by StoreName, sum LineTotal, count > 1,000,000.) *Watch out:* two stores share the name **Meridian Portland** (S002 in Oregon, S038 in Maine); grouped by Store Name they combine to $997,094.71, still under $1M. If you change the condition to **> 800000**, 6 names pass by Store Name (WEB, Portland combined, Grand Rapids, Colorado Springs, Bozeman, Boston) but only 5 by Store ID. Filter on Store ID when names can repeat.
3. **Dynamic parameter.** Edit `Top N` so **Value when workbook opens** is the current value, and create a second parameter `As of Date` (Date) whose value when the workbook opens comes from the field **Order Date** with aggregation **Maximum**. — *Answer:* it opens at **31 October 2026**, the last order date in the data. The value updates only when the workbook opens or the extract refreshes, not while you use it.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Top N shows fewer bars than the slider, or the wrong products, after choosing a region | Region is an ordinary dimension filter; Top N runs first | Right-click the Region pill → **Add to Context** (pill turns grey) |
| The Top N parameter does not appear in the Top tab's dropdown | Parameter created after the dialog opened, or data type is not Integer | Close and reopen the Filter dialog; check the parameter's data type |
| Moving the Top N slider or changing Select Measure does nothing | Nothing references the parameter yet | Make sure the Top filter uses `[Top N]` and the Columns shelf holds **Selected Measure**, not SUM(Line Total) |
| Selected Measure: "Cannot mix aggregate and non-aggregate arguments" | A branch returns a row-level value | Wrap each field in SUM(); Gross Margin is already aggregate |
| Gross Margin option shows the same bars as Revenue | A WHEN string does not match the list value exactly, so it falls into ELSE, or vice versa | Compare spelling and capitals between the parameter list and the CASE |
| Camping is still visible after the Margin % filter | Typed 45 instead of 0.45 | Margin % is a fraction (0.4471); use 0.45 |
| Rolling 12 months total is not $13,068,366.99 | Anchor relative to not set, or anchored to today | Edit the Order Date filter and set the anchor to 31 October 2026 |
| Region filter card missing on a new sheet | Filter was applied to Only This Worksheet | Right-click the pill → Apply to Worksheets → All Using This Data Source |

## Answer key

All formulas used in this lab, in order:

```tableau
// Gross Margin (from Module 5; needed only when rejoining)
SUM([Line Total]) - SUM([Line Cost])
```

```tableau
// Margin % (from Module 5; needed only when rejoining)
[Gross Margin] / SUM([Line Total])
```

```tableau
// Selected Measure (Part E)
CASE [Select Measure]
  WHEN "Revenue" THEN SUM([Line Total])
  WHEN "Units"   THEN SUM([Quantity])
  ELSE [Gross Margin]
END
```

Parameters:

| Parameter | Data type | Allowable values | Current value |
|---|---|---|---|
| Top N | Integer | Range 5 to 25, step 5 | 10 |
| Select Measure | String | List: Revenue, Units, Gross Margin | Revenue |

Filters at the end of the lab:

| Sheet | Filter | Setting |
|---|---|---|
| All sheets on the data source | Region | General, all values; shown as Multiple Values (List); **in context** |
| Top N Products | Product Name | Top → By field → Top [Top N] by Line Total (Sum) |
| Revenue by Category | Margin % | At least 0.45 |
| Revenue Trend | Order Date | Relative dates → Last 12 months, anchored to 2026-10-31 |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | All regions: Water Sports $19,838,886.94; total $50,613,219.96. Online only: $21,886,208.83 |
| B | Top 10 products as listed; #1 Expedition Paddle 330 $803,626.14; #10 Storm Kayak 710 $615,770.19; sum $6,881,731.20 |
| C | Mountain top 5 in context: Storm Paddle 160 $83,201.40; Trail Kayak 330 $74,727.67; Summit PFD 410 $74,367.88; Expedition Kayak 960 $72,863.42; Storm Kayak 710 $69,551.35 |
| D1 | Six categories remain; Camping (44.71%) removed; remaining total $43,136,537.14 |
| D2 | Last 12 months (Nov 2025–Oct 2026) = $13,068,366.99 |
| E | Revenue $50,613,219.96; Units 210,224; Gross Margin $23,292,778.06 (no Margin % filter) |
| F | Water Sports: Kayaks $4,903,817.80 first; Camping: Sleeping Bags $1,664,000.88 first |
| Stretch 1 | 18 Ultralight products, $2,582,315.70 |
| Stretch 2 | 1 store (meridianoutfitters.com) above $1,000,000 |
