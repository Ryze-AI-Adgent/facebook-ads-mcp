#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the file in input/.

Standard library only. Run from any directory:

    python3 -I tests/facebook-ads-placement-report/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

Rules from skills/facebook-ads-placement-report/SKILL.md (rules of thumb): judge a placement
with >= 10 results, or spend >= 3 x ad set CPR with <= 1 result; getting cheaper = latest week
CPR at least 15% below the first week and spend share up; rising cost = latest week CPR at
least 25% above the first week and spend share down; test without it = 4-week CPR >= 3 x ad set
CPR and no week below 1.5 x; keep = 4-week CPR <= 1.5 x ad set CPR.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "input" / "adset-by-placement-by-week.csv"
SP = "Amount spent (EUR)"
results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


rows = list(csv.DictReader(FILE.open(encoding="utf-8")))
weeks = sorted({r["Reporting starts"] for r in rows})
by = defaultdict(dict)
for r in rows:
    by[r["Placement"]][r["Reporting starts"]] = r
spend = sum(float(r[SP]) for r in rows)
res = sum(int(r["Results"]) for r in rows)
imp = sum(int(r["Impressions"]) for r in rows)
clk = sum(int(r["Link clicks"]) for r in rows)
cpr = spend / res
ctr = clk / imp
rpc = res / clk
wk_sp = {w: sum(float(r[SP]) for r in rows if r["Reporting starts"] == w) for w in weeks}
wk_res = {w: sum(int(r["Results"]) for r in rows if r["Reporting starts"] == w) for w in weeks}

check("ad set spend", spend, 5618.0)
check("ad set results", res, 183)
check("ad set cost per result", round(cpr, 2), 30.70)
check("ad set link CTR %", round(ctr * 100, 2), 1.42)
check("ad set results per link click %", round(rpc * 100, 2), 1.90)
check("ad set CPR week 1", round(wk_sp[weeks[0]] / wk_res[weeks[0]], 2), 29.17)
check("ad set CPR week 4", round(wk_sp[weeks[3]] / wk_res[weeks[3]], 2), 31.18)


def verdict(p):
    d = by[p]
    sp = [float(d[w][SP]) for w in weeks]
    rs = [int(d[w]["Results"]) for w in weeks]
    S, R = sum(sp), sum(rs)
    judged = R >= 10 or (S >= 3 * cpr and R <= 1)
    if not judged:
        return "too little data", S, R
    share1 = sp[0] / wk_sp[weeks[0]]
    share4 = sp[3] / wk_sp[weeks[3]]
    c1 = sp[0] / rs[0] if rs[0] else None
    c4 = sp[3] / rs[3] if rs[3] else None
    ratio = (S / R / cpr) if R else float("inf")
    weekly_ok = all((s / r if r else float("inf")) >= 1.5 * cpr for s, r in zip(sp, rs))
    if c1 and c4 and c4 <= 0.85 * c1 and share4 > share1:
        return "getting cheaper: keep", S, R
    if c1 and c4 and c4 >= 1.25 * c1 and share4 < share1:
        return "rising cost: Meta is already moving away", S, R
    if ratio >= 3 and weekly_ok:
        return "test without it", S, R
    if ratio <= 1.5:
        return "keep", S, R
    return "watch", S, R


EXP = {
    "Instagram Reels": ("getting cheaper: keep", 2140.0, 63),
    "Facebook Feed": ("rising cost: Meta is already moving away", 1328.0, 57),
    "Instagram Feed": ("keep", 1030.0, 37),
    "Instagram Stories": ("keep", 660.0, 22),
    "Facebook Reels": ("too little data", 180.0, 3),
    "Audience Network (native, banner and interstitial)": ("test without it", 280.0, 1),
}
for p, (v, s, r) in EXP.items():
    gv, gs, gr = verdict(p)
    check(f"{p}: verdict", gv, v)
    check(f"{p}: spend", gs, s)
    check(f"{p}: results", gr, r)

reels = by["Instagram Reels"]
check("Reels 4-week CPR", round(2140 / 63, 2), 33.97)
check("Reels CPR / ad set", round(2140 / 63 / cpr, 2), 1.11)
check("Reels week 1 CPR", round(float(reels[weeks[0]][SP]) / int(reels[weeks[0]]["Results"]), 2), 40.00)
check("Reels week 4 CPR", round(float(reels[weeks[3]][SP]) / int(reels[weeks[3]]["Results"]), 2), 29.00)
check("Reels share week 1 %", round(float(reels[weeks[0]][SP]) / wk_sp[weeks[0]] * 100, 1), 34.3)
check("Reels share week 4 %", round(float(reels[weeks[3]][SP]) / wk_sp[weeks[3]] * 100, 1), 41.3)
ff = by["Facebook Feed"]
check("FB Feed 4-week CPR", round(1328 / 57, 2), 23.30)
check("FB Feed share week 1 %", round(float(ff[weeks[0]][SP]) / wk_sp[weeks[0]] * 100, 1), 30.0)
check("FB Feed share week 4 %", round(float(ff[weeks[3]][SP]) / wk_sp[weeks[3]] * 100, 1), 17.7)
check("FB Feed CPR change %", round((31.0 / 20.0 - 1) * 100, 1), 55.0)
an = by["Audience Network (native, banner and interstitial)"]
an_imp = sum(int(an[w]["Impressions"]) for w in weeks)
an_clk = sum(int(an[w]["Link clicks"]) for w in weeks)
check("AN link CTR %", round(an_clk / an_imp * 100, 2), 3.14)
check("AN CTR / ad set CTR", round(an_clk / an_imp / ctr, 2), 2.21)
check("AN link clicks", an_clk, 2931)
check("AN results per click %", round(1 / an_clk * 100, 3), 0.034)
check("AN CPR / ad set", round(280 / cpr, 2), 9.12)
check("AN money at stake, 4 weeks", round(280 - 1 * cpr, 2), 249.30)
check("AN money at stake per week", round((280 - 1 * cpr) / 4, 2), 62.33)
check("AN share of ad set spend %", round(280 / spend * 100, 1), 5.0)
check("3 x ad set CPR (judging line)", round(3 * cpr, 2), 92.10)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
