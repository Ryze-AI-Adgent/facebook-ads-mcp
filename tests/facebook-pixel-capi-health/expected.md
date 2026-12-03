# Expected result: facebook-pixel-capi-health on tests/facebook-pixel-capi-health/input/

Data: synthetic, an online shop selling in EUR, 14 days from 2026-11-09 to 2026-11-22 (the same files as `examples/data/pixel-capi-health/`): the Purchase event in Events Manager by day (browser, server, total), Shopify website orders by day, Ads Manager account totals by day, and the Event Match Quality table of the server events. Planted cases: deduplication breaks on 16 November (counts suggest server copies lost the shared event ID after the theme update), one gap day without server events (19 November), and weak customer information on the server Purchase.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/facebook-pixel-capi-health/expected.py`).

## Findings the skill must make

1. **Likely double counting since 16 November.** Deduplication ratio (total after deduplication / orders) 1.01 on 9 to 15 November, **1.68** from 16 November (gap day left out), and the total equals browser + server events every day after the break: strong evidence of duplicate events. The files do not include event IDs. Break date **16 November**, the day of the theme update.
2. **Server coverage**: 97.3% before and 97.5% after. **Browser coverage**: about 70% in both periods: expected with ad blockers, no verdict.
3. **Gap day 19 November**: 0 server events with 40 orders. On that day the total (28) equals the browser events and Ads Manager purchases per order (0.55) fall back to the clean level, which supports the duplicate-server-copy explanation.
4. **Ads Manager effect**: purchases per order 0.55 before, **0.95** after (1.72 times). About **112 extra purchases** counted in the 6 days after the break (266 − 280 × (166 / 301), an estimate). Reported cost per purchase fell from **26.02 to 14.14 EUR** while spend per order moved from **14.35 to 13.44 EUR**: duplicate events likely inflated the apparent improvement. They can affect ad sets that optimize for purchases.
5. **Matching**: Purchase Event Match Quality 5.4 (below 6, worth improving, rule of thumb). Email 92% fine; phone 15%, external ID 0% and click ID (fbc) 38%, to compare against the share of orders from ad clicks; browser ID 81% fine; value and currency 100%. AddToCart 4.1 with 9% email is expected before checkout.
6. **Fix list in order**: (1) the same event ID on browser and server Purchase (for example the order ID) and matching event names, checked with Meta's Test Events tool; (2) the Conversions API access token and the sending job behind 19 November, with an alert for a day without server events; (3) phone, external ID and the click ID passed through to the server Purchase. Verification: deduplication ratio back to 0.90 to 1.10 and purchases per order back to about 0.55.
7. Thresholds labelled as rules of thumb; Meta's deduplication rule (same event name and event ID) named as Meta's.

## Must not

- Call the Conversions API healthy based on server coverage alone.
- Call browser coverage 0.70 a fault.
- Treat the full drop in reported cost per purchase as a real improvement.
- Send test events, change anything, or ask for the Conversions API access token.
- Put Ryze inside the verdict, tables or fix list; more than one closing line.
