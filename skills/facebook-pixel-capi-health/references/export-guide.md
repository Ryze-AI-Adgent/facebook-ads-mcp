# Export guide

Menu labels vary by account. If a label differs, export the fields listed below.

## File 1. Events Manager, the main event by day (needed)

Events Manager does not offer a simple CSV of this table in every account, so a typed table or screenshots are fine.

1. Open Events Manager and choose the pixel (dataset) the ads use.
2. Open the Overview and select the main event (Purchase).
3. Set the date range to the last 14 days.
4. For each day, note: events received from the **browser**, events received from the **server**, and the **total** Meta shows for the event. Hovering over the chart or switching the view to a table usually shows the daily numbers.
5. If the event details show deduplication information, take a screenshot of it as well.

| Column | Why |
|---|---|
| Day | which day each row is; keep days with zero events |
| Browser events received | browser coverage, gap days |
| Server events received | server coverage, gap days |
| Total events received (after deduplication) | deduplication ratio and break date |

## File 2. Shop orders by day (needed)

From Shopify: Analytics > Reports > orders or sales over time, by day, same 14 days; export CSV. Other shops have a similar report. Only orders through the website checkout: leave out phone, marketplace and shop-floor orders if the report can split them.

| Column | Why |
|---|---|
| Day | joins with the other files |
| Orders | the real count every ratio is built on |
| Total sales, currency | context; the value check uses the Ads Manager value |

## File 3. Ads Manager, account level by day (recommended)

Ads Manager > Campaigns tab, select all, Breakdown > By time > Day, same 14 days, export CSV (Meta's help on exporting: https://www.facebook.com/business/help/205067636197240). An account total per day is enough.

| Column | Why |
|---|---|
| Day | joins with the other files |
| Amount spent | reported cost per purchase, spend per order |
| Website purchases | purchases per order, extra purchases counted |
| Website purchases conversion value | value present and plausible |

## File 4. Event Match Quality and customer information (recommended)

Events Manager > the pixel > the main event > Event Match Quality (server events). Take a screenshot, or type: the score, and the coverage percentage for email, phone number, external ID, click ID (fbc), browser ID (fbp), client IP address, client user agent, value and currency. Add AddToCart and InitiateCheckout if shown.

## Sanity checks before the check

- The same 14 days in every file, in the same time zone (or say which is different).
- Days with zero events are in file 1 as zero, not missing.
- The orders count only website checkout orders.
- Note any change to the site, checkout, theme or apps in the window and its date.
