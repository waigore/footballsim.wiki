# Evidence — issue #478

- Issue: https://github.com/waigore/footballsim/issues/478
- PRs: https://github.com/waigore/footballsim/pull/483 (merged)
- Platform(s) exercised: Linux desktop (gd-tools / Godot 4.7 headless)

## Expected

Scheduled tier-2 `tests-full` on main is green: finishing chance tripwires match the live rating landscape, and every suite loads.

## Proof

### Failures on the sticky run

Run https://github.com/waigore/footballsim/actions/runs/46115497330 — two asserts in `test_finishing.gd` (chance quality above the old bands). Census and UX VLM jobs on that run were already green.

Actuals vs old bands:

- central 11 m even: `0.0658` (band was `0.047–0.057`)
- central 12 m even: `0.0559` (band was `0.038–0.047`)
- central 12 m rating-gap: `0.0910` (band was `0.054–0.066`)

### Local prove after the fix

```text
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    23 │     23 │      0 │       0 │  115.85s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 23 test(s) passed.
```

(`gd-tools test tests/test_finishing.gd tests/test_uefa_season.gd`)

### Code change

- `tests/test_finishing.gd` — retarget 11 m / 12 m census bands to the measured post-FC-ratings levels
- `tests/test_uefa_season.gd` — pass `[]` for `cup_countries` so `uefa=true` stays the eighth create argument

## Notes

Tier-2 census on the failing run already agreed with λ, so finishing constants were left alone; only the tripwire bands moved. The UEFA create fix unblocks a suite that #477 left unloadable on current main.
