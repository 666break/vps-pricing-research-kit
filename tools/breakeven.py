#!/usr/bin/env python3
"""Break-even hours for an hourly-capped VPS plan vs its monthly cap.

Formula (transcribed from the source page):
    capped_total(n, H) = n * min(r_hourly * H, cap_monthly)
    flat_total(n)      = n * price_monthly
    break_even_hours   = cap_monthly / r_hourly

Source of formula and of every rate/cap used in the self-test:
    https://serverbudget.com/cheap-vps-hourly-monthly-annual-cost

Usage:
    python breakeven.py HOURLY_RATE MONTHLY_CAP
    python breakeven.py --self-test

No network access. No estimates. Pure arithmetic on inputs you supply.
"""
import sys


def break_even_hours(rate_hourly: float, cap_monthly: float) -> float:
    if rate_hourly <= 0:
        raise ValueError("hourly rate must be > 0")
    if cap_monthly <= 0:
        raise ValueError("monthly cap must be > 0")
    return cap_monthly / rate_hourly


def main(argv):
    if "--self-test" in argv:
        cases = [
            (0.00595, 4, 672.27),
            (0.00893, 6, 671.89),
            (0.01786, 12, 671.89),
            (0.02679, 18, 671.89),
            (0.03571, 24, 672.08),
            (0.07143, 48, 671.99),
            (0.14286, 96, 671.99),
        ]
        for rate, cap, expected in cases:
            got = break_even_hours(rate, cap)
            status = "OK" if abs(got - expected) < 0.01 else "MISMATCH"
            print(f"{rate:.5f} / {cap:>3} -> {got:.2f} h (source {expected:.2f}) {status}")
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        rate = float(argv[0])
        cap = float(argv[1])
    except ValueError:
        print("rate and cap must be numbers")
        return 2
    h = break_even_hours(rate, cap)
    print(f"break-even: {h:.2f} hours = {h / 24:.2f} days at 24h/day")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
