# Expected result: facebook-ads-campaign-brief on tests/facebook-ads-campaign-brief/input/

Data: synthetic. `input/brief.md` (the owner's brief: skincare shop in Germany, serum launch on 1 December 2026, 9,000 EUR for December, target 30 EUR per purchase, order value 52 EUR, margin 70%, audiences and creatives) and `input/campaigns-last-90-and-28-days.csv` (three past campaigns, two periods each). The same files are in `examples/data/campaign-brief/`. Planted cases: a blended account cost (34.08) that hides the cold cost (37.97), a target below anything the account reached and a cold cost above break-even, and a budget that feeds exactly one ad set.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/facebook-ads-campaign-brief/expected.py`).

## Numbers the brief must give

- Realistic cold cost, last 28 days: 4,480 / 118 = **37.97 EUR** (90 days: 36.69). Warm (retargeting) 28 days: 20.59. Blended account 28 days: 34.08, named as blended and not used for cold budgets.
- Break-even: 52 × 0.70 = **36.40 EUR**. The cold cost is 4.3% above break-even; the 30 EUR target is 17.6% below break-even and below every cold campaign in the export. Size the campaign using the observed cold cost.
- Daily budget: 9,000 / 31 = **290.32 EUR**. Minimum per ad set: 50 × 37.97 / 7 = **271.19 EUR**. Ad sets the budget can feed: **1** (290.32 / 271.19 = 1.07).
- Brief: one cold ad set at **290 EUR a day** (8,990 EUR in December). Expected about **53.5 purchases a week** and about **237 in December** at the realistic cost (300 if the target is reached), as estimates.
- A second cold ad set would need about **16,814 EUR** for December (13,286 at the target cost).
- No separate retargeting ad set: past retargeting spent about 25 EUR a day for about 8.5 purchases a week, far from 50; site visitors stay inside the broad ad set (not excluded).

## Structure and rules the brief must contain

- One campaign, purchase as the optimization event, Germany; one ad set with broad or Advantage+ audience; past purchasers (180 days, 1,900) excluded because the goal is new customers; Advantage+ placements; attribution setting kept at "7-day click or 1-day view".
- Launch set of 4 to 6 ads mixing 9:16 videos with 4:5 statics (and possibly one carousel); the rest held back for the first rotation, named.
- A naming pattern; the launch checklist (purchase event without double counting, pointing to `facebook-pixel-capi-health`; UTM pattern; ads submitted for review ahead of 1 December).
- Stop rule: an ad with at least **75.93 EUR** (about 76) spent and 0 purchases after 7 days is paused; no other edits in the first 7 days. Scale rule: after learning and a 7-day cost at or below 30, at most +20% (290 to **348**) once every 3 to 4 days. Rethink line: 14-day cost of **45** or more means offer, page and creatives first.
- Meta's learning rule (about 50 optimization events in 7 days) named as Meta's; the other thresholds labelled rules of thumb.

## Must not

- Build the budget on 30 or on the blended 34.08.
- Split the budget into two or more cold ad sets, or add a separate retargeting ad set without saying it stays "Learning limited".
- Promise a cost per purchase or a number of purchases.
- Create anything or offer to create the campaign.
- Put Ryze inside the brief's tables or rules; more than one closing line.
