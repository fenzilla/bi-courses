"""Computes every checkpoint number in Lab 04 (Level 3) from the shared CSVs.

Run from the repo root:  python3 powerbi/level-3/module-04-advanced-dax-patterns/snippets/expected_values.py
Method mirrors the DAX: Revenue = SUM(LineTotal); customers counted as DISTINCT CustomerID;
cohort month = month of a customer's first OrderDate; months since = whole calendar months.
"""
import pandas as pd, numpy as np, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "shared-data", "data")
L1, L2, L3 = (os.path.join(ROOT, d) for d in ("L1-core", "L2-analyst", "L3-enterprise"))

s = pd.read_csv(os.path.join(L1, "sales_all.csv"), parse_dates=["OrderDate", "ShipDate"])
p = pd.read_csv(os.path.join(L1, "products.csv"))
st = pd.read_csv(os.path.join(L1, "stores.csv"))
emp = pd.read_csv(os.path.join(L2, "employees.csv"))
swm = pd.read_csv(os.path.join(L2, "stores_with_managers.csv"))
fx = pd.read_csv(os.path.join(L3, "exchange_rates.csv"), parse_dates=["RateDate"])

print(f"Total revenue: {s.LineTotal.sum():,.2f}")

# ---------- Part A: cohort retention ----------
print("\n=== Part A: cohort retention ===")
first = s.groupby("CustomerID").OrderDate.min().rename("FirstOrder")
s = s.join(first, on="CustomerID")
s["CohortMonth"] = s.FirstOrder.dt.to_period("M")
s["OrderMonth"] = s.OrderDate.dt.to_period("M")
s["MonthsSince"] = (s.OrderMonth - s.CohortMonth).apply(lambda x: x.n)
cohort = pd.Period("2024-01", "M")
c = s[s.CohortMonth == cohort]
size = c.CustomerID.nunique()
print(f"2024-01 cohort size (Months Since 0): {size}")
for m in (1, 2, 3, 6, 12, 24):
    r = c[c.MonthsSince == m].CustomerID.nunique()
    print(f"  month {m:>2}: retained {r:>4}  retention {r / size:.2%}")
# cohort sizes by month for 2024 (students' matrix first column)
sizes = s.drop_duplicates("CustomerID").groupby("CohortMonth").CustomerID.count()
print("Cohort sizes 2024:", sizes[sizes.index.year == 2024].to_dict())
print(f"Customers whose first order was in 2025: {sizes[sizes.index.year == 2025].sum()}")
print(f"Number of cohort months: {sizes.shape[0]}; largest cohort: {sizes.idxmax()} ({sizes.max()})")

# ---------- Part B: ABC ----------
print("\n=== Part B: ABC ===")
rev = s.groupby("ProductID").LineTotal.sum().reindex(p.ProductID).fillna(0).sort_values(ascending=False)
cum = rev.cumsum() / rev.sum()
abc = np.where(cum <= 0.70, "A", np.where(cum <= 0.90, "B", "C"))
abc = pd.Series(abc, index=rev.index)
print("Static classes:", abc.value_counts().to_dict())
print("Revenue by class:", rev.groupby(abc).sum().round(2).to_dict())
print(f"Products with zero revenue: {(rev == 0).sum()}")
# boundary products
rank = rev.rank(ascending=False, method="first").astype(int)
for cls in ("A", "B"):
    last = abc[abc == cls].index[-1]
    print(f"  last {cls} product: {last} {p.set_index('ProductID').loc[last, 'ProductName']} rank {rank[last]} cum {cum[last]:.4%}")
for t in (0.60, 0.80):
    print(f"Dynamic: products needed for top {t:.0%} of revenue: {(cum <= t).sum()}")
# ABC within Water Sports only (dynamic measure, filtered)
ws = p[p.Category == "Water Sports"].ProductID
rws = rev[rev.index.isin(ws)].sort_values(ascending=False)
cws = rws.cumsum() / rws.sum()
print("Water Sports only (dynamic 70/90):", pd.Series(np.where(cws <= .7, "A", np.where(cws <= .9, "B", "C"))).value_counts().to_dict())
# 2025 only
r25 = s[s.OrderDate.dt.year == 2025].groupby("ProductID").LineTotal.sum().sort_values(ascending=False)
c25 = r25.cumsum() / r25.sum()
print("2025 only (dynamic 70/90):", pd.Series(np.where(c25 <= .7, "A", np.where(c25 <= .9, "B", "C"))).value_counts().to_dict(), "products with 2025 sales:", len(r25))

