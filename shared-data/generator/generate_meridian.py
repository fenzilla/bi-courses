#!/usr/bin/env python3
"""
Meridian Outfitters synthetic dataset generator.

Produces every data file used by the Power BI, Tableau and Claude Architect courses.
Deterministic (fixed seed). Run:  python3 generate_meridian.py --out ../data

Levels:
  L1 core:   products, stores, customers (3 regional files with different layouts),
             sales (monthly folder + combined), date table, planted-messy variants
  L2 adds:   returns, targets, inventory snapshots, employees
  L3 adds:   web sessions (large), store geo (GeoJSON), exchange rates
Also writes: meridian.db (SQLite, clean tables), meridian_core.xlsx, DATA_DICTIONARY.md
"""
import argparse, json, os, sqlite3, random
from datetime import date, datetime, timedelta
import numpy as np
import pandas as pd
from faker import Faker

SEED = 20260101
rng = np.random.default_rng(SEED)
random.seed(SEED)
fake = Faker("en_US")
Faker.seed(SEED)

START = date(2022, 1, 1)
END = date(2026, 10, 31)

# ----------------------------------------------------------------------------- reference data
CATEGORIES = {
    "Camping":     ["Tents", "Sleeping Bags", "Sleeping Pads", "Camp Kitchen", "Lanterns & Lighting"],
    "Hiking":      ["Daypacks", "Backpacks", "Trekking Poles", "Hydration", "Navigation"],
    "Climbing":    ["Harnesses", "Ropes", "Carabiners & Hardware", "Climbing Shoes", "Helmets"],
    "Water Sports":["Kayaks", "Paddleboards", "Paddles", "PFDs", "Dry Bags"],
    "Apparel":     ["Jackets", "Base Layers", "Pants & Shorts", "Fleece", "Rainwear"],
    "Footwear":    ["Hiking Boots", "Trail Runners", "Sandals", "Approach Shoes", "Winter Boots"],
    "Accessories": ["Headlamps", "Knives & Tools", "Water Bottles", "Sunglasses", "Gloves & Hats"],
}
BRANDS = ["Meridian", "Summit Ridge", "NorthForge", "Cascadia Gear", "TrailWorks", "Aurora", "Granite Peak", "Blue Fjord"]
# price band per category: (cost_low, cost_high)
COST_BAND = {"Camping": (15, 260), "Hiking": (10, 180), "Climbing": (8, 220), "Water Sports": (20, 700),
             "Apparel": (12, 160), "Footwear": (25, 150), "Accessories": (4, 90)}
# seasonality multiplier by month index (1..12), per category
SEASON = {
    "Camping":      [0.5, 0.5, 0.7, 0.9, 1.2, 1.5, 1.6, 1.4, 1.0, 0.7, 0.8, 1.1],
    "Hiking":       [0.6, 0.6, 0.8, 1.0, 1.2, 1.4, 1.5, 1.4, 1.2, 0.9, 0.8, 1.1],
    "Climbing":     [0.8, 0.8, 1.0, 1.1, 1.2, 1.2, 1.1, 1.1, 1.2, 1.1, 0.9, 1.1],
    "Water Sports": [0.3, 0.3, 0.5, 0.9, 1.5, 2.0, 2.1, 1.7, 0.9, 0.4, 0.3, 0.5],
    "Apparel":      [1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 1.2, 1.4, 1.5, 1.8],
    "Footwear":     [0.8, 0.8, 1.0, 1.2, 1.2, 1.2, 1.1, 1.1, 1.2, 1.1, 1.0, 1.3],
    "Accessories":  [0.8, 0.8, 0.9, 1.0, 1.1, 1.2, 1.2, 1.1, 1.0, 1.0, 1.2, 1.9],
}
RETURN_REASONS = ["Wrong size", "Defective", "Changed mind", "Not as described", "Arrived late", "Duplicate order"]
RETURN_RATE = {"Apparel": 0.14, "Footwear": 0.16, "Camping": 0.05, "Hiking": 0.06, "Climbing": 0.03, "Water Sports": 0.04, "Accessories": 0.05}

