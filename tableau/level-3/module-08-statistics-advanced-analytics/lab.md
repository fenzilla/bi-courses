# Lab 08: Statistics and advanced analytics with TabPy

**Course:** Tableau · Level 3 · Module 08
**Time:** 90 minutes (Part A 15 · Part B 30 · Part C 15 · Part D 15 · Part E 10, plus wrap-up). Parts A, D and E run entirely in Python and work offline; Parts B and C need Tableau Desktop connected to a local TabPy.
**Stakeholder request:** Priya Natarajan, Head of E-commerce, asks: "Give every customer a churn-risk score I can see on a dashboard, show me the fifty high-value customers most likely to leave, and tell me which months of revenue were genuinely unusual."
**You will build:** a logistic-regression churn model trained in Python on RFM features and deployed to TabPy; a Tableau dashboard that scores customers live with `SCRIPT_REAL` computed by Customer ID; an inline z-score and a deployed isolation-forest anomaly flag on monthly revenue; a Python seasonal forecast overlaid on Tableau's built-in forecast; and a Prep script step that batch-scores the same model.
**Start from:** `Meridian-L3-M06.twbx` (Module 7 produced the `governance/` pack, not a workbook) or see *Rejoining* below.
**Save as:** `Meridian-L3-M08.twbx`, plus `snippets/churn_model.json`, `snippets/forecast_compare.csv` and your `snippets/tabpy/` deploy scripts.

## Before you start

