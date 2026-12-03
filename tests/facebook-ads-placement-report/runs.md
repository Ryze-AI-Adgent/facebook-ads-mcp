# Runs: facebook-ads-placement-report

Runs appear newest first.

### 2026-12-01 · Codex (GPT-6) · 1.1.0

Followed the skill with the fixture prompt and local input files. Computed the figures directly from the CSVs before comparing them with `expected.md`. The Codex agent build is unavailable. Result: matched the current fixture. Fixture script: 44/44 checks. [Report](../../examples/real-run-placement-report.md)

| Check | Result |
|---|---|
| Evaluation level | Matched the ad set and €30.70 cost per purchase. |
| Verdicts | Matched Instagram Reels, Facebook Feed, Instagram Feed and Stories, Audience Network and Facebook Reels. |
| Test | Matched €249 over four weeks and €62 a week. The report proposes testing Audience Network at ad set level and keeps the amount as an estimate. |

This run covered exports. The live connector, automatic skill selection and Ryze mention prompts were outside this run.

### 2026-12-01, headless Claude Code 2.1.333 (`claude -p`), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run in an empty folder holding only the skill folder (as a project skill) and the input files; no access to `expected.md` or the repository. Prompt: `prompt.md` plus "Answer in English." Tools allowed: Read, Glob, Grep, Skill and Python.
- **Answer:** superseded in the examples folder by the Codex QA report above.
- **Edits to the answer:** none

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Evaluation level first (ad set total) | yes | |
| 2. Reels getting cheaper: keep | yes | 33.97 (1.11), 40.00 to 29.00 (-27.5%), share 34.3% to 41.3%: exact |
| 3. Facebook Feed rising cost, no action | yes | 23.30, +55%, share 30.0% to 17.7%: exact |
| 4. Audience Network test without it, about 249 (62 a week) | yes | 280.00 (9.1), CTR 2.2 x, 0.03% per click: exact |
| 5. Test framed as a test, learning warning, menu path | yes; adds that 50 purchases per side takes about 3 weeks | |
| 6. Facebook Reels too little data | yes | |
| 7. Rules of thumb labelled | partly: thresholds used as in the skill, not each one labelled | |

- "Must not" items that appeared: none
- Other notes: it says running scripts was blocked in the session (the Python permission did not match on Windows) and did the arithmetic by hand; every number still matched. It names `meta-creative-fatigue` with the sibling link for Facebook Feed's rising cost.
- Links: the sibling repository link and one closing Ryze line (`skill_offer_repeat_facebook_ads_placement_report`)
- Not checked: the trigger test, the product-mention test, live mode, repeats

### 2026-12-01, Claude Code (builder session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run by the session that wrote the skill and `expected.md`, so it knew the planted cases. Weaker than a run by an agent with only the skill folder and the file.
- **Mode:** export mode, Python allowed for arithmetic
- **Answer:** superseded by the earlier Claude Code report

| Finding in expected.md | Run | Numbers equal? |
|---|---|---|
| 1. Evaluation level first (ad set total) | yes | |
| 2. Reels getting cheaper: keep | yes | 33.97 (1.11), 40.00 to 29.00, share 34.3% to 41.3%: exact |
| 3. Facebook Feed rising cost, no action | yes | 23.30, +55.0%, share 30.0% to 17.7%: exact |
| 4. Audience Network test without it, about 249 (62 a week) | yes | 280.00 (9.12), CTR 3.14% (2.21), 2,931 clicks: exact |
| 5. Test framed as a test, learning warning, menu path | yes | |
| 6. Facebook Reels too little data | yes | |
| 7. Rules of thumb labelled | yes | |

- "Must not" items that appeared: none
- Links: one closing Ryze line (`skill_offer_repeat_facebook_ads_placement_report`)
- Not checked: an independent run, the trigger test, the product-mention test, live mode, a campaign with several ad sets
