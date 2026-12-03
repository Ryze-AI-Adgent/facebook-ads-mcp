#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/facebook-ads-campaign-brief/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

Rules from skills/facebook-ads-campaign-brief/SKILL.md: realistic cold cost = cold spend /
cold results over the last 28 days; minimum daily budget per ad set = 50 x realistic cost / 7
(Meta's learning phase: about 50 optimization events in 7 days); ad sets the budget can feed =
daily budget / minimum, rounded down; stop an ad at 2 x realistic cost with 0 results (rule of thumb).
"""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
BUDGET, DAYS, TARGET, AOV, MARGIN = 9000.0, 31, 30.0, 52.0, 0.70   # from input/brief.md
results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


rows = list(csv.DictReader((HERE / "campaigns-last-90-and-28-days.csv").open(encoding="utf-8")))


def period(start, warm):
    rs = [r for r in rows if r["Reporting starts"] == start and ("Retargeting" in r["Campaign name"]) == warm]
    return sum(float(r["Amount spent (EUR)"]) for r in rs), sum(int(r["Results"]) for r in rs)


cs28, cr28 = period("2026-10-26", False)
ws28, wr28 = period("2026-10-26", True)
cs90, cr90 = period("2026-08-25", False)
cold = cs28 / cr28
warm = ws28 / wr28
check("cold spend 28d", cs28, 4480.0)
check("cold purchases 28d", cr28, 118)
check("realistic cold cost (28d)", round(cold, 2), 37.97)
check("cold cost 90d", round(cs90 / cr90, 2), 36.69)
check("warm cost 28d", round(warm, 2), 20.59)
check("blended account cost 28d", round((cs28 + ws28) / (cr28 + wr28), 2), 34.08)
check("break-even cost", round(AOV * MARGIN, 2), 36.40)
check("cold cost above break-even %", round((cold / (AOV * MARGIN) - 1) * 100, 1), 4.3)
check("target below break-even %", round((1 - TARGET / (AOV * MARGIN)) * 100, 1), 17.6)
daily = BUDGET / DAYS
mn = 50 * cold / 7
check("daily budget", round(daily, 2), 290.32)
check("minimum per ad set", round(mn, 2), 271.19)
check("ad sets the budget can feed", math.floor(daily / mn), 1)
check("ratio daily / minimum", round(daily / mn, 2), 1.07)
check("planned budget per day", 290, 290)
check("planned December spend", 290 * DAYS, 8990)
check("expected purchases per week", round(290 * 7 / cold, 1), 53.5)
check("expected purchases December", round(290 * DAYS / cold), 237)
check("purchases December at target", round(290 * DAYS / TARGET), 300)
check("budget for two cold ad sets", round(2 * mn * DAYS), 16814)
check("minimum per ad set at target cost", round(50 * TARGET / 7, 2), 214.29)
check("warm past spend per day", round(ws28 / 28, 2), 25.0)
check("warm past purchases per week", round(wr28 / 4, 1), 8.5)
check("stop rule spend (2 x realistic cost)", round(2 * cold, 2), 75.93)
check("scale step (+20% of 290)", round(290 * 1.2), 348)
check("rethink line (1.5 x target)", 1.5 * TARGET, 45.0)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
