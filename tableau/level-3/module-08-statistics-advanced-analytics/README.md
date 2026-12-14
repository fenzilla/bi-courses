# Module 08: Statistics and advanced analytics with TabPy

**Course:** Tableau · Level 3 · Module 08
**Time:** 65 min lecture + 90 min lab
**Start from:** `Meridian-L3-M06.twbx` (Module 7 produced the `governance/` pack, not a workbook); `lab.md` has a *Rejoining* section
**Deliver:** `Meridian-L3-M08.twbx` with the **Churn Risk** and **Forecast Comparison** dashboards and the worksheets **Customer Scores**, **Risk Histogram**, **Top 50 At Risk**, **Risk by Segment**, **Risk by Tier**, **Monthly Revenue Z**, **Forecast Overlay**, **Tableau Forecast**; plus `snippets/churn_model.json`, `snippets/forecast_compare.csv` and the TabPy deploy scripts

## What this module is

Level 2 Module 9 gave you Tableau's built-in statistics and stopped at a wall: no custom model, no library, no training history. This module goes through the wall with analytics extensions, chiefly TabPy, Tableau's open-source Python server. The lecture surveys the extension landscape (TabPy, Rserve, Einstein Discovery, the open Analytics Extensions API), installs and secures TabPy (authentication, HTTPS, `TABPY_EVALUATE_ENABLE`, the Desktop and Cloud connection dialogs), then spends its core on the four `SCRIPT_` functions as table calculations: the `_arg1` convention, why addressing and partitioning decide what Python receives, and why one call with lists of 22,726 beats 22,726 calls of one. It compares deployed functions with inline scripts, lists the use cases that earn an extension, weighs live scoring in a viz against batch scoring in Prep and precomputed columns on latency, cost and governance, recaps the MODEL_ functions and their limits, and ends with the interpretation checks (base rate, calibration, drift, explainability, uncertainty) and the privacy consequences of data leaving the Tableau boundary.

The lab trains a logistic-regression churn model on RFM features in Python, deploys it to TabPy, scores every customer live in a dashboard with `SCRIPT_REAL` computed by Customer ID, flags anomalous revenue months with an inline z-score and a deployed isolation forest, overlays a Python seasonal forecast on Tableau's built-in forecast, and batch-scores the same model in a Prep script step.

## Learning objectives

By the end of this module you will be able to:

1. **Install** TabPy with authentication enabled, **connect** Tableau Desktop to it (Help → Settings and Performance → Manage Analytics Extension Connection) and **explain** what a Tableau Cloud site needs instead.
2. **Write** `SCRIPT_REAL`, `SCRIPT_INT`, `SCRIPT_STR` and `SCRIPT_BOOL` calculations with aggregated `_argN` inputs and **set** Compute Using deliberately, predicting how many calls Tableau makes and what list each receives.
3. **Deploy** a Python function with `tabpy_client.deploy`, **call** it with `tabpy.query`, and **justify** deployed functions over inline scripts for production.
4. **Choose** between live scoring in a view, batch scoring in a Prep script step (with `get_output_schema`) and precomputed columns, using latency, cost, freshness and governance criteria.
5. **Evaluate** a model's output against its base rate and AUC, **state** its calibration, drift and explainability limits, and **refuse** to present a score without its uncertainty.
6. **Identify** what data leaves Tableau in each pattern and **apply** the minimum controls (TLS, authentication, minimal fields, evaluate disabled, documentation).

## Prerequisites

