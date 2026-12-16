"""Lab 1, Part C helper: put the entitlement table where the virtual connection can see it.

Two jobs:

1. Add security_region_access.csv to a COPY of meridian.db as table SecurityRegionAccess
   (for the Bridge / ODBC path, or just to inspect the join locally).
2. Optionally copy the five tables the virtual connection needs to any SQL database that
   Tableau Cloud can reach (PostgreSQL, MySQL, SQL Server, Snowflake ...) through a
   SQLAlchemy URL. vw_SalesDetail is copied under the name Sales because it carries Region.

Usage (from the repo root, after copying meridian.db to your working folder):

    python3 load_entitlements.py --db work/meridian.db
    python3 load_entitlements.py --db work/meridian.db --target postgresql://user:pw@host/meridian

Needs: pandas; sqlalchemy (and the driver for your target) only when --target is given.
Never point --db at shared-data/data/database/meridian.db itself: other labs expect it unchanged.
"""
import argparse
import sqlite3
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[4]
ENTITLEMENTS = REPO / "shared-data" / "data" / "L2-analyst" / "security_region_access.csv"

# What the virtual connection exposes -> where it comes from in meridian.db
TABLES = {
    "Sales": "SELECT * FROM vw_SalesDetail",       # Sales + Category, Subcategory, Brand, Region, Channel
    "Stores": "SELECT * FROM Stores",
    "Products": "SELECT * FROM Products",
    "Dates": "SELECT * FROM Dates",
    "SecurityRegionAccess": "SELECT * FROM SecurityRegionAccess",
}


def add_entitlements(db_path: Path) -> int:
    ent = pd.read_csv(ENTITLEMENTS)
    with sqlite3.connect(db_path) as con:
        ent.to_sql("SecurityRegionAccess", con, if_exists="replace", index=False)
        n = con.execute("SELECT COUNT(*) FROM SecurityRegionAccess").fetchone()[0]
    return n


def copy_to_target(db_path: Path, target_url: str) -> None:
    from sqlalchemy import create_engine  # imported here so the SQLite-only path needs no SQLAlchemy

    engine = create_engine(target_url)
    with sqlite3.connect(db_path) as con:
        for name, sql in TABLES.items():
            df = pd.read_sql_query(sql, con)
            df.to_sql(name, engine, if_exists="replace", index=False, chunksize=10_000)
            print(f"  {name}: {len(df):,} rows")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", required=True, help="path to YOUR COPY of meridian.db")
    ap.add_argument("--target", help="SQLAlchemy URL of a database Tableau Cloud can reach (optional)")
    args = ap.parse_args()

    db_path = Path(args.db).resolve()
    if db_path.parent.name == "database" and db_path.parent.parent.name == "data":
        raise SystemExit("Refusing to modify the shared meridian.db; copy it to a working folder first.")

    n = add_entitlements(db_path)
    print(f"SecurityRegionAccess loaded into {db_path}: {n} rows (expect 7)")

    with sqlite3.connect(db_path) as con:
        rows = con.execute("SELECT COUNT(*), ROUND(SUM(LineTotal), 2) FROM vw_SalesDetail").fetchone()
    print(f"vw_SalesDetail: {rows[0]:,} rows, revenue {rows[1]:,.2f} (expect 169,502 and 50,613,219.96)")

    if args.target:
        print(f"Copying tables to {args.target.split('@')[-1]} ...")
        copy_to_target(db_path, args.target)
        print("Done. In the virtual connection pick Sales, Stores, Products, Dates and SecurityRegionAccess.")


if __name__ == "__main__":
    main()