REGIONS = {
    "West":    ["WA", "OR", "CA", "NV", "ID", "UT", "AZ"],
    "Mountain":["CO", "MT", "WY", "NM"],
    "Central": ["TX", "MN", "IL", "MO", "WI", "MI", "OH"],
    "East":    ["NY", "MA", "PA", "VA", "NC", "GA", "FL", "VT", "ME"],
}
STATE_REGION = {s: r for r, ss in REGIONS.items() for s in ss}
STORE_CITIES = [
    # (city, state, lat, lon)
    ("Seattle", "WA", 47.6062, -122.3321), ("Portland", "OR", 45.5152, -122.6784), ("Bend", "OR", 44.0582, -121.3153),
    ("San Francisco", "CA", 37.7749, -122.4194), ("Sacramento", "CA", 38.5816, -121.4944), ("Los Angeles", "CA", 34.0522, -118.2437),
    ("San Diego", "CA", 32.7157, -117.1611), ("Reno", "NV", 39.5296, -119.8138), ("Boise", "ID", 43.6150, -116.2023),
    ("Salt Lake City", "UT", 40.7608, -111.8910), ("Flagstaff", "AZ", 35.1983, -111.6513), ("Tucson", "AZ", 32.2226, -110.9747),
    ("Denver", "CO", 39.7392, -104.9903), ("Boulder", "CO", 40.0150, -105.2705), ("Colorado Springs", "CO", 38.8339, -104.8214),
    ("Bozeman", "MT", 45.6770, -111.0429), ("Jackson", "WY", 43.4799, -110.7624), ("Santa Fe", "NM", 35.6870, -105.9378),
    ("Austin", "TX", 30.2672, -97.7431), ("Dallas", "TX", 32.7767, -96.7970), ("Minneapolis", "MN", 44.9778, -93.2650),
    ("Chicago", "IL", 41.8781, -87.6298), ("St. Louis", "MO", 38.6270, -90.1994), ("Madison", "WI", 43.0731, -89.4012),
    ("Grand Rapids", "MI", 42.9634, -85.6681), ("Columbus", "OH", 39.9612, -82.9988),
    ("New York", "NY", 40.7128, -74.0060), ("Albany", "NY", 42.6526, -73.7562), ("Boston", "MA", 42.3601, -71.0589),
    ("Pittsburgh", "PA", 40.4406, -79.9959), ("Philadelphia", "PA", 39.9526, -75.1652), ("Richmond", "VA", 37.5407, -77.4360),
    ("Asheville", "NC", 35.5951, -82.5515), ("Charlotte", "NC", 35.2271, -80.8431), ("Atlanta", "GA", 33.7490, -84.3880),
    ("Orlando", "FL", 28.5383, -81.3792), ("Burlington", "VT", 44.4759, -73.2121), ("Portland", "ME", 43.6591, -70.2568),
    ("Tampa", "FL", 27.9506, -82.4572),
]
STORE_FORMATS = ["Flagship", "Standard", "Outlet"]


def d2s(d):  # date -> iso string
    return d.isoformat()


# ----------------------------------------------------------------------------- products
def make_products(n=320):
    rows = []
    pid = 1000
    adjectives = ["Ultralight", "Pro", "Trail", "Alpine", "Summit", "Ridge", "Storm", "Classic", "Expedition", "Lite", "Thermal", "Granite"]
    for cat, subs in CATEGORIES.items():
        per_sub = n // sum(len(s) for s in CATEGORIES.values())
        for sub in subs:
            for _ in range(per_sub + rng.integers(0, 3)):
                pid += 1
                lo, hi = COST_BAND[cat]
                cost = round(float(rng.uniform(lo, hi)), 2)
                markup = float(rng.uniform(1.6, 2.4))
                price = round(cost * markup / 5) * 5 - 0.01 if cost * markup > 20 else round(cost * markup, 2)
                brand = rng.choice(BRANDS, p=[0.30, 0.12, 0.12, 0.1, 0.1, 0.1, 0.08, 0.08])
                name = f"{rng.choice(adjectives)} {sub[:-1] if sub.endswith('s') and not sub.endswith('ss') else sub} {rng.integers(10, 99) * 10}"
                launch = START + timedelta(days=int(rng.integers(-900, 1200)))
                status = "Discontinued" if rng.random() < 0.08 else "Active"
                rows.append({
                    "ProductID": pid,
                    "SKU": f"MO-{cat[:3].upper()}-{pid}",
                    "ProductName": name,
                    "Category": cat,
                    "Subcategory": sub,
                    "Brand": brand,
                    "Color": rng.choice(["Black", "Forest Green", "Slate Blue", "Ember Orange", "Sand", "Charcoal", "Glacier White", "Burgundy"]),
                    "Size": rng.choice(["XS", "S", "M", "L", "XL", "One Size"]) if cat in ("Apparel", "Footwear") else "One Size",
                    "UnitCost": cost,
                    "ListPrice": round(price, 2),
                    "Weight_g": int(rng.integers(50, 12000)),
                    "LaunchDate": d2s(launch),
                    "Status": status,
                })
    return pd.DataFrame(rows)