- Level 2 Module 5 (table calculations and Compute Using), Level 2 Module 9 (Analytics pane, forecasts, MODEL_ functions), Level 3 Module 2 (Prep script step pattern, `rfm_score.py`), Level 3 Module 7 (governance pack).
- Tableau Desktop 2025.x (Creator). Prep Builder for Part E (optional).
- Python 3.9+ with `pandas` and `numpy`. `scikit-learn`, `statsmodels` and `tabpy-client` are optional: every script falls back to numpy or to a `--dry-run` that prints the deployment call and scores samples locally.
- TabPy (`pip install tabpy`) for the Tableau parts of the lab. Students without it complete Parts A, D and E and read the expected views for B and C.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 35 slides (39 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-3/module-08-statistics-advanced-analytics/deck.json` |
| `module-08-statistics-advanced-analytics-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | The lab: Parts A–E, checkpoints, troubleshooting, stretch goals, answer key with recorded script outputs |
| `quiz.md` | 12-question knowledge check with answer key; 3 questions in Certified Data Analyst style |
| `snippets/calculations.txt` | Every calculated field and Compute Using setting used in the lab |
| `snippets/train_churn.py` | Builds RFM features as of 2026-04-30, labels churn (no order May–Oct 2026), fits logistic regression (scikit-learn or numpy), reports accuracy/AUC, writes `churn_model.json`; `--score-as-of 2026-10-31` prints the dashboard checkpoints |
| `snippets/churn_model.json` | The trained weights (means, standard deviations, coefficients, intercept) that both the deployed function and the Prep step load |
| `snippets/anomaly_months.py` | Reference computation for Part C: inline z-score, seasonally adjusted z-score, isolation forest; writes `monthly_revenue.csv` |
| `snippets/monthly_revenue.csv` | 58 monthly totals with z, seasonal index and isolation score |
| `snippets/forecast_compare.py` | Holt-Winters (statsmodels) or seasonal-naive × growth forecast, 6 months; writes `forecast_compare.csv` |
| `snippets/forecast_compare.csv` | 58 actual rows + 6 forecast rows with Lower/Upper, for the overlay sheet |
| `snippets/prep_churn_score.py` | Prep script step (`churn_batch`, `get_output_schema`) for batch scoring; runs standalone for Checkpoint E |
| `snippets/tabpy/deploy_churn.py` | Deploys `churn_score(recency, frequency, monetary)`; `--dry-run` prints the call and scores 5 samples; `--query` verifies the endpoint |
| `snippets/tabpy/deploy_anomaly.py` | Deploys `month_anomaly(values)` (isolation forest); `--dry-run` scores the 58 months locally |
| `snippets/tabpy/tabpy.conf` | TabPy configuration with authentication on and the HTTPS and `TABPY_EVALUATE_ENABLE=false` production lines shown |

`train_churn.py` also writes `churn_scores_2026-10-31.csv` (one row per customer) when run with `--score-as-of`; it is a regenerable output and is not kept in the repository.

## How it fits the Meridian story

Priya Natarajan (Head of E-commerce) wants a churn-risk score on every customer, the fifty high-value customers most likely to leave, and a list of months whose revenue was genuinely unusual. The pipeline works end to end: RFM features anchored to an **As Of Date** parameter through FIXED LODs, one `SCRIPT_REAL` call carrying 22,726 customers to the deployed `churn_score` function, a histogram, a top-50 table and risk by Segment and Loyalty Tier. The model, however, is honest: trained as of 2026-04-30 on 21,829 customers with a 52.03% churn rate, it reaches a hold-out **AUC of 0.499** and 50.5% accuracy against a 50.7% always-predict-churn baseline, because the synthetic generator assigns orders to customers at random. Every score lies between 0.49 and 0.58, every segment averages 0.522, and the "top-50 at-risk" list is the top-50 by spend with a coin flip attached. The lab requires a model card on the dashboard stating the AUC and base rate, and the deck's fourth section is built on this result. The anomaly work is cleaner: on 58 monthly totals only **July 2026** (z = 2.165) passes |z| > 2, the seasonally adjusted variant flags **February 2026** instead, and the isolation forest ranks July 2026, July 2025 and June 2026 first. The forecast overlay compares a Python seasonal forecast (December 2026 ≈ $1.73M) with Tableau's exponential smoothing from Level 2 Module 9. Sam Kowalczyk's concerns, where TabPy runs, who reads its logs and whether `TABPY_EVALUATE_ENABLE` is off, close the module.

## Checkpoints at a glance

| Part | Verify |
|---|---|
| A | 21,829 labelled customers; 11,357 churned (52.03%); accuracy 0.5050 vs baseline 0.5069; AUC 0.4992; dry-run sample C014616 → 0.5058 |
| B | 22,726 rows, mean risk 0.5222 (0.4851–0.5756); histogram peak 8,724 customers in the 0.51 bin; top-50 starts C014616, C022483, C019839; segments 0.5220–0.5229; model card shows AUC and base rate |
| C | One |z| > 2 month: July 2026 (z 2.165); isolation forest top three Jul 2026, Jul 2025, Jun 2026 |
| D | Python Nov 2026 $888,327.62, Dec 2026 $1,728,158.30, 6-month total $5,750,951.72; last actual Oct 2026 $786,398.48 |
| E | 22,726 scored; mean 0.5222; Typical 11,108 · Elevated 10,916 · High 702 |

## What's next

Module 9 (Tableau and Power BI: an honest comparison) opens `Meridian-L3-M08.twbx` and uses the churn view as the example of how each platform reaches Python (TabPy versus Power BI's Python visuals and Fabric notebooks).
