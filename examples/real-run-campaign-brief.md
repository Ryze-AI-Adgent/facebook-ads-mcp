# Facebook and Instagram launch brief for the serum

> Codex QA run on 1 December 2026 using the [fixture prompt](../tests/facebook-ads-campaign-brief/prompt.md) and the [sample exports](README.md).

Launch one purchase campaign in Germany on 1 December with one broad ad set at **€290/day**. At the recent cold cost, expect about **53.5 purchases a week or 237 in December**. The recent cold cost is above break-even, so watch the offer and the purchase rate before increasing spend.

| Number | Result |
|---|---:|
| Cold cost per purchase, 28 days | €37.97 (€4,480 / 118) |
| Cold cost per purchase, 90 days | €36.69 (€13,650 / 372) |
| Warm cost per purchase, 28 days / 90 days | €20.59 / €20.00 |
| Blended cost, 28 days | €34.08 |
| Break-even cost | €36.40 (€52 × 70%) |
| Target cost | €30.00 |
| Daily budget available | €290.32 (€9,000 / 31) |
| Minimum daily budget per ad set at the cold cost | €271.19 (50 × €37.9661 / 7) |

The recent cold cost is 4.3% above break-even. The target is 17.6% below break-even and below any cold campaign in the supplied export. Use the recent cold cost to size the campaign. The blended cost includes cheaper retargeting. The budget supports one ad set (1.07 at the minimum). At €290/day the 31-day budget is €8,990. At the €30 target it would buy about 300 purchases. Both purchase counts are estimates. Two cold ad sets would need about €16,814 for December at the recent cost, or €13,286 if both sustain the target cost.

| Campaign | Ad set | Audience | Exclude | Budget | Event | Placements |
|---|---|---|---|---:|---|---|
| DE serum launch | Broad prospecting | Broad or Advantage+ audience, Germany | Purchasers in the last 180 days (1,900) | €290/day | Purchase | Advantage+ |

Keep attribution at 7-day click or 1-day view. Leave site visitors eligible. Past retargeting averaged €25/day and about 8.5 purchases a week, so skip a separate warm ad set. Exclude the full customer list only if it represents past purchasers or you choose that exclusion.

**Ads.** Start with videos 1-3, statics 1-2 and carousel 1. Use 9:16 for Reels and Stories and 4:5 for Feed. Hold video 4, statics 3-6 and carousel 2 for the first rotation. These are placeholders for the supplied set of assets.

**Naming.** Use `FB | DE | Serum | Purchase | 2026-12` for the campaign, `DE | Broad | Purchase | 180d buyers excluded` for the ad set and `Video 9:16 | Hook | v1` for ads.

**Before launch.** Check that browser and server Purchase events deduplicate using the pixel and CAPI health skill. Add one UTM naming pattern and verify that the landing page matches the serum offer. Confirm the ad category and submit for review at least one working day ahead of launch.

| When | Rule |
|---|---|
| First seven days | Hold settings steady. After day seven, pause an ad with zero purchases once it has spent €75.93 or more. |
| After learning or at day 14 | Review acquisition cost since launch. When the ad set is out of learning and the last seven days cost €30 or less per purchase, a single 20% increase is €290 to €348. Check the remaining monthly budget before increasing. Review again in three to four days. |
| At day 14 | If purchases cost €45 or more, check the offer, landing page and ads before changing the budget. |

Meta describes about 50 optimization events in seven days for learning. Check the current Meta guidance for the account. The stop, scale and rethink thresholds are rules of thumb.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=example_facebook_ads_campaign_brief), I can check the launch against the €75.93 stop rule and pause a qualifying ad after you confirm.
