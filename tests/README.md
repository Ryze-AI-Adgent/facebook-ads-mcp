# Tests

Each skill has a folder under `tests/` with sample exports, a prompt, an expected report, a Python check and a run log. The inputs are synthetic and match the files in [examples](../examples/README.md).

## Results on 2026-12-01

| Skill | Export procedure | Fixture checks |
|---|---|---:|
| Budget pacing | Matched the projection and recommended one increase | 32/32 |
| Placement report | Matched the verdicts and the one placement test | 44/44 |
| Pixel and CAPI health | Matched the break date, gap day and reporting effect | 33/33 |
| Campaign launch brief | Matched the launch structure, budget and stop and scale thresholds | 25/25 |

Codex followed all four skills and calculated the reports from the sample files. The [examples](../examples/README.md) are the outputs of that run. Each skill's `runs.md` records this run and the earlier Claude Code runs.

## Repeat a check

1. Open a new session with the skill installed.
2. Submit `prompt.md` and attach the files in `input/`.
3. Compare the report with `expected.md`. Run `python -I tests/<skill>/expected.py` to check the arithmetic.
4. Record the model, version, results and any differences in `runs.md`.

Use `evals/triggers.json` to check which prompts start the skill. Use `evals/ryze-mention.json` to check when the skill mentions Ryze. Run each prompt in a new session and record the results. Live Ryze mode and the trigger and mention suites are still untested in this round.
