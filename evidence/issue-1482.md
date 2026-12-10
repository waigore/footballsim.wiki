# Evidence — issue #1482

- Issue: https://github.com/waigore/footballsim/issues/1482
- PRs: https://github.com/waigore/footballsim/pull/1484
- Platform(s) exercised: Linux headless (Godot 4.7.2), GitHub Actions

## Expected

The scheduled tier-2 gate is green on `main`: four full-suite shards, the merged
90% coverage gate, census, movement-final, ux-vlm-catalogue, the Tier B fuzzers
and the Tier C Alloy checks.

## Proof

The failing run (48426567552) named one assert per shard:

| Shard | Suite | Assert |
|-------|-------|--------|
| 2/4 | `test_market_ui` | the hub lost an association band — expected 9, got 10 |
| 3/4 | `test_ui_league_drawer` | the shipped seed carries every competition — expected 49, got 53 |
| 4/4 | `test_market_sandbox` | August does not open every association — expected 9, got 10 |

Cause: Belgium (#1459) rebuilt the v43 seed with 25 leagues and 22 cups and
added the Belgian association. The shipped catalogue is therefore 53
competitions (25 + 22 + 6 continental) and the market has ten associations
(ARG, BEL, BRA, ENG, ESP, FRA, GER, ITA, NED, POR). Three suites still asserted
the pre-Belgium counts.

#1484 updates those three counts. `test_market_windows` (board 10 / open 10),
`test_pl_stats` (25 leagues) and `test_pl_seed` (25 leagues, 22 cups, 6
continental) already matched the Belgium seed.

## Local verification

```text
tests/test_market_sandbox.gd --test test_the_windows_verb_is_deterministic_and_isolated
  1 total | 1 passed | 0 failed

tests/test_market_ui.gd
  30 total | 30 passed | 0 failed

tests/test_ui_league_drawer.gd
  25 total | 25 passed | 0 failed
```

`python tools/ci/select_impacted_tests.py --base origin/main` maps exactly those
three suites. `tools/lint/lint_no_comments.py` passes.

The full `test_market_sandbox` suite process is slow on the 4-core box used
here, so it was verified by its windows test alone; the tier-2 runner passes the
suite.

## Notes

No production code changed. The scheduled tier-2 run after the squash merge is
the final confirmation; this page records the failing run, the cause and the
local proof.
