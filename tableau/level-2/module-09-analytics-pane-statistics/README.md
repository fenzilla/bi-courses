# Module 09: Analytics pane and statistics

**Course:** Tableau · Level 2 · Module 09
**Time:** 65 min lecture + 80–90 min lab
**Start from:** `Meridian-L2-M08.twbx` (Module 8 workbook: the **Meridian Sales** source with the Level 1 field names (spaces), Stores carrying Square Feet, Format and Open Date, the Level 2 facts, the Level 1 calculated fields Discount Amount, Margin % and Average Order Value, and the Module 3 FIXED field Order Value. Module 8's duplicated **Meridian Spatial** source and its spatial sheets are left alone; this module uses Meridian Sales only)
**Deliver:** `Meridian-L2-M09.twbx` with worksheets **Revenue Forecast**, **Discount vs Margin**, **Store Clusters**, **Order Value Box Plot**, **Revenue vs Size**, **Water Sports Months** and **Category Band** (names are required by Module 10), the saved group **Store Cluster** and the parameter **Revenue Target**

## What this module is

Everything in Level 2 so far describes what happened. This module adds Tableau's statistical tools, which make claims: what is typical (reference lines, distributions, box plots), what is related (trend lines), what comes next (forecasts), what belongs together (clusters), why a mark is what it is (Explain Data) and what a store "should" earn (MODEL_QUANTILE and MODEL_PERCENTILE). The lecture covers the Analytics pane inventory and the distribution computations; the five trend models, their options and the Describe Trend Model dialog, with one slide on what a p-value below 0.05 does and does not mean; exponential-smoothing forecasts with automatic model selection, seasonality, prediction intervals and data requirements; k-means clustering, Describe Clusters and saving clusters as a group; Explain Data; the predictive modeling functions and why their table-calculation nature makes Compute Using decisive; and four interpretation traps (correlation, overfitting, small n, extrapolation). The lab has students build each one on Meridian data and read every Describe dialog against values computed independently in Python.

## Learning objectives

By the end of this module you will be able to:

1. **Add** reference lines, bands, distributions (percentiles, quantiles, standard deviation, confidence interval) and box plots from the Analytics pane, **set** their scope, and **explain** that they are computed on the marks at the view's level of detail.
2. **Fit** a trend line with a deliberately chosen model (linear, logarithmic, exponential, polynomial, power), **read** Describe Trend Model (n, R-squared, p-value, coefficients) and **state** correctly what a p-value does and does not establish.
3. **Configure** a forecast (length, Ignore Last, seasonality, prediction interval), **read** Describe Forecast, and **judge** whether the seasonal shape of the forecast is plausible against a naive estimate.
4. **Cluster** marks with k-means on chosen variables, **interpret** Describe Clusters (centers, ANOVA) and **save** the result as a group while stating its limitations.
5. **Write** MODEL_QUANTILE and MODEL_PERCENTILE calculations with aggregated predictors, **set** Compute Using explicitly, and **build** residual and over/under-performer flags from them.
6. **Use** Explain Data on a single mark and **report** its output as descriptive patterns, not causes.

## Prerequisites

- Modules 1–8 of Level 2, with `Meridian-L2-M08.twbx` saved; in particular Module 3 (the FIXED `Order Value` field), Module 5 (table calculations and Compute Using, which the MODEL_ functions inherit) and Module 6 (bullet graphs and box plots as chart types). `lab.md` has a *Rejoining* section if the file is missing.
- Tableau Desktop 2025.x or Tableau Public. Every part of the lab works in Tableau Public; Explain Data requires Desktop or web authoring and the lab provides the expected reading for students who cannot run it.
- Data: `shared-data/data/L1-core/` (already inside the Module 8 workbook).
- Python 3 with pandas and numpy, optional, to run `snippets/stats_check.py` and reproduce every expected value.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slides (41 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-09-analytics-pane-statistics/deck.json` |
| `module-09-analytics-pane-statistics-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-09-analytics-pane-statistics-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–G, checkpoints, troubleshooting, stretch goals, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Certified Data Analyst style |
| `snippets/analytics.txt` | Every calculated field and every Analytics pane setting used in the lab |
| `snippets/stats_check.py` | The Python (pandas + numpy only) that produced every expected value; run from the repo root |

## How it fits the Meridian story

Lena Okafor (Finance Controller) needs a six-month revenue forecast for the FY plan and wants the "discounting is eating margin" argument settled. Marcus Oyelaran (VP Retail Operations) wants his 39 stores in three manageable tiers and a list of stores under-performing for their size. The data answers honestly rather than conveniently: the forecast shows the November–December lift after the last actual month (October 2026, $786,398.48) and can be sanity-checked against "same month last year × 1.12" (December 2025 $1,526,538.22 × 1.12 = $1,709,722.81); the discount-rate versus margin scatter across 35 subcategories has R-squared 0.009 and p = 0.59, so there is no evidence for Lena's story at that level of detail; k-means isolates the three stores opened in 2024–2025 (Burlington, Portland ME, Tampa) and splits the rest by average order value, not by Format as Marcus expected; and store size explains essentially nothing about revenue (R-squared 0.004), so the "under-performers for their size" are simply the young stores. Every exact checkpoint is computed by `snippets/stats_check.py` with the method stated; forecasts and clusters, which Tableau computes with its own algorithms, are checked by shape and membership rather than to the cent, and the lab says so.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Revenue Forecast | Last actual Oct 2026 $786,398.48; seasonality 12, Ignore Last 0; Dec 2026 far above Oct (naive Dec 2025 × 1.12 = $1,709,722.81; Nov = $878,851.20) |
| Discount vs Margin | n = 35; R² ≈ 0.009; p ≈ 0.589; slope ≈ −1.137; intercept ≈ 0.541 |
| Store Clusters | Three-store cluster = Burlington, Portland ME, Tampa (mean revenue $358,058.96, ≈1,473 units); other 36 split by AOV; Format does not separate |
| Order Value Box Plot | Medians: Accessories $229.98, Apparel $308.73, Camping $446.23, Climbing $369.98, Footwear $309.99, Hiking $336.73, Water Sports $1,004.99 |
| Revenue vs Size | OLS slope −1.193 $/sq ft, intercept $749,729.64, R² 0.0043; residuals Portland ME −$501,052, Tampa −$315,999, Burlington −$309,891; only those three flagged |
| Water Sports Months | July 2026 $899,520.62, 984 lines; Kayaks $238,892.85, Dry Bags $188,599.38, PFDs $176,481.40 |
| Category Band | 25th–75th percentile band $4,873,482.15 – $6,524,675.19; $6,000,000 target cleared by Water Sports and Camping only |

## What's next

Module 10 (Performance) opens `Meridian-L2-M09.twbx`, records a performance session on these sheets (the 157,000-mark box plot, the live forecast and clustering are deliberately expensive) and applies eight optimisations with the Workbook Optimizer before and after.
