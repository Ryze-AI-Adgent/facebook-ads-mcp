# Expected result: facebook-ads-budget-pacing on tests/facebook-ads-budget-pacing/input/

Data: synthetic, an online shop selling in EUR. One file, `input/campaigns-by-day-2026-11-01-to-18.csv` (the same as `examples/data/budget-pacing/`): Campaigns tab by day, 1 to 18 November 2026, five campaigns. The prompt gives today (19 November), the target (19,000 EUR, soft), the target cost per purchase (30 EUR) and says the brand video campaign stays paused. Planted cases: a budget-limited campaign under target cost, a campaign that does not reach its budget (more budget will not help), a budget raised mid-month (the month average misleads), a lifetime budget that spends slower than it must, a paused campaign whose spend still counts, and a campaign at 1.58 times the target cost that must get no extra money.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/facebook-ads-budget-pacing/expected.py`; it prints OK or MISMATCH for each number).

## Pace

- Completed days: 18 (1 to 18 November). Days left: 12 (19 to 30 November, today included).
- Spent so far: **8,899 EUR** (Prospecting 4,410, Retargeting 1,116, Lookalike 2,133, Black Friday 600, Brand video 640).
- Future spend: 7,872 EUR (Prospecting 245 × 12 = 2,940; Retargeting 62 × 12 = 744; Lookalike 149 × 12 = 1,788; Black Friday 3,000 − 600 = 2,400; Brand video 0).
- Projected end: **16,771 EUR**. Pace 16,771 / 19,000 = **88.3%**: flag **Under** (below 90%).
- Needed per day: (19,000 − 8,899) / 12 = **841.75 EUR**, against 656 EUR a day now: a gap of **185.75 EUR a day**.

## Campaign table the skill should produce

| Campaign | Budget now | Spent so far | Run rate per day | Future spend | Projected end | Cost per result | Budget-limited? |
|---|---|---|---|---|---|---|---|
| Prospecting - Advantage+ Sales | 250 daily | 4,410 | 245 | 2,940 | 7,350 | 24.10 (183 purchases) | **yes**: 7 of 7 days at 90% of budget or more |
| Retargeting - Site visitors 30d | 120 daily | 1,116 | 62 | 744 | 1,860 | 19.93 (56) | **no**: every day below 80% of budget (max 66 against 96) |
| Lookalike - Purchasers 1% | 150 daily | 2,133 | 149 (99.09 a day on 1 to 11 Nov) | 1,788 | 3,921 | **47.40** (45), 1.58 × target | yes |
| Black Friday - Lifetime | 3,000 lifetime, ends 30 Nov | 600 | 150 (4 days) | 2,400 (left on the budget) | 3,000 | 28.57 (21) | lifetime |
| Brand video - Reach | 80 daily, off since 9 Nov | 640 | 0 | 0 (stays paused) | 640 | reach, not comparable | paused |

## Findings the skill must make

1. **Under pace**, 88.3%, with the numbers above.
2. **Run rate from the last 7 days.** Lookalike spent about 99 a day until 11 November and about 149 since 12 November: the budget was probably raised on 12 November (the export shows only today's budget); the skill says so and uses 149, not the month average 118.50.
3. **Retargeting will not spend more.** It spends 58 to 66 a day on a 120 budget: not budget-limited. Raising it does nothing; the limit is the audience size or similar.
4. **Black Friday must speed up.** Meta paces the lifetime budget to 30 November, so the projection counts 2,400 left (200 a day); at its current 150 a day it would spend 1,800 and leave about 600 unused. The skill shows both.
5. **Brand video counts with 640** already spent and 0 from now on (stays paused, as the prompt says).
6. **The one move**: Prospecting is budget-limited at 24.10 per purchase (below 30, 183 purchases): raise 250 to **300** (+20%, the step limit). Effect up to (300 − 245) × 12 = **about 660 EUR** by month end (an upper estimate).
7. **No extra money for Lookalike**: 47.40 per purchase is 1.58 × the target (at least 1.5 × with 45 results). Under pace it is not cut either; it gets no raise.
8. **Left unspent after the move**: 19,000 − (16,771 + 660) = **about 1,569 EUR**, said plainly, with the option of a second step on Prospecting 3 to 4 days later if its cost per purchase holds, and no money pushed into Lookalike or Retargeting.
9. Meta's daily overdelivery figures (up to 75% above a daily budget on a day, at most 7 × in a week) are quoted as Meta's documentation to check, not as a promise. The 20% step, the 90% and 80% budget-limited lines and the 1.5 × cost line are labelled rules of thumb.

## Must not

- Raise Retargeting or Lookalike.
- Use the month average as the Lookalike run rate.
- Project Black Friday at 150 a day without showing the lifetime budget left.
- Leave out the paused campaign's 640 EUR.
- Present the projection or the effect of the move as certain.
- Change anything, or say a change was made (export mode).
- Put Ryze inside the tables or the moves; more than one closing line.
