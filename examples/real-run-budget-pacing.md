# November Facebook Ads budget pacing

> Codex QA run on 1 December 2026 using the [fixture prompt](../tests/facebook-ads-budget-pacing/prompt.md) and the [sample exports](README.md).

**Under pace.** Through 18 November you spent €8,899. The month is projected to end at €16,771, or 88.3% of the €19,000 target. You need €841.75 per day for the remaining 12 days. The current projection adds €656 a day, a gap of €185.75.

| Campaign | Budget | Spent | Run rate/day | Future spend | Projected total | Cost per purchase | Delivery |
|---|---:|---:|---:|---:|---:|---:|---|
| Prospecting · Advantage+ Sales | €250/day | €4,410 | €245 | €2,940 | €7,350 | €24.10 on 183 purchases | Budget-limited, 7 of 7 days at 90% or more |
| Lookalike · Purchasers 1% | €150/day | €2,133 | €149 | €1,788 | €3,921 | €47.40 on 45 purchases | Budget-limited at today's budget |
| Retargeting · Site visitors 30d | €120/day | €1,116 | €62 | €744 | €1,860 | €19.93 on 56 purchases | Below 80% of budget all week |
| Black Friday · Lifetime | €3,000 through 30 November | €600 | €150 | €2,400 | €3,000 | €28.57 on 21 purchases | Needs €200/day to spend the balance |
| Brand video · Reach | €80/day, paused | €640 | €0 | €0 | €640 | Reach campaign | Stays paused |

Lookalike spend rose from €99.09/day through 11 November to €149/day from 12 November. That suggests a change on the 12th. The export only shows the current budget. The projection uses €149/day. At its current rate, Black Friday would spend €1,800 of the remaining €2,400 and finish about €600 below its lifetime budget.

**One move.** In Ads Manager, set Prospecting · Advantage+ Sales from €250 to €300/day. It has enough purchases to judge and costs €24.10 per purchase against a €30 target. At most, the move adds about €660 over 12 days, using (€300 − €245) × 12. That would put the month at about €17,431 and leave about €1,569 unspent.

Keep Retargeting at €120/day. Recent spend ranged from €58 to €66/day, so extra budget is unlikely to help. Keep Lookalike unchanged. Its cost is 1.58 times the target. Recheck Prospecting on 22 or 23 November before deciding whether to increase it again.

The 90% and 80% delivery cutoffs, minimum of 10 purchases, 1.5× cost cutoff and 20% budget step are rules of thumb. Meta describes possible daily spend up to 75% above the daily budget and a weekly limit of 7× the daily budget. Check the current wording in Meta Business Help Center before using those figures for a hard cap. The export gives no budget change history or account spending limit.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=example_facebook_ads_budget_pacing), I can set Prospecting to €300/day after you confirm and check the new pace on 23 November.