def mess_up_products(df):
    """Planted problems for the Power Query / Tableau prep modules."""
    m = df.copy()
    m = m.astype({"UnitCost": "object", "ListPrice": "object"})
    # inconsistent casing and whitespace in Category
    idx = rng.choice(m.index, 40, replace=False)
    m.loc[idx[:15], "Category"] = m.loc[idx[:15], "Category"].str.upper()
    m.loc[idx[15:30], "Category"] = m.loc[idx[15:30], "Category"].str.lower()
    m.loc[idx[30:], "Category"] = m.loc[idx[30:], "Category"] + "  "
    # trailing spaces in names
    idx2 = rng.choice(m.index, 25, replace=False)
    m.loc[idx2, "ProductName"] = "  " + m.loc[idx2, "ProductName"] + " "
    # N/A strings in cost
    idx3 = rng.choice(m.index, 12, replace=False)
    m.loc[idx3, "UnitCost"] = "N/A"
    # price stored as text with $ sign
    idx4 = rng.choice(m.index, 30, replace=False)
    m.loc[idx4, "ListPrice"] = m.loc[idx4, "ListPrice"].map(lambda v: f"${v}")
    # duplicate rows
    dups = m.sample(18, random_state=1)
    m = pd.concat([m, dups], ignore_index=True)
    # a combined "Color/Size" column instead of two
    m["Color/Size"] = m["Color"] + " / " + m["Size"]
    m = m.drop(columns=["Color", "Size"])
    # rename headers awkwardly and add 2 junk header rows (written in writer)
    m = m.rename(columns={"ProductID": "Product Id", "ProductName": "Product Name", "UnitCost": "Unit Cost ($)", "ListPrice": "List Price"})
    return m.sample(frac=1, random_state=2).reset_index(drop=True)


# ----------------------------------------------------------------------------- stores
def make_stores():
    rows = []
    for i, (city, st, lat, lon) in enumerate(STORE_CITIES, start=1):
        sid = f"S{i:03d}"
        fmt = rng.choice(STORE_FORMATS, p=[0.15, 0.65, 0.2])
        open_d = date(2008, 1, 1) + timedelta(days=int(rng.integers(0, 365 * 17)))
        if i in (37, 38, 39):  # stores opened mid-period for "new store" analysis
            open_d = date(2024, 3, 1) + timedelta(days=int(rng.integers(0, 500)))
        rows.append({
            "StoreID": sid, "StoreName": f"Meridian {city}", "Channel": "Store", "Format": fmt,
            "City": city, "State": st, "Region": STATE_REGION[st], "Country": "USA",
            "OpenDate": d2s(open_d), "SquareFeet": int(rng.integers(3500, 22000)) if fmt != "Outlet" else int(rng.integers(2500, 6000)),
            "Latitude": lat, "Longitude": lon,
        })
    rows.append({"StoreID": "WEB", "StoreName": "meridianoutfitters.com", "Channel": "Online", "Format": "Online",
                 "City": "Denver", "State": "CO", "Region": "Online", "Country": "USA", "OpenDate": "2012-05-01",
                 "SquareFeet": 0, "Latitude": 39.7392, "Longitude": -104.9903})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- customers
def make_customers(n=24000):
    rows = []
    states = list(STATE_REGION.keys())
    weights = np.array([3 if s in ("CA", "TX", "NY", "CO", "WA", "FL") else 1 for s in states], dtype=float)
    weights /= weights.sum()
    for i in range(1, n + 1):
        st = rng.choice(states, p=weights)
        gender = rng.choice(["F", "M", "Other"], p=[0.48, 0.49, 0.03])
        first = fake.first_name_female() if gender == "F" else fake.first_name_male() if gender == "M" else fake.first_name()
        last = fake.last_name()
        birth = date(1950, 1, 1) + timedelta(days=int(rng.integers(0, 365 * 57)))
        join = date(2012, 1, 1) + timedelta(days=int(rng.integers(0, (END - date(2012, 1, 1)).days)))
        rows.append({
            "CustomerID": f"C{i:06d}", "FirstName": first, "LastName": last,
            "Email": f"{first.lower()}.{last.lower()}{rng.integers(1,999)}@{rng.choice(['example.com','mail.example.org','inbox.example.net'])}",
            "Gender": gender, "BirthDate": d2s(birth), "City": fake.city(), "State": st, "Region": STATE_REGION[st],
            "JoinDate": d2s(join),
            "LoyaltyTier": rng.choice(["None", "Bronze", "Silver", "Gold"], p=[0.45, 0.3, 0.17, 0.08]),
            "Segment": rng.choice(["Weekend Warrior", "Serious Enthusiast", "Family Camper", "Urban Casual", "Professional Guide"],
                                  p=[0.35, 0.2, 0.2, 0.2, 0.05]),
            "MarketingOptIn": bool(rng.random() < 0.6),
        })
    return pd.DataFrame(rows)


