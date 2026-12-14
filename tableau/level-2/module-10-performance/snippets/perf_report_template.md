# Performance report: <dashboard name>

**To:** Sam Kowalczyk, IT / Data Platform lead
**From:** <your name>, Analytics
**Date:** <yyyy-mm-dd>
**Workbook:** `Meridian-L2-M10.twbx` · **Data:** `sales_all.csv` + `products.csv` + `stores.csv` + `customers.csv` (169,502 order lines)
**Tool versions:** Tableau Desktop <2025.x> · Performance Recorder (Desktop) · Workbook Optimizer

## 1. The complaint (2–3 sentences)

Who reported it, which dashboard, what action was slow (open / filter change / tab switch), how slow in seconds.

## 2. How I measured (2–3 sentences)

Performance recording: Help → Settings and Performance → Start/Stop Performance Recording, same actions each time (open dashboard → change Region → change Category → open detail sheet), second run of each recording used (first run discarded as cold cache). Summaries saved as `perf-before.twbx` and `perf-after.twbx`. Tableau Public users: stopwatch, three timed runs, median reported.

## 3. Where the time went (before)

| Rank | Event type | Sheet / object | Seconds | What it was doing |
|---|---|---|---|---|
| 1 | Executing Query | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

Total elapsed (dashboard open + 2 filter changes): **___ s**. Number of Executing Query events on open: **___**.

## 4. What I changed and what it saved

| # | Change | Stage it targets | Before (s) | After (s) | Saved (s) | Kept? |
|---|---|---|---|---|---|---|
| 1 | Scatter of 169,502 order lines → Order Value band × Category (159 marks) | Layout / Render | | | | |
| 2 | Removed Order Line ID × Category crosstab (169,502 rows) | Query / Layout | | | | |
| 3 | Hide All Unused Fields + extract (Physical Tables) | Connect / Query | | | | |
| 4 | "Ops" copy with extract filter Order Date ≥ 2024-01-01 (109,645 lines) | Query | | | | |
| 5 | String LOD `{FIXED [Customer ID] : MAX(UPPER([Email]))}` → `Email Upper` on Customers | Query | | | | |
| 6 | Customer ID / Product Name quick filters → Region context filter + action filters | Query | | | | |
| 7 | Dashboard size Automatic → Fixed 1400 × 900 | Layout / cache | | | | |
| 8 | Extract → Compute Calculations Now | Query | | | | |
| 9 | Aggregate extract Store × Month (2,214 rows) for summary sheets | Query | | | | |

Total elapsed after: **___ s** (**___ %** faster). Executing Query events on open after: **___**.

## 5. Workbook Optimizer

| Rule | Before | After |
|---|---|---|
| Dashboard size not fixed | Take action | Passed |
| Filter uses "Only relevant values" | | |
| Unused fields | | |
| Non-materialized calculations | | |
| Number of views in dashboard | | |
| Number of filters | | |
| Live data connections | | |
| Number of LOD calculations | | |
| <other rules reported> | | |

## 6. Recommendations for publishing (3–5 bullets)

- Which data source to publish (detail extract vs Store × Month aggregate) and its refresh schedule (incremental on Order Date nightly, full weekly).
- Default filter state to maximise cache hits on Tableau Cloud.
- What was deliberately not changed and why (e.g. kept COUNTD(Order ID) for the orders KPI).
- Open risks (e.g. row-level security in Module 11 will reduce cache hits).
