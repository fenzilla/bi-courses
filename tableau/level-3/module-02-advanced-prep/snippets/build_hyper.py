"""
build_hyper.py — build web_sessions.hyper from web_sessions.csv with pantab.

Usage
-----
    python3 build_hyper.py --csv shared-data/data/L3-enterprise/web_sessions.csv \
                           --out web_sessions.hyper [--table web_sessions] [--dry-run]

--dry-run reads and types the CSV, prints the schema and row count, and
prints the pantab call it WOULD make, without importing pantab or writing a
file. Use it to check the shape before the real run, or when pantab and the
Hyper API are not installed. Requires only pandas in dry-run mode.

Real run: pip install pantab   (pulls in tableauhyperapi; Python 3.9+)
"""
import argparse
import sys
import pandas as pd

DTYPES = {
    "SessionID": "string",
    "CustomerID": "string",
    "Device": "string",
    "Channel": "string",
    "LandingCategory": "string",
    "PagesViewed": "int64",
    "DurationSeconds": "int64",
    "AddedToCart": "bool",
    "Converted": "bool",
    "RevenueAttributed": "float64",
}


def load_sessions(csv_path: str) -> pd.DataFrame:
    """Read the CSV with explicit types so Hyper gets the right columns:
    text, big integers, booleans, a double and one timestamp."""
    df = pd.read_csv(csv_path, dtype=DTYPES, parse_dates=["SessionStart"])
    # Anonymous sessions have a blank CustomerID; keep them as NULL, not "".
    df["CustomerID"] = df["CustomerID"].replace("", pd.NA)
    return df


def describe(df: pd.DataFrame) -> None:
    print(f"rows: {len(df):,}   columns: {len(df.columns)}")
    print(f"SessionStart: {df['SessionStart'].min()} -> {df['SessionStart'].max()}")
    print("schema that pantab will create:")
    for name, dtype in df.dtypes.items():
        print(f"  {name:<18} {dtype}")
    print(f"identified sessions (CustomerID present): {df['CustomerID'].notna().sum():,}")
    print(f"converted: {int(df['Converted'].sum()):,}  "
          f"attributed revenue: {df['RevenueAttributed'].sum():,.2f}")


def write_hyper(df: pd.DataFrame, out_path: str, table: str) -> None:
    import pantab  # imported here so --dry-run works without it
    # One call: creates the .hyper file (overwrites if present) with one table
    # in the default "public" schema. Use table_mode="a" to append instead.
    pantab.frame_to_hyper(df, out_path, table=table)
    back = pantab.frame_from_hyper(out_path, table=table)
    print(f"wrote {out_path}: {len(back):,} rows in table '{table}'")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--csv", required=True, help="path to web_sessions.csv")
    ap.add_argument("--out", default="web_sessions.hyper")
    ap.add_argument("--table", default="web_sessions")
    ap.add_argument("--dry-run", action="store_true",
                    help="read and describe only; do not write the .hyper")
    args = ap.parse_args(argv)

    df = load_sessions(args.csv)
    describe(df)
    if args.dry_run:
        print("\n[dry-run] would call:")
        print(f"  pantab.frame_to_hyper(df, {args.out!r}, table={args.table!r})")
        return 0
    write_hyper(df, args.out, args.table)
    return 0


if __name__ == "__main__":
    sys.exit(main())
