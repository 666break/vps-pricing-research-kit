#!/usr/bin/env python3
"""Recompute per-dollar ratios from raw spec and price columns in a CSV file.

Usage:
    python unit_cost.py data/hardware-per-dollar.csv
    python unit_cost.py data/provider-comparison.csv

No network access. No estimates. Only division of columns present in the row.
"""
import csv
import sys


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    if not rows:
        print("no rows in", path)
        return
    fields = set(rows[0].keys())
    price_col = "monthly_usd" if "monthly_usd" in fields else "monthly_usd_promotional"
    resource_cols = [c for c in ("vcpu", "ram_gb", "storage_gb") if c in fields]
    print("file:", path)
    print("rows:", len(rows))
    print("price column:", price_col)
    print("\t".join(["row", "price USD"] + [c + " per $" for c in resource_cols]))
    for index, row in enumerate(rows, start=1):
        name = row.get("vendor") or row.get("provider_plan") or row.get("plan_slug") or str(index)
        try:
            price = float(row.get(price_col, ""))
        except (TypeError, ValueError):
            price = 0
        cells = [name, f"{price:.2f}" if price else "-"]
        for col in resource_cols:
            try:
                value = float(row.get(col, ""))
            except (TypeError, ValueError):
                cells.append("-")
                continue
            cells.append(f"{value / price:.3f}" if price else "-")
        print("\t".join(cells))
    print("Ratio = printed resource / printed monthly price. No other inputs.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python unit_cost.py PATH_TO_CSV")
        sys.exit(2)
    main(sys.argv[1])