def split_customers_regionally(cust):
    """Three regional extracts with deliberately different layouts (Module 4 merge/append lab)."""
    west = cust[cust.Region.isin(["West", "Mountain"])].copy()
    central = cust[cust.Region == "Central"].copy()
    east = cust[cust.Region == "East"].copy()
    # West: clean, FirstName/LastName, ISO dates
    west_out = west[["CustomerID", "FirstName", "LastName", "Email", "Gender", "BirthDate", "City", "State", "JoinDate", "LoyaltyTier", "Segment", "MarketingOptIn"]]
    # Central: FullName combined, US date format, different column order, tier lowercase
    central_out = pd.DataFrame({
        "Cust ID": central.CustomerID,
        "Full Name": central.FirstName + " " + central.LastName,
        "E-mail": central.Email,
        "Joined": pd.to_datetime(central.JoinDate).dt.strftime("%m/%d/%Y"),
        "DOB": pd.to_datetime(central.BirthDate).dt.strftime("%m/%d/%Y"),
        "City": central.City, "ST": central.State,
        "Tier": central.LoyaltyTier.str.lower(),
        "Segment": central.Segment,
        "Gender": central.Gender,
        "Opt In": central.MarketingOptIn.map({True: "Y", False: "N"}),
    })
    # East: "Last, First" name, dates as text dd-Mon-yyyy, tier as numeric code
    tier_code = {"None": 0, "Bronze": 1, "Silver": 2, "Gold": 3}
    east_out = pd.DataFrame({
        "customer_id": east.CustomerID,
        "customer_name": east.LastName + ", " + east.FirstName,
        "email": east.Email,
        "gender": east.Gender,
        "birth_date": pd.to_datetime(east.BirthDate).dt.strftime("%d-%b-%Y"),
        "city": east.City, "state": east.State,
        "join_date": pd.to_datetime(east.JoinDate).dt.strftime("%d-%b-%Y"),
        "loyalty_tier_code": east.LoyaltyTier.map(tier_code),
        "segment": east.Segment,
        "marketing_opt_in": east.MarketingOptIn.astype(int),
    })
    return west_out, central_out, east_out


# ----------------------------------------------------------------------------- sales
def make_sales(products, stores, customers, target_rows=250000):
    """Order lines across the date range with seasonality, growth, store openings."""
    prod = products[products.Status == "Active"].reset_index(drop=True)
    prod_all = products.reset_index(drop=True)
    cats = prod_all.Category.values
    store_ids = stores.StoreID.values
    store_open = pd.to_datetime(stores.OpenDate).dt.date.values
    cust_ids = customers.CustomerID.values
    cust_join = pd.to_datetime(customers.JoinDate).dt.date.values

    days = pd.date_range(START, END, freq="D")
    n_days = len(days)
    # daily volume weights: growth 12%/yr, weekend bump, seasonality via category mix later
    growth = np.array([(1.12 ** ((d - pd.Timestamp(START)).days / 365.0)) for d in days])
    dow = np.array([1.35 if d.dayofweek >= 5 else 1.0 for d in days])
    month_season = np.array([np.mean([SEASON[c][d.month - 1] for c in SEASON]) for d in days])
    holiday = np.array([1.8 if (d.month == 11 and d.day >= 24) or (d.month == 12 and d.day <= 23) else 1.0 for d in days])
    w = growth * dow * month_season * holiday
    w /= w.sum()
    # number of orders per day
    total_orders = int(target_rows / 2.3)
    orders_per_day = rng.multinomial(total_orders, w)

    rows = []
    order_no = 100000
    promo_codes = ["", "", "", "", "", "SPRING10", "SUMMER15", "FALL10", "BF25", "LOYAL5"]
    for di, d in enumerate(days):
        dd = d.date()
        n_orders = orders_per_day[di]
        if n_orders == 0:
            continue
        # category weights this month
        cat_w = np.array([SEASON[c][d.month - 1] for c in cats])
        cat_w /= cat_w.sum()
        # stores open on this date
        open_mask = store_open <= dd
        open_stores = store_ids[open_mask]
        # online share grows over time: 35% -> 50%
        online_share = 0.35 + 0.15 * ((dd - START).days / (END - START).days)
        for _ in range(n_orders):
            order_no += 1
            if rng.random() < online_share:
                sid = "WEB"
            else:
                sid = rng.choice(open_stores[open_stores != "WEB"])
            # customer joined before order date (approx: pick, retry a couple times)
            for _try in range(3):
                ci = rng.integers(0, len(cust_ids))
                if cust_join[ci] <= dd:
                    break
            cid = cust_ids[ci]
            n_lines = int(rng.choice([1, 1, 1, 2, 2, 3, 4], p=[0.3, 0.2, 0.1, 0.18, 0.1, 0.08, 0.04]))
            ship_days = int(rng.choice([0, 1, 2, 3, 4, 5, 7], p=[0.1, 0.25, 0.3, 0.15, 0.1, 0.06, 0.04])) if sid == "WEB" else 0
            promo = rng.choice(promo_codes)
            line_ids = rng.choice(len(prod_all), n_lines, replace=False, p=cat_w)
            for li, pi in enumerate(line_ids, start=1):
                p = prod_all.iloc[pi]
                qty = int(rng.choice([1, 1, 1, 1, 2, 2, 3], p=[0.4, 0.2, 0.1, 0.1, 0.1, 0.06, 0.04]))
                disc = 0.0
                if promo == "BF25": disc = 0.25
                elif promo in ("SUMMER15",): disc = 0.15
                elif promo in ("SPRING10", "FALL10"): disc = 0.10
                elif promo == "LOYAL5": disc = 0.05
                elif rng.random() < 0.08: disc = float(rng.choice([0.1, 0.2, 0.3]))
                unit_price = float(p.ListPrice)
                line_total = round(qty * unit_price * (1 - disc), 2)
                rows.append((
                    f"SO-{order_no}", f"SO-{order_no}-{li}", d2s(dd), d2s(dd + timedelta(days=ship_days)),
                    cid, int(p.ProductID), sid, qty, unit_price, disc, line_total,
                    round(qty * float(p.UnitCost), 2), promo,
                ))
    sales = pd.DataFrame(rows, columns=["OrderID", "OrderLineID", "OrderDate", "ShipDate", "CustomerID", "ProductID",
                                        "StoreID", "Quantity", "UnitPrice", "Discount", "LineTotal", "LineCost", "PromoCode"])
    return sales


