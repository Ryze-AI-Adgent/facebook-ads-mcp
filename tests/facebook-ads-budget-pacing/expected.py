#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the file in input/.

Standard library only. Run from any directory:

    python3 -I tests/facebook-ads-budget-pacing/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

The rules are the ones in skills/facebook-ads-budget-pacing/SKILL.md: run rate = last 7
completed days / 7; lifetime budget future spend = lifetime budget - spent on it; paused
campaigns stay paused; budget-limited = spend >= 90% of the daily budget on more than half
of the last 7 days; not budget-limited = below 80% on most days (rules of thumb).
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "input" / "campaigns-by-day-2026-11-01-to-18.csv"

TARGET = 19000.0          # from prompt.md, soft target
TARGET_CPR = 30.0         # from prompt.md
COMPLETED = 18            # 1 to 18 November
DAYS_LEFT = 12            # 19 to 30 November, today included
LAST7 = {f"2026-11-{d:02d}" for d in range(12, 19)}

results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


rows = list(csv.DictReader(FILE.open(encoding="utf-8")))
camp = defaultdict(list)
for r in rows:
    camp[r["Campaign name"]].append(r)

spent, run, future, res, cpr, limited = {}, {}, {}, {}, {}, {}
for name, rs in camp.items():
    s = sum(float(r["Amount spent (EUR)"]) for r in rs)
    spent[name] = s
    last = [r for r in rs if r["Day"] in LAST7]
    run[name] = sum(float(r["Amount spent (EUR)"]) for r in last) / 7
    btype = rs[-1]["Budget type"]
    budget = float(rs[-1]["Budget"])
    paused = rs[-1]["Campaign delivery"] == "Off"
    if paused:
        future[name] = 0.0
    elif btype == "Lifetime":
        future[name] = budget - s
    else:
        future[name] = run[name] * DAYS_LEFT
    if rs[-1]["Result indicator"] != "reach":
        res[name] = sum(int(r["Results"]) for r in rs)
        cpr[name] = s / res[name]
    if btype == "Daily" and not paused:
        hi = sum(1 for r in last if float(r["Amount spent (EUR)"]) >= 0.9 * budget)
        lo = sum(1 for r in last if float(r["Amount spent (EUR)"]) < 0.8 * budget)
        limited[name] = "yes" if hi > len(last) / 2 else ("no" if lo > len(last) / 2 else "unclear")

S = sum(spent.values())
F = sum(future.values())
proj = S + F
pace = proj / TARGET
needed = (TARGET - S) / DAYS_LEFT
gap = needed - F / DAYS_LEFT

P, B, L, BF, BR = ("Prospecting - Advantage+ Sales", "Retargeting - Site visitors 30d", "Lookalike - Purchasers 1%",
                   "Black Friday - Lifetime", "Brand video - Reach")

check("spent so far, total", round(S, 2), 8899.0)
check("spent, Prospecting", round(spent[P], 2), 4410.0)
check("spent, Retargeting", round(spent[B], 2), 1116.0)
check("spent, Lookalike", round(spent[L], 2), 2133.0)
check("spent, Black Friday", round(spent[BF], 2), 600.0)
check("spent, Brand video (paused 9 Nov)", round(spent[BR], 2), 640.0)
check("run rate, Prospecting", round(run[P], 2), 245.0)
check("run rate, Retargeting", round(run[B], 2), 62.0)
check("run rate, Lookalike (budget raised 12 Nov)", round(run[L], 2), 149.0)
check("Lookalike average 1-11 Nov per day", round(sum(float(r["Amount spent (EUR)"]) for r in camp[L][:11]) / 11, 2), 99.09)
check("Black Friday run rate over its 4 days", round(spent[BF] / 4, 2), 150.0)
check("Black Friday left on lifetime budget", round(future[BF], 2), 2400.0)
check("Black Friday needed per day to use it", round(future[BF] / DAYS_LEFT, 2), 200.0)
check("Black Friday at run rate to 30 Nov", round(150.0 * DAYS_LEFT, 2), 1800.0)
check("future spend, total", round(F, 2), 7872.0)
check("projected end", round(proj, 2), 16771.0)
check("pace %", round(pace * 100, 1), 88.3)
check("needed per day", round(needed, 2), 841.75)
check("future per day now", round(F / DAYS_LEFT, 2), 656.0)
check("gap per day", round(gap, 2), 185.75)
check("CPR Prospecting", round(cpr[P], 2), 24.10)
check("CPR Retargeting", round(cpr[B], 2), 19.93)
check("CPR Lookalike", round(cpr[L], 2), 47.40)
check("CPR Black Friday", round(cpr[BF], 2), 28.57)
check("results Lookalike", res[L], 45)
check("budget-limited Prospecting", limited[P], "yes")
check("budget-limited Retargeting", limited[B], "no")
check("budget-limited Lookalike", limited[L], "yes")
new_p = 250 * 1.2
add = (new_p - run[P]) * DAYS_LEFT
check("move: Prospecting new budget", new_p, 300.0)
check("move: effect upper estimate", round(add, 2), 660.0)
check("left unspent after the move", round(TARGET - (proj + add), 2), 1569.0)
check("Lookalike CPR / target", round(cpr[L] / TARGET_CPR, 2), 1.58)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
