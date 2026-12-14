"""Compute the Lab 07 checkpoint values from the Meridian data.

Run from the repo root:
    python3 powerbi/level-2/module-07-table-functions-patterns/snippets/expected_values.py
Requires pandas.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
CORE = ROOT / "shared-data" / "data" / "L1-core"

sales = pd.read_csv(CORE / "sales_all.csv", parse_dates=["OrderDate"])
products = pd.read_csv(CORE / "products.csv")
stores = pd.read_csv(CORE / "stores.csv")

d = sales["OrderDate"]
sales["Year"] = d.dt.year


def money(x):
    return f"{x:,.2f}"


def window(start, end):
    return sales[(d >= start) & (d <= end)]["LineTotal"].sum()


print("== Part A: Time Calculations (Total Revenue) ==")
by_year = sales.groupby("Year")["LineTotal"].sum()
for y in by_year.index:
    py = by_year.get(y - 1)
    yoy = f"{(by_year[y] / py - 1) * 100:.2f}%" if py else "blank"
    print(f"{y}: Current {money(by_year[y])}  PY {money(py) if py else 'blank'}  YoY {yoy}")
print("2025 FYTD at year level (Oct-Dec 2025 = Q4 2025):", money(window("2025-10-01", "2025-12-31")))
print("2025 YTD to 30 June:", money(window("2025-01-01", "2025-06-30")),
      " same period 2024:", money(window("2024-01-01", "2024-06-30")),
      f" YoY {(window('2025-01-01', '2025-06-30') / window('2024-01-01', '2024-06-30') - 1) * 100:.2f}%")
print("Rolling 12M ending 2026-10-31:", money(window("2025-11-01", "2026-10-31")))
units = sales.groupby("Year")["Quantity"].sum()
print(f"Units 2025 {units[2025]:,} PY {units[2024]:,} YoY {(units[2025] / units[2024] - 1) * 100:.2f}%")

print("\n== Part C: Discount Scenario ==")
gross = (sales["Quantity"] * sales["UnitPrice"]).sum()
actual = sales["LineTotal"].sum()
for pct in (0.0, 0.10, 0.30):
    proj = gross * (1 - pct)
    print(f"{pct:>4.0%}: Projected {money(proj)}  Delta vs actual {money(proj - actual)}")
print("Gross (undiscounted):", money(gross), " Actual:", money(actual),
      f" Avg line discount {sales['Discount'].mean() * 100:.2f}%")

print("\n== Part D: Region Selector ==")
m = sales.merge(stores[["StoreID", "Region"]], on="StoreID")
by_region = m.groupby("Region")["LineTotal"].sum()
print(by_region.map(money).to_string())
print("West + East:", money(by_region["West"] + by_region["East"]))

print("\n== Part E: table functions ==")
mp = sales.merge(products[["ProductID", "ProductName", "Category"]], on="ProductID")
grid = mp.groupby(["Category", "Year"])["LineTotal"].sum()
print("SUMMARIZECOLUMNS rows:", len(grid), " Water Sports 2025:", money(grid[("Water Sports", 2025)]))
cat = mp.groupby("Category")["LineTotal"].sum().sort_values(ascending=False)
print("Share:", (cat / actual * 100).round(2).to_string())
top10 = mp.groupby("ProductName")["LineTotal"].sum().sort_values(ascending=False).head(10)
print("Top 10 products:")
print(top10.map(money).to_string())