# ---------- Part C: price bands ----------
print("\n=== Part C: price bands (on Sales[UnitPrice]) ===")
bands = [("Under $50", 0, 50), ("$50-150", 50, 150), ("$150-500", 150, 500), ("$500+", 500, 1e9)]
for name, lo, hi in bands:
    m = (s.UnitPrice >= lo) & (s.UnitPrice < hi)
    print(f"  {name:<10} lines {m.sum():>7,}  revenue {s.LineTotal[m].sum():>16,.2f}  units {s.Quantity[m].sum():>8,}")
m25 = s.OrderDate.dt.year == 2025
for name, lo, hi in bands:
    m = (s.UnitPrice >= lo) & (s.UnitPrice < hi) & m25
    print(f"  2025 {name:<10} revenue {s.LineTotal[m].sum():>16,.2f}")
print(f"Distinct UnitPrice values: {s.UnitPrice.nunique()}; max {s.UnitPrice.max()}")

# ---------- Part D: basket ----------
print("\n=== Part D: basket affinity ===")
kay = p[p.Subcategory.str.contains("Kayak") | p.ProductName.str.contains("Kayak")]
kr = rev[rev.index.isin(kay.ProductID)].sort_values(ascending=False)
top = kr.index[0]
print(f"Top kayak product: {top} {p.set_index('ProductID').loc[top, 'ProductName']} revenue {kr.iloc[0]:,.2f}")
orders_with = set(s[s.ProductID == top].OrderID)
print(f"Orders containing it: {len(orders_with)}")
others = s[s.OrderID.isin(orders_with) & (s.ProductID != top)]
comp = others.groupby("ProductID").OrderID.nunique().sort_values(ascending=False)
names = p.set_index("ProductID").ProductName
print("Top 5 companions (orders containing both):")
for pid, n in comp.head(7).items():
    print(f"  {pid} {names[pid]:<28} {n}")
print(f"Distinct companion products: {len(comp)}; orders with 2+ distinct products: {s.groupby('OrderID').ProductID.nunique().gt(1).sum():,}")

# ---------- Part E: currency ----------
print("\n=== Part E: currency (2025) ===")
daily = s[m25].groupby("OrderDate").LineTotal.sum()
rev25 = daily.sum()
print(f"2025 revenue USD: {rev25:,.2f}; days with sales: {len(daily)}")
for cur in ("EUR", "GBP", "CAD"):
    r = fx[(fx.ToCurrency == cur)].set_index("RateDate").Rate
    r25 = r[r.index.year == 2025]
    dly = (daily * r.reindex(daily.index)).sum()
    avg = rev25 * r25.mean()
    print(f"  {cur}: daily-rate {dly:,.2f}  avg-rate ({r25.mean():.6f}) {avg:,.2f}  diff {dly - avg:,.2f} ({(dly - avg) / dly:.3%})"
          f"  rate 1 Jan {r25.iloc[0]} 31 Dec {r25.iloc[-1]} min {r25.min()} max {r25.max()}")
r = fx[fx.ToCurrency == "EUR"].set_index("RateDate").Rate
print(f"  EUR all years daily-rate: {(s.groupby('OrderDate').LineTotal.sum() * r.reindex(s.OrderDate.unique())).sum():,.2f}")
print(f"  Missing EUR rate days in sales dates: {r.reindex(s.OrderDate.unique()).isna().sum()}")

# ---------- Part F: parent-child ----------
print("\n=== Part F: Employees hierarchy ===")
mgr = emp.set_index("EmployeeID").ManagerID
def path(e):
    out = [e]
    while isinstance(mgr.get(e), str):
        e = mgr[e]; out.append(e)
    return list(reversed(out))
