"""
train_churn.py — train the Meridian churn-risk model on RFM features.

What it does
------------
1. Reads sales_all.csv and customers.csv.
2. Builds one row per customer who ordered on or before the AS-OF date
   (default 2026-04-30):
       recency    days from the customer's last order to the as-of date
       frequency  distinct orders up to the as-of date
       monetary   SUM(LineTotal) up to the as-of date
3. Labels churned = 1 when the customer placed NO order in the six months
   after the as-of date (May-Oct 2026 for the default), else 0.
4. Splits 80/20 (seed 42), standardises the three features, fits a
   logistic regression and reports accuracy and AUC on the 20% hold-out.
   scikit-learn is used when installed; otherwise the same model is fitted
   with plain numpy gradient descent (the two agree to ~3 decimals).
5. Saves the model as  churn_model.json  (feature means, standard
   deviations, coefficients, intercept) and, when scikit-learn is present,
   also  churn_model.pkl . deploy_churn.py and prep_churn_score.py read
   the JSON, so the lab never depends on scikit-learn.
6. With --score-as-of DATE it re-builds the features at that date, scores
   every customer and prints the expected dashboard numbers: average risk
   by Segment and Loyalty Tier, the risk histogram, and the top at-risk
   high-value customers. These are the lab's Part B checkpoints.

Run from the repo root:
    python3 -I tableau/level-3/module-08-statistics-advanced-analytics/snippets/train_churn.py
    python3 -I .../train_churn.py --score-as-of 2026-10-31

Requires pandas and numpy only.
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "shared-data", "data", "L1-core")
FEATURES = ["recency", "frequency", "monetary"]


def rfm_features(sales: pd.DataFrame, as_of: pd.Timestamp) -> pd.DataFrame:
    """One row per customer with an order on or before as_of."""
    past = sales[sales["OrderDate"] <= as_of]
    g = past.groupby("CustomerID").agg(
        last_order=("OrderDate", "max"),
        frequency=("OrderID", "nunique"),
        monetary=("LineTotal", "sum"),
    ).reset_index()
    g["recency"] = (as_of - g["last_order"]).dt.days.astype(int)
    g["monetary"] = g["monetary"].round(2)
    return g[["CustomerID", "recency", "frequency", "monetary"]]


def label_churn(sales: pd.DataFrame, feats: pd.DataFrame, as_of: pd.Timestamp,
                horizon_months: int = 6) -> pd.Series:
    end = as_of + pd.offsets.MonthEnd(horizon_months)      # 2026-04-30 -> 2026-10-31
    future = sales[(sales["OrderDate"] > as_of) & (sales["OrderDate"] <= end)]
    active = set(future["CustomerID"])
    return (~feats["CustomerID"].isin(active)).astype(int)


# --------------------------------------------------------------------------
# Logistic regression: scikit-learn when available, numpy otherwise
# --------------------------------------------------------------------------
def fit_numpy(X: np.ndarray, y: np.ndarray, epochs: int = 4000, lr: float = 0.1):
    """Plain batch gradient descent on the log-loss. X is standardised."""
    n, k = X.shape
    w = np.zeros(k)
    b = 0.0
    for _ in range(epochs):
        z = X @ w + b
        p = 1.0 / (1.0 + np.exp(-z))
        grad_w = X.T @ (p - y) / n
        grad_b = float(np.mean(p - y))
        w -= lr * grad_w
        b -= lr * grad_b
    return w, b


def fit(X, y):
    try:
        from sklearn.linear_model import LogisticRegression  # type: ignore
        m = LogisticRegression(C=1e6, max_iter=2000)   # ~unpenalised
        m.fit(X, y)
        return m.coef_[0], float(m.intercept_[0]), m
    except ImportError:
        w, b = fit_numpy(X, y)
        return w, b, None


def predict_proba(X, w, b):
    return 1.0 / (1.0 + np.exp(-(X @ w + b)))


def auc_score(y, p):
    """Rank-based AUC (Mann-Whitney), no scikit-learn needed."""
    s = pd.Series(p).rank(method="average").to_numpy()   # average ranks for ties
    n1 = y.sum()
    n0 = len(y) - n1
    return (s[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--as-of", default="2026-04-30")
    ap.add_argument("--score-as-of", default=None,
                    help="also score every customer at this date and print dashboard checkpoints")
    ap.add_argument("--out", default=HERE)
    args = ap.parse_args()
    as_of = pd.Timestamp(args.as_of)

    sales = pd.read_csv(os.path.join(DATA, "sales_all.csv"),
                        usecols=["OrderID", "OrderDate", "CustomerID", "LineTotal"],
                        parse_dates=["OrderDate"])
    customers = pd.read_csv(os.path.join(DATA, "customers.csv"),
                            usecols=["CustomerID", "Segment", "LoyaltyTier"])

    feats = rfm_features(sales, as_of)
    feats["churned"] = label_churn(sales, feats, as_of)
    n = len(feats)
    print(f"as-of {as_of.date()}: {n:,} customers with orders; "
          f"churned (no order {(as_of + pd.Timedelta(days=1)).date()} .. "
          f"{(as_of + pd.offsets.MonthEnd(6)).date()}) = {feats.churned.sum():,} "
          f"({feats.churned.mean():.2%})")
    print("feature means:", {f: round(float(feats[f].mean()), 2) for f in FEATURES})

    # 80/20 split with a fixed seed
    rng = np.random.default_rng(42)
    idx = rng.permutation(n)
    cut = int(0.8 * n)
    tr, te = idx[:cut], idx[cut:]
    X = feats[FEATURES].to_numpy(dtype=float)
    y = feats["churned"].to_numpy(dtype=float)
    mu = X[tr].mean(axis=0)
    sd = X[tr].std(axis=0)
    Xs = (X - mu) / sd

    w, b, sk_model = fit(Xs[tr], y[tr])
    p_te = predict_proba(Xs[te], w, b)
    acc = float(((p_te >= 0.5) == (y[te] == 1)).mean())
    auc = float(auc_score(y[te], p_te))
    base = float(max(y[te].mean(), 1 - y[te].mean()))
    print(f"\ntrain rows {len(tr):,}  test rows {len(te):,}")
    print(f"coefficients (standardised): "
          + ", ".join(f"{f}={c:+.4f}" for f, c in zip(FEATURES, w))
          + f", intercept={b:+.4f}")
    print(f"test accuracy = {acc:.4f}   (always-predict-majority baseline = {base:.4f})")
    print(f"test AUC      = {auc:.4f}")
    print("engine:", "scikit-learn" if sk_model is not None else "numpy gradient descent")

    model = {
        "features": FEATURES,
        "mean": [float(v) for v in mu],
        "std": [float(v) for v in sd],
        "coef": [float(v) for v in w],
        "intercept": float(b),
        "trained_as_of": str(as_of.date()),
        "label": "no order in the 6 months after as-of",
        "test_accuracy": round(acc, 4),
        "test_auc": round(auc, 4),
    }
    out_json = os.path.join(args.out, "churn_model.json")
    with open(out_json, "w") as fh:
        json.dump(model, fh, indent=2)
    print(f"saved {out_json}")
    if sk_model is not None:
        import pickle
        with open(os.path.join(args.out, "churn_model.pkl"), "wb") as fh:
            pickle.dump({"scaler_mean": mu, "scaler_std": sd, "model": sk_model}, fh)
        print("saved churn_model.pkl")

    if args.score_as_of:
        score_at = pd.Timestamp(args.score_as_of)
        cur = rfm_features(sales, score_at).merge(customers, on="CustomerID", how="left")
        Xc = (cur[FEATURES].to_numpy(dtype=float) - mu) / sd
        cur["risk"] = predict_proba(Xc, w, b)
        print(f"\n=== scoring every customer as of {score_at.date()} ({len(cur):,} customers) ===")
        print(f"mean risk = {cur.risk.mean():.4f}; min {cur.risk.min():.4f}; max {cur.risk.max():.4f}; "
              f"customers with risk >= 0.5 = {(cur.risk >= 0.5).sum():,}")
        bins = np.round(np.arange(0.40, 0.651, 0.01), 2)
        hist, _ = np.histogram(cur["risk"], bins=bins)
        print("risk histogram (bins of 0.01, lower edge: count):",
              {f"{bins[i]:.2f}": int(h) for i, h in enumerate(hist) if h})
        print("\naverage risk by Segment:")
        print(cur.groupby("Segment")["risk"].agg(["mean", "count"]).round(4).to_string())
        print("\naverage risk by Loyalty Tier:")
        print(cur.groupby("LoyaltyTier", dropna=False)["risk"].agg(["mean", "count"]).round(4).to_string())
        top = cur[cur.risk >= 0.5].sort_values("monetary", ascending=False).head(50)
        print(f"\ntop 50 at-risk (risk >= 0.5) by Monetary, first 10:")
        print(top[["CustomerID", "recency", "frequency", "monetary", "risk", "Segment", "LoyaltyTier"]]
              .head(10).round(4).to_string(index=False))
        print(f"50th: {top.iloc[-1]['CustomerID']} monetary {top.iloc[-1]['monetary']:,.2f}")
        print(f"sum Monetary of the top 50 = {top.monetary.sum():,.2f}; "
              f"mean risk of the top 50 = {top.risk.mean():.4f}")
        print("top 50 IDs:", " ".join(top.CustomerID))
        cur.round(4).to_csv(os.path.join(args.out, f"churn_scores_{score_at.date()}.csv"), index=False)
        print(f"wrote churn_scores_{score_at.date()}.csv")


if __name__ == "__main__":
    main()
