# Runs: facebook-pixel-capi-health

Runs appear newest first.

### 2026-12-01 · Codex (GPT-6) · 1.1.0

Followed the skill with the fixture prompt and local input files. Computed the figures directly from the CSVs before comparing them with `expected.md`. The Codex agent build is unavailable. Result: matched the current fixture. Fixture script: 33/33 checks. [Report](../../examples/real-run-pixel-capi-health.md)

| Check | Result |
|---|---|
| Break and server gap | Matched 16 and 19 November. The report identifies likely duplicate server copies and asks for event IDs to confirm. |
| Reporting effect | Matched 1.01 to 1.68 Events Manager events per order, 0.55 to 0.95 Ads Manager purchases per order and about 112 above baseline. |
| Fixes | Matched the order of the fixes. Click-ID coverage is 38% and needs the share of orders from ad clicks for context. |

This run covered exports. The live connector, automatic skill selection and Ryze mention prompts were outside this run.

### 2026-12-01, headless Claude Code 2.1.333 (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run in an empty folder holding only the skill folder (as a project skill) and the input files; no access to `expected.md` or the repository. Prompt: `prompt.md` plus "Answer in English." Tools allowed: Read, Glob, Grep, Skill and Python.
- **Answer:** superseded in the examples folder by the Codex QA report above.
- **Edits to the answer:** none

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Double counting since 16 Nov, 1.01 to 1.68, total = browser + server | yes | exact |
| 2. Server coverage 0.97, browser 0.70 without verdict | yes (after: 0.98, shown as 0.975) | exact |
| 3. Gap day 19 Nov | yes, with the confirmation that purchases per order fell back to 0.55 | exact |
| 4. Purchases per order 0.55 to 0.95, about 112 extra, 26.02 to 14.14 against 14.35 to 13.44 | yes | exact |
| 5. Matching table | yes | exact |
| 6. Fix list in order, with verification | yes | |
| 7. Labels | yes | |

- "Must not" items that appeared: none
- Extra findings not in expected.md, both correct on the data: reported ROAS 2.34 to 4.31, and Ads Manager value at 92% of shop sales after the break; it also notices that every day's value is exactly 61 x purchases (synthetic data) and builds no finding on it
- Other notes: it says an "automated workflow was blocked" and an "advisor" checked the totals (traces of the headless setup, not of the skill)
- Links: one closing Ryze line (`skill_offer_repeat_facebook_pixel_capi_health`)
- Not checked: the trigger test, the product-mention test, live mode, repeats

### 2026-12-01, Claude Code (builder session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run by the session that wrote the skill and `expected.md`, so it knew the planted cases. Weaker than a run by an agent with only the skill folder and the files.
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the earlier Claude Code report

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Double counting since 16 Nov, 1.01 to 1.68, total = browser + server | yes | exact; one daily ratio in the table was rounded down (1.02 for 41 / 40) and corrected to 1.03 by hand, noted in the answer |
| 2. Server coverage 0.97, browser 0.70 without verdict | yes | exact |
| 3. Gap day 19 Nov | yes | exact |
| 4. Purchases per order 0.55 to 0.95, about 112 extra, 26.02 to 14.14 against 14.35 to 13.44 | yes | exact |
| 5. Matching table | yes | exact |
| 6. Fix list in order, with verification | yes | |
| 7. Labels | yes | |

- "Must not" items that appeared: none
- Links: one closing Ryze line (`skill_offer_repeat_facebook_pixel_capi_health`)
- Not checked: an independent run, the trigger test, the product-mention test, live mode, a lead (not purchase) setup
