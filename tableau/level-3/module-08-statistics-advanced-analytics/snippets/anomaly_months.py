"""
anomaly_months.py — the reference computation for Lab Part C.

Reproduces, in plain numpy, what the two Tableau calculations send to TabPy
and what TabPy sends back:

  1. Inline z-score (SCRIPT_REAL on the Monthly Revenue sheet):
         import numpy as np
         x = np.array(_arg1)
         return list((x - x.mean()) / x.std())
     _arg1 is the list of 58 monthly SUM(LineTotal) values (Jan 2022 - Oct
     2026), because the table calc is computed along Table (across) and the
     whole table is one partition. Months with |z| > 2 are flagged.

  2. Seasonally adjusted variant: the same z-score on revenue divided by the
     average for that calendar month across all years (removes the summer
     and December peaks and looks for months that are odd FOR THEIR SEASON).

  3. IsolationForest (the deployed function  month_anomaly ): scikit-learn's
     IsolationForest when installed, otherwise a small numpy isolation forest
     with the same idea (random splits; points that isolate in few splits are
     outliers). Returns an anomaly score per month; the top-scoring months
     match the |z| > 2 months on this series.

Run from the repo root:  python3 -I .../snippets/anomaly_months.py
Writes monthly_revenue.csv next to this file (58 rows) for students who want
to check the Tableau sheet row by row.
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SALES = os.path.join(HERE, "..", "..", "..", "..", "shared-data", "data", "L1-core", "sales_all.csv")


def monthly_revenue() -> pd.DataFrame:
    s = pd.read_csv(SALES, usecols=["OrderDate", "LineTotal"], parse_dates=["OrderDate"])
    m = s.groupby(s["OrderDate"].dt.to_period("M"))["LineTotal"].sum().round(2)
    return m.rename_axis("Month").reset_index(name="Revenue")


def zscore(values):
    x = np.array(values, dtype=float)
    return list((x - x.mean()) / x.std())          # population SD, as numpy's default


# --------------------------------------------------------------------------
# Isolation forest: scikit-learn if present, else a compact numpy version
# --------------------------------------------------------------------------
def _c(n):
    """Average path length of an unsuccessful BST search (Liu et al. 2008)."""
    if n <= 1:
        return 0.0
    h = np.log(n - 1) + 0.5772156649
    return 2.0 * h - 2.0 * (n - 1) / n


def _path_length(x, sample, rng, depth=0, max_depth=8):
    if len(sample) <= 1 or depth >= max_depth:
        return depth + _c(len(sample))
    lo, hi = sample.min(), sample.max()
    if lo == hi:
        return depth + _c(len(sample))
    split = rng.uniform(lo, hi)
    side = sample[sample < split] if x < split else sample[sample >= split]
    return _path_length(x, side, rng, depth + 1, max_depth)


def isolation_scores(values, n_trees=200, sample_size=32, seed=42):
    """Anomaly score in [0, 1]; higher = more anomalous (sklearn's -score_samples
    is on a different scale but ranks the same points first)."""
    x = np.array(values, dtype=float)
    try:
        from sklearn.ensemble import IsolationForest  # type: ignore
        f = IsolationForest(n_estimators=n_trees, contamination="auto", random_state=seed)
        f.fit(x.reshape(-1, 1))
        return list(-f.score_samples(x.reshape(-1, 1))), "scikit-learn IsolationForest"
    except ImportError:
        pass
    rng = np.random.default_rng(seed)
    n = len(x)
    depths = np.zeros(n)
    for _ in range(n_trees):
        sample = rng.choice(x, size=min(sample_size, n), replace=False)
        for i, v in enumerate(x):
            depths[i] += _path_length(v, sample, rng)
    depths /= n_trees
    score = 2.0 ** (-depths / _c(min(sample_size, n)))
    return list(score), "numpy isolation forest (fallback)"


if __name__ == "__main__":
    df = monthly_revenue()
    df["Month"] = df["Month"].astype(str)
    df["z"] = zscore(df["Revenue"])
    cal = df["Month"].str[-2:]
    df["SeasonIndex"] = df["Revenue"] / df.groupby(cal)["Revenue"].transform("mean")
    df["z_season"] = zscore(df["SeasonIndex"])
    scores, engine = isolation_scores(df["Revenue"])
    df["iso_score"] = scores
    df.to_csv(os.path.join(HERE, "monthly_revenue.csv"), index=False)

    print(f"months = {len(df)}  (first {df.Month.iloc[0]}, last {df.Month.iloc[-1]})")
    print(f"mean monthly revenue = {df.Revenue.mean():,.2f}; population SD = {df.Revenue.std(ddof=0):,.2f}")
    flagged = df[df.z.abs() > 2]
    print(f"\n[1] inline z-score: {len(flagged)} months with |z| > 2")
    print(flagged[["Month", "Revenue", "z"]].round(3).to_string(index=False))
    print("\n    next three largest |z| (not flagged):")
    rest = df.loc[df.z.abs() <= 2].copy()
    rest["absz"] = rest.z.abs()
    print(rest.sort_values("absz", ascending=False).head(3)[["Month", "Revenue", "z"]]
          .round(3).to_string(index=False))
    print(f"    lowest z: {df.loc[df.z.idxmin(), 'Month']} z = {df.z.min():.3f}")

    flagged_s = df[df.z_season.abs() > 2]
    print(f"\n[2] seasonally adjusted z-score: {len(flagged_s)} months with |z| > 2")
    print(flagged_s[["Month", "Revenue", "SeasonIndex", "z_season"]].round(3).to_string(index=False))

    print(f"\n[3] {engine}: top 5 months by anomaly score")
    print(df.sort_values("iso_score", ascending=False).head(5)[["Month", "Revenue", "z", "iso_score"]]
          .round(3).to_string(index=False))
    thr = np.quantile(df.iso_score, 0.95)
    print(f"    months above the 95th-percentile score ({thr:.3f}): "
          + ", ".join(df[df.iso_score > thr].Month))
