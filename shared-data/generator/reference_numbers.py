#!/usr/bin/env python3
"""Compute the reference numbers lab answer keys quote. Writes ../REFERENCE_NUMBERS.md"""
import pandas as pd, numpy as np, os, json
D = os.path.join(os.path.dirname(__file__), "..", "data")
s = pd.read_csv(f"{D}/L1-core/sales_all.csv", parse_dates=["OrderDate", "ShipDate"])
p = pd.read_csv(f"{D}/L1-core/products.csv"); st = pd.read_csv(f"{D}/L1-core/stores.csv"); c = pd.read_csv(f"{D}/L1-core/customers.csv")
r = pd.read_csv(f"{D}/L2-analyst/returns.csv", parse_dates=["ReturnDate"]); t = pd.read_csv(f"{D}/L2-analyst/targets_monthly.csv")
inv = pd.read_csv(f"{D}/L2-analyst/inventory_snapshots.csv"); emp = pd.read_csv(f"{D}/L2-analyst/employees.csv")
web = pd.read_csv(f"{D}/L3-enterprise/web_sessions.csv")
s = s.merge(p[["ProductID", "Category", "Subcategory", "Brand"]], on="ProductID").merge(st[["StoreID", "Region", "Channel", "StoreName"]], on="StoreID")
s["Year"] = s.OrderDate.dt.year; s["Margin"] = s.LineTotal - s.LineCost
out = []
def md(title, df, fmt=None):
    out.append(f"\n### {title}\n")
    out.append(df.to_markdown(floatfmt=",.2f" if fmt is None else fmt))
    out.append("")
money = lambda v: f"${v:,.2f}"
out.append("# Meridian reference numbers (answer-key values)\n")
out.append("Computed from the generated data by `generator/reference_numbers.py`. Quote these in labs so students can verify their work. Revenue = SUM(LineTotal); Cost = SUM(LineCost); Margin = Revenue - Cost.\n")
out.append("## Grand totals\n")
tot = {"Revenue": money(s.LineTotal.sum()), "Cost": money(s.LineCost.sum()), "Margin": money(s.Margin.sum()), "Margin %": f"{s.Margin.sum()/s.LineTotal.sum():.2%}",
       "Order lines": f"{len(s):,}", "Orders (distinct OrderID)": f"{s.OrderID.nunique():,}", "Units": f"{s.Quantity.sum():,}",
       "Average order value": money(s.groupby('OrderID').LineTotal.sum().mean()), "Average line discount": f"{s.Discount.mean():.2%}",
       "Customers who purchased": f"{s.CustomerID.nunique():,} of {len(c):,}", "First / last order date": f"{s.OrderDate.min().date()} / {s.OrderDate.max().date()}"}
