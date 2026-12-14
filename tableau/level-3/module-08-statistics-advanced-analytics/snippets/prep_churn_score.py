"""
prep_churn_score.py — Tableau Prep script step (TabPy) that batch-scores
customers with the Module 8 churn model. Lab Part E.

Same pattern as Module 2's rfm_score.py: Prep sends the step's rows as ONE
pandas DataFrame, calls churn_batch(df), and first calls get_output_schema()
to learn the output columns.

Expected input columns (from an Aggregate step grouped by CustomerID):
    CustomerID     string
    LastOrderDate  date      MAX(OrderDate)
    Orders         integer   COUNT DISTINCT(OrderID)
    Revenue        decimal   SUM(LineTotal)
Recency is measured from the latest LastOrderDate in the batch (2026-10-31
for sales_all.csv), the same as rfm_score.py.

The weights are read from churn_model.json in the same folder; when this
file is deployed to a TabPy server that has no access to the folder, paste
the JSON into MODEL_INLINE below.

Standalone check (the lab's Checkpoint E):
    python3 -I .../snippets/prep_churn_score.py
aggregates sales_all.csv like the Prep step, scores it and prints the
counts per Risk Band plus the mean risk, which must match train_churn.py's
--score-as-of 2026-10-31 output.
"""
import json
import math
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_INLINE = None   # paste the churn_model.json dict here for a server without file access


def _load_model():
    if MODEL_INLINE:
        return MODEL_INLINE
    with open(os.path.join(HERE, "churn_model.json")) as fh:
        return json.load(fh)


def _risk_band(p: float) -> str:
    if p >= 0.55:
        return "High"
    if p >= 0.52:
        return "Elevated"
    return "Typical"


def churn_batch(df: pd.DataFrame) -> pd.DataFrame:
    """Called by Tableau Prep with the step's rows as a DataFrame."""
    model = _load_model()
    mean, std, coef, b = model["mean"], model["std"], model["coef"], model["intercept"]
    out = pd.DataFrame({"CustomerID": df["CustomerID"].astype(str)})
    last = pd.to_datetime(df["LastOrderDate"])
    as_of = last.max()
    out["Recency"] = (as_of - last).dt.days.astype(int)
    out["Frequency"] = df["Orders"].astype(int)
    out["Monetary"] = df["Revenue"].astype(float).round(2)
    z = b
    for col, mu, sd, w in zip(["Recency", "Frequency", "Monetary"], mean, std, coef):
        z = z + w * (out[col] - mu) / sd
    out["Churn Risk"] = (1.0 / (1.0 + (-z).apply(math.exp))).round(4)
    out["Risk Band"] = out["Churn Risk"].apply(_risk_band)
    out["Model Version"] = f"logreg-rfm-{model['trained_as_of']}"
    out["Scored As Of"] = as_of.strftime("%Y-%m-%d")
    return out


def get_output_schema():
    """Prep calls this first; churn_batch must return exactly these columns."""
    return pd.DataFrame({
        "CustomerID": prep_string(),
        "Recency": prep_int(),
        "Frequency": prep_int(),
        "Monetary": prep_decimal(),
        "Churn Risk": prep_decimal(),
        "Risk Band": prep_string(),
        "Model Version": prep_string(),
        "Scored As Of": prep_string(),
    })


if "prep_string" not in globals():          # stand-ins outside Prep's TabPy
    def prep_string():  return pd.Series(dtype="object")
    def prep_int():     return pd.Series(dtype="int64")
    def prep_decimal(): return pd.Series(dtype="float64")
    def prep_bool():    return pd.Series(dtype="bool")


def aggregate_like_prep(sales_csv: str) -> pd.DataFrame:
    s = pd.read_csv(sales_csv, usecols=["OrderID", "OrderDate", "CustomerID", "LineTotal"],
                    parse_dates=["OrderDate"])
    return s.groupby("CustomerID").agg(
        LastOrderDate=("OrderDate", "max"),
        Orders=("OrderID", "nunique"),
        Revenue=("LineTotal", "sum"),
    ).reset_index()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        HERE, "..", "..", "..", "..", "shared-data", "data", "L1-core", "sales_all.csv")
    scored = churn_batch(aggregate_like_prep(path))
    assert list(get_output_schema().columns) == list(scored.columns), "schema mismatch"
    print(f"customers scored: {len(scored):,}  as of {scored['Scored As Of'].iloc[0]}  "
          f"model {scored['Model Version'].iloc[0]}")
    print(f"mean Churn Risk = {scored['Churn Risk'].mean():.4f}")
    print("Risk Band counts:", scored["Risk Band"].value_counts().to_dict())
    print(scored.sort_values("Churn Risk", ascending=False).head(3).to_string(index=False))
