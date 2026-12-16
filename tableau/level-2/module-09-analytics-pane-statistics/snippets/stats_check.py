"""
Module 09 (Tableau Level 2): Analytics pane and statistics
Reference computations for the lab checkpoints.

Run from the repo root:
    python3 tableau/level-2/module-09-analytics-pane-statistics/snippets/stats_check.py

Needs only pandas and numpy. Every number quoted in lab.md comes from here, and
the method behind each is written next to the code so you can reproduce it.

Where Tableau's own algorithm cannot be reproduced exactly (forecast, k-means
clusters, random-forest / Gaussian-process predictive models, Explain Data) the
script prints the INPUTS Tableau sees and a reference fit you can compare with
qualitatively. Linear trend lines, Pearson r, OLS and percentiles are exact.
"""
import math
import numpy as np
import pandas as pd

DATA = "shared-data/data/L1-core"
sales = pd.read_csv(f"{DATA}/sales_all.csv", parse_dates=["OrderDate"])
stores = pd.read_csv(f"{DATA}/stores.csv", parse_dates=["OpenDate"])
products = pd.read_csv(f"{DATA}/products.csv")
sales = sales.merge(products[["ProductID", "Category", "Subcategory"]], on="ProductID")
sales = sales.merge(stores[["StoreID", "StoreName", "Format", "SquareFeet", "OpenDate"]], on="StoreID")