# ----------------------------------------------------------------------------- level 2
def make_returns(sales, products):
    cat = products.set_index("ProductID").Category
    s = sales.copy()
    s["Category"] = s.ProductID.map(cat)
    s["rr"] = s.Category.map(RETURN_RATE)
    mask = rng.random(len(s)) < s.rr
    r = s[mask].copy()
    r["ReturnID"] = [f"RT-{i:07d}" for i in range(1, len(r) + 1)]
    r["ReturnDate"] = (pd.to_datetime(r.ShipDate) + pd.to_timedelta(rng.integers(2, 35, len(r)), unit="D")).dt.strftime("%Y-%m-%d")
    r["ReturnQuantity"] = np.minimum(r.Quantity, rng.integers(1, 3, len(r)))
    r["Reason"] = rng.choice(RETURN_REASONS, len(r), p=[0.35, 0.2, 0.2, 0.12, 0.08, 0.05])
    r["RefundAmount"] = (r.ReturnQuantity * r.UnitPrice * (1 - r.Discount)).round(2)
    r["Condition"] = rng.choice(["Resellable", "Damaged", "Open Box"], len(r), p=[0.6, 0.15, 0.25])
    r = r[pd.to_datetime(r.ReturnDate) <= pd.Timestamp(END)]
    return r[["ReturnID", "OrderLineID", "ReturnDate", "StoreID", "ProductID", "CustomerID", "ReturnQuantity", "Reason", "Condition", "RefundAmount"]].reset_index(drop=True)


def make_targets(sales, products, stores):
    cat = products.set_index("ProductID").Category
    s = sales.copy()
    s["Category"] = s.ProductID.map(cat)
    s["Year"] = pd.to_datetime(s.OrderDate).dt.year
    s["Month"] = pd.to_datetime(s.OrderDate).dt.month
    agg = s.groupby(["Year", "Month", "StoreID", "Category"], as_index=False).LineTotal.sum()
    # target = last year's actual * growth factor, noisy; for 2022 use own actual * 0.95 noise
    agg["TargetRevenue"] = (agg.LineTotal * rng.uniform(0.92, 1.18, len(agg))).round(0)
    # fill a full grid for 2023..2026 incl. months after END (forward targets)
    grid = []
    for y in range(2022, 2027):
        for m in range(1, 13):
            if date(y, m, 1) > date(2026, 12, 1):
                continue
            for sid in stores.StoreID:
                for c in CATEGORIES:
                    grid.append((y, m, sid, c))
    g = pd.DataFrame(grid, columns=["Year", "Month", "StoreID", "Category"])
    g = g.merge(agg[["Year", "Month", "StoreID", "Category", "TargetRevenue"]], how="left")
    med = agg.groupby(["StoreID", "Category"]).TargetRevenue.median()
    g["TargetRevenue"] = g.apply(lambda r: r.TargetRevenue if pd.notna(r.TargetRevenue) else med.get((r.StoreID, r.Category), 2000) * 1.1, axis=1).round(0)
    g["TargetDate"] = pd.to_datetime(dict(year=g.Year, month=g.Month, day=1)).dt.strftime("%Y-%m-%d")
    return g[["TargetDate", "Year", "Month", "StoreID", "Category", "TargetRevenue"]]


def make_inventory(products, stores, sales):
    """Month-end snapshots (semi-additive) for a subset of products per store."""
    month_ends = pd.date_range(START, END, freq="ME")
    pids = products.ProductID.values
    rows = []
    for sid in stores.StoreID:
        sub = rng.choice(pids, 60, replace=False) if sid != "WEB" else rng.choice(pids, 200, replace=False)
        base = rng.integers(5, 80, len(sub)) if sid != "WEB" else rng.integers(50, 600, len(sub))
        for me in month_ends:
            noise = rng.integers(-8, 9, len(sub))
            season = 1 + 0.4 * np.sin((me.month - 3) / 12 * 2 * np.pi)
            units = np.clip((base * season + noise).astype(int), 0, None)
            for p, u, b in zip(sub, units, base):
                rows.append((me.strftime("%Y-%m-%d"), sid, int(p), int(u), int(b * 0.3)))
    return pd.DataFrame(rows, columns=["SnapshotDate", "StoreID", "ProductID", "UnitsOnHand", "ReorderPoint"])


