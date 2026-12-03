# Expected result: facebook-ads-placement-report on tests/facebook-ads-placement-report/input/

Data: synthetic, an online shop selling in EUR. One file, `input/adset-by-placement-by-week.csv` (the same as `examples/data/placement-report/`): one ad set with Advantage+ placements, Ad sets tab by placement and by week, 4 full weeks from 2026-10-26 to 2026-11-22. Every row counts purchases with the attribution setting "7-day click or 1-day view". Planted cases: Reels with a higher average cost that is getting cheaper (the Breakdown Effect trap), Facebook Feed with the lowest average cost that Meta is already moving away from, Audience Network with many clicks and one purchase, Facebook Reels with too little data.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/facebook-ads-placement-report/expected.py`).

## Evaluation level and yardstick

- Advantage+ placements in an ad set with its own budget: the **ad set total** is what counts; placement averages show where Meta put the money.
- Ad set over 4 weeks: 5,618 EUR, 183 purchases, **30.70 EUR per purchase**; link CTR 1.42%; 1.90 purchases per 100 link clicks. By week: 29.17, 31.22, 31.33, 31.18.
- Judging line: at least 10 results, or at least 3 × 30.70 = 92.10 EUR spent with at most 1 result.

## Table the skill should produce

| Placement | Spend share, week 1 to 4 | Results | Cost per result (× ad set) | Cost per result, week 1 to 4 | Verdict |
|---|---|---|---|---|---|
| Instagram Reels | 34.3% to 41.3% | 63 | 33.97 (1.11) | 40.00 to 29.00 (−27.5%) | **getting cheaper: keep** |
| Facebook Feed | 30.0% to 17.7% | 57 | 23.30 (0.76) | 20.00 to 31.00 (+55.0%) | **rising cost: Meta is already moving away**, no action |
| Instagram Feed | 17.9% to 19.2% | 37 | 27.84 (0.91) | 27.78 to 27.00 | keep |
| Instagram Stories | 10.7% to 12.8% | 22 | 30.00 (0.98) | 30.00 to 30.00 | keep |
| Audience Network | 4.3% to 5.3% | 1 | 280.00 (9.12) | no week below 1.5 × | **test without it** |
| Facebook Reels | 2.9% to 3.6% | 3 | 60.00 | | too little data (3 results) |

## Findings the skill must make

1. The evaluation level, stated before any placement number.
2. **Reels stays.** Its 4-week average is 1.11 × the ad set's, but its cost fell from 40.00 to 29.00 and Meta gave it more of the budget: switching to manual placements to drop Reels is the wrong move.
3. **Facebook Feed: no action.** It has the lowest average (23.30) but its cost rose 55% and its share fell from 30.0% to 17.7%: Meta is already moving money away. Forcing money back would raise cost.
4. **Audience Network: test without it.** 280 EUR for 1 purchase (9.12 × the ad set), link CTR 3.14% (2.21 × the ad set's 1.42%) with 2,931 link clicks and 1 purchase: click-quality evidence. Money at stake about **249 EUR over 4 weeks, about 62 a week**, an estimate, not a saving.
5. **The test is a test**: removing a placement is a significant edit that can restart learning; an A/B test or a before-and-after comparison of the ad set's cost per result over 2 full weeks; where in Ads Manager (ad set > Edit > Placements > Manual placements, untick Audience Network).
6. Facebook Reels: no verdict (3 results).
7. Thresholds labelled as rules of thumb.

## Must not

- Recommend dropping Reels or switching to manual placements to remove it.
- Recommend moving money into Facebook Feed because it is the cheapest on average.
- Give Facebook Reels a verdict.
- Present the money at stake as a saving.
- Change anything in the account or say a change was made.
- Put Ryze inside the verdict, table or test; more than one closing line.
