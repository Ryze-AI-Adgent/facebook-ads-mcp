# Runs: facebook-ads-campaign-brief

Runs appear newest first.

### 2026-12-01 · Codex (GPT-6) · 1.1.0

Followed the skill with the fixture prompt and local input files. Computed the figures directly from the CSVs before comparing them with `expected.md`. The Codex agent build is unavailable. Result: matched the current fixture. Fixture script: 25/25 checks. [Report](../../examples/real-run-campaign-brief.md)

| Check | Result |
|---|---|
| Cost and budget | Matched €37.97 cold cost, €36.40 break-even, one ad set and a €290 daily budget. |
| Launch | Matched targeting, placements, attribution and asset mix. Uses the 180-day purchaser exclusion without assuming the full email list is buyers. |
| Stop and scale | Matched €75.93, €348 and €45. The scale step is a recommendation for Ads Manager. |

This run covered exports. The live connector, automatic skill selection and Ryze mention prompts were outside this run.

### 2026-12-01, headless Claude Code 2.1.333 (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run in an empty folder holding only the skill folder (as a project skill) and the input files; no access to `expected.md` or the repository. Prompt: `prompt.md` plus "Answer in English." Tools allowed: Read, Glob, Grep, Skill and Python.
- **Answer:** superseded in the examples folder by the Codex QA report above.
- **Edits to the answer:** two, noted at its top: the UTM ad-name macro in double curly braces changed to `<ad name>`, and one word about what the serum costs the customer removed from the landing-page line of the launch checklist

| Item in expected.md | Run | Numbers equal? |
|---|---|---|
| Realistic cold cost 37.97 (90 days 36.69), warm 20.59, blended 34.08 named | yes (also blended 90 days, 32.94) | exact |
| Break-even 36.40, target 30 named as a goal | yes | exact |
| 290.32 per day, 271.19 minimum, 1 ad set | yes | exact |
| 290 a day, about 54 a week, about 237 in December | yes | exact (9,000 / 37.97 instead of 8,990 / 37.97; both round to 237) |
| Second ad set about 16,814 | yes | exact |
| No separate retargeting ad set, visitors kept in | yes | |
| Structure, exclusions, placements, attribution | yes; **differs**: it also excludes the 4,200 customer list (stated as an assumption) and advises pausing the three old campaigns at launch | |
| Launch set and held-back creatives | yes, 6 ads at launch | |
| Stop 76, scale 348, rethink 45 | yes, plus a watch line at 40.65 (290.32 x 7 / 50) | exact |

- "Must not" items that appeared: none
- Other notes: it says writing `answer.md` was blocked in this mode (the run had no write permission, as intended)
- Links: one closing Ryze line (`skill_offer_repeat_facebook_ads_campaign_brief`)
- Not checked: the trigger test, the product-mention test, live mode, an account without past results, repeats

### 2026-12-01, Claude Code (builder session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run by the session that wrote the skill and `expected.md`, so it knew the planted cases. Weaker than a run by an agent with only the skill folder and the files.
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the earlier Claude Code report

| Item in expected.md | Run | Numbers equal? |
|---|---|---|
| Realistic cold cost 37.97 (90 days 36.69), warm 20.59, blended 34.08 named | yes | exact |
| Break-even 36.40, target 30 named as a goal | yes | exact (4.3% and 17.6% written as "about 4%" and "about 18%") |
| 290.32 per day, 271.19 minimum, 1 ad set | yes | exact |
| 290 a day, about 53.5 a week, about 237 in December (300 at target) | yes | exact |
| Second ad set about 16,814 | yes | exact |
| No separate retargeting ad set, visitors kept in | yes | 25 a day, 8.5 a week: exact |
| Structure, exclusions, placements, attribution | yes | |
| Launch set and held-back creatives | yes | 2 videos, 2 statics, 1 carousel at launch |
| Stop 76, scale 348, rethink 45 | yes | exact |

- "Must not" items that appeared: none
- Links: one closing Ryze line (`skill_offer_repeat_facebook_ads_campaign_brief`)
- Not checked: an independent run, the trigger test, the product-mention test, live mode, an account without past results