def ols(x, y):
    """Ordinary least squares y = a + b*x. Returns slope, intercept, r, R^2, p-value of slope."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x)
    b = np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1)
    a = y.mean() - b * x.mean()
    r = np.corrcoef(x, y)[0, 1]
    r2 = r * r
    # two-sided p-value for H0: slope = 0, via the t distribution with n-2 df
    t = r * math.sqrt((n - 2) / max(1e-12, 1 - r2))
    p = 2 * (1 - t_cdf(abs(t), n - 2))
    return b, a, r, r2, p, t


def t_cdf(t, df):
    """Student-t CDF by numeric integration (no scipy needed)."""
    grid = np.linspace(0, max(t, 1e-9), 20001)
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    pdf = c * (1 + grid ** 2 / df) ** (-(df + 1) / 2)
    return 0.5 + np.trapezoid(pdf, grid) if hasattr(np, "trapezoid") else 0.5 + np.trapz(pdf, grid)


def money(v):
    return f"${v:,.2f}"


print("=" * 78)
print("PART A: monthly revenue, last actual month, naive seasonal estimate")
print("=" * 78)
monthly = sales.groupby(sales.OrderDate.dt.to_period("M"))["LineTotal"].sum()
print("Months of data:", len(monthly), "| first:", monthly.index[0], "| last:", monthly.index[-1])
print("Last actual (Oct 2026):", money(monthly.iloc[-1]))
for p in ["2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04"]:
    v = monthly[pd.Period(p)]
    print(f"  {p}: {money(v):>16}   x1.12 -> {money(v * 1.12):>16}")
# naive estimate: same month last year x 1.12 (the generator's ~12% growth), for Nov 2026..Apr 2027
print("Naive 'same month last year x 1.12' estimates for the 6 forecast months:")
future = pd.period_range("2026-11", "2027-04", freq="M")
for p in future:
    prev = monthly[p - 12]
    print(f"  {p}: {money(prev * 1.12):>16}")
# a crude multiplicative seasonal index over 2023-2025 (full years) to show the shape
full = monthly["2023-01":"2025-12"]
idx = (full / full.groupby(full.index.year).transform("mean")).groupby(full.index.month).mean()
print("Seasonal index (month / year mean, 2023-2025 average):")
print("  " + "  ".join(f"{m}:{v:.2f}" for m, v in idx.items()))
print("Rolling 12 months ending 2026-10:", money(monthly.iloc[-12:].sum()))
# MAPE of the naive method on 2026 Jan-Oct, for the stretch goal discussion
act = monthly["2026-01":"2026-10"]
naive = monthly["2025-01":"2025-10"].values * 1.12
mape_naive = np.mean(np.abs(act.values - naive) / act.values) * 100
flat = np.full(len(act), monthly["2025-01":"2025-12"].mean())
mape_flat = np.mean(np.abs(act.values - flat) / act.values) * 100
print(f"MAPE on 2026 Jan-Oct: seasonal naive x1.12 = {mape_naive:.1f}% ; flat 2025 mean (no seasonality) = {mape_flat:.1f}%")

print()
print("=" * 78)
print("PART B: discount rate vs margin % by Subcategory (35 points), linear trend")
print("=" * 78)
sales["Gross"] = sales.Quantity * sales.UnitPrice
sales["DiscountAmount"] = sales.Gross * sales.Discount
sub = sales.groupby("Subcategory").agg(Gross=("Gross", "sum"), Disc=("DiscountAmount", "sum"),
                                       Rev=("LineTotal", "sum"), Cost=("LineCost", "sum"))
sub["DiscountRate"] = sub.Disc / sub.Gross
sub["MarginPct"] = (sub.Rev - sub.Cost) / sub.Rev
b, a, r, r2, p, t = ols(sub.DiscountRate, sub.MarginPct)
print(f"n = {len(sub)}  Pearson r = {r:.4f}  R^2 = {r2:.4f}  slope = {b:.4f}  intercept = {a:.4f}")
print(f"t = {t:.3f} on {len(sub)-2} df, two-sided p = {p:.4f}")
print("Discount rate range: {:.2%} to {:.2%}; Margin % range: {:.2%} to {:.2%}".format(
    sub.DiscountRate.min(), sub.DiscountRate.max(), sub.MarginPct.min(), sub.MarginPct.max()))
print("Extremes:")
print(sub.sort_values("MarginPct")[["DiscountRate", "MarginPct"]].iloc[[0, 1, -2, -1]].to_string(
    float_format=lambda v: f"{v:.4f}"))
print("Overall discount rate = {:.2%}; overall margin % = {:.2%}".format(
    sub.Disc.sum() / sub.Gross.sum(), (sub.Rev.sum() - sub.Cost.sum()) / sub.Rev.sum()))

print()
print("=" * 78)
print("PART C: store metrics for clustering (physical stores, k = 3)")
print("=" * 78)
phys = sales[sales.StoreID != "WEB"]
st = phys.groupby(["StoreID", "StoreName", "Format", "SquareFeet", "OpenDate"]).agg(
    Revenue=("LineTotal", "sum"), Orders=("OrderID", "nunique"), Units=("Quantity", "sum")).reset_index()
st["AOV"] = st.Revenue / st.Orders
X = st[["Revenue", "AOV", "Units"]].to_numpy(float)
Z = (X - X.mean(0)) / X.std(0, ddof=1)          # Tableau standardizes variables before k-means


def kmeans(Z, k, seed):
    rng = np.random.default_rng(seed)
    cent = Z[rng.choice(len(Z), k, replace=False)]
    for _ in range(100):
        lab = np.argmin(((Z[:, None, :] - cent[None]) ** 2).sum(2), 1)
        new = np.array([Z[lab == j].mean(0) if (lab == j).any() else cent[j] for j in range(k)])
        if np.allclose(new, cent):
            break
        cent = new
    inertia = ((Z - cent[lab]) ** 2).sum()
    return lab, cent, inertia


best = min((kmeans(Z, 3, s) for s in range(50)), key=lambda t: t[2])
lab, cent, inertia = best
order = np.argsort([st.Revenue[lab == j].mean() for j in range(3)])[::-1]
rename = {old: new for new, old in enumerate(order)}
st["Cluster"] = [rename[l] + 1 for l in lab]
print("Reference k-means (standardized, best of 50 restarts). Cluster 1 = highest revenue.")
for c in sorted(st.Cluster.unique()):
    g = st[st.Cluster == c]
    print(f"Cluster {c}: n={len(g):2d}  mean revenue {money(g.Revenue.mean()):>14}  mean AOV {money(g.AOV.mean()):>8}  "
          f"mean units {g.Units.mean():,.0f}  formats={g.Format.value_counts().to_dict()}")
    print("   ", ", ".join(g.StoreName.str.replace("Meridian ", "")))
print("Store table (sorted by revenue):")
print(st.sort_values("Revenue", ascending=False)[["StoreID", "StoreName", "Format", "SquareFeet", "Revenue", "Orders", "AOV", "Units"]]
      .to_string(index=False, float_format=lambda v: f"{v:,.2f}"))
print("Correlation revenue~units: {:.3f}; revenue~AOV: {:.3f}".format(
    np.corrcoef(st.Revenue, st.Units)[0, 1], np.corrcoef(st.Revenue, st.AOV)[0, 1]))

print()
print("=" * 78)
print("PART D: box plot of Order Value by Category (Order ID on Detail)")
print("=" * 78)
# Order Value = {FIXED [Order ID] : SUM([Line Total])}. With Category on Columns and Order ID on
# Detail, each mark is one (order, category) pair carrying the ORDER's total value, so an order that
# contains two categories appears once under each. We reproduce exactly that.
ov = sales.groupby("OrderID")["LineTotal"].sum().rename("OrderValue")
pairs = sales[["OrderID", "Category"]].drop_duplicates().join(ov, on="OrderID")
rows = []
for cat, g in pairs.groupby("Category"):
    q1, med, q3 = np.percentile(g.OrderValue, [25, 50, 75])  # linear interpolation (numpy default)
    iqr = q3 - q1
    upper_whisker = g.OrderValue[g.OrderValue <= q3 + 1.5 * iqr].max()
    lower_whisker = g.OrderValue[g.OrderValue >= q1 - 1.5 * iqr].min()
    rows.append((cat, len(g), q1, med, q3, iqr, lower_whisker, upper_whisker, g.OrderValue.max()))
print(pd.DataFrame(rows, columns=["Category", "Marks", "Q1", "Median", "Q3", "IQR", "LowerWhisker", "UpperWhisker", "Max"])
      .to_string(index=False, float_format=lambda v: f"{v:,.2f}"))
print("Total (order, category) marks:", len(pairs), "| distinct orders:", len(ov))
print("All orders: median {}, Q1 {}, Q3 {}".format(*[money(v) for v in np.percentile(ov, [50, 25, 75])]))

print()
print("=" * 78)
print("PART E: store revenue ~ square feet (physical stores, all years)")
print("=" * 78)
b, a, r, r2, p, t = ols(st.SquareFeet, st.Revenue)
print(f"n = {len(st)}  slope = {b:.4f} $/sqft  intercept = {money(a)}  r = {r:.4f}  R^2 = {r2:.4f}  p = {p:.4f}")
st["Predicted"] = a + b * st.SquareFeet
st["Residual"] = st.Revenue - st.Predicted
print("Square feet range: {:,} to {:,}; mean {:,.0f}".format(st.SquareFeet.min(), st.SquareFeet.max(), st.SquareFeet.mean()))
print("Largest positive residuals (over-performers vs size):")
print(st.sort_values("Residual", ascending=False)[["StoreName", "Format", "SquareFeet", "Revenue", "Predicted", "Residual"]].head(5)
      .to_string(index=False, float_format=lambda v: f"{v:,.0f}"))
print("Largest negative residuals (under-performers vs size):")
print(st.sort_values("Residual")[["StoreName", "Format", "SquareFeet", "Revenue", "Predicted", "Residual", "OpenDate"]].head(5)
      .to_string(index=False, float_format=lambda v: f"{v:,.0f}"))
# Excluding the three stores opened 2024-2025 (partial trading history)
mature = st[st.OpenDate < "2024-01-01"]
b2, a2, r_2, r22, p2, _ = ols(mature.SquareFeet, mature.Revenue)
print(f"Mature stores only (n={len(mature)}): slope {b2:.4f}  intercept {money(a2)}  R^2 {r22:.4f}  p {p2:.4f}")
# Residual as % of predicted, the "MODEL_PERCENTILE" analogue
st["ResidPct"] = st.Residual / st.Predicted
print("Stores more than 15% below the size-based prediction:",
      ", ".join(st[st.ResidPct < -0.15].StoreName.str.replace("Meridian ", "")))
print("Stores more than 15% above:", ", ".join(st[st.ResidPct > 0.15].StoreName.str.replace("Meridian ", "")))

print()
print("=" * 78)
print("PART F: Water Sports monthly revenue, highest month")
print("=" * 78)
ws = sales[sales.Category == "Water Sports"].groupby(sales.OrderDate.dt.to_period("M"))["LineTotal"].sum()
top = ws.idxmax()
print("Highest month:", top, money(ws.max()), "| second:", ws.drop(top).idxmax(), money(ws.drop(top).max()))
print("Water Sports monthly mean:", money(ws.mean()), "| std dev:", money(ws.std(ddof=1)),
      "| z of top month: {:.2f}".format((ws.max() - ws.mean()) / ws.std(ddof=1)))
wsm = sales[(sales.Category == "Water Sports") & (sales.OrderDate.dt.to_period("M") == top)]
print("Lines in that month:", len(wsm), "| units:", wsm.Quantity.sum(), "| avg line:", money(wsm.LineTotal.mean()),
      "| mean line in other Water Sports months:", money(sales[(sales.Category == "Water Sports")].LineTotal.mean()))
print("Top subcategories that month:")
print(wsm.groupby("Subcategory")["LineTotal"].sum().sort_values(ascending=False).head(5).apply(money).to_string())
print("Channel split that month:", wsm.groupby(wsm.StoreID == "WEB")["LineTotal"].sum().apply(money).to_dict())

print()
print("=" * 78)
print("PART G: category bar, 25th-75th percentile band and target line")
print("=" * 78)
cat = sales.groupby("Category")["LineTotal"].sum().sort_values(ascending=False)
print(cat.apply(money).to_string())
q25, q50, q75 = np.percentile(cat, [25, 50, 75])
print(f"25th pct {money(q25)} | median {money(q50)} | 75th pct {money(q75)} | mean {money(cat.mean())}")
print("Std dev (sample):", money(cat.std(ddof=1)), "| mean + 1 sd:", money(cat.mean() + cat.std(ddof=1)))
print("Categories above a $6,000,000 target:", list(cat[cat > 6_000_000].index))

print()
print("=" * 78)
print("STRETCH: polynomial trend on daily revenue")
print("=" * 78)
daily = sales.groupby("OrderDate")["LineTotal"].sum()
xd = np.arange(len(daily), dtype=float)
for deg in (1, 2, 3, 6):
    coef = np.polyfit(xd, daily.values, deg)
    fit = np.polyval(coef, xd)
    ss_res = ((daily.values - fit) ** 2).sum(); ss_tot = ((daily.values - daily.values.mean()) ** 2).sum()
    print(f"degree {deg}: R^2 = {1 - ss_res / ss_tot:.4f}")
print("Days:", len(daily), "| daily mean:", money(daily.mean()), "| daily max:", money(daily.max()), daily.idxmax().date())

print()
print("=" * 78)
print("PART E (continued): where each store sits under the linear model (MODEL_PERCENTILE analogue)")
print("=" * 78)
# Under a linear model with normal errors, MODEL_PERCENTILE ~ Phi(residual / residual SD).
# Tableau's exact figure will differ slightly (it estimates the error distribution its own way),
# but the ordering and the near-zero values for the three new stores are robust.
sd = st.Residual.std(ddof=1)
st["ApproxPercentile"] = st.Residual.apply(lambda r: 0.5 * (1 + math.erf(r / sd / math.sqrt(2))))
print(f"Residual SD (all 39) = {money(sd)}; excluding the 3 stores opened 2024-2025 = "
      f"{money(st[st.OpenDate < '2024-01-01'].Residual.std(ddof=1))}")
print(st.sort_values("ApproxPercentile")[["StoreName", "Residual", "ApproxPercentile"]]
      .iloc[[0, 1, 2, 3, 4, -3, -2, -1]].to_string(index=False, float_format=lambda v: f"{v:,.3f}"))
