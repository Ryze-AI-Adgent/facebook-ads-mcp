#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/facebook-pixel-capi-health/expected.py

Each line prints the value computed from the data, the value written in expected.md
and OK or MISMATCH. The exit code is 1 if any number does not match.

Rules from skills/facebook-pixel-capi-health/SKILL.md (rules of thumb): server coverage
>= 0.90 covers the orders. A ratio above 1.30 with both sources sending suggests
duplicate events. Look for two comparable high days in a row, skipping gap days.
gap day = 0 server or browser events with at least 5 orders.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent / "input"
results = []


def check(label, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'} {label}: computed {got!r}, expected.md {want!r}")


def read(name):
    return list(csv.DictReader((HERE / name).open(encoding="utf-8")))


em = read("events-manager-purchase-by-day.csv")
sh = read("shopify-orders-by-day.csv")
am = read("ads-manager-account-by-day.csv")
emq = {r["Event"]: r for r in read("event-match-quality-server.csv")}
days = [r["Day"] for r in em]
orders = [int(r["Orders"]) for r in sh]
br = [int(r["Browser events received"]) for r in em]
sv = [int(r["Server events received"]) for r in em]
tot = [int(r["Total events received"]) for r in em]
ap = [int(r["Website purchases"]) for r in am]
sp = [float(r["Amount spent (EUR)"]) for r in am]

gaps = [days[i] for i in range(len(days)) if (sv[i] == 0 or br[i] == 0) and orders[i] >= 5]
check("gap days", gaps, ["2026-11-19"])
ratio = [t / o if o else None for t, o in zip(tot, orders)]
comparable = [i for i, day in enumerate(days) if day not in gaps and orders[i] and br[i] and sv[i]]
brk = next((days[i] for i, j in zip(comparable, comparable[1:])
            if ratio[i] > 1.30 and ratio[j] > 1.30), None)
check("break date", brk, "2026-11-16")
bi = days.index(brk)
before = [i for i in range(bi) if days[i] not in gaps]
after = [i for i in range(bi, len(days)) if days[i] not in gaps]


def s(arr, idx):
    return sum(arr[i] for i in idx)


check("orders 14 days", sum(orders), 621)
check("orders before", s(orders, before), 301)
check("orders after (gap day left out)", s(orders, after), 280)
check("server coverage before (%)", round(100 * s(sv, before) / s(orders, before), 1), 97.3)
check("server coverage after (%)", round(100 * s(sv, after) / s(orders, after), 1), 97.5)
check("browser coverage before", round(s(br, before) / s(orders, before), 2), 0.70)
check("browser coverage after", round(s(br, after) / s(orders, after), 2), 0.70)
check("dedup ratio before", round(s(tot, before) / s(orders, before), 2), 1.01)
check("dedup ratio after", round(s(tot, after) / s(orders, after), 2), 1.68)
check("total after = browser + server after", all(tot[i] == br[i] + sv[i] for i in after), True)
check("dedup ratio 19 Nov (gap day)", round(ratio[days.index("2026-11-19")], 2), 0.70)
check("dedup ratio 16 Nov", round(ratio[bi], 2), 1.67)
ppo_b = s(ap, before) / s(orders, before)
ppo_a = s(ap, after) / s(orders, after)
check("AM purchases before", s(ap, before), 166)
check("AM purchases after", s(ap, after), 266)
check("purchases per order before", round(ppo_b, 2), 0.55)
check("purchases per order after", round(ppo_a, 2), 0.95)
check("purchases per order change", round(ppo_a / ppo_b, 2), 1.72)
check("extra purchases counted after", round(s(ap, after) - s(orders, after) * ppo_b, 1), 111.6)
check("reported CPA before", round(s(sp, before) / s(ap, before), 2), 26.02)
check("reported CPA after", round(s(sp, after) / s(ap, after), 2), 14.14)
check("spend per order before", round(s(sp, before) / s(orders, before), 2), 14.35)
check("spend per order after", round(s(sp, after) / s(orders, after), 2), 13.44)
check("AM purchases 19 Nov per order", round(ap[days.index("2026-11-19")] / orders[days.index("2026-11-19")], 2), 0.55)
p = emq["Purchase"]
check("Purchase EMQ", float(p["Event Match Quality"]), 5.4)
check("Purchase phone coverage", p["Phone number"], "15%")
check("Purchase external ID coverage", p["External ID"], "0%")
check("Purchase fbc coverage", p["Click ID (fbc)"], "38%")
check("Purchase email coverage", p["Email"], "92%")
check("Purchase fbp coverage", p["Browser ID (fbp)"], "81%")
check("Purchase value and currency", (p["Value"], p["Currency"]), ("100%", "100%"))
check("AddToCart EMQ", float(emq["AddToCart"]["Event Match Quality"]), 4.1)

print(f"\n{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
