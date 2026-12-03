# Meta Pixel and Conversions API health check

> Codex QA run on 1 December 2026 using the [fixture prompt](../tests/facebook-pixel-capi-health/prompt.md) and the [sample exports](README.md).

**Likely duplicate purchases starting 16 November.** That is the day of the theme update. Events Manager rose from 1.01 to 1.68 reported Purchase events per Shopify order. On the six days with server events after the update, the total equals browser plus server events. On 19 November the server sent nothing and Ads Manager purchases per order fell back to the earlier level. Check the event names and IDs to confirm the cause.

| November | Orders | Browser | Server | Events Manager total | Server/orders | Total/orders | Ads Manager purchases |
|---|---:|---:|---:|---:|---:|---:|---:|
| 9 | 38 | 27 | 37 | 38 | 0.97 | 1.00 | 21 |
| 10 | 41 | 29 | 40 | 41 | 0.98 | 1.00 | 23 |
| 11 | 40 | 28 | 39 | 41 | 0.98 | 1.03 | 22 |
| 12 | 44 | 31 | 43 | 44 | 0.98 | 1.00 | 24 |
| 13 | 52 | 36 | 50 | 52 | 0.96 | 1.00 | 29 |
| 14 | 47 | 33 | 46 | 48 | 0.98 | 1.02 | 26 |
| 15 | 39 | 27 | 38 | 39 | 0.97 | 1.00 | 21 |
| **16 · break** | 42 | 29 | 41 | 70 | 0.98 | 1.67 | 40 |
| 17 | 45 | 32 | 44 | 76 | 0.98 | 1.69 | 43 |
| 18 | 43 | 30 | 42 | 72 | 0.98 | 1.67 | 41 |
| **19 · server gap** | 40 | 28 | 0 | 28 | 0.00 | 0.70 | 22 |
| 20 | 46 | 32 | 45 | 77 | 0.98 | 1.67 | 44 |
| 21 | 55 | 39 | 53 | 92 | 0.96 | 1.67 | 52 |
| 22 | 49 | 34 | 48 | 82 | 0.98 | 1.67 | 46 |

| Measure | 9-15 November | 16-22 November, excluding 19 November |
|---|---:|---:|
| Shopify orders | 301 | 280 |
| Server events per order | 97.3% | 97.5% |
| Browser events per order | 70.1% | 70.0% |
| Events Manager total per order | 1.01 | 1.68 |
| Ads Manager purchases | 166 | 266 |
| Ads Manager purchases per order | 0.55 | 0.95 |
| Reported cost per purchase | €26.02 | €14.14 |
| Spend per Shopify order | €14.35 | €13.44 |

The Ads Manager ratio rose 1.72×. Using the earlier ratio, about **112 of the 266 reported purchases** were above baseline (266 − 280 × 166/301). Reported cost fell much more than spend per order. Spend per order fell by about 6%. The event counts suggest duplicates inflated the larger reported improvement. On 19 November, 22 reported purchases on 40 orders gave a ratio of 0.55.

**Matching.** Purchase Event Match Quality is 5.4. Email coverage is 92%, browser ID 81%, and value and currency 100%. Phone is present on 15% of server events and external ID on none. Click ID is present on 38%. Check how many orders actually followed an ad click before setting a click-ID target. AddToCart has a score of 4.1 and 9% email coverage. Low email coverage is expected before checkout.

1. For the same order, send the same event name and event ID from the browser and server. This is Meta's deduplication rule. Use Test Events to check both copies of a test Purchase.
2. Check the integration job and token around 19 November. Set an alert for a day with website orders and zero server events.
3. Add phone and a stable external ID where available, using Meta's required hashing. Check that the click ID survives the checkout where there was an ad click.
4. Verify that Events Manager returns near one Purchase event per order and that Ads Manager purchases per order return toward 0.55, using the same attribution and order scope. Check for an Events Manager ratio of 0.90 to 1.10.

The thresholds used here are rules of thumb: a ratio above 1.30 with both sources sending, zero events with at least five orders, and Purchase Event Match Quality below six. The exports contain no event IDs and give no source time zones.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=example_facebook_pixel_capi_health), I can compare fresh Meta Ads purchases and Shopify orders to see whether the ratio returns toward 0.55 after the fix.
