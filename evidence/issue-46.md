# Evidence — issue #46

- Issue: https://github.com/waigore/footballsim/issues/46
- PRs: [pull/50](https://github.com/waigore/footballsim/pull/50) (merged 2026-11-23, squash `7abb71d`)
- Platform(s) exercised: GitHub Actions `ubuntu-latest` (headless) and macOS arm64 (headless)

## Expected

One **sim-only** Manchester United v Manchester City match (seed **1000**) runs to
full time through `MatchEngine`, prints the final score and exits — no pitch, HUD,
team select or highlights. CI's `e2e-smoke` check runs that script, and the smoke
wall budget is documented at 4 minutes.

## Proof

### Merged CI run — job `e2e-smoke`

Run: https://github.com/waigore/footballsim/actions/runs/45204981610/job/137798291843
(job `pass` in **2m11s**, which includes checkout, Godot setup and `--import`)

```text
SMOKE kickoff MUN v MCI seed=1000
SMOKE half time MUN 0-1 MCI clock=45:00 +02:09
SMOKE full time MUN 0-2 MCI clock=90:00 +04:40
SMOKE OK MUN 0-2 MCI seed=1000 ticks=340853 wall=117.3s
```

### Local run — macOS arm64

```text
$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE kickoff MUN v MCI seed=1000
SMOKE half time MUN 0-1 MCI clock=45:00 +02:09
SMOKE full time MUN 0-2 MCI clock=90:00 +04:40
SMOKE OK MUN 0-2 MCI seed=1000 ticks=340853 wall=121.9s
exit=0
```

Same scoreline, same 340853 ticks and the same added time on both platforms, so
the smoke is deterministic and finishes in roughly a quarter of the 4 minute job
budget.

### Failure path — budget cut to 1 s

```text
SMOKE FAIL match did not reach full time in 1s (phase=play clock=03:00)
exit=1
```

The script stops and fails instead of running into the CI job timeout.

## Acceptance

| Issue bullet | Evidence |
|--------------|----------|
| `godot --headless --path . --script res://tools/e2e_smoke.gd` completes MUN–MCI and prints a score | Both logs above |
| Exits as soon as full time is reached | `quit(0)` right after `SMOKE OK`; 117 s of a 240 s job |
| CI `e2e-smoke` runs the script when project + script exist; fails if the match does not finish | Job 137798291843 ran it and passed; failure probe exits 1 |
| Smoke wall budget documented and set to 4 minutes | `.github/workflows/ci.yml` `timeout-minutes: 4`; `docs/testing.md`, `docs/pull-requests.md`, `docs/README.md`, `AGENTS.md` |
| Wiki / docs note the new smoke behavior and budget | `docs/testing.md` § E2E smoke; this page |
| Desktop + mobile playability | N/A — CI harness only, no player-facing surface |

## Notes

- No wiki rule page described the CI smoke before this issue (searched the wiki
  for smoke / e2e / CI test notes), so no Simulation rules page changed; the
  in-repo `docs/testing.md` carries the behavior and budget.
- The smoke is a required tier-1 check and now measures the engine, not the
  presentation layer (REQ-P3 / RUB-P3).
