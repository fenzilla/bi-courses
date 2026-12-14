# Lab 09: Analytics pane and statistics

**Course:** Tableau · Level 2 · Module 09
**Time:** 80–90 minutes (Parts A–D ≈ 50 min; Parts E–G ≈ 35 min)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "Give me a six-month revenue forecast I can put in the FY plan, and settle the argument about whether our discounting is eating margin." Marcus Oyelaran, VP Retail Operations, adds: "Group my 39 stores into three tiers I can manage differently, and tell me which stores are under-performing for their size."
**You will build:** seven worksheets, each using one Analytics pane object or predictive function (forecast, trend line, cluster, box plot, MODEL_QUANTILE/MODEL_PERCENTILE, Explain Data, distribution band + parameter line), and you will read each Describe dialog against values computed independently in Python.
**Start from:** `Meridian-L2-M08.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M09.twbx`

> **Sheet names matter.** Module 10 (Performance) opens `Meridian-L2-M09.twbx` and records a performance session on worksheets named exactly **Revenue Forecast**, **Discount vs Margin**, **Store Clusters**, **Order Value Box Plot**, **Revenue vs Size**, **Water Sports Months** and **Category Band**. Name them as you go.

## Before you start

- Files needed: nothing new. `Meridian-L2-M08.twbx` already contains the **Meridian Sales** source (Sales related to Products, Stores, Customers, Dates, plus the Level 2 facts) with the Level 1 field names. Use **Meridian Sales** for every sheet in this lab, not Module 8's **Meridian Spatial** copy (click Meridian Sales at the top of the Data pane before building each sheet). Fields used: `[Line Total]`, `[Line Cost]`, `[Order Date]`, `[Order ID]`, `[Store ID]`, `[Store Name]`, `[Square Feet]`, `[Format]`, `[Open Date]`, `[Category]`, `[Subcategory]`, `[Quantity]`, `[Unit Price]`, `[Discount]`, `[Channel]`. If your fields still have the raw CSV names (`LineTotal`, `SquareFeet`, …), use those.
- Calculated fields from earlier modules this lab reuses: `Discount Amount` (L1 M07), `Margin %` (L1 M05), `Average Order Value` (L1 M07), `Order Value` (L2 M03). The *Rejoining* section recreates them.
- Concepts from the lecture this lab exercises, in deck order: the Analytics pane and distribution computations (slides "What the Analytics pane offers", "How a distribution band or box plot is built", "Distribution computations in the Edit Reference Line dialog"); trend models, options and Describe Trend Model ("Trend model types", "Trend line options that change the answer", "Reading Describe Trend Model", "What p < 0.05 does and does not mean"); forecasting mechanism, options and Describe Forecast ("How Tableau builds a forecast", "Requirements and options", "Seasonality on or off for Meridian monthly revenue", "Reading Describe Forecast"); clustering steps, Describe Clusters, Explain Data ("Clustering in six steps", "Describe Clusters and the limits of saved clusters", "Explain Data: what it analyses"); MODEL_QUANTILE / MODEL_PERCENTILE as table calcs ("MODEL_QUANTILE and MODEL_PERCENTILE", "Linear vs random forest vs Gaussian process", "They are table calculations: Compute Using decides the model"); the four interpretation traps ("Four ways a fitted line fools you"). The lab does forecasting first (Part A) because the Ignore Last trap is best met early; everything else follows deck order.
- Tableau Public users: every part of this lab works in Tableau Public and in Tableau Desktop 2025.x. Explain Data (Part F) is available in Desktop and web authoring; if your version hides it, read Part F and compare with the Python output.
- All formulas are in `snippets/analytics.txt`. The Python used for every expected value is `snippets/stats_check.py`; run it from the repo root with `python3 tableau/level-2/module-09-analytics-pane-statistics/snippets/stats_check.py` (needs only pandas and numpy).

### A note on what can and cannot be verified exactly

