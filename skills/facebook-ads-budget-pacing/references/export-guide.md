# Export guide

Menu labels vary by account. If a label differs, export the fields listed below.

## How to export (send this to the user)

1. Open Ads Manager and choose the ad account.
2. Set the date range (top right): from the 1st of the month (or the flight start) to yesterday.
3. Open the **Campaigns** tab. Do not select single campaigns: export all campaigns with spend. Paused campaigns that spent this month must be in the file: if a filter hides them, clear it.
4. Columns: use the Columns menu, choose "Customize columns", tick the columns below, and save the set (for example as "Pacing") so the next export is one click.
5. Breakdown: use the Breakdown menu, "By time" > "Day".
6. Export: the export or download option above the table (in many accounts Reports > "Export table data"), CSV or XLSX.

Meta's help page on exporting: https://www.facebook.com/business/help/205067636197240

Column names in the file can differ slightly from the names on screen. That is fine: map them by meaning.

## File 1. Campaigns by day (needed)

**Tab and breakdown:** Campaigns, Breakdown > By time > Day
**Period:** the 1st of the month (or flight start) to yesterday
**Columns the skill uses:**

| Column on screen | Why |
|---|---|
| Day (or Reporting starts) | which day each row is |
| Campaign name | one line per campaign in the report |
| Campaign delivery | active, off, ended: paused campaigns keep their spend |
| Budget | the budget as it is set today (daily or lifetime, or "Using ad set budget") |
| Ends | end date of a lifetime budget |
| Amount spent | spent so far, run rate, budget-limited test |
| Results, Result indicator, Cost per result | where extra money goes and where cuts come from |

**If the daily breakdown is not offered:** export the Campaigns tab for the last 7 days (one file) and for the month to date (another file). The budget-limited verdict is then preliminary.

## File 2. Ad sets (only when budgets are set at ad set level)

**Tab and breakdown:** Ad sets, Breakdown > By time > Day
**Period:** the same dates
**Columns:** Ad set name, Campaign name, Ad set delivery, Budget, Ends, Amount spent, Results, Cost per result

## Sanity checks before the check

- One currency in the file, and the account time zone known.
- The last day in the file is yesterday; today's partial day is left out.
- Every campaign that spent this month is in the file, paused ones included.
- If spend of a campaign jumps on one day and stays there, a budget was probably changed that day; confirm the date with the user.
