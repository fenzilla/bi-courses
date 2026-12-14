"""
deploy_anomaly.py — publish  month_anomaly(values)  to TabPy (Lab Part C,
IsolationForest variant).

Tableau calls it as
    SCRIPT_REAL("return tabpy.query('month_anomaly', _arg1)['response']", SUM([Line Total]))
computed along Table (across), so _arg1 is the list of 58 monthly totals and
the response is one anomaly score per month (higher = more unusual).

--dry-run scores the 58 Meridian months locally (reads monthly_revenue.csv
written by anomaly_months.py; falls back to recomputing it from sales_all.csv)
and prints the top five. Uses scikit-learn's IsolationForest when installed,
otherwise the numpy isolation forest from anomaly_months.py. Needs no server.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from anomaly_months import isolation_scores, monthly_revenue  # noqa: E402

ENDPOINT = "month_anomaly"


def month_anomaly(values):
    """Isolation-forest anomaly score per value (list in, list out)."""
    scores, _ = isolation_scores([float(v) for v in values])
    return scores


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabpy", default="http://localhost:9004")
    ap.add_argument("--user")
    ap.add_argument("--password")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    df = monthly_revenue()
    scores = month_anomaly(list(df["Revenue"]))
    df["score"] = scores
    engine = isolation_scores([1.0, 2.0, 3.0])[1]
    if args.dry_run:
        print(f"Would run: client.deploy('{ENDPOINT}', month_anomaly, 'isolation-forest score per month', override=True)")
        print(f"engine: {engine}")
        print("top 5 months by anomaly score (local):")
        top = df.sort_values("score", ascending=False).head(5)
        for _, row in top.iterrows():
            print(f"  {row.Month}  revenue {row.Revenue:>13,.2f}  score {row.score:.3f}")
        return
    try:
        import tabpy_client  # type: ignore
    except ImportError:
        sys.exit("tabpy_client is not installed: pip install tabpy-client   (or use --dry-run)")
    client = tabpy_client.Client(args.tabpy)
    if args.user:
        client.set_credentials(args.user, args.password)
    client.deploy(ENDPOINT, month_anomaly, "isolation-forest anomaly score per month", override=True)
    print(f"deployed {ENDPOINT} to {args.tabpy}")


if __name__ == "__main__":
    main()