out.append(pd.Series(tot).to_frame("Value").to_markdown()); out.append("")
y = s.groupby("Year").agg(Revenue=("LineTotal", "sum"), Cost=("LineCost", "sum"), Orders=("OrderID", "nunique"), Lines=("OrderLineID", "count"), Units=("Quantity", "sum"))
y["Margin %"] = (y.Revenue - y.Cost) / y.Revenue * 100; y["YoY %"] = y.Revenue.pct_change() * 100
md("Revenue by year (2026 is Jan–Oct only)", y)
cat = s.groupby("Category").agg(Revenue=("LineTotal", "sum"), Units=("Quantity", "sum"), Lines=("OrderLineID", "count")).sort_values("Revenue", ascending=False)
cat["Share %"] = cat.Revenue / cat.Revenue.sum() * 100
md("Revenue by category (all years)", cat)
reg = s.groupby("Region").agg(Revenue=("LineTotal", "sum"), Orders=("OrderID", "nunique")).sort_values("Revenue", ascending=False)
md("Revenue by region (all years)", reg)
ch = s.groupby(["Year", "Channel"]).LineTotal.sum().unstack(); ch["Online %"] = ch.Online / (ch.Online + ch.Store) * 100
md("Revenue by channel and year", ch)
md("Revenue by year × category", s.pivot_table(index="Year", columns="Category", values="LineTotal", aggfunc="sum"))
yc = s[s.Year == 2025].groupby("Category").LineTotal.sum().sort_values(ascending=False)
md("2025 revenue by category", yc.to_frame("Revenue"))
md("Top 10 products by revenue (all years)", s.groupby(["ProductID", "ProductID"]).size().head(0) if False else s.merge(p[["ProductID", "ProductName"]], on="ProductID").groupby(["ProductID", "ProductName"]).LineTotal.sum().sort_values(ascending=False).head(10).to_frame("Revenue"))
md("Top 10 stores by revenue (all years)", s.groupby(["StoreID", "StoreName"]).LineTotal.sum().sort_values(ascending=False).head(10).to_frame("Revenue"))
md("Bottom 5 stores by revenue (all years)", s.groupby(["StoreID", "StoreName"]).LineTotal.sum().sort_values().head(5).to_frame("Revenue"))
md("Revenue by brand", s.groupby("Brand").LineTotal.sum().sort_values(ascending=False).to_frame("Revenue"))
md("Revenue by loyalty tier", s.merge(c[["CustomerID", "LoyaltyTier"]], on="CustomerID").groupby("LoyaltyTier").LineTotal.sum().sort_values(ascending=False).to_frame("Revenue"))
md("Revenue by customer segment", s.merge(c[["CustomerID", "Segment"]], on="CustomerID").groupby("Segment").LineTotal.sum().sort_values(ascending=False).to_frame("Revenue"))
md("Revenue by promo code", s.assign(PromoCode=s.PromoCode.fillna("(none)")).groupby("PromoCode").agg(Revenue=("LineTotal", "sum"), Lines=("OrderLineID", "count")))
m = s[s.Year.isin([2024, 2025])].assign(Month=s.OrderDate.dt.month).pivot_table(index="Month", columns="Year", values="LineTotal", aggfunc="sum"); m["YoY %"] = (m[2025] / m[2024] - 1) * 100
md("Monthly revenue 2024 vs 2025 (for time-intelligence labs)", m)
ytd = s[(s.Year == 2025) & (s.OrderDate <= "2025-06-30")].LineTotal.sum(); ytd24 = s[(s.Year == 2024) & (s.OrderDate <= "2024-06-30")].LineTotal.sum()
out.append(f"\n**Time-intelligence checkpoints:** 2025 YTD through 30 June = {money(ytd)}; same period 2024 = {money(ytd24)}; YoY = {(ytd/ytd24-1):.2%}. Rolling 12 months ending 2026-10-31 = {money(s[s.OrderDate > '2025-10-31'].LineTotal.sum())}. Q4 2025 = {money(s[(s.OrderDate >= '2025-10-01') & (s.OrderDate <= '2025-12-31')].LineTotal.sum())}. FY2026 (Oct 2025–Sep 2026) = {money(s[(s.OrderDate >= '2025-10-01') & (s.OrderDate <= '2026-09-30')].LineTotal.sum())}.\n")
ship = s[s.StoreID == "WEB"]; ship_by_month = (ship.set_index("ShipDate").LineTotal.resample("ME").sum() - ship.set_index("OrderDate").LineTotal.resample("ME").sum()).abs().max()
out.append(f"**Ship date vs order date:** online revenue by ShipDate differs from OrderDate in every month; largest monthly difference = {money(ship_by_month)}. Average WEB ship lag = {(ship.ShipDate - ship.OrderDate).dt.days.mean():.2f} days.\n")
out.append("## Level 2 facts\n")
rr = r.merge(p[["ProductID", "Category"]], on="ProductID").groupby("Category").agg(Returns=("ReturnID", "count"), Refunds=("RefundAmount", "sum"))
rr = rr.join(cat[["Lines", "Revenue"]]); rr["Return rate % (returns / lines)"] = rr.Returns / rr.Lines * 100; rr["Refund % of revenue"] = rr.Refunds / rr.Revenue * 100
md("Returns by category", rr)
out.append(f"Total returns = {len(r):,}; total refunds = {money(r.RefundAmount.sum())}; overall return rate = {len(r)/len(s):.2%} of order lines. Most common reason = {r.Reason.mode()[0]}.\n")
tt = t.merge(s.groupby(["Year", "StoreID", "Category"]).LineTotal.sum().reset_index().rename(columns={"LineTotal": "Actual"}), how="left")
ta = t.groupby("Year").TargetRevenue.sum().to_frame("Target"); ta["Actual"] = y.Revenue; ta["Attainment %"] = ta.Actual / ta.Target * 100
md("Target vs actual by year (targets include Nov–Dec 2026 with no actuals)", ta)
inv["SnapshotDate"] = pd.to_datetime(inv.SnapshotDate)
last = inv[inv.SnapshotDate == inv.SnapshotDate.max()].UnitsOnHand.sum(); first = inv[inv.SnapshotDate == "2026-01-31"].UnitsOnHand.sum()
out.append(f"**Inventory (semi-additive):** units on hand at 2026-10-31 = {last:,}; at 2026-01-31 = {first:,}; naive SUM over all snapshots = {inv.UnitsOnHand.sum():,} (wrong, which is the point). WEB share of 2026-10-31 units = {inv[(inv.SnapshotDate == inv.SnapshotDate.max()) & (inv.StoreID == 'WEB')].UnitsOnHand.sum() / last:.1%}.\n")
out.append(f"**Employees:** {len(emp)} total; {emp.Title.str.startswith('Regional Manager').sum()} regional managers; {(emp.Title == 'Store Manager').sum()} store managers; deepest hierarchy depth = 5 (CEO → VP → Regional Manager → Store Manager → Associate).\n")
rm = emp[emp.Title.str.startswith("Regional Manager")][["FullName", "Email", "Region"]]
md("Regional managers (RLS test users)", rm.set_index("FullName"), fmt="")
out.append("\n## Level 3 facts\n")
w = web.groupby("Device").agg(Sessions=("SessionID", "count"), ConvRate=("Converted", "mean"), Revenue=("RevenueAttributed", "sum")); w["ConvRate"] *= 100
md("Web sessions by device (ConvRate in %)", w)
wc = web.groupby("Channel").agg(Sessions=("SessionID", "count"), ConvRate=("Converted", "mean")); wc["ConvRate"] *= 100
md("Web sessions by channel", wc)
out.append(f"Total sessions = {len(web):,}; identified (CustomerID present) = {web.CustomerID.notna().sum():,} ({web.CustomerID.notna().mean():.1%}); overall conversion = {web.Converted.mean():.2%}; attributed revenue = {money(web.RevenueAttributed.sum())}.\n")
# cohort / customer analytics
first_order = s.groupby("CustomerID").OrderDate.min(); orders_per = s.groupby("CustomerID").OrderID.nunique()
out.append(f"**Customer analytics:** customers with ≥2 orders = {(orders_per >= 2).sum():,} ({(orders_per >= 2).mean():.1%} of buyers); average orders per buyer = {orders_per.mean():.2f}; customers whose first order was in 2025 = {(first_order.dt.year == 2025).sum():,}. Average basket size (lines per order) = {len(s)/s.OrderID.nunique():.2f}.\n")
# ABC
pr = s.groupby("ProductID").LineTotal.sum().sort_values(ascending=False); cum = pr.cumsum() / pr.sum()
out.append(f"**ABC classification (by revenue):** A (top 70%) = {(cum <= 0.7).sum()} products; B (70–90%) = {((cum > 0.7) & (cum <= 0.9)).sum()}; C (rest) = {(cum > 0.9).sum()}.\n")
open(os.path.join(os.path.dirname(__file__), "..", "REFERENCE_NUMBERS.md"), "w").write("\n".join(out))
print("wrote REFERENCE_NUMBERS.md")