Trend-line statistics (slope, intercept, R-squared, p-value), percentiles, medians and OLS fits are deterministic: Tableau's numbers will match the Python values below to rounding. **Forecasts and clusters will not match exactly.** Tableau's forecast is its own exponential-smoothing implementation with automatic model selection, and its k-means uses its own initialisation and scaling. For those parts the lab gives you the inputs Tableau sees, a reference computation, and the shape and ranges to expect, and tells you which features of the result must agree. If your forecast shows the December lift and your clusters isolate the three new stores, you have it right.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page drag `products.csv` and `stores.csv` onto the canvas to create relationships (Sales–Products on ProductID; Sales–Stores on StoreID). Dates, Customers and the Level 2 facts are not needed for this lab.
3. Rename the fields you will use (right-click → **Rename**): `LineTotal` → **Line Total**, `LineCost` → **Line Cost**, `OrderDate` → **Order Date**, `OrderID` → **Order ID**, `StoreID` → **Store ID**, `StoreName` → **Store Name**, `SquareFeet` → **Square Feet**, `UnitPrice` → **Unit Price**, `OpenDate` → **Open Date**.
4. Create an extract (**Data Source page → Extract**), then go to Sheet 1 and create these four fields (**Analysis → Create Calculated Field…**):

```text
// Discount Amount
[Quantity] * [Unit Price] * [Discount]

// Margin %
(SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])

// Average Order Value
SUM([Line Total]) / COUNTD([Order ID])

// Order Value
{FIXED [Order ID] : SUM([Line Total])}
```

5. Drag **Line Total** to Text on Sheet 1: it must read **50,613,219.96**. You can now start Part A.

---

## Part A: Revenue Forecast (≈12 min)

Lena wants six months of revenue beyond the last actual month. The data ends on **31 October 2026**, so October is a complete month and the forecast must run **November 2026 to April 2027**.

1. New worksheet named **Revenue Forecast**.
2. Drag **Order Date** to **Columns**; right-click the pill → choose the **Month** option in the lower, continuous group (example *May 2015*). The pill is green and reads **MONTH(Order Date)**.
3. Drag **Line Total** to **Rows**. Hover the last point: **October 2026 = $786,398.48**.
4. Click the **Analytics** tab at the top of the Data pane. Drag **Forecast** (in the Model group) onto the view and release anywhere. Tableau extends the axis and shades a prediction interval.
5. Look at where the forecast starts. With default options it begins at **October 2026**, treating a complete month as unknown. Fix it: right-click the view → **Forecast → Forecast Options…**.
6. Set **Forecast Length → Exactly 6 Months**. Under **Source Data**, set **Ignore Last: 0 Months** (untick or set to zero). Leave **Seasonality: Automatic**. Leave **Prediction Intervals: 95%**. Click **OK**.
7. Read the chart: a small change from October into November, a jump for December, then a fall into January and February 2027.
8. Right-click the view → **Forecast → Describe Forecast**. On the **Summary** tab confirm the Options line says 6 months ahead, ignoring the last 0 months, and seasonality **12**. Note the **Seasonal effect** (lowest and highest month) and **Quality**. On the **Models** tab note the model type and the Level/Trend/Season smoothing coefficients. Click **Copy to Clipboard** and paste into a text note for Lena.
9. Hover the December 2026 and November 2026 forecast points and write down the estimates and their 95% interval.

> 📷 _Screenshot: monthly revenue line 2022–Oct 2026 with a shaded forecast region Nov 2026–Apr 2027 that peaks in December; the Describe Forecast dialog open on the Summary tab showing seasonality 12._