def make_employees(stores):
    rows = []
    eid = 1
    # executives
    ceo = eid; rows.append({"EmployeeID": f"E{eid:04d}", "FullName": "Dana Whitfield", "Email": "dana.whitfield@meridianoutfitters.example", "Title": "Chief Executive Officer", "Department": "Executive", "StoreID": None, "Region": "All", "ManagerID": None, "HireDate": "2008-02-11"}); eid += 1
    vp = eid; rows.append({"EmployeeID": f"E{eid:04d}", "FullName": "Marcus Oyelaran", "Email": "marcus.oyelaran@meridianoutfitters.example", "Title": "VP Retail Operations", "Department": "Operations", "StoreID": None, "Region": "All", "ManagerID": f"E{ceo:04d}", "HireDate": "2010-06-01"}); eid += 1
    region_mgr = {}
    for reg in list(REGIONS) + ["Online"]:
        name = fake.name()
        rows.append({"EmployeeID": f"E{eid:04d}", "FullName": name, "Email": name.lower().replace(" ", ".").replace("'", "") + "@meridianoutfitters.example",
                     "Title": f"Regional Manager - {reg}", "Department": "Operations", "StoreID": None, "Region": reg,
                     "ManagerID": f"E{vp:04d}", "HireDate": d2s(date(2012, 1, 1) + timedelta(days=int(rng.integers(0, 3000))))})
        region_mgr[reg] = f"E{eid:04d}"; eid += 1
    store_mgr = {}
    for _, s in stores.iterrows():
        name = fake.name()
        rows.append({"EmployeeID": f"E{eid:04d}", "FullName": name, "Email": name.lower().replace(" ", ".").replace("'", "") + "@meridianoutfitters.example",
                     "Title": "Store Manager" if s.StoreID != "WEB" else "E-commerce Manager", "Department": "Retail", "StoreID": s.StoreID, "Region": s.Region,
                     "ManagerID": region_mgr[s.Region], "HireDate": d2s(max(date(2010, 1, 1), datetime.strptime(s.OpenDate, "%Y-%m-%d").date()) + timedelta(days=int(rng.integers(0, 400))))})
        store_mgr[s.StoreID] = f"E{eid:04d}"; eid += 1
        for _ in range(int(rng.integers(3, 9))):
            name = fake.name()
            rows.append({"EmployeeID": f"E{eid:04d}", "FullName": name, "Email": name.lower().replace(" ", ".").replace("'", "") + "@meridianoutfitters.example",
                         "Title": rng.choice(["Sales Associate", "Senior Sales Associate", "Gear Specialist", "Assistant Manager"], p=[0.5, 0.2, 0.2, 0.1]),
                         "Department": "Retail", "StoreID": s.StoreID, "Region": s.Region, "ManagerID": store_mgr[s.StoreID],
                         "HireDate": d2s(date(2015, 1, 1) + timedelta(days=int(rng.integers(0, 4000))))})
            eid += 1
    emp = pd.DataFrame(rows)
    return emp, store_mgr


# ----------------------------------------------------------------------------- level 3
def make_web_sessions(customers, products, n=300000):
    days = pd.date_range(date(2025, 1, 1), END, freq="D")
    w = np.array([1.3 if d.dayofweek >= 5 else 1.0 for d in days]) * np.array([1 + 0.5 * (d.month in (6, 7, 11, 12)) for d in days])
    w /= w.sum()
    day_idx = rng.choice(len(days), n, p=w)
    secs = rng.integers(0, 86400, n)
    ts = pd.to_datetime(days[day_idx]) + pd.to_timedelta(secs, unit="s")
    known = rng.random(n) < 0.42
    cust = np.where(known, rng.choice(customers.CustomerID.values, n), "")
    df = pd.DataFrame({
        "SessionID": [f"WS-{i:08d}" for i in range(1, n + 1)],
        "SessionStart": ts.strftime("%Y-%m-%d %H:%M:%S"),
        "CustomerID": cust,
        "Device": rng.choice(["Mobile", "Desktop", "Tablet"], n, p=[0.58, 0.35, 0.07]),
        "Channel": rng.choice(["Organic Search", "Paid Search", "Email", "Social", "Direct", "Referral"], n, p=[0.3, 0.2, 0.15, 0.15, 0.15, 0.05]),
        "LandingCategory": rng.choice(list(CATEGORIES), n),
        "PagesViewed": rng.geometric(0.25, n),
        "DurationSeconds": rng.integers(5, 1800, n),
        "AddedToCart": rng.random(n) < 0.18,
    })
    df["Converted"] = df.AddedToCart & (rng.random(n) < 0.35)
    df["RevenueAttributed"] = np.where(df.Converted, (rng.uniform(25, 400, n)).round(2), 0.0)
    return df.sort_values("SessionStart").reset_index(drop=True)