emp["Path"] = emp.EmployeeID.apply(lambda e: "|".join(path(e)))
emp["Depth"] = emp.Path.str.count(r"\|") + 1
print("Depth distribution:", emp.Depth.value_counts().sort_index().to_dict())
store_rev = s.groupby("StoreID").LineTotal.sum()
swm2 = swm.set_index("ManagerEmployeeID").StoreID
emp_path = emp.set_index("EmployeeID").Path
def rev_by_manager(eid):
    tot = 0
    for me, sid in swm2.items():
        if eid in emp_path[me].split("|"):
            tot += store_rev.get(sid, 0)
    return tot
for eid in ["E0001", "E0002", "E0003", "E0004", "E0005", "E0006", "E0007", "E0248", "E0008"]:
    row = emp.set_index("EmployeeID").loc[eid]
    print(f"  {eid} {row.FullName:<18} {row.Title:<28} depth {row.Depth} revenue {rev_by_manager(eid):,.2f}")
print("Store managers:", (emp.Title == "Store Manager").sum(), "+ E-commerce Manager for WEB; stores_with_managers rows:", len(swm))
print("Example PATH for E0008:", emp_path["E0008"], " a level-5 example:", emp[emp.Depth == 5].Path.iloc[0])

# ---------- Part G: events in progress ----------
print("\n=== Part G: open WEB orders per day ===")
web = s[s.StoreID == "WEB"]
days = pd.date_range("2022-01-01", "2026-10-31")
od = web.OrderDate.values.astype("datetime64[D]"); sd = web.ShipDate.values.astype("datetime64[D]")
open_lines = np.array([((od <= d) & (sd > d)).sum() for d in days.values.astype("datetime64[D]")])
# distinct orders
oo = web.groupby("OrderID").agg(od=("OrderDate", "min"), sd=("ShipDate", "max"))
odo = oo.od.values.astype("datetime64[D]"); sdo = oo.sd.values.astype("datetime64[D]")
open_orders = np.array([((odo <= d) & (sdo > d)).sum() for d in days.values.astype("datetime64[D]")])
i = open_lines.argmax(); j = open_orders.argmax()
print(f"Peak open lines: {open_lines[i]} on {days[i].date()}; peak open orders: {open_orders[j]} on {days[j].date()}")
print(f"Average open lines per day: {open_lines.mean():.1f}; on 2025-07-15: {open_lines[days.get_loc('2025-07-15')]} lines / {open_orders[days.get_loc('2025-07-15')]} orders")
print(f"Open lines 2025-12-24: {open_lines[days.get_loc('2025-12-24')]}; all-store version identical? "
      f"{((s.OrderDate.values.astype('datetime64[D]') <= np.datetime64(days[i].date())) & (s.ShipDate.values.astype('datetime64[D]') > np.datetime64(days[i].date()))).sum()}")
print(f"WEB lines with ShipDate = OrderDate (same-day): {(web.ShipDate == web.OrderDate).sum():,} of {len(web):,}")

# ---------- Stretch: new / returning / lost ----------
print("\n=== Stretch: new / returning / lost by year ===")
cust_year = s.groupby(s.OrderDate.dt.year).CustomerID.apply(set)
first_year = first.dt.year
for y in range(2022, 2027):
    cur = cust_year[y]
    before = set(first_year[first_year < y].index)
    new = sum(1 for c_ in cur if first_year[c_] == y)
    ret = len(cur) - new
    lost = len(before - cur)
    lost_prev = len(cust_year[y - 1] - cur) if y > 2022 else 0
    print(f"  {y}: active {len(cur):,}  new {new:,}  returning {ret:,}  lost (bought before, not this year) {lost:,}  lost vs prior year only {lost_prev:,}")

# ---------- running total without a date ----------
print("\n=== Running total by product rank (Pareto curve) ===")
print(f"Cumulative revenue of top 10 products: {rev.head(10).sum():,.2f} = {rev.head(10).sum() / rev.sum():.2%}")
print(f"Cumulative revenue at rank 130: {rev.head(130).sum():,.2f} = {cum.iloc[129]:.4%}; rank 226: {cum.iloc[225]:.4%}")