> ✅ **Checkpoint A:** Last actual month **October 2026 = $786,398.48** (SUM of LineTotal for 2026-10, Python). Describe Forecast must report **seasonality 12** and **0 periods ignored**. The forecast must show the **Nov–Dec seasonal lift**: December 2026 well above October. Compare with the naive estimate "same month last year × 1.12" (the generator's ~12% annual growth): **Nov 2025 $784,688.57 × 1.12 = $878,851.20**; **Dec 2025 $1,526,538.22 × 1.12 = $1,709,722.81**; Jan 2027 ≈ $574,939.55; Feb ≈ $590,570.87; Mar ≈ $883,182.81; Apr ≈ $1,052,335.01. Tableau's point forecasts will differ from these (different method) but should sit in the same neighbourhood, and the ordering Dec > Apr > Nov ≈ Mar > Feb ≈ Jan must agree. The 95% interval should widen from November to April. If December is *not* far above October, your seasonality is None or Ignore Last is still 1.

## Part B: Discount vs Margin trend line (≈12 min)

Lena's argument: "discounting is eating margin." Test it across the 35 subcategories.

1. New worksheet named **Discount vs Margin**.
2. Create two calculated fields (**Analysis → Create Calculated Field…**):

```text
// Gross
[Quantity] * [Unit Price]

// Discount Rate
SUM([Discount Amount]) / SUM([Gross])
```

3. Drag **Discount Rate** to **Columns** and **Margin %** to **Rows**. Both are aggregate calcs, so the pills read **AGG(…)**.
4. Drag **Subcategory** to **Detail** on the Marks card. You have 35 marks. Set the mark type to **Circle**. Drag **Category** to **Color**.
5. Right-click each axis → **Edit Axis…** → untick **Include zero** so the points spread out. Notice how narrow the x range is: about 6.9% to 7.6%.
6. On the **Analytics** tab drag **Trend Line** onto the view and drop it on **Linear**.
7. Tableau draws one line per colour (Category) by default, five to seven short lines. Right-click a line → **Edit Trend Lines…** → untick **Allow a trend line per color** → OK. One line through all 35 marks remains.
8. Right-click the line → **Describe Trend Model**. Read: number of modeled observations (35), **R-Squared**, **p-value**, and in the lower table the **Value** of the Discount Rate term (slope) and the intercept.
9. Hover the line itself for the equation and p-value tooltip.

> 📷 _Screenshot: 35 coloured circles in a loose cloud between 42% and 49% margin; a nearly flat trend line; the Describe Trend Model window showing R-Squared 0.009 and p-value 0.589._

> ✅ **Checkpoint B:** Describe Trend Model reports **35 modeled observations**, **R-Squared ≈ 0.009**, **p-value ≈ 0.589** (model p-value and the Discount Rate term p-value are the same for a single-predictor linear model), slope ≈ **−1.137**, intercept ≈ **0.541**. Method (Python, `stats_check.py` Part B): aggregate `Quantity×UnitPrice`, `Quantity×UnitPrice×Discount`, `LineTotal`, `LineCost` per Subcategory; discount rate = disc/gross; margin % = (rev−cost)/rev; ordinary least squares of margin % on discount rate over the 35 points gives Pearson **r = −0.0946**, **R² = 0.0090**, slope **−1.1369**, intercept **0.5408**, t = −0.546 on 33 df, two-sided **p = 0.5887**. Extremes: Winter Boots (7.20% discount, 42.12% margin), Carabiners & Hardware (7.44%, 49.06%). Overall discount rate 7.29% and margin % 46.02% match REFERENCE_NUMBERS. **Answer for Lena:** across subcategories, discount rate does not predict margin; both vary in a narrow band and the fitted slope is indistinguishable from zero. Do not say "there is no effect"; say "no evidence of one at this level of detail".

## Part C: Store Clusters (≈12 min)

Marcus's hypothesis: Flagships are the high tier, Standards the middle, and the new stores the low tier. Let k-means answer.

1. New worksheet named **Store Clusters**.
2. Drag **Channel** to **Filters** and keep only **Store** (this removes WEB, whose $21.9M would dominate everything).
3. Drag **Line Total** to **Columns** (SUM) and **Average Order Value** to **Rows**. Drag **Store Name** to **Detail**. Set the mark type to **Circle**. You have 39 marks. Untick **Include zero** on both axes.
4. On the **Analytics** tab drag **Cluster** onto the view. Tableau adds a **Clusters** pill to Color and opens the Clusters dialog.
5. In the dialog, drag **Quantity** from the Data pane into the **Variables** list; it appears as **SUM(Quantity)** (units sold). The three variables are now SUM(Line Total), AGG(Average Order Value), SUM(Quantity).
6. Set **Number of Clusters** to **3**. Close the dialog.
7. Right-click the **Clusters** pill on Color → **Describe Clusters**. On **Summary**, read the cluster centers table: one cluster has far lower revenue and units than the other two. On **Models**, read the ANOVA F-statistics and p-values per variable.
8. Hover the three low marks: they are **Meridian Portland (ME, S038)**, **Meridian Tampa** and **Meridian Burlington**, the stores opened in 2024–2025. Drag **Format** to **Shape** temporarily and notice Flagship, Standard and Outlet are mixed inside the two large clusters. Remove Format from Shape.
9. Save the result: drag the **Clusters** pill from the Marks card into the **Data pane**. It becomes a group field named *Clusters*. Right-click it → **Rename** → **Store Cluster**.
10. Right-click **Store Cluster** → **Edit Group…** and rename the members by what you saw: the three-store cluster **New stores**; of the other two, the one with the higher AOV centre **Established – higher AOV** and the other **Established – lower AOV**. Replace the Clusters pill on Color with **Store Cluster**.

> 📷 _Screenshot: scatter of 39 circles; three circles far to the left (revenue ≈ $240K–$420K) in one colour; the remaining 36 between $680K and $825K split into two colours mainly by vertical position (AOV); the Describe Clusters dialog open._

> ✅ **Checkpoint C (qualitative, as Tableau's k-means is not reproducible outside Tableau):** Inputs Tableau sees (Python, `stats_check.py` Part C, physical stores, all years): revenue from **$242,526.19 (Portland ME)** to **$823,480.17 (Grand Rapids)**; AOV from **$442.18 (Richmond)** to **$490.30 (Tampa)**; units from **996 (Portland ME)** to **3,369 (Grand Rapids)**. Revenue and units are almost the same variable (correlation **0.990**); AOV is unrelated to revenue (0.034). A reference k-means on standardised variables (best of 50 restarts) gives: **Cluster "New stores" n = 3** (Burlington, Portland ME, Tampa; mean revenue **$358,058.96**, mean units **1,473**); the other 36 stores split **25 / 11** by AOV (centres ≈ $472.85 vs $452.79; revenue centres $778K vs $745K). **Must agree:** the three 2024–2025 openings form their own cluster. **May differ:** exactly how the 36 established stores split, which is driven by small AOV differences and is unstable; Tableau may give 24/12 or 26/10. **Marcus's hypothesis fails:** Format does not separate the clusters (the 25-store cluster holds 11 Standard, 8 Outlet and 6 Flagship). Store age does. Write that in the sheet caption, with the date the clustering was run.

## Part D: Order Value Box Plot (≈10 min)

How does a typical order's value differ by category?

1. New worksheet named **Order Value Box Plot**.
2. Drag **Category** to **Columns**.
3. Drag **Order Value** (the Module 3 FIXED field) to **Rows**. It defaults to **SUM(Order Value)**. Drag **Order ID** to **Detail**.
4. Right-click the **SUM(Order Value)** pill → **Measure → Minimum**. (Why: each mark is now one order inside one category; the order's value is a single number repeated on every line, and SUM would multiply it by the number of lines. MIN, MAX or AVG all return the same single value.)
5. Set the mark type to **Circle** and reduce the size. You have about 157,000 marks; be patient.
6. On the **Analytics** tab drag **Box Plot** onto the view and drop it on the **Cell** target.
7. Hover a box: the tooltip shows **Lower Whisker, Lower Hinge, Median, Upper Hinge, Upper Whisker**. Right-click the box → **Edit…** to see that whiskers are set to **Data within 1.5 times the IQR** and the hinges are the 25th and 75th percentiles.
8. Optional: right-click the Order Value axis → **Edit Axis…** and fix the range to 0–3,000 so the boxes are readable; the outliers above are still in the data.

> 📷 _Screenshot: seven columns of circles with a box in each; Water Sports' box sits far higher (median ≈ $1,005) than the others (medians $230–$446)._

> ✅ **Checkpoint D:** Hover each box and compare with these values. Method (Python, `stats_check.py` Part D): Order Value = SUM(LineTotal) per OrderID; one mark per distinct (OrderID, Category) pair carrying the order's total (an order with lines in two categories appears once under each, exactly as Tableau draws it with Order ID on Detail); percentiles by linear interpolation (numpy default). Tableau's hinges may differ by a few cents.
>
> | Category | Marks | Lower hinge (Q1) | Median | Upper hinge (Q3) | IQR | Upper whisker |
> |---|---:|---:|---:|---:|---:|---:|
> | Accessories | 23,122 | $109.98 | **$229.98** | $494.95 | $384.97 | $1,070.96 |
> | Apparel | 25,433 | $176.24 | **$308.73** | $579.96 | $403.72 | $1,184.98 |
> | Camping | 21,428 | $274.99 | **$446.23** | $764.98 | $489.99 | $1,499.95 |
> | Climbing | 22,107 | $194.99 | **$369.98** | $659.97 | $464.98 | $1,355.97 |
> | Footwear | 23,085 | $174.98 | **$309.99** | $588.98 | $414.00 | $1,209.97 |
> | Hiking | 22,124 | $175.47 | **$336.73** | $624.98 | $449.51 | $1,297.47 |
> | Water Sports | 20,159 | $656.24 | **$1,004.99** | $1,449.99 | $793.75 | $2,639.98 |
>
> Total marks 157,458 across 108,695 distinct orders. All orders together: median $294.98, Q1 $148.49, Q3 $589.97.

## Part E: Revenue vs Size with MODEL_QUANTILE and MODEL_PERCENTILE (≈15 min)

Marcus: "Which stores under-perform for their size?" Predict each store's revenue from its square footage and look at the gap.

1. New worksheet named **Revenue vs Size**.
2. Drag **Channel** to **Filters**, keep **Store** only (WEB has 0 square feet).
3. Drag **Square Feet** to **Columns**. Right-click the pill → **Dimension** (so it is not summed). Drag **Line Total** to **Rows**. Drag **Store Name** to **Detail**. Mark type **Circle**. 39 marks.
4. Create the prediction field:

```text
// Predicted Revenue
MODEL_QUANTILE(0.5, SUM([Line Total]), ATTR([Square Feet]))
```

5. Drag **Predicted Revenue** to **Rows** next to SUM(Line Total); right-click it → **Dual Axis**, then right-click the right axis → **Synchronize Axis**. Set the Predicted Revenue marks to **Line**. The pill carries the **Δ** triangle: it is a table calculation.
6. Right-click the **Predicted Revenue** pill → **Edit Table Calculation…** → **Compute Using → Specific Dimensions** → tick **Store Name** only. The line should be almost flat.
7. Create the residual and the percentile flags:

```text
// Revenue Residual
SUM([Line Total]) - [Predicted Revenue]

// Revenue Percentile vs Size
MODEL_PERCENTILE(SUM([Line Total]), ATTR([Square Feet]))

// Size Performance Flag
IF [Revenue Percentile vs Size] < 0.10 THEN "Under-performer"
ELSEIF [Revenue Percentile vs Size] > 0.90 THEN "Over-performer"
ELSE "As expected"
END
```

8. Drag **Size Performance Flag** to **Color** and **Revenue Residual** to **Tooltip**. For every new Δ pill, **Edit Table Calculation → Specific Dimensions → Store Name**.
9. Hover the three lowest marks and the highest. Then duplicate the sheet as a text table (Store Name on Rows; Square Feet, SUM(Line Total), Predicted Revenue, Revenue Residual, Revenue Percentile vs Size on Text) and sort by residual.
10. Try `MODEL_QUANTILE("model=rf", 0.5, SUM([Line Total]), ATTR([Square Feet]))` in a scratch field and compare the line: the random forest steps rather than slopes. Delete the scratch field.

> 📷 _Screenshot: 39 circles from 2,727 to 21,842 sq ft, almost all between $680K and $825K, three far below; a nearly horizontal Predicted Revenue line; three circles coloured "Under-performer"._

> ✅ **Checkpoint E:** Method (Python, `stats_check.py` Part E): OLS of store revenue (all years) on SquareFeet across the 39 physical stores. **Slope = −1.193 $/sq ft, intercept = $749,729.64, r = −0.065, R² = 0.0043, p = 0.693.** Store size explains nothing about revenue in this data. Tableau's linear MODEL_QUANTILE(0.5, …) reproduces the OLS line: Predicted Revenue ≈ **$746,476 for Orlando (2,727 sq ft)** down to **$723,673 for Boise (21,842 sq ft)**. Residuals: **Portland ME −$501,052**, **Tampa −$315,999**, **Burlington −$309,891** (the 2024–2025 openings with partial trading history), then Richmond −$57,440 and Madison −$35,565; the largest positive is **Grand Rapids +$79,134**, then Bozeman +$74,885 and Boston +$74,449. MODEL_PERCENTILE should flag only the **three new stores as Under-performers** (percentile ≈ 0.00) and **no Over-performers**: with the three outliers inflating the residual spread (SD ≈ $116K), the established stores all land between about 0.3 and 0.75. If you exclude the three new stores with a filter, the fit is still flat (slope −0.199, R² 0.0020, p 0.795) and the spread shrinks to ≈ $28.5K. **Answer for Marcus:** the under-performers for their size are the three young stores, and that is age, not size; among mature stores, size is irrelevant to revenue at Meridian.

## Part F: Explain Data on the biggest Water Sports month (≈8 min)

1. New worksheet named **Water Sports Months**.
2. Drag **Order Date** to **Columns** as continuous **Month**; **Line Total** to **Rows**; **Category** to **Filters**, keep **Water Sports**. Set the mark type to **Bar**.
3. Hover the tallest bar: **July 2026 = $899,520.62** (the next is July 2025, $888,515.65).
4. Click that bar to select it. In the tooltip click the **lightbulb (Explain Data)** icon, or right-click → **Explain Data**.
5. Read the Explain Data pane. Under the mark's value, open each explanation: **Number of records**, **Contributing dimensions** (expand Subcategory, Store Name), **Contributing measures**, and any **Extreme values**. Click **Open** on the Subcategory explanation to see the breakdown viz.
6. Note in the sheet caption what Explain Data suggests and what it does not (it does not say *why* July is high; it says which rows make it so).

> ✅ **Checkpoint F (qualitative):** The mark is **July 2026, $899,520.62**, **984 order lines**, **1,229 units** (Python, `stats_check.py` Part F). Water Sports' monthly mean is $342,049.77 with SD $241,458.55, so this month sits **2.3 SD above the mean**, but every July is high: it is seasonality, not an anomaly. Expect Explain Data to lead with **number of records** (more lines than a typical month, at a normal average line value of $914 vs $910 overall) and **contributing dimensions**: Subcategory **Kayaks $238,892.85**, **Dry Bags $188,599.38**, **PFDs $176,481.40**, Paddles $152,106.55, Paddleboards $143,440.44. Channel split: stores $475,806.65, WEB $423,713.97. Extreme-value explanations, if any, will be a handful of multi-kayak lines; excluding them barely moves the bar. Which explanations Tableau ranks first depends on its internal model and may differ from this list; the subcategory names should not.

## Part G: Category Band with a parameter target (≈8 min)

1. New worksheet named **Category Band**. Drag **Category** to **Columns**, **Line Total** to **Rows**. Sort descending.
2. On the **Analytics** tab drag **Distribution Band** (Custom group) onto the view and drop on **Table**. In the dialog set **Computation → Percentiles**, type **25, 75**, label **Value**, pick a light fill. OK.
3. Create a parameter: right-click in the Data pane → **Create Parameter…**. Name **Revenue Target**, data type **Float**, current value **6000000**, display format Currency. OK. Right-click it → **Show Parameter**.
4. On the **Analytics** tab drag **Reference Line** onto **Table**. In the dialog set **Value → Revenue Target** (parameters are listed below the measures), **Label → Custom** `Target: <Value>`, a solid line. OK.
5. Type 5,000,000 into the parameter control and watch the line move; set it back to 6,000,000.

> 📷 _Screenshot: seven descending bars; a shaded band from about $4.87M to $6.52M covering Apparel, Climbing and the Hiking/Footwear pair; a labelled target line at $6,000,000 that only Water Sports and Camping exceed._

> ✅ **Checkpoint G:** Band edges **25th percentile = $4,873,482.15**, **75th percentile = $6,524,675.19** (Python: `numpy.percentile` with linear interpolation over the seven category totals in REFERENCE_NUMBERS; median $5,172,548.28 = Apparel; mean $7,230,459.99). With the target at **$6,000,000**, only **Water Sports ($19,838,886.94)** and **Camping ($7,476,682.82)** clear it.

## Wrap-up

- Save as `Meridian-L2-M09.twbx` (**File → Save As**, type *Tableau Packaged Workbook*). Tableau Public: save to your profile as "Meridian L2 M09", hidden.
- What you built: a seasonal 6-month forecast with its Describe output; a trend line that honestly found nothing (R² 0.009, p 0.59); three store clusters saved as the **Store Cluster** group, which turned out to be about store age rather than format; a box plot of order values by category; a MODEL_QUANTILE/MODEL_PERCENTILE size model that flagged the three new stores; an Explain Data reading of July 2026; a percentile band and a parameter-driven target line.
- What's next: Module 10 opens this file, runs the Performance Recorder on these sheets (the 157,000-mark box plot and the live forecast are deliberately expensive) and tunes them.

## Stretch goals

1. **Polynomial trend on daily revenue.** New sheet: Order Date as continuous **Day** on Columns, SUM(Line Total) on Rows (1,765 points). Add a **Linear** trend, read R-Squared in Describe Trend Model, then **Edit Trend Lines → Polynomial, Degree 2**, then **Degree 6**. — *Answer:* R² ≈ **0.154 (linear), 0.154 (degree 2), 0.160 (degree 3), 0.183 (degree 6)** (Python `numpy.polyfit` on day index). Four extra bends buy three points of R² while fitting the summer and December humps as a wiggle: overfitting. The seasonal forecast in Part A is the right model for this series, not a polynomial.
2. **Forecast with seasonality forced to None.** Duplicate **Revenue Forecast**, **Forecast Options → Seasonality → None**, Describe Forecast. — *Answer:* the December 2026 lift disappears; the forecast is a near-flat line around the recent level (~$0.8M) and the 95% interval balloons because the model treats the seasonal swing as noise. Describe Forecast's **MAPE** will be far worse than the seasonal model's. For scale, the Python reference on 2026 Jan–Oct gives MAPE **5.8%** for "same month last year × 1.12" versus **38.6%** for a flat 2025 mean; Tableau's own two MAPE values will differ in level but the ordering must match. Delete the duplicate or keep it as **Revenue Forecast (no season)**.
3. **Trend per Category.** On **Discount vs Margin**, re-tick **Allow a trend line per color**. — *Answer:* seven lines of five points each with wildly different slopes and p-values mostly above 0.3: five marks cannot support a model (small n). Untick it again before saving.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Forecast starts at October 2026 and "6 months" ends in March | **Ignore Last** is still 1 | Forecast Options → Source Data → Ignore Last = 0 |
| Forecast shows no December lift | Seasonality None, or the axis is Year/Quarter | Set Seasonality Automatic or 12; use continuous Month |
| "Forecast cannot be computed" or greyed out | Date is discrete, or a table calc is on the view | Use a continuous (green) date; remove Δ pills from the forecast sheet |
| Trend line is seven short lines | **Allow a trend line per color** is on with Category on Color | Edit Trend Lines → untick it |
| Describe Trend Model shows 1 observation per line / R² blank | Marks are too few per pane | Remove Factors; untick per-color; confirm 35 marks |
| Cluster dialog will not accept a field | Table calcs, groups, sets, bins, parameters cannot be variables | Use plain measures: SUM(Line Total), AGG(Average Order Value), SUM(Quantity) |
| Box plot is one box with seven points | Order ID is not on Detail | Drag Order ID to Detail; use MIN(Order Value) |
| Box plot medians are several times too large | Rows pill is SUM(Order Value) | Change aggregation to Minimum (or Average) |
| MODEL_QUANTILE returns null everywhere | Partition has one mark, or a predictor is not aggregated | Compute Using → Specific Dimensions → Store Name; wrap predictors in ATTR/SUM |
| Predicted Revenue line slopes steeply or WEB appears | WEB (0 sq ft, $21.9M) is in the view | Filter Channel = Store |
| Explain Data icon missing | Measure is a table calc, several marks selected, or the feature is disabled for the data source | Select one bar of plain SUM(Line Total); check Analysis → Explain Data Settings |

## Answer key

All formulas used in this lab, in order:

```text
// Rejoining only: Discount Amount
[Quantity] * [Unit Price] * [Discount]

// Rejoining only: Margin %
(SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])

// Rejoining only: Average Order Value
SUM([Line Total]) / COUNTD([Order ID])

// Rejoining only: Order Value (Module 3)
{FIXED [Order ID] : SUM([Line Total])}

// Part B: Gross
[Quantity] * [Unit Price]

// Part B: Discount Rate
SUM([Discount Amount]) / SUM([Gross])

// Part E: Predicted Revenue  (table calc; Compute Using → Store Name)
MODEL_QUANTILE(0.5, SUM([Line Total]), ATTR([Square Feet]))

// Part E: Revenue Residual  (Compute Using → Store Name)
SUM([Line Total]) - [Predicted Revenue]

// Part E: Revenue Percentile vs Size  (Compute Using → Store Name)
MODEL_PERCENTILE(SUM([Line Total]), ATTR([Square Feet]))

// Part E: Size Performance Flag
IF [Revenue Percentile vs Size] < 0.10 THEN "Under-performer"
ELSEIF [Revenue Percentile vs Size] > 0.90 THEN "Over-performer"
ELSE "As expected"
END

// Part E (step 10, scratch): random forest variant
MODEL_QUANTILE("model=rf", 0.5, SUM([Line Total]), ATTR([Square Feet]))

// Part G: parameter Revenue Target — Float, current value 6000000
```

Analytics-pane settings: Part A Forecast Options = Exactly 6 Months, Ignore Last 0, Seasonality Automatic (→ 12), 95% interval. Part B Trend Line = Linear, per-color off. Part C Cluster = variables SUM(Line Total), AGG(Average Order Value), SUM(Quantity); k = 3; saved as group **Store Cluster**. Part D Box Plot on Cell, whiskers 1.5 IQR. Part G Distribution Band = Percentiles 25, 75 on Table; Reference Line value = parameter Revenue Target.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Last actual Oct 2026 $786,398.48; seasonality 12; Dec 2026 forecast far above Oct (naive Dec 2025 × 1.12 = $1,709,722.81; Nov = $878,851.20); interval widens |
| B | n = 35; R² ≈ 0.009; p ≈ 0.589; slope ≈ −1.137; intercept ≈ 0.541; r = −0.0946 |
| C | Three-store cluster = Burlington, Portland ME, Tampa (mean revenue $358,058.96); remaining 36 split by AOV (reference 25/11); Format does not separate clusters |
| D | Medians: Accessories $229.98; Apparel $308.73; Camping $446.23; Climbing $369.98; Footwear $309.99; Hiking $336.73; Water Sports $1,004.99 (hinges in the Part D table) |
| E | OLS slope −1.193 $/sq ft, intercept $749,729.64, R² 0.0043, p 0.693; residuals Portland ME −$501,052, Tampa −$315,999, Burlington −$309,891; Grand Rapids +$79,134; only the three new stores flagged |
| F | July 2026 $899,520.62; 984 lines; Kayaks $238,892.85, Dry Bags $188,599.38, PFDs $176,481.40 |
| G | Band $4,873,482.15 – $6,524,675.19; target $6,000,000 cleared by Water Sports and Camping only |
