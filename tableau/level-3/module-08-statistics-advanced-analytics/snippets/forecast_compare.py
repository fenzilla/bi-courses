"""
forecast_compare.py — Lab Part D: a Python seasonal forecast to overlay on
Tableau's built-in forecast.

Fits on monthly revenue Jan 2022 - Oct 2026 (58 months) and forecasts the
next 6 months (Nov 2026 - Apr 2027).

  * With statsmodels installed: Holt-Winters exponential smoothing
    (ExponentialSmoothing, additive trend, multiplicative seasonality,
    period 12), the same family of model Tableau uses, with a 95% interval
    from the model's simulate().
  * Without statsmodels: a seasonal-naive-with-growth forecast, the sanity
    check Level 2 Module 9 used: same month last year x the trailing
    12-month growth ratio. Its interval is +/- 1.96 x the standard deviation
    of that method's percentage errors over the last 24 months.

Writes forecast_compare.csv with columns
    Month, Series, Revenue, Lower, Upper
where Series is "Actual" for the 58 history rows and "Python forecast" for
the 6 new rows. Students union this file with the Tableau sheet's actuals
(or simply bring it in as a second data source) and overlay Tableau's
forecast on the same axis.

Run from the repo root:  python3 -I .../snippets/forecast_compare.py
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SALES = os.path.join(HERE, "..", "..", "..", "..", "shared-data", "data", "L1-core", "sales_all.csv")
HORIZON = 6


def monthly_revenue() -> pd.Series:
    s = pd.read_csv(SALES, usecols=["OrderDate", "LineTotal"], parse_dates=["OrderDate"])
    m = s.groupby(s["OrderDate"].dt.to_period("M"))["LineTotal"].sum().round(2)
    m.index = m.index.to_timestamp()
    return m


def seasonal_naive(y: pd.Series, horizon: int):
    """Same month last year x trailing-12-month growth."""
    growth = y.iloc[-12:].sum() / y.iloc[-24:-12].sum()
    idx = pd.date_range(y.index[-1] + pd.offsets.MonthBegin(1), periods=horizon, freq="MS")
    point = np.array([y.iloc[-12 + h] if h < 12 else np.nan for h in range(horizon)]) * growth
    # backtest the method on the last 24 months to size an interval
    errs = []
    for i in range(len(y) - 24, len(y)):
        g = y.iloc[i - 12:i].sum() / y.iloc[i - 24:i - 12].sum()
        fc = y.iloc[i - 12] * g
        errs.append((y.iloc[i] - fc) / fc)
    sd = float(np.std(errs))
    mape = float(np.mean(np.abs(errs)))
    return pd.Series(point, index=idx), sd, growth, mape


def holt_winters(y: pd.Series, horizon: int):
    from statsmodels.tsa.holtwinters import ExponentialSmoothing  # type: ignore
    model = ExponentialSmoothing(y, trend="add", seasonal="mul", seasonal_periods=12,
                                 initialization_method="estimated").fit()
    point = model.forecast(horizon)
    sims = model.simulate(horizon, repetitions=1000, error="mul", random_state=42)
    lower = sims.quantile(0.025, axis=1)
    upper = sims.quantile(0.975, axis=1)
    fitted_mape = float(np.mean(np.abs((y - model.fittedvalues) / y)))
    return point, lower, upper, model, fitted_mape


if __name__ == "__main__":
    y = monthly_revenue()
    print(f"history: {len(y)} months, {y.index[0]:%Y-%m} to {y.index[-1]:%Y-%m}; "
          f"last actual = {y.iloc[-1]:,.2f}")
    try:
        point, lower, upper, model, mape = holt_winters(y, HORIZON)
        engine = "statsmodels Holt-Winters (add trend, mul season, 12)"
        p = model.params
        print(f"engine: {engine}")
        print(f"smoothing: alpha={p['smoothing_level']:.3f} beta={p['smoothing_trend']:.3f} "
              f"gamma={p['smoothing_seasonal']:.3f}; in-sample MAPE={mape:.1%}")
    except ImportError:
        point, sd, growth, mape = seasonal_naive(y, HORIZON)
        engine = "seasonal naive x trailing-12-month growth (fallback)"
        lower = point * (1 - 1.96 * sd)
        upper = point * (1 + 1.96 * sd)
        print(f"engine: {engine}")
        print(f"growth ratio (Nov 2025-Oct 2026 / Nov 2024-Oct 2025) = {growth:.4f}; "
              f"24-month backtest: MAPE={mape:.1%}, SD of % error={sd:.3f}")

    out = pd.DataFrame({
        "Month": list(y.index.strftime("%Y-%m-01")) + list(point.index.strftime("%Y-%m-01")),
        "Series": ["Actual"] * len(y) + ["Python forecast"] * HORIZON,
        "Revenue": list(y.round(2)) + list(np.round(point.values, 2)),
        "Lower": [np.nan] * len(y) + list(np.round(np.asarray(lower), 2)),
        "Upper": [np.nan] * len(y) + list(np.round(np.asarray(upper), 2)),
    })
    path = os.path.join(HERE, "forecast_compare.csv")
    out.to_csv(path, index=False)
    print(f"\nforecast ({engine}):")
    print(out.tail(HORIZON).to_string(index=False))
    print(f"\n6-month total = {point.sum():,.2f}")
    print(f"wrote {path} ({len(out)} rows)")
