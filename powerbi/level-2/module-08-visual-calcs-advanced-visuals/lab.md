# Lab 08: Marcus's Analytics page

**Course:** Power BI · Level 2 · Module 08
**Time:** 85 minutes (Parts A–E; stretch goals optional)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Don't just show me the numbers. Show me which months carry the year, where online revenue really comes from, what gets returned and why, where the trend looks odd, and what the next six months look like."
**You will build:** an **Analytics** report page combining visual calculations on a monthly matrix, a decomposition tree, a key influencers visual on a new `Was Returned` flag, a smart narrative, anomaly detection and a forecast on the monthly revenue line, a clustered scatter with a play axis, a small-multiples line chart, a Card (new) with reference labels and conditional-formatting icons on attainment.
**Start from:** `Meridian-L2-M07.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M08.pbix`

## Before you start

- Files needed: only `Meridian-L2-M07.pbix`. To rejoin: `shared-data/data/L1-core/` (products, stores, customers, dates, sales_all) and `shared-data/data/L2-analyst/` (returns, targets_monthly).
- Snippets: `snippets/visual-calculations.dax`, `snippets/returned-flag.dax`, `snippets/dynamic-titles.dax`, `snippets/rejoin-measures.dax`.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): visual calculations and the reset argument ("What a visual calculation is", "The visual matrix and its axes", "Adding a visual calculation", "Running totals and previous values", "Rank, percent of parent, and the hierarchy", "Lookups and the templates", "Visual calculation or model measure?", "Running total and rank on the Meridian matrix"), decomposition tree ("Decomposition tree"), key influencers ("Key influencers"), smart narrative and anomaly detection ("Smart narrative and anomaly detection"), forecasting ("Forecasting in the Analytics pane"), clustering and play axis ("Scatter chart: clustering and the play axis"), small multiples ("Small multiples"), Card (new) and reference labels ("The new card and the new slicer"), conditional formatting with fx ("Conditional formatting with the fx dialog", "Conditional formatting options and where they apply"), dynamic titles ("Dynamic titles and subtitles bound to measures"). Q&A ("Setting up the Q&A visual") and custom visuals ("Custom visuals: certified, uncertified, organizational") are stretch goals.
- Measures assumed to exist, by the names earlier modules gave them: `Total Revenue`, `Units Sold`, `Margin %` (Level 1), `Target Revenue`, `Attainment %` (Module 01), `Revenue PY`, `Revenue YoY %` (Module 06). If any is missing, create it from `snippets/rejoin-measures.dax`.

### Rejoining if you don't have the previous file

1. New file. **Home → Get data → Text/CSV** for `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv` (L1-core) and `returns.csv`, `targets_monthly.csv` (L2-analyst). Name the tables Products, Stores, Customers, Dates, Sales, Returns, Targets.
2. In **Model view** relate Sales→Products (ProductID), Sales→Stores (StoreID), Sales→Customers (CustomerID), Sales→Dates (OrderDate→Date); Returns→Products, Returns→Stores, Returns→Customers, Returns→Dates (ReturnDate→Date); Targets→Stores (StoreID), Targets→Dates (TargetDate→Date). Do **not** relate Returns to Sales (Part C depends on this).
3. Mark Dates as a date table (**Table tools → Mark as date table**, column Date). Sort `Dates[MonthName]` by `MonthNumber` (**Column tools → Sort by column**).
4. Paste the measures from `snippets/rejoin-measures.dax` one at a time via **Modeling → New measure**.
5. Checkpoint: a card with `Total Revenue` reads **$50,613,219.96**.

---

## Part A: Visual calculations on the monthly matrix (≈20 min)

1. **Insert → New page**. Rename it **Analytics** (double-click the page tab).
2. Add a **Matrix** visual. Rows: `Dates[Year]`, then `Dates[MonthName]` below it. Values: `Total Revenue`.
3. In the visual header click the **Expand all down one level in the hierarchy** icon (forked arrow) so every month is visible under its year.
4. Confirm months are in calendar order (Jan, Feb, Mar…). If they are alphabetical, select `Dates[MonthName]` in the Data pane and set **Column tools → Sort by column → MonthNumber**. `PREVIOUS` reads the row above, so the order must be right.
5. With the matrix selected, click **Home → New visual calculation**. The visual calculations edit mode opens: the matrix on top, a formula bar, and a data grid underneath.
6. In the formula bar type the running total and press **Enter**.