def make_exchange_rates():
    days = pd.date_range(START, END, freq="D")
    base = {"EUR": 0.92, "GBP": 0.79, "CAD": 1.35, "AUD": 1.5, "JPY": 145.0}
    rows = []
    for cur, b in base.items():
        walk = np.cumsum(rng.normal(0, 0.0025, len(days)))
        rate = b * (1 + walk)
        for d, r in zip(days, rate):
            rows.append((d.strftime("%Y-%m-%d"), "USD", cur, round(float(r), 4)))
    return pd.DataFrame(rows, columns=["RateDate", "FromCurrency", "ToCurrency", "Rate"])


def make_store_geojson(stores):
    feats = []
    for _, s in stores.iterrows():
        if s.StoreID == "WEB":
            continue
        feats.append({"type": "Feature", "geometry": {"type": "Point", "coordinates": [s.Longitude, s.Latitude]},
                      "properties": {"StoreID": s.StoreID, "StoreName": s.StoreName, "Region": s.Region, "Format": s.Format}})
    return {"type": "FeatureCollection", "features": feats}


def make_date_table():
    days = pd.date_range(START, date(2026, 12, 31), freq="D")
    df = pd.DataFrame({"Date": days})
    df["DateKey"] = df.Date.dt.strftime("%Y%m%d").astype(int)
    df["Year"] = df.Date.dt.year
    df["Quarter"] = "Q" + df.Date.dt.quarter.astype(str)
    df["YearQuarter"] = df.Year.astype(str) + "-" + df.Quarter
    df["MonthNumber"] = df.Date.dt.month
    df["MonthName"] = df.Date.dt.strftime("%B")
    df["MonthShort"] = df.Date.dt.strftime("%b")
    df["YearMonth"] = df.Date.dt.strftime("%Y-%m")
    df["DayOfWeek"] = df.Date.dt.dayofweek + 1
    df["DayName"] = df.Date.dt.strftime("%A")
    df["IsWeekend"] = df.DayOfWeek >= 6
    # Meridian fiscal year starts 1 October
    df["FiscalYear"] = np.where(df.MonthNumber >= 10, df.Year + 1, df.Year)
    df["FiscalQuarter"] = "FQ" + (((df.MonthNumber - 10) % 12) // 3 + 1).astype(str)
    df["Date"] = df.Date.dt.strftime("%Y-%m-%d")
    return df


# ----------------------------------------------------------------------------- writers
def write_csv(df, path, **kw):
    df.to_csv(path, index=False, **kw)
    print(f"  {os.path.relpath(path):60s} {len(df):>9,} rows")


def main(out):
    os.makedirs(out, exist_ok=True)
    for sub in ["L1-core", "L1-core/sales_monthly", "L1-core/customers_regional", "L1-core/messy", "L2-analyst", "L3-enterprise", "database"]:
        os.makedirs(os.path.join(out, sub), exist_ok=True)

    print("Generating reference tables...")
    products = make_products()
    stores = make_stores()
    customers = make_customers()
    dates = make_date_table()
    print("Generating sales (this takes a minute)...")
    sales = make_sales(products, stores, customers)
    print(f"  sales rows: {len(sales):,}")

    # ---- L1 core
    L1 = os.path.join(out, "L1-core")
    write_csv(products, f"{L1}/products.csv")
    write_csv(stores, f"{L1}/stores.csv")
    write_csv(customers, f"{L1}/customers.csv")
    write_csv(dates, f"{L1}/dates.csv")
    write_csv(sales, f"{L1}/sales_all.csv")
    # monthly folder
    sales["_ym"] = sales.OrderDate.str[:7]
    for ym, g in sales.groupby("_ym"):
        g.drop(columns="_ym").to_csv(f"{L1}/sales_monthly/sales_{ym}.csv", index=False)
    print(f"  sales_monthly/: {sales._ym.nunique()} files")
    sales = sales.drop(columns="_ym")
    # regional customer extracts
    west, central, east = split_customers_regionally(customers)
    write_csv(west, f"{L1}/customers_regional/customers_west.csv")
    write_csv(central, f"{L1}/customers_regional/customers_central.csv")
    write_csv(east, f"{L1}/customers_regional/customers_east.csv")
    # messy variants
    messy = mess_up_products(products)
    with open(f"{L1}/messy/products_export_raw.csv", "w") as f:
        f.write("Meridian Outfitters - Product Master Export\n")
        f.write(f"Exported: 2026-10-31 by ERP batch job 4471,,,,,\n")
        messy.to_csv(f, index=False)
    print(f"  {os.path.relpath(f'{L1}/messy/products_export_raw.csv'):60s} {len(messy):>9,} rows (+2 junk header rows)")
    # stores pivoted the wrong way (wide by year sq-ft... use a budget-by-month wide table)
    wide = pd.DataFrame({"StoreID": stores.StoreID})
    for m in ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]:
        wide[f"Budget {m}"] = rng.integers(40, 180, len(wide)) * 1000
    write_csv(wide, f"{L1}/messy/store_budget_2026_wide.csv")
    # a legacy sales file with different date format and column names
    legacy = sales[sales.OrderDate.str.startswith("2024-07")].copy()
    legacy["OrderDate"] = pd.to_datetime(legacy.OrderDate).dt.strftime("%m/%d/%Y")
    legacy["ShipDate"] = pd.to_datetime(legacy.ShipDate).dt.strftime("%m/%d/%Y")
    legacy = legacy.rename(columns={"OrderID": "Order No", "LineTotal": "Net Amount", "Quantity": "Qty"})
    legacy["Net Amount"] = legacy["Net Amount"].map(lambda v: f"${v:,.2f}")
    write_csv(legacy, f"{L1}/messy/sales_2024-07_legacy_format.csv")

    # ---- L2
    L2 = os.path.join(out, "L2-analyst")
    returns = make_returns(sales, products)
    targets = make_targets(sales, products, stores)
    inventory = make_inventory(products, stores, sales)
    employees, store_mgr = make_employees(stores)
    stores2 = stores.copy(); stores2["ManagerEmployeeID"] = stores2.StoreID.map(store_mgr)
    write_csv(returns, f"{L2}/returns.csv")
    write_csv(targets, f"{L2}/targets_monthly.csv")
    write_csv(inventory, f"{L2}/inventory_snapshots.csv")
    write_csv(employees, f"{L2}/employees.csv")
    write_csv(stores2, f"{L2}/stores_with_managers.csv")
    # RLS mapping: region manager email -> region
    rls = employees[employees.Title.str.startswith("Regional Manager")][["Email", "Region"]].copy()
    rls = pd.concat([rls, pd.DataFrame({"Email": ["marcus.oyelaran@meridianoutfitters.example", "dana.whitfield@meridianoutfitters.example"], "Region": ["All", "All"]})])
    write_csv(rls, f"{L2}/security_region_access.csv")

    # ---- L3
    L3 = os.path.join(out, "L3-enterprise")
    web = make_web_sessions(customers, products)
    fx = make_exchange_rates()
    write_csv(web, f"{L3}/web_sessions.csv")
    write_csv(fx, f"{L3}/exchange_rates.csv")
    with open(f"{L3}/stores.geojson", "w") as f:
        json.dump(make_store_geojson(stores), f)
    print("  stores.geojson")
    # store currency mapping for FX exercise (a few stores report in CAD for a what-if)
    curmap = pd.DataFrame({"Region": ["West", "Mountain", "Central", "East", "Online"], "ReportingCurrency": ["USD", "USD", "USD", "USD", "USD"]})
    write_csv(curmap, f"{L3}/region_reporting_currency.csv")

    # ---- Excel workbook (core, clean)
    xlsx = os.path.join(out, "L1-core", "meridian_core.xlsx")
    with pd.ExcelWriter(xlsx, engine="openpyxl") as xw:
        products.to_excel(xw, sheet_name="Products", index=False)
        stores2.to_excel(xw, sheet_name="Stores", index=False)
        customers.to_excel(xw, sheet_name="Customers", index=False)
        dates.to_excel(xw, sheet_name="Dates", index=False)
        sales[sales.OrderDate >= "2026-01-01"].to_excel(xw, sheet_name="Sales_2026", index=False)
    print("  meridian_core.xlsx (Sales sheet limited to 2026 to keep the file small)")

    # ---- SQLite
    db = os.path.join(out, "database", "meridian.db")
    if os.path.exists(db):
        os.remove(db)
    con = sqlite3.connect(db)
    for name, df in [("Products", products), ("Stores", stores2), ("Customers", customers), ("Dates", dates), ("Sales", sales),
                     ("Returns", returns), ("Targets", targets), ("InventorySnapshots", inventory), ("Employees", employees),
                     ("ExchangeRates", fx), ("WebSessions", web)]:
        df.to_sql(name, con, index=False)
    con.execute("CREATE VIEW vw_SalesDetail AS SELECT s.*, p.Category, p.Subcategory, p.Brand, st.Region, st.Channel FROM Sales s JOIN Products p ON p.ProductID=s.ProductID JOIN Stores st ON st.StoreID=s.StoreID")
    con.commit(); con.close()
    print("  database/meridian.db")

    # ---- summary stats for the docs
    stats = {
        "products": len(products), "stores": len(stores), "customers": len(customers), "sales_lines": len(sales),
        "orders": sales.OrderID.nunique(), "revenue_total": round(float(sales.LineTotal.sum()), 2),
        "returns": len(returns), "inventory_rows": len(inventory), "employees": len(employees), "web_sessions": len(web),
        "date_range": [d2s(START), d2s(END)],
    }
    with open(os.path.join(out, "stats.json"), "w") as f:
        json.dump(stats, f, indent=2)
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "data"))
    args = ap.parse_args()
    main(os.path.abspath(args.out))
