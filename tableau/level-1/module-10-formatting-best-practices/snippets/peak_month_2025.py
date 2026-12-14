# Lab 10, Part F: find Meridian's peak revenue month in 2025.
# Run from the repo root:  python3 -I tableau/level-1/module-10-formatting-best-practices/snippets/peak_month_2025.py
# Method: SUM(LineTotal) grouped by the calendar month of OrderDate, 2025 only, then take the maximum.
import csv
from collections import defaultdict

revenue_by_month = defaultdict(float)
with open("shared-data/data/L1-core/sales_all.csv", newline="") as f:
    for row in csv.DictReader(f):
        if row["OrderDate"].startswith("2025"):
            revenue_by_month[row["OrderDate"][:7]] += float(row["LineTotal"])

for month in sorted(revenue_by_month):
    print(month, f"{revenue_by_month[month]:,.2f}")

peak = max(revenue_by_month, key=revenue_by_month.get)
print("Peak month of 2025:", peak, f"${revenue_by_month[peak]:,.2f}")
# Expected: 2025-07  $1,590,105.83