```dax
Running Total = RUNNINGSUM ( [Total Revenue] )
```

7. Scroll the grid to the last row (2026, October). The running total equals the grand total.
8. Add a second calculation with **Home → New visual calculation** (you stay in edit mode):

```dax
MoM Change % =
DIVIDE (
    [Total Revenue] - PREVIOUS ( [Total Revenue] ),
    PREVIOUS ( [Total Revenue] )
)
```

9. With *MoM Change %* selected in the grid, open the **Format** pane → **Visual calculation** (or the field's format options in the Data pane) and set the format to **Percentage**, 2 decimals.
10. Add the rank. First the plain version so you can see the difference:

```dax
Rank All Months = RANK ( DENSE, ROWS, ORDERBY ( [Total Revenue], DESC ) )
```

11. Check: July 2026 is rank **1** of all 58 months and July 2025 is rank **2**. This ranks the whole ROWS axis.
12. Now make it restart at each year. Add the reset argument, which tells RANK to restart at the highest level of the rows hierarchy (Year):

```dax
Rank in Year =
RANK ( DENSE, ROWS, ORDERBY ( [Total Revenue], DESC ), HIGHESTPARENT )
```

   If your Desktop build highlights the reset argument as an error, choose the **Rank** template from the **New visual calculation** drop-down and let IntelliSense show where the reset keyword (`HIGHESTPARENT`) goes in that build's signature. As a fallback check, add a Year slicer set to 2025 and confirm the ranks below.

13. Check: within 2025, July = **1**, December = **2**, August = **3**, February = **12**.
14. Add the share of the parent (year) total and format it as Percentage:

```dax
% of Year = DIVIDE ( [Total Revenue], COLLAPSE ( [Total Revenue], ROWS ) )
```

15. Add the three-month moving average and format it as Currency:

```dax
3M Moving Avg = MOVINGAVERAGE ( [Total Revenue], 3 )
```

16. Click **Back to report**. Optionally hide *Rank All Months* from the visual (the eye icon next to the field in the visual's Data list) now that *Rank in Year* exists.

> 📷 _Screenshot: visual calculations edit mode with the grid showing Year, MonthName, Total Revenue, Running Total, MoM Change %, Rank in Year, % of Year and 3M Moving Avg for 2025._

> ✅ **Checkpoint A:** The *Running Total* on the last row (2026, Oct) reads **$50,613,219.96**. The 2025 December row of a running total that restarts per year (`RUNNINGSUM([Total Revenue], HIGHESTPARENT)`, optional) reads **$11,815,659.61**. For July 2025: *MoM Change %* = **18.49 %**, *Rank in Year* = **1**, *% of Year* = **13.46 %**. *3M Moving Avg* for December 2025 = **$996,974.14** (average of Oct–Dec 2025). Method: pandas, monthly SUM of `LineTotal`, cumulative sum, pct_change, dense rank descending within year, rolling(3).mean().

## Part B: Decomposition tree (≈10 min)

1. Add a **Decomposition tree** visual (the tree icon in the Visualizations pane).
2. **Analyze**: `Total Revenue`. **Explain by**: `Stores[Region]`, `Stores[StoreName]`, `Products[Category]`, `Products[Brand]` (in that order).
3. Click the **+** next to the root node and choose **High value** (the light-bulb option). The AI split picks the field whose top node is largest and expands it.
4. Keep clicking **+** → **High value** on the top node until Brand is reached. Hover the light bulb on each header to see that it was an AI split.
5. Write down the path and the four values; you will put them in the smart narrative in Part D.
6. Hover a level header and click the **lock** icon on the Region level so consumers cannot change the first split.

> 📷 _Screenshot: decomposition tree with Online → meridianoutfitters.com → Water Sports → Meridian expanded, light-bulb icons on each level header._

> ✅ **Checkpoint B:** The High value path is **Online $21,886,208.83 → meridianoutfitters.com $21,886,208.83 → Water Sports $8,479,866.43 → Meridian $2,588,861.44**. Method: pandas, Sales joined to Stores and Products, SUM of `LineTotal` grouped by Region; then filtered to Region = Online and grouped by StoreName, Category and Brand successively, taking the largest at each step. Note the store level adds nothing for Online (one store), which is a good moment to explain that the AI split still has to pass through it because it is in the Explain by list.

## Part C: Key influencers on returns (≈15 min)

Returns is a second fact table related to Products, Stores, Customers and Dates, **not** to Sales. Key influencers needs the outcome and the candidate drivers at the same grain, so we add a flag column to Sales that looks up whether each order line has a return.

1. Select the **Sales** table in the Data pane. **Modeling → New column**:

```dax
Was Returned =
NOT ISBLANK (
    LOOKUPVALUE (
        Returns[ReturnID],
        Returns[OrderLineID], Sales[OrderLineID]
    )
)
```

2. Add a second column for the discount band (discounts take the values 0, 5, 10, 15, 20, 25 and 30 %):

```dax
Discount Band =
SWITCH (
    TRUE (),
    Sales[Discount] = 0, "0%",
    Sales[Discount] <= 0.10, "1-10%",
    Sales[Discount] <= 0.20, "11-20%",
    "21-30%"
)
```

3. Verify the flag: add a temporary **Table** visual with `Sales[Was Returned]`, then drag `Sales[OrderLineID]` into Values and set its aggregation to **Count**. True = **12,937**, False = **156,565** (169,502 lines in total). Delete the table afterwards.
4. Add a **Key influencers** visual. **Analyze**: `Sales[Was Returned]`. **Explain by**: `Products[Category]`, `Products[Brand]`, `Stores[Channel]`, `Sales[Discount Band]`.
5. In the visual header, set **What influences Was Returned to be** → **True**.
6. Read the left panel. Click the top influencer bubble to see the right-hand chart comparing return rate by Category with the overall average line.
7. Click the **Top segments** tab and open the first segment to see its size and return rate.

> 📷 _Screenshot: key influencers with "Category is Footwear" and "Category is Apparel" at the top of the list, both increasing the likelihood of True by about 2×._

> ✅ **Checkpoint C:** The top two influencers are **Category is Footwear** and **Category is Apparel**, each roughly **2×** the likelihood of a return. Underlying rates: overall **7.63 %** of order lines returned; Footwear **15.49 %**, Apparel **13.65 %** (REFERENCE_NUMBERS, Returns by category). Brand (6.9–8.2 %), Channel (Online 7.60 %, Store 7.65 %) and Discount Band (7.4–7.7 %) barely differ, so they rank low or are omitted. The visual's "x times" figure comes from its own model (comparing each value with all other values), so expect approximately 2.0–2.2× for Footwear, not an exact match to 15.49 / 7.63.

## Part D: Narrative, anomalies, forecast, clustered scatter (≈25 min)

### Smart narrative

1. **Insert → Smart narrative**. A text box appears summarising the page.
2. Click into the text at the end and type "Revenue changed by ". Then click **+ Value** in the text box toolbar.
3. In the value box type `Revenue YoY %` (or select the measure `[Revenue YoY %]`), click **Review**, confirm the value, then **Save**. Finish the sentence: " versus the prior year."
4. Add a sentence of your own from Part B: "The largest online category is Water Sports." (static text is fine here).
5. Add a **Slicer** with `Dates[Year]` to the page (single select, or the new **Slicer (new)** in button style if your version has it) and select **2025**. The narrative's YoY value should now read **12.90 %**; select **2026** and it reads **-8.96 %**.

### Anomaly detection

6. Add a **Line chart**. X-axis: `Dates[Date]` (set the axis type to **Continuous**) or `Dates[YearMonth]`; Y-axis: `Total Revenue`. Make sure the X-axis shows months: in the X-axis well use the Date hierarchy down to Month, or use `YearMonth`. No legend.
7. Open the **Analytics** pane (the magnifier icon), expand **Find anomalies**, click **+ Add**.
8. Set **Sensitivity** to **80 %**. Under **Explain by** add `Products[Category]`.
9. Click any flagged point. The **Anomalies** pane opens with possible explanations ranked by strength.
10. Remove the Year slicer's effect on this chart if you want the full 58 months: **Format → Edit interactions** with the slicer selected, set the line chart to **None**.

### Forecast

11. Duplicate the line chart (**Ctrl+C**, **Ctrl+V**) and on the copy remove the anomaly detection (Analytics → Find anomalies → delete).
12. **Analytics → Forecast → + Add**. Set **Forecast length** = **6** (points = months), **Ignore last** = **0**, **Seasonality** = **12** points, **Confidence interval** = **95 %**. **Apply**.
13. Hover the forecast points for Nov 2026 to Apr 2027 and note that the band widens.
14. Bind the title: **Format → General → Title → Text → fx**. Create the measure first via **Modeling → New measure**:

```dax
Analytics Title =
"Monthly revenue — " & SELECTEDVALUE ( Dates[Year], "all years" )
```

```dax
Analytics Subtitle =
VAR _yoy = [Revenue YoY %]
RETURN
    IF (
        ISBLANK ( _yoy ),
        "No prior year for comparison",
        FORMAT ( _yoy, "+0.0%;-0.0%" ) & " versus prior year"
    )
```

   In the fx dialog choose **Field value** → `[Analytics Title]`. Turn on **Subtitle** and bind it to `[Analytics Subtitle]` the same way.

### Clustered scatter with a play axis

15. Add a **Scatter chart**. **Values** (details): `Stores[StoreID]`. **X-axis**: `Units Sold`. **Y-axis**: `Margin %`. **Play axis**: `Dates[Year]`.
16. Filter the visual to physical stores: in the **Filters** pane add `Stores[Channel]` = **Store** on this visual.
17. Click the **…** (More options) in the visual header → **Automatically find clusters**. Set **Number of clusters** = **3**. **OK**. A new field `StoreID (clusters)` appears in the Stores table and in the **Legend** well.
18. Press the **play** button under the chart to animate 2022 → 2026. Pause on 2025 and click one bubble to trace its path.

> 📷 _Screenshot: scatter chart with three coloured clusters, play axis slider at 2025, one store's trail highlighted._

> ✅ **Checkpoint D:** With the Year slicer on 2026 the forecast chart's title reads **"Monthly revenue — 2026"** and its subtitle **"-9.0% versus prior year"** (reference YoY -8.96 %). The narrative's YoY value for 2025 is **12.90 %**. The scatter: all physical stores sit between about **45 % and 47.3 %** margin in 2025, so the clusters separate mainly on units (2025 units per store range **433 to 797**); the three newest stores (S037 Burlington, S038 Portland ME, S039 Tampa) sit at the low-units end. Method: pandas, SUM of Quantity and (LineTotal−LineCost)/LineTotal per StoreID for Channel = Store, 2025. Anomaly and cluster membership are algorithm outputs and will not be identical on every machine; what you check is that the visuals run and the band/clusters appear.

## Part E: Small multiples, Card (new), conditional-formatting icons (≈15 min)

### Small multiples

1. Add a **Line chart**. X-axis: `Dates[YearMonth]` (or the Date hierarchy to Month); Y-axis: `Total Revenue`; **Small multiples**: `Products[Category]`.
2. **Format → Small multiples → Layout**: **Rows** = 2, **Columns** = 4, so all seven panels show.
3. Toggle **Format → Y-axis → Scale → Shared / Independent** and observe the difference: shared shows Water Sports dwarfing the rest; independent reveals that Apparel and Accessories peak in Nov–Dec while Camping and Water Sports peak in summer.

### Card (new) with reference labels

4. Add a **Card (new)** visual. **Data**: `Total Revenue`.
5. In the **Reference labels** well (below Data), add **Title**: type a text or use a measure; **Value**: `Revenue PY`; **Detail**: `Revenue YoY %`.
6. **Format → Reference labels → Title → Text**: "Prior year". Set **Layout** to one callout.
7. With the Year slicer on **2026**, read the card.

### Conditional formatting icons on attainment

8. Add a **Table**. Columns: `Stores[StoreName]`, `Stores[StoreID]` (keeps the two Portlands apart), `Total Revenue`, `Target Revenue`, `Attainment %`.
9. Select the table. **Format → Cell elements**. In **Series** choose `Attainment %`, turn on **Icons**, click **fx**.
10. **Format style** = **Rules**. **Based on field** = `Attainment %`. Create three rules, top to bottom: `>= 1` **Number** → green circle; `>= 0.9` and `< 1` **Number** → amber triangle; `< 0.9` **Number** → red diamond. **Icon layout**: Left of data. **OK**.
11. With the Year slicer on **2025**, sort by *Attainment %* and count the colours.

> 📷 _Screenshot: table of 40 stores with amber and red icons next to Attainment %, sorted ascending, S038 at the top at 54.17 %._

> ✅ **Checkpoint E:** With the Year slicer on **2026**, the Card (new) shows **$10,757,140.20** with reference label **$11,815,659.61** and **-8.96 %**. With the slicer on **2025**, the icons show **0 green, 35 amber, 5 red**: the red stores are **S038 (54.17 %), S029 (87.29 %), S039 (88.89 %), S022 (89.11 %), S023 (89.42 %)**. No store reached 100 % of its 2025 target (best: S010 Salt Lake City at 97.53 %), and overall 2025 attainment is **93.93 %** (REFERENCE_NUMBERS). The absence of green is the finding Marcus takes to Lena. Method: pandas, SUM of LineTotal / SUM of TargetRevenue per StoreID for 2025.

## Wrap-up

- Tidy the page: give each visual a title, align them, and put the Year slicer top-left.
- Save as `Meridian-L2-M08.pbix`.
- What you built: five visual calculations on a hierarchy matrix with a per-year reset; a decomposition tree with AI splits; a `Was Returned` flag and a key influencers visual; a smart narrative with a dynamic value; anomaly detection, a 6-month forecast with yearly seasonality and measure-bound titles; a clustered scatter with a play axis; small multiples; a Card (new) with reference labels; rule-based icons on attainment.
- What's next: Module 9 opens this file, runs Performance Analyzer and DAX Studio on the Analytics page, and shows which of today's visuals are expensive.

## Stretch goals

1. **Q&A setup.** Add a **Q&A** visual (**Insert → Q&A**). In **Model view**, select the `Total Revenue` measure and in **Properties → Synonyms** add `sales, turnover, takings`. Open the visual's **Q&A setup** (gear icon) → **Teach Q&A** and type "show big stores revenue"; when "big stores" is not understood, define it as `Stores[Format]` is `Flagship`. Under **Suggested questions** add "total revenue by region 2025". — *Answer:* Asking "turnover by region 2025" now returns a bar chart whose Online bar is **$5,393,310.76** (REFERENCE_NUMBERS, Revenue by channel and year, 2025 Online); "big stores revenue" filters to Flagship stores.
2. **Certified custom visual.** **Insert → More visuals → From AppSource**, filter **Certified**, search **Bullet Chart** (Microsoft) and **Add**. Build one with **Value** = `Total Revenue`, **Target value** = `Target Revenue`, filtered to 2025. — *Answer:* The bar stops short of the target marker; with 2025 selected the bar is 93.93 % of the target. Check the blue certified badge on the visual's AppSource page and explain to Sam why that matters (no external calls; renders in PDF export).
3. **Running total that restarts per year.** Add `Running Total YTD = RUNNINGSUM([Total Revenue], HIGHESTPARENT)` to the Part A matrix. — *Answer:* December 2025 reads **$11,815,659.61**; June 2025 reads **$4,921,695.53** (matches the Module 6 YTD checkpoint).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| *MoM Change %* compares the wrong months (e.g. April vs August) | `MonthName` sorted alphabetically | Select `Dates[MonthName]` → **Column tools → Sort by column → MonthNumber** |
| *Rank in Year* ranks across all 58 months | Reset argument missing or rejected | Add `HIGHESTPARENT` as the reset; or use the **Rank** template and follow IntelliSense; verify with a 2025 slicer (July = 1) |
| New visual calculation button is greyed out | No visual selected, or the visual type does not support visual calculations (e.g. Card (new), slicer) | Select the matrix first; use matrix, table, bar/line charts |
| `Was Returned` is False for every row | Returns loaded with a different `OrderLineID` format, or the Returns table has a relationship to Sales that filters the lookup | Check sample values match `SO-######-n`; LOOKUPVALUE ignores relationships, so verify the column names in the formula |
| Key influencers says "Not enough data" or rejects a field | A measure in Explain by with a categorical target; or the visual is filtered to too few rows | Use columns only; remove visual-level filters |
| Forecast / Find anomalies not offered in the Analytics pane | X-axis is categorical, a legend is present, or the axis is not a date | Set X-axis type to Continuous on `Dates[Date]` (or a date hierarchy at Month), remove the legend |
| Clusters option missing from the … menu | Scatter has no Details field or has a Legend field already | Put `Stores[StoreID]` in Values/Details; clear the Legend before clustering |

## Answer key

All formulas used in this lab, in order:

```dax
-- Part A: visual calculations (Home -> New visual calculation on the matrix)
Running Total = RUNNINGSUM ( [Total Revenue] )

MoM Change % =
DIVIDE (
    [Total Revenue] - PREVIOUS ( [Total Revenue] ),
    PREVIOUS ( [Total Revenue] )
)

Rank All Months = RANK ( DENSE, ROWS, ORDERBY ( [Total Revenue], DESC ) )

Rank in Year =
RANK ( DENSE, ROWS, ORDERBY ( [Total Revenue], DESC ), HIGHESTPARENT )

% of Year = DIVIDE ( [Total Revenue], COLLAPSE ( [Total Revenue], ROWS ) )

3M Moving Avg = MOVINGAVERAGE ( [Total Revenue], 3 )

-- Stretch 3
Running Total YTD = RUNNINGSUM ( [Total Revenue], HIGHESTPARENT )

-- Part C: calculated columns on Sales
Was Returned =
NOT ISBLANK (
    LOOKUPVALUE (
        Returns[ReturnID],
        Returns[OrderLineID], Sales[OrderLineID]
    )
)

Discount Band =
SWITCH (
    TRUE (),
    Sales[Discount] = 0, "0%",
    Sales[Discount] <= 0.10, "1-10%",
    Sales[Discount] <= 0.20, "11-20%",
    "21-30%"
)

-- Part D: title measures
Analytics Title =
"Monthly revenue — " & SELECTEDVALUE ( Dates[Year], "all years" )

Analytics Subtitle =
VAR _yoy = [Revenue YoY %]
RETURN
    IF (
        ISBLANK ( _yoy ),
        "No prior year for comparison",
        FORMAT ( _yoy, "+0.0%;-0.0%" ) & " versus prior year"
    )
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Running Total (Oct 2026) $50,613,219.96; per-year running total Dec 2025 $11,815,659.61; Jul 2025 MoM 18.49 %, Rank in Year 1, % of Year 13.46 %; 3M Moving Avg Dec 2025 $996,974.14 |
| B | Online $21,886,208.83 → meridianoutfitters.com → Water Sports $8,479,866.43 → Meridian $2,588,861.44 |
| C | Top influencers Footwear and Apparel (~2×); return rate 7.63 % overall, Footwear 15.49 %, Apparel 13.65 %; 12,937 True lines |
| D | Title "Monthly revenue — 2026", subtitle "-9.0% versus prior year"; narrative YoY 2025 = 12.90 %; store margins 45–47.3 %, 2025 units 433–797 |
| E | Card 2026: $10,757,140.20 / PY $11,815,659.61 / -8.96 %; 2025 icons 0 green, 35 amber, 5 red (S038, S029, S039, S022, S023) |
