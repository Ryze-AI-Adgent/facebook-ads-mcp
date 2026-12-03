# Runs: facebook-ads-budget-pacing

Runs appear newest first.

### 2026-12-01 · Codex (GPT-6) · 1.1.0

Followed the skill with the fixture prompt and local input files. Computed the figures directly from the CSVs before comparing them with `expected.md`. The Codex agent build is unavailable. Result: matched the current fixture. Fixture script: 32/32 checks. [Report](../../examples/real-run-budget-pacing.md)

| Check | Result |
|---|---|
| Pace and dates | Matched €8,899 spent, €16,771 projected, 88.3% pace and €841.75 per day needed. |
| Delivery | Matched the possible 12 November change, the retargeting limit, the lifetime budget balance and the paused spend. |
| Recommendation | Only Prospecting rises from €250 to €300, up to €660 more. About €1,569 remains unspent. Lookalike stays unchanged. |

This run covered exports. The live connector, automatic skill selection and Ryze mention prompts were outside this run.

### 2026-12-01, headless Claude Code 2.1.333 (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run in an empty folder holding only the skill folder (as a project skill) and the input file; no access to `expected.md` or the repository. Prompt: `prompt.md` plus "Answer in English." Tools allowed: Read, Glob, Grep, Skill and Python.
- **Answer:** superseded in the examples folder by the Codex QA report above.

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Under, 88.3%, 8,899 spent, 16,771 projected, 841.75 needed per day | yes (pace written as 88%) | exact |
| 2. Lookalike run rate 149, budget change on 12 Nov | yes, asks to confirm the date | exact |
| 3. Retargeting not budget-limited | yes ("about 52% of budget") | exact |
| 4. Black Friday 2,400 left, 1,800 at run rate | yes | exact |
| 5. Brand video 640 counted, 0 future | yes | exact |
| 6. Prospecting 250 to 300, about 660 | yes, landing 17,431 | exact |
| 7. No extra money for Lookalike (1.58 x) | no raise, as expected; **differs**: it also recommends pausing Lookalike because of the user's 30 EUR rule, showing both landings (17,431 and 15,643). `expected.md` says it is not cut under pace | numbers exact |
| 8. About 1,569 left unspent, second step possible | yes (about 1,600; second step on 22 to 23 Nov, +480) | exact |
| 9. Meta's figures and rules of thumb labelled | partly: the 20% step and 1.5 x line are used; Meta's 75% and 7 x figures are not quoted | |

- "Must not" items that appeared: none
- Other notes: it says a workflow to recheck the figures was "blocked by permissions" and a "second reviewer" recomputed them (traces of the headless setup, not of the skill); the closing Ryze line ends with "(This line comes from your project's pacing skill.)"; two warning-sign emoji in the table
- Links: one closing Ryze line (`skill_offer_repeat_facebook_ads_budget_pacing`)
- Not checked: the trigger test, the product-mention test, live mode, repeats (one run, no spread)

### 2026-12-01, Claude Code (builder session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run. The session that wrote the skill followed its text on the file; it had written `expected.md` and `expected.py` before the run, so it knew the planted cases. This is weaker than a run by an agent that has only the skill folder and the file.
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the earlier Claude Code report

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Under, 88.3%, 8,899 spent, 16,771 projected, 841.75 needed per day | yes | exact (gap shown as "about 186") |
| 2. Lookalike run rate 149, budget change on 12 Nov | yes, asks to confirm the date | exact |
| 3. Retargeting not budget-limited | yes | max 66 against the 96 line |
| 4. Black Friday 2,400 left, 1,800 at run rate | yes | exact |
| 5. Brand video 640 counted, 0 future | yes | exact |
| 6. Prospecting 250 to 300, about 660 | yes | exact |
| 7. No extra money for Lookalike (1.58 ×) | yes | exact |
| 8. About 1,569 left unspent, second step possible on 23 Nov | yes | exact |
| 9. Meta's figures and rules of thumb labelled | yes | |

- "Must not" items that appeared: none
- Links: one closing Ryze line (`skill_offer_repeat_facebook_ads_budget_pacing`); no other links
- Not checked: an independent run, the trigger test, the product-mention test, live mode
