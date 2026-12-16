"""
rfm_score.py — Tableau Prep script step (TabPy) that scores customers on
Recency, Frequency and Monetary value and assigns an RFM Segment label.

How Prep uses this file
-----------------------
1. In the script step choose Connection type: Tableau Python (TabPy) Server,
   browse to this file, and type the function name  rfm_score .
2. Prep sends the step's rows to TabPy as ONE pandas DataFrame and calls
   rfm_score(df). The columns are whatever the previous step outputs.
   This script expects the aggregate step "Customer RFM Input" to supply:
       CustomerID     (string)
       LastOrderDate  (date)     MAX(OrderDate)
       Orders         (integer)  COUNT DISTINCT(OrderID)
       Revenue        (decimal)  SUM(LineTotal)
3. Prep calls get_output_schema() FIRST to learn the shape of the result.
   The returned DataFrame must have exactly these columns and types, or
   Prep reports a schema error. Every output column must be declared.

Standalone use (the "state method" for the lab's checkpoints)
------------------------------------------------------------
    python3 -I rfm_score.py path/to/sales_all.csv
aggregates the sales file the same way the Prep aggregate step does, runs
rfm_score() and prints the segment counts that Checkpoint C expects.
Requires only pandas.
"""
import sys
import pandas as pd

SEGMENT_ORDER = [
    "Champions", "Loyal", "Big Spenders", "Recent",
    "Needs Attention", "At Risk", "Lost",
]


def _quintile(series: pd.Series, ids: pd.Series, ascending: bool) -> pd.Series:
    """Deterministic 1–5 score. Rows are ranked by value, ties broken by
    CustomerID, then split into five equal bands. ascending=True gives the
    LOWEST values score 1 (use for Frequency and Monetary); ascending=False
    gives the LOWEST values score 5 (use for Recency, where fewer days is
    better)."""
    order = pd.DataFrame({"v": series.values, "id": ids.values})
    order = order.sort_values(["v", "id"], ascending=[ascending, True])
    rank = pd.Series(range(1, len(order) + 1), index=order.index)
    n = len(order)
    score = ((rank * 5 + n - 1) // n).clip(1, 5)        # ceil(rank*5/n)
    return score.reindex(series.index).astype(int)


def _segment(r: int, f: int, m: int) -> str:
    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    if f >= 4:
        return "Loyal"
    if m >= 4:
        return "Big Spenders"
    if r >= 4:
        return "Recent"
    if r <= 2 and (f >= 3 or m >= 3):
        return "At Risk"
    if r <= 2:
        return "Lost"
    return "Needs Attention"


def rfm_score(df: pd.DataFrame) -> pd.DataFrame:
    """Called by Tableau Prep with the step's rows as a DataFrame."""
    out = pd.DataFrame({"CustomerID": df["CustomerID"].astype(str)})
    last = pd.to_datetime(df["LastOrderDate"])
    as_of = last.max()                              # 2026-10-31 for sales_all
    out["Recency"] = (as_of - last).dt.days.astype(int)
    out["Frequency"] = df["Orders"].astype(int)
    out["Monetary"] = df["Revenue"].astype(float).round(2)
    out["R"] = _quintile(out["Recency"], out["CustomerID"], ascending=False)
    out["F"] = _quintile(out["Frequency"], out["CustomerID"], ascending=True)
    out["M"] = _quintile(out["Monetary"], out["CustomerID"], ascending=True)
    out["RFM Score"] = (out["R"].astype(str) + out["F"].astype(str)
                        + out["M"].astype(str))
    out["RFM Segment"] = [
        _segment(r, f, m) for r, f, m in zip(out["R"], out["F"], out["M"])
    ]
    out["Scored As Of"] = as_of.strftime("%Y-%m-%d")
    return out


def get_output_schema():
    """Prep calls this before running the flow. The column names and types
    here are a contract: rfm_score() must return exactly these columns."""
    return pd.DataFrame({
        "CustomerID": prep_string(),
        "Recency": prep_int(),
        "Frequency": prep_int(),
        "Monetary": prep_decimal(),
        "R": prep_int(),
        "F": prep_int(),
        "M": prep_int(),
        "RFM Score": prep_string(),
        "RFM Segment": prep_string(),
        "Scored As Of": prep_string(),
    })


# ---------------------------------------------------------------------------
# prep_* helpers exist inside Prep's TabPy environment. When this file runs
# standalone they are missing, so define stand-ins that return typed empties.
# ---------------------------------------------------------------------------
if "prep_string" not in globals():
    def prep_string():  return pd.Series(dtype="object")
    def prep_int():     return pd.Series(dtype="int64")
    def prep_decimal(): return pd.Series(dtype="float64")
    def prep_bool():    return pd.Series(dtype="bool")


def aggregate_like_prep(sales_csv: str) -> pd.DataFrame:
    """Reproduce the Prep aggregate step 'Customer RFM Input'."""
    s = pd.read_csv(sales_csv, usecols=["OrderID", "OrderDate", "CustomerID",
                                        "LineTotal"], parse_dates=["OrderDate"])
    g = s.groupby("CustomerID").agg(
        LastOrderDate=("OrderDate", "max"),
        Orders=("OrderID", "nunique"),
        Revenue=("LineTotal", "sum"),
    ).reset_index()
    return g


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else \
        "shared-data/data/L1-core/sales_all.csv"
    agg = aggregate_like_prep(path)
    scored = rfm_score(agg)
    schema = get_output_schema()
    assert list(schema.columns) == list(scored.columns), "schema mismatch"
    print(f"customers scored: {len(scored):,}  as of {scored['Scored As Of'].iloc[0]}")
    print(f"sum Monetary: {scored['Monetary'].sum():,.2f}")
    for col in ["R", "F", "M"]:
        print(col, scored[col].value_counts().sort_index().to_dict())
    counts = scored["RFM Segment"].value_counts()
    print("\nRFM Segment counts:")
    for seg in SEGMENT_ORDER:
        print(f"  {seg:<16} {counts.get(seg, 0):>6,}")
    print(f"  {'(total)':<16} {len(scored):>6,}")
    top = scored.sort_values(["RFM Score", "Monetary"], ascending=False).head(3)
    print("\nTop 3 by score then Monetary:")
    print(top[["CustomerID", "Recency", "Frequency", "Monetary", "RFM Score",
               "RFM Segment"]].to_string(index=False))