- Files needed: `shared-data/data/L1-core/sales_all.csv`, `customers.csv`, `products.csv`, `stores.csv`; everything in this module's `snippets/` folder.
- Software: Python 3.9+ with `pandas` and `numpy` (required). `scikit-learn`, `statsmodels` and `tabpy-client` are used when present and every script has a fallback or a `--dry-run` without them. Tableau Desktop 2025.x (Creator). TabPy: `pip install tabpy`. Tableau Prep Builder for Part E (optional; the Python standalone run gives you the checkpoint).
- Run every Python command from the repository root with `python3 -I` so that only the script's own folder is on the import path.
- Concepts from the lecture this lab exercises, in deck order: the extension round trip and TabPy setup and security (slides "What happens when a view calls Python", "TabPy setup and security, in order", "Desktop versus Cloud: who holds the connection"; Part A); `SCRIPT_REAL` as a table calculation, `_arg1`, addressing and partitioning ("Anatomy of a SCRIPT_REAL calculation", "One partition in, one list out", "Rules that follow from being a table calculation"; Parts B and C); deployed functions versus inline scripts ("The four functions and their cousins", "Deployed functions versus inline scripts"; Parts A–C); the use-case table and live versus batch scoring ("Use cases that earn an analytics extension", "Three places a model can run", "Live scoring versus batch or precomputed"; Parts D and E); the five interpretation checks and privacy ("Five checks before a score reaches a dashboard", "What the Meridian churn model honestly reports", "Data privacy when scripts leave the Tableau boundary", "What leaves Tableau, pattern by pattern"; Part B's model card).

> **Read this first.** The churn model you train in Part A is correctly built and it finds nothing: test AUC 0.499, accuracy below the always-predict-churn baseline. Meridian's synthetic generator assigns each order to a customer at random, so past behaviour carries no information about future behaviour. That is not a bug in your work. The lab makes you build the whole pipeline anyway, because the mechanics are what Module 8 teaches, and then makes you report the result honestly on the dashboard, because that is what the module is really about. On real retail data the same features typically give an AUC of 0.7–0.8 and the same dashboard becomes useful without changing a single calculation.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop. **Connect → Text file** → `sales_all.csv`. In the canvas, add `customers.csv` (relate on **CustomerID**), `products.csv` (**ProductID**) and `stores.csv` (**StoreID**).
2. Rename the fields you will use: `OrderDate` → **Order Date**, `OrderID` → **Order ID**, `CustomerID` → **Customer ID**, `LineTotal` → **Line Total**, `LoyaltyTier` → **Loyalty Tier**.
3. Check: a text table of SUM(Line Total) reads **$50,613,219.96** and COUNTD(Customer ID) reads **22,726**.

---

## Part A: Train and deploy the churn model (≈15 min, Python)

Priya's question is "who will stop buying?". We define it operationally: a customer **churned** if, having ordered on or before an as-of date, they placed **no order in the following six months**. Training as of **2026-04-30** gives a label window of **May–October 2026**, the last six months of data. Features are the RFM trio from Module 2, computed at the as-of date: **Recency** (days since last order), **Frequency** (distinct orders) and **Monetary** (SUM of LineTotal).

1. Open a terminal at the repository root and train the model:
   ```bash
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/train_churn.py --score-as-of 2026-10-31
   ```
2. Read the output top to bottom. The first block is the labelled training set; the second is the 80/20 hold-out metrics; the third (because of `--score-as-of`) scores **every** customer as of 31 October 2026, the date your dashboard will default to, and prints the numbers Part B's checkpoints use. The script writes `snippets/churn_model.json` (feature means, standard deviations, three coefficients and an intercept) and `snippets/churn_scores_2026-10-31.csv` (one row per customer; delete it when you are done, it is regenerated on every run).
3. Open `churn_model.json` and note the coefficient signs: recency positive (longer since the last order, higher risk), frequency negative (more orders, lower risk). The directions are sensible; the magnitudes are tiny, which is the story.
4. Dry-run the deployment. This prints the `tabpy_client` call the script would make and scores five sample customers locally with the same weights:
   ```bash
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/tabpy/deploy_churn.py --dry-run
   ```
5. **If you have TabPy** (needed for Parts B and C): in a second terminal, `pip install tabpy tabpy-client`, then start the server with the lab's config file so authentication is on from the first minute:
   ```bash
   cd tableau/level-3/module-08-statistics-advanced-analytics/snippets/tabpy
   tabpy-user add -u analyst -p Meridian2026! -f tabpy_users.txt
   tabpy --config=tabpy.conf
   ```
   The console ends with a line that it is listening on port **9004**. Leave it running. (`tabpy.conf` keeps HTTP for localhost; the HTTPS lines are present and commented so you can see exactly what production adds.)
6. Deploy the real function:
   ```bash
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/tabpy/deploy_churn.py --user analyst --password Meridian2026!
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/tabpy/deploy_churn.py --query --user analyst --password Meridian2026!
   ```
   The `--query` call sends the five samples to the server and prints the server's response under the local scores; the two lines must match.
7. Deploy the anomaly function for Part C the same way: `python3 -I .../snippets/tabpy/deploy_anomaly.py --user analyst --password Meridian2026!` (`--dry-run` first if you like).

> ✅ **Checkpoint A (model metrics and churn rate).** Method: pandas over `sales_all.csv`; RFM at 2026-04-30; label = no order 2026-05-01..2026-10-31; `numpy.random.default_rng(42)` permutation, first 80% train; features standardised on the training rows; logistic regression by numpy gradient descent (4,000 epochs, learning rate 0.1) or scikit-learn with C = 1e6 when installed. Expect: **21,829** customers with orders by the as-of date; **11,357 churned (52.03%)**; train **17,463** / test **4,366**; **test accuracy 0.5050** against an always-predict-majority baseline of **0.5069**; **test AUC 0.4992**. Standardised coefficients recency **+0.0356**, frequency **−0.0232**, monetary **+0.0072**, intercept **+0.0946**. With scikit-learn the coefficients and metrics agree to about three decimals. Dry-run sample scores: C014616 **0.5058**, C002355 **0.5046**, the zero-history edge case **0.5231**, the one-order-years-ago case **0.5728**, the near-mean case **0.5263**.

## Part B: Live churn scoring in Tableau (≈30 min, Desktop + TabPy)

### B1. Connect Desktop to TabPy

1. **Help → Settings and Performance → Manage Analytics Extension Connection…**.
2. Select **TabPy**. Hostname **localhost**, port **9004**. Tick **Sign in with a username and password** and enter `analyst` / `Meridian2026!`. Leave **Require SSL** unticked for localhost. Click **Test Connection**, then **Save**.

> 📷 _Screenshot: the Manage Analytics Extension Connection dialog with TabPy selected, localhost:9004, sign-in ticked, and the "Successfully connected" message._

### B2. Parameter and RFM fields anchored to a date

3. Create a parameter **As Of Date**: data type **Date**, current value **2026-10-31**, allowable values **All**. Right-click it → **Show Parameter**.
4. Create the three RFM fields. Each is a **FIXED** LOD per customer that only counts orders on or before the parameter date, so the whole dashboard re-scores when Priya moves the date.
   ```text
   // Recency Days
   DATEDIFF('day',
     { FIXED [Customer ID] : MAX(IF [Order Date] <= [As Of Date] THEN [Order Date] END) },
     [As Of Date])
   ```
   ```text
   // Frequency
   { FIXED [Customer ID] : COUNTD(IF [Order Date] <= [As Of Date] THEN [Order ID] END) }
   ```
   ```text
   // Monetary
   { FIXED [Customer ID] : SUM(IF [Order Date] <= [As Of Date] THEN [Line Total] END) }
   ```
5. Create **Churn Risk**. It is a table calculation; Tableau sends three lists to the deployed function and gets one list back:
   ```text
   // Churn Risk
   SCRIPT_REAL(
     "return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']",
     AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))
   ```
   The `AVG` wrappers are required because SCRIPT_ arguments must be aggregates; with Customer ID in the view each AVG is over one customer's identical FIXED values, so it changes nothing.

### B3. Customer Scores sheet (one call, 22,726 rows)

6. New worksheet **Customer Scores**. Drag **Customer ID** to Rows. Double-click **Recency Days**, **Frequency**, **Monetary** so they appear as Measure Values; change each pill's aggregation to **AVG**.
7. Drag **Churn Risk** onto Measure Values. The status bar shows the extension call; the first render takes a few seconds.
8. Right-click the **Churn Risk** pill → **Compute Using → Customer ID**. This makes one partition (the whole table) addressed along Customer ID: **one** request carrying three lists of 22,726 values. Do not choose Table (down) and leave Customer ID out of the addressing, and never partition by Customer ID: that would be 22,726 requests of one value each.
9. Add a filter: drag **Frequency** to Filters, **At least 1**. Customers with no order by the as-of date have null RFM values and would return null risk. (With the default date this removes nobody: all 22,726 buyers ordered by 2026-10-31. Move the parameter to 2024-12-31 later and watch the row count fall to 18,000-odd.)
10. Create **Mean Risk (window)** to read the average across customers without leaving the sheet, and add it to Measure Values with the same Compute Using:
    ```text
    // Mean Risk (window)
    WINDOW_AVG([Churn Risk])
    ```

> 📷 _Screenshot: Customer Scores text table, 22,726 rows, Churn Risk values all between 0.49 and 0.58, Mean Risk 0.5222 on every row._

> ✅ **Checkpoint B1.** 22,726 rows. **Mean Risk (window) = 0.5222**; lowest Churn Risk **0.4851**, highest **0.5756** (sort by Churn Risk to see them). Customer **C014616**: Recency 128, Frequency 14, Monetary **$12,636.23**, Churn Risk **0.5058**, identical to the dry-run sample. Method: `train_churn.py --score-as-of 2026-10-31` (RFM at 2026-10-31 for every buyer, scored with the saved weights).

### B4. Risk histogram

Table calculations cannot be binned with **Create Bins**, so build the bin as a table calculation and stack one unit per customer.

11. New worksheet **Risk Histogram**. Create:
    ```text
    // Risk Bin
    FLOOR([Churn Risk] * 100) / 100
    ```
12. Drag **Risk Bin** to Columns and convert it to **Discrete** (right-click → Discrete). Drag **Customer ID** to **Detail**. Type `MIN(1)` into a new Rows pill (double-click the Rows shelf). Marks: **Bar**, stacked (Analysis → Stack Marks → On).
13. Set **Compute Using → Customer ID** on both **Churn Risk** (inside Risk Bin, via the pill's **Edit Table Calculation…**, nested calculation **Churn Risk**) and **Risk Bin**. Add the **Frequency ≥ 1** filter.
14. Format the axis title to **Customers**. Ten thin bars appear between 0.48 and 0.57; the shape is a narrow spike, and the lecture told you why.

> ✅ **Checkpoint B2.** Bar heights (lower bin edge: customers): **0.48: 2 · 0.49: 116 · 0.50: 2,309 · 0.51: 8,724 · 0.52: 7,139 · 0.53: 2,653 · 0.54: 1,083 · 0.55: 420 · 0.56: 212 · 0.57: 68**. Method: `numpy.histogram` with 0.01 bins over the scored customers. Hover the 0.51 bar to confirm 8,724.

### B5. Top-50 at-risk, high-value customers

15. New worksheet **Top 50 At Risk**. Customer ID on Rows; AVG(Monetary), AVG(Recency Days), AVG(Frequency) and Churn Risk as Measure Values; **Segment** and **Loyalty Tier** on Rows after Customer ID (as attributes of the customer).
16. Create the rank among at-risk customers. Only customers with risk at or above 0.5 are eligible; eligible customers are ranked by spend:
    ```text
    // At-Risk Rank
    RANK(IF [Churn Risk] >= 0.5 THEN AVG([Monetary]) END, 'desc')
    ```
    Set **Compute Using → Customer ID** on At-Risk Rank and, through Edit Table Calculation → nested **Churn Risk**, on the inner calculation too. Drag **At-Risk Rank** to Filters, **At most 50**. Sort Customer ID by At-Risk Rank ascending (Sort → Field → At-Risk Rank).
    *If your Desktop build refuses to nest a table calculation inside RANK*, do it in two steps instead: filter **Churn Risk ≥ 0.5** (drag Churn Risk to Filters), then rank with `RANK(AVG([Monetary]), 'desc')` and keep ranks **at most 54**; four excluded customers leave gaps at ranks 3, 7, 11 and 48, which the troubleshooting table explains.

> ✅ **Checkpoint B3.** Fifty rows. The first ten Customer IDs in order: **C014616 ($12,636.23, risk 0.5058) · C022483 ($12,024.71, 0.5155) · C019839 ($10,791.77, 0.5156) · C015400 ($10,636.48, 0.5029) · C023094 ($10,556.05, 0.5120) · C002355 ($10,332.30, 0.5046) · C016642 ($10,091.03, 0.5016) · C016975 ($10,081.26, 0.5039) · C004789 ($10,008.84, 0.5186) · C012212 ($9,994.47, 0.5167)**. 50th: **C010992, $8,565.30**. Sum of Monetary over the fifty **$471,562.65**; mean risk of the fifty **0.5127**. Four big spenders are excluded because their score is just under 0.5: **C003889 (0.4988), C012632 (0.4980), C017669 (0.4951), C014541 (0.4990)**. Notice that the "most at risk" list is simply the biggest spenders with a coin-flip attached; say so in the caption.

### B6. Risk by Segment and by Loyalty Tier

Averaging a table calculation by a dimension means partitioning the call by that dimension and averaging within the partition.

17. New worksheet **Risk by Segment**. **Segment** on Rows, **Customer ID** on Detail. Create and drag to Columns:
    ```text
    // Avg Risk (partition)
    WINDOW_AVG([Churn Risk])
    ```
18. Set **Compute Using → Specific Dimensions**, tick **Customer ID** only (Segment unticked), on **Avg Risk (partition)** and on the nested **Churn Risk**. Five partitions, five extension calls. Marks: **Bar**. Each segment's thousands of marks overlap at the same length; that is fine. Fix the axis from **0 to 1** so the bars are visibly identical, then add a reference line at **0.5203**, the churn base rate from Checkpoint A.
19. Duplicate the sheet as **Risk by Tier**, replacing Segment with **Loyalty Tier**.

> ✅ **Checkpoint B4.** Averages by Segment: **Family Camper 0.5222 (4,606) · Professional Guide 0.5229 (1,114) · Serious Enthusiast 0.5222 (4,533) · Urban Casual 0.5222 (4,547) · Weekend Warrior 0.5220 (7,926)**. By Loyalty Tier: **Bronze 0.5223 (6,926) · Gold 0.5224 (1,770) · Silver 0.5220 (3,852) · None 0.5221 (10,178)**. Method: mean of the scored customers per group, `train_churn.py --score-as-of 2026-10-31`. Differences in the fourth decimal are not insight; the reference line shows every group sits at the base rate.

### B7. The dashboard and the model card

20. New dashboard **Churn Risk**, size Automatic. Layout: **Risk Histogram** top-left, **Risk by Segment** and **Risk by Tier** stacked top-right, **Top 50 At Risk** across the bottom. Show the **As Of Date** parameter.
21. Add a **Text** object titled **Model card** and type, in full: *Logistic regression on Recency / Frequency / Monetary, trained as of 2026-04-30 on 21,829 customers; label = no order in the next 6 months (base rate 52.0%). Hold-out AUC 0.499, accuracy 50.5% vs 50.7% baseline. The model does not rank customers better than chance on this data; scores are shown for pipeline validation only. Scored live via TabPy `churn_score` v1.*
22. Change **As Of Date** to **2025-10-31** and watch every sheet re-score (five or six extension calls). Set it back to 2026-10-31.

> 📷 _Screenshot: the Churn Risk dashboard: a narrow histogram spike around 0.52, five identical segment bars with a reference line at 0.52, the top-50 table, and the model card text visible._

> ✅ **Checkpoint B5 (judgement).** Your model card states the AUC and the base rate. A dashboard without those two numbers fails this lab even if every SCRIPT_REAL field works.

## Part C: Anomalous months (≈15 min, Desktop + TabPy)

### C1. Inline z-score

1. New worksheet **Monthly Revenue Z**. **Order Date** on Columns as continuous **Month** (green pill, `MONTH(Order Date)` with the year, 58 marks). **SUM(Line Total)** on Rows. Marks: Line.
2. Create the inline script and drag it to Rows as a second axis (right-click → Dual Axis is optional; a second row is clearer):
   ```text
   // Revenue Z
   SCRIPT_REAL(
     "import numpy as np
   x = np.array(_arg1)
   return list((x - x.mean()) / x.std())",
     SUM([Line Total]))
   ```
3. Right-click **Revenue Z** → **Compute Using → Table (across)**. One partition of 58 months, one call, 58 z-scores back.
4. Create the flag and put it on Color for both rows:
   ```text
   // Anomaly (|z| > 2)
   ABS([Revenue Z]) > 2
   ```
5. Now drag **Category** onto Color on the revenue row and read the z-scores again with Compute Using still at Table (across): they are nonsense, because `_arg1` interleaved seven categories. Set **Compute Using → Specific Dimensions → Month of Order Date** only. Each category is now its own partition and its own call. Remove Category when you have seen it.

> ✅ **Checkpoint C1.** Mean monthly revenue **$872,641.72**, population standard deviation **$367,015.86** (numpy `std()` default, which is what the script uses). Exactly **one** month has |z| > 2: **July 2026, $1,667,118.48, z = 2.165**. The next largest are **July 2025 (z 1.955)**, **June 2026 (1.920)** and **December 2025 (1.782)**; the lowest is **February 2023 (−1.533)**. The December peaks do **not** pass 2 on this series. Method: `snippets/anomaly_months.py` section [1].

### C2. Deployed isolation forest

6. Create the deployed-function version; it calls `month_anomaly`, which you deployed in Part A step 7:
   ```text
   // Anomaly Score (IsolationForest)
   SCRIPT_REAL("return tabpy.query('month_anomaly', _arg1)['response']", SUM([Line Total]))
   ```
7. Add it as a third row with **Compute Using → Table (across)**. Sort a copy of the sheet (text table, Month on Rows) by Anomaly Score descending.

> ✅ **Checkpoint C2.** Top five months by score with the numpy fallback forest (`deploy_anomaly.py --dry-run`): **July 2026 0.690 · July 2025 0.645 · June 2026 0.643 · February 2023 0.633 · December 2025 0.620**. Three months exceed the 95th-percentile score (0.634): **July 2025, June 2026, July 2026**. The forest ranks the lowest month (Feb 2023) as anomalous too, because isolation does not care about direction. If scikit-learn is installed the server returns `-score_samples`, a different scale; the same months should lead, but the exact values will differ and the lab does not check them.

## Part D: Python forecast versus Tableau's forecast (≈15 min, Python + Desktop)

1. Run the forecast script from the repository root:
   ```bash
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/forecast_compare.py
   ```
   Without statsmodels it reports the **seasonal-naive × growth** fallback (same month last year × the trailing-12-month growth ratio) with a 95% band from a 24-month backtest; with statsmodels it fits Holt-Winters (additive trend, multiplicative season, period 12). Either way it writes `snippets/forecast_compare.csv`: 58 **Actual** rows and 6 **Python forecast** rows with Lower and Upper.
2. In Desktop, **Data → New Data Source → Text file** → `forecast_compare.csv`. New worksheet **Forecast Overlay**: **Month** (continuous month) on Columns; **Revenue** on Rows; **Series** on Color; add **Lower** and **Upper** via Measure Values on a dual axis as a band (or simply as two thin lines). The Python forecast continues the actual line from November 2026 to April 2027.
3. Switch back to the Meridian sales source. New worksheet **Tableau Forecast**: continuous Month on Columns, SUM(Line Total) on Rows. **Analytics → Forecast**. Right-click → **Forecast → Forecast Options…**: **Exactly 6 Months**, **Ignore Last 0 Months**, Seasonality Automatic, 95% interval. **Describe Forecast** and copy the Nov 2026 and Dec 2026 estimates and intervals.
4. New dashboard **Forecast Comparison** with both sheets stacked, axes fixed to the same range (**$0–$2,000,000**), so the two forecast shapes sit on top of each other.
5. In a Text object, answer in two sentences: where do the two forecasts agree (the December peak, the January–February trough, the April rise) and where do they differ (level of the December peak, width of the interval, how each treats the trend)?

> ✅ **Checkpoint D.** Python fallback forecast (growth ratio Nov 2025–Oct 2026 over the prior 12 months = **1.1321**; backtest MAPE **5.9%**): **Nov 2026 $888,327.62 · Dec 2026 $1,728,158.30 · Jan 2027 $581,138.97 · Feb 2027 $596,938.84 · Mar 2027 $892,705.94 · Apr 2027 $1,063,682.06**; six-month total **$5,750,951.72**. The 95% band is ±14.7% (Dec: $1,475,185.88–$1,981,130.71). Tableau's exponential smoothing will give different point values; what must agree is the ordering **Dec > Apr > Mar ≈ Nov > Feb ≈ Jan** and the fact that the last actual month is **October 2026 = $786,398.48**. If you have statsmodels, expect Holt-Winters to land within a few percent of these figures and to show a slightly damped December; record your values in the answer key column for your cohort.

## Part E: Batch scoring in a Prep script step (≈10 min)

The live view is right for Priya's what-if. The nightly dashboard for 150 account managers should read a scored field from a published source instead (slides "Three places a model can run" and "Live scoring versus batch or precomputed"). Reuse Module 2's script-step pattern.

1. Run the standalone check first (works without Prep or TabPy):
   ```bash
   python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/prep_churn_score.py
   ```
2. In **Tableau Prep Builder**: **Connect → Text file** → `sales_all.csv`. Add an **Aggregate** step: group by **CustomerID**; aggregated fields **OrderDate → MAX** (rename **LastOrderDate**), **OrderID → Count Distinct** (rename **Orders**), **LineTotal → SUM** (rename **Revenue**).
3. Add a **Script** step. **Connection type: Tableau Python (TabPy) Server**; **Connect to Tableau Python (TabPy) Server** → localhost, 9004, your credentials. **Browse** to `snippets/prep_churn_score.py`; **Function name** `churn_batch`. Prep calls `get_output_schema()` first and shows the eight output columns.
4. Add an **Output** step → **Publish as data source** on your site (or save a `.hyper` locally): name it **Meridian Customer Churn Scores**, and in the description write the model version string the script emits.
5. Compare with Part B: `Churn Risk` for C014616 is 0.5058 in both. Live and batch load the same `churn_model.json`, so they cannot disagree.

> ✅ **Checkpoint E.** Standalone output: **22,726 customers scored as of 2026-10-31**, model `logreg-rfm-2026-04-30`, **mean Churn Risk 0.5222**; Risk Band counts **Typical 11,108 · Elevated 10,916 · High 702** (bands: Typical < 0.52 ≤ Elevated < 0.55 ≤ High); highest score **C021602, 0.5756** (recency 1,756 days, one order). Method: `prep_churn_score.py` aggregating like the Prep step.

> ℹ️ The three Risk Band labels are mechanical cut-points so that the Prep output has a categorical column to demonstrate `get_output_schema`. With a hold-out AUC of 0.499 they carry no information: publish them only next to the model-card text, never as action tiers, and do not promise "high-risk" lists to Priya. The capstone (Module 10) asks for the score, its range and the AUC caveat, not for bands.

## Wrap-up

- Save as `Meridian-L3-M08.twbx` (the packaged workbook embeds `forecast_compare.csv`; the TabPy connection is **not** saved with it). Keep `snippets/churn_model.json` and your `snippets/tabpy/` scripts next to it.
- What you built: a deployed TabPy function scoring 22,726 customers in one `SCRIPT_REAL` call computed by Customer ID, driven by an as-of parameter through FIXED LODs; a dashboard that reports its own AUC and base rate; an inline z-score (July 2026 is the only |z| > 2 month) and a deployed isolation forest; a Python seasonal forecast overlaid on Tableau's; and a Prep script step with `get_output_schema` that batch-scores the same weights.
- What's next: Module 9 compares Tableau with Power BI and uses this workbook's churn view as the example of how each platform reaches Python.

## Stretch goals

1. **Seasonally adjusted anomalies.** The z-score flags July because every July is high. Compute each month's revenue divided by the all-years average for that calendar month, then z-score that. Inline script with a second argument `ATTR(MONTH([Order Date]))` (the month number 1–12):
   ```text
   SCRIPT_REAL(
     "import numpy as np
   x = np.array(_arg1, dtype=float); m = np.array(_arg2)
   idx = np.array([x[m == k].mean() for k in m])
   s = x / idx
   return list((s - s.mean()) / s.std())",
     SUM([Line Total]), ATTR(MONTH([Order Date])))
   ```
   — *Answer:* exactly one month passes |z| > 2 and it is **February 2026: $527,295.42, 1.362× the February average, z = 2.132** (`anomaly_months.py` section [2]). July 2026 drops to z = 1.344. Unusual *for its season* is a different, and usually better, question than unusual overall.
2. **Where would a real signal come from?** Add `tenure` (days since JoinDate at the as-of date) as a fourth feature in `train_churn.py` and retrain. — *Answer:* test AUC **0.5003**, accuracy 0.5062: still chance. The 94 customers whose JoinDate is after the as-of date (a generator approximation) churn at 73%, too few to move the metric. Candidate features with plausible signal in real data, none of which exist in this synthetic set: web-session activity, return history, promo-code response, email opt-in changes.
3. **One call or 22,726?** On Customer Scores, change Churn Risk's Compute Using to **Table (down)** with Customer ID as the only dimension (same answer, same single call), then deliberately set **Specific Dimensions** with Customer ID *unticked*. — *Answer:* Tableau now partitions by Customer ID and issues one extension request per customer; the sheet takes minutes or times out. Undo it. This is the performance lesson of the slide "One partition in, one list out".

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "The calculation contains errors: SCRIPT_REAL requires an analytics extension" or Test Connection fails | Desktop has no TabPy connection, or the server is not running | Start `tabpy --config=tabpy.conf`; Help → Settings and Performance → Manage Analytics Extension Connection → Test Connection |
| "Unauthorized" / 401 in the TabPy console | Server started with `TABPY_PWD_FILE` but Desktop's sign-in is unticked or wrong | Tick **Sign in with a username and password** and use `analyst` / `Meridian2026!`; or restart without the password file for a quick test |
| "Argument to SCRIPT_REAL must be an aggregate" | A bare field such as `[Recency Days]` passed as `_argN` | Wrap it: `AVG([Recency Days])` or `ATTR(...)` |
| Churn Risk is null for every row | `tabpy.query` could not find `churn_score`, or the response length differs from the partition | Re-run `deploy_churn.py`; confirm with `--query`; check the function returns `len(out) == len(recency)` |
| Customer Scores takes minutes; TabPy console scrolls thousands of requests | Compute Using partitions by Customer ID (one call per customer) | Compute Using → Customer ID (addressing), so the whole table is one partition |
| Risk by Segment shows one bar at 0.5222 for all segments combined | WINDOW_AVG and Churn Risk computed across the whole table | Compute Using → Specific Dimensions → Customer ID only, Segment unticked, on both the outer and nested calculation |
| At-Risk Rank shows gaps (1, 2, 4, 5, 6, 8…) | You used the two-step fallback: the filter on Churn Risk is applied after RANK | Expected; keep ranks ≤ 54, or use the nested `RANK(IF ... THEN AVG([Monetary]) END)` form |
| After publishing, every SCRIPT_ field errors on Tableau Cloud | The site has no analytics extension connection, or your TabPy is on localhost | Site admin: Settings → Extensions → Analytics Extensions, pointing at a TabPy reachable from Tableau Cloud over SSL with the same deployed functions |
| `ModuleNotFoundError: sklearn` / `statsmodels` / `tabpy_client` | Optional libraries not installed | Every script has a numpy fallback or `--dry-run`; checkpoints are computed with the fallbacks |

## Answer key

All calculated fields used in this lab, in order (also in `snippets/calculations.txt`):

```text
// Parameter: As Of Date — Date, current value 2026-10-31, allowable values All

// Recency Days
DATEDIFF('day',
  { FIXED [Customer ID] : MAX(IF [Order Date] <= [As Of Date] THEN [Order Date] END) },
  [As Of Date])

// Frequency
{ FIXED [Customer ID] : COUNTD(IF [Order Date] <= [As Of Date] THEN [Order ID] END) }

// Monetary
{ FIXED [Customer ID] : SUM(IF [Order Date] <= [As Of Date] THEN [Line Total] END) }

// Churn Risk  (Compute Using → Customer ID)
SCRIPT_REAL(
  "return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']",
  AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))

// Mean Risk (window)  (Compute Using → Customer ID)
WINDOW_AVG([Churn Risk])

// Risk Bin  (discrete; Compute Using → Customer ID, nested Churn Risk too)
FLOOR([Churn Risk] * 100) / 100

// At-Risk Rank  (Compute Using → Customer ID; filter At most 50)
RANK(IF [Churn Risk] >= 0.5 THEN AVG([Monetary]) END, 'desc')

// Avg Risk (partition)  (Compute Using → Specific Dimensions → Customer ID only)
WINDOW_AVG([Churn Risk])

// Revenue Z  (Compute Using → Table (across))
SCRIPT_REAL(
  "import numpy as np
x = np.array(_arg1)
return list((x - x.mean()) / x.std())",
  SUM([Line Total]))

// Anomaly (|z| > 2)
ABS([Revenue Z]) > 2

// Anomaly Score (IsolationForest)  (Compute Using → Table (across))
SCRIPT_REAL("return tabpy.query('month_anomaly', _arg1)['response']", SUM([Line Total]))

// Stretch 1: Seasonally Adjusted Z  (Compute Using → Table (across))
SCRIPT_REAL(
  "import numpy as np
x = np.array(_arg1, dtype=float); m = np.array(_arg2)
idx = np.array([x[m == k].mean() for k in m])
s = x / idx
return list((s - s.mean()) / s.std())",
  SUM([Line Total]), ATTR(MONTH([Order Date])))
```

Python commands and their recorded outputs (all run offline with `python3 -I`, pandas 3.0 / numpy 2.5, without scikit-learn, statsmodels or tabpy_client installed, so every fallback path is what produced these numbers):

| Command | Recorded output |
|---|---|
| `train_churn.py --score-as-of 2026-10-31` | 21,829 customers; 11,357 churned (52.03%); train 17,463 / test 4,366; coefficients recency +0.0356, frequency −0.0232, monetary +0.0072, intercept +0.0946; accuracy 0.5050 (baseline 0.5069); AUC 0.4992; engine numpy gradient descent. Scoring 22,726 customers: mean 0.5222, min 0.4851, max 0.5756; 22,608 at or above 0.5; histogram 0.48:2 · 0.49:116 · 0.50:2,309 · 0.51:8,724 · 0.52:7,139 · 0.53:2,653 · 0.54:1,083 · 0.55:420 · 0.56:212 · 0.57:68; segment and tier means as Checkpoint B4; top-50 as Checkpoint B3 |
| `tabpy/deploy_churn.py --dry-run` | Prints `client.deploy('churn_score', churn_score, ..., override=True)`; samples C014616 0.5058, C002355 0.5046, C000002 (no history) 0.5231, C999999 (1,700 days, 1 order) 0.5728, C000001 (near means) 0.5263 |
| `anomaly_months.py` | 58 months; mean $872,641.72; SD $367,015.86; |z|>2: July 2026 only (z 2.165); next Jul 2025 1.955, Jun 2026 1.920, Dec 2025 1.782; lowest Feb 2023 −1.533; seasonally adjusted |z|>2: Feb 2026 only (index 1.362, z 2.132); isolation forest top 5: Jul 2026 0.690, Jul 2025 0.645, Jun 2026 0.643, Feb 2023 0.633, Dec 2025 0.620 |
| `tabpy/deploy_anomaly.py --dry-run` | Same top five as above; engine "numpy isolation forest (fallback)" |
| `forecast_compare.py` | Fallback seasonal naive × 1.1321; backtest MAPE 5.9%, SD of % error 0.075; Nov 2026 $888,327.62 · Dec $1,728,158.30 · Jan 2027 $581,138.97 · Feb $596,938.84 · Mar $892,705.94 · Apr $1,063,682.06; total $5,750,951.72; 64 rows written |
| `prep_churn_score.py` | 22,726 scored as of 2026-10-31; mean 0.5222; Typical 11,108 · Elevated 10,916 · High 702; top C021602 0.5756 |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | 21,829 labelled customers; churn rate 52.03% (11,357); accuracy 0.5050 vs baseline 0.5069; AUC 0.4992 |
| B1 | 22,726 rows; mean risk 0.5222; min 0.4851; max 0.5756; C014616 = 0.5058 |
| B2 | Histogram bars 2 · 116 · 2,309 · 8,724 · 7,139 · 2,653 · 1,083 · 420 · 212 · 68 for bins 0.48…0.57 |
| B3 | Top-50 at-risk by Monetary starts C014616, C022483, C019839, C015400, C023094; 50th C010992 $8,565.30; sum $471,562.65 |
| B4 | Segments 0.5220–0.5229; tiers 0.5220–0.5224; all at the 0.5203 base rate |
| B5 | Model card shows AUC 0.499 and base rate 52.0% |
| C1 | 1 anomaly month: July 2026, z = 2.165; December 2025 z = 1.782 is not flagged |
| C2 | Isolation forest top three: Jul 2026, Jul 2025, Jun 2026 |
| D | Python Nov 2026 $888,327.62, Dec 2026 $1,728,158.30; 6-month total $5,750,951.72; last actual Oct 2026 $786,398.48 |
| E | 22,726 scored; mean 0.5222; Typical 11,108 · Elevated 10,916 · High 702 |
