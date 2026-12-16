"""
deploy_churn.py — publish the Meridian churn model to TabPy as the endpoint
    churn_score(recency, frequency, monetary)

Tableau calls it from a SCRIPT_REAL calculation:
    SCRIPT_REAL("return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']",
                AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))
Each _argN arrives as a Python list with one element per row of the
partition; the function must return a list of the same length.

Usage (from the repo root)
    python3 -I .../tabpy/deploy_churn.py --dry-run
        prints the deployment call it WOULD make and scores 5 sample
        customers locally. Works offline; needs only numpy.
    python3 -I .../tabpy/deploy_churn.py --tabpy http://localhost:9004
        actually deploys (needs  pip install tabpy-client  and a running
        TabPy). Add --user/--password if the server has auth enabled.
    python3 -I .../tabpy/deploy_churn.py --query ... --tabpy ...
        calls the deployed endpoint with the 5 samples to verify it.

The model weights are read from ../churn_model.json (written by
train_churn.py) and baked into the function as literals, so the TabPy
server needs no access to the file afterwards and no scikit-learn.
"""
import argparse
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(HERE, "..", "churn_model.json")
ENDPOINT = "churn_score"

# Five customers to sanity-check with; expected scores are printed by --dry-run
SAMPLES = [
    # id,        recency, frequency, monetary   (as of 2026-10-31)
    ("C014616", 128, 14, 12636.23),   # the highest-spending customer
    ("C002355", 10, 12, 10332.30),    # recent and frequent
    ("C000002", 0, 0, 0.0),           # a customer with no orders (edge case)
    ("C999999", 1700, 1, 45.00),      # one order, years ago
    ("C000001", 365, 4, 1950.00),     # near the feature means
]


def make_scorer(model: dict):
    """Build churn_score with the weights captured as literals (closure)."""
    mean, std, coef, b = model["mean"], model["std"], model["coef"], model["intercept"]

    def churn_score(recency, frequency, monetary):
        """Probability (0-1) that the customer places no order in the next
        6 months. Inputs are equal-length lists (Tableau sends lists)."""
        out = []
        for r, f, m in zip(recency, frequency, monetary):
            if r is None or f is None or m is None:
                out.append(None)
                continue
            z = b
            for x, mu, sd, w in zip((r, f, m), mean, std, coef):
                z += w * (float(x) - mu) / sd
            out.append(1.0 / (1.0 + math.exp(-z)))
        return out

    return churn_score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabpy", default="http://localhost:9004")
    ap.add_argument("--user")
    ap.add_argument("--password")
    ap.add_argument("--dry-run", action="store_true", help="print the call, score samples locally, do not connect")
    ap.add_argument("--query", action="store_true", help="call the deployed endpoint with the samples")
    args = ap.parse_args()

    with open(MODEL_PATH) as fh:
        model = json.load(fh)
    churn_score = make_scorer(model)
    print(f"model trained as of {model['trained_as_of']}; test AUC {model['test_auc']}, "
          f"accuracy {model['test_accuracy']}")

    r = [s[1] for s in SAMPLES]
    f = [s[2] for s in SAMPLES]
    m = [s[3] for s in SAMPLES]
    local = churn_score(r, f, m)

    if args.dry_run:
        print("\nWould run:")
        print(f"  client = tabpy_client.Client('{args.tabpy}')")
        if args.user:
            print(f"  client.set_credentials('{args.user}', '<password>')")
        print(f"  client.deploy('{ENDPOINT}', churn_score,\n"
              f"                'Meridian churn probability from recency/frequency/monetary "
              f"(logistic regression, trained {model['trained_as_of']})',\n"
              f"                override=True)")
        print("\nTableau would then call:")
        print(f"  tabpy.query('{ENDPOINT}', _arg1, _arg2, _arg3)['response']")
        print("\nLocal scores for the 5 sample customers:")
        for (cid, rr, ff, mm), p in zip(SAMPLES, local):
            print(f"  {cid}: recency={rr:>5} frequency={ff:>3} monetary={mm:>10,.2f} -> risk {p:.4f}")
        return

    try:
        import tabpy_client  # type: ignore
    except ImportError:
        sys.exit("tabpy_client is not installed: pip install tabpy-client   (or use --dry-run)")
    client = tabpy_client.Client(args.tabpy)
    if args.user:
        client.set_credentials(args.user, args.password)
    if args.query:
        res = client.query(ENDPOINT, r, f, m)
        print("server response:", [round(v, 4) for v in res["response"]])
        print("local          :", [round(v, 4) for v in local])
        return
    client.deploy(ENDPOINT, churn_score,
                  f"Meridian churn probability from recency/frequency/monetary "
                  f"(logistic regression, trained {model['trained_as_of']})",
                  override=True)
    print(f"deployed {ENDPOINT} to {args.tabpy}; verify with --query")


if __name__ == "__main__":
    main()
