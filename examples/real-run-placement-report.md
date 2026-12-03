# Facebook and Instagram placement report

> Codex QA run on 1 December 2026 using the [fixture prompt](../tests/facebook-ads-placement-report/prompt.md) and the [sample exports](README.md).

Judge this test at the **ad set level**. Broad · Advantage+ audience has its own budget and Meta decides how to split it across placements. Keep Instagram Reels and test the ad set without Audience Network. Leave Facebook Feed alone for now.

The ad set spent **€5,618 for 183 purchases**, or **€30.70 per purchase**. Weekly costs were €29.17, €31.22, €31.33 and €31.18. Link click-through rate was 1.42% and 1.90% of link clicks led to a purchase.

| Placement | Spend | Share, first to last week | Purchases | Cost per purchase (× ad set) | Cost, first to last week | Link CTR | Purchases per click | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Instagram Reels | €2,140 | 34.3% to 41.3% | 63 | €33.97 (1.11×) | €40 to €29 | 1.10% | 2.41% | Getting cheaper. Keep. |
| Facebook Feed | €1,328 | 30.0% to 17.7% | 57 | €23.30 (0.76×) | €20 to €31 | 1.40% | 3.07% | Rising cost. Meta has cut its share. |
| Instagram Feed | €1,030 | 17.9% to 19.2% | 37 | €27.84 (0.91×) | €27.78 to €27 | 1.20% | 2.84% | Keep. |
| Instagram Stories | €660 | 10.7% to 12.8% | 22 | €30.00 (0.98×) | €30 to €30 | 0.90% | 2.96% | Keep. |
| Audience Network | €280 | 4.3% to 5.3% | 1 | €280.00 (9.12×) | 0 purchases in both weeks | 3.14% | 0.034% | Test without it. |
| Facebook Reels | €180 | 2.9% to 3.6% | 3 | €60.00 (1.95×) | €40 to €50 | 0.80% | 1.46% | Too little data. |

Instagram Reels got 27.5% cheaper. Facebook Feed averaged less, but became 55% more expensive as its spend share fell. Audience Network counted one purchase from 2,931 link clicks. Its click-through rate was 2.21 times the ad set's, and no week had a purchase below 1.5 times the ad set's €30.70 average. Against that average, about €249 over four weeks, or €62 a week, bought fewer purchases than expected. The test will show whether the ad set can use that spend better.

**Test one change.** Use an A/B test in Ads Manager with the same setup on both sides, except for Audience Network. Use the same manual placement list on both sides. Under Ad set > Edit > Placements > Manual placements, untick Audience Network on the test side only. Run it for two full weeks and until both sides have 50 purchases if feasible. Compare the ad sets' cost per purchase. Changing placements may send an ad set back into learning. If you compare before and after instead, use two full weeks on each side and keep the other settings steady.

The verdict thresholds and test volumes are rules of thumb. A placement needs 10 purchases or at least €92.10 in spend with at most one purchase to get a verdict here. No creative breakdown or purchase target was supplied.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=example_facebook_ads_placement_report), I can pull the weekly placement rows again and compare the ad set before and after your Audience Network test.
