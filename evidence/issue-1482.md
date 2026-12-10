# Evidence — issue #1482

- Issue: https://github.com/waigore/footballsim/issues/1482
- PRs: https://github.com/waigore/footballsim/pull/1484 (merged `4bf83acd`), https://github.com/waigore/footballsim/pull/1493 (merged `55c28062`)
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

## Fourth count (run 48446731096)

After #1484 merged, the scheduled tier-2 run on `main` passed every other job
but still failed `tests-full shard 2/4`:

```text
test_conditions_constraints.test_every_family_shares_one_count
  market counted 71 predicates, not 70
```

C-DATA-01 (#1483) added `C-DATA-01`, so `data/market_constraints.json` holds
**71** predicates (all checked). `tests/test_market_constraints.gd` already
pinned 71, but the cross-family table in
`tests/test_conditions_constraints.gd` still expected 70.

#1493 bumps that one expected count. I compared every family in the table
against its registry JSON (`data/*_constraints.json`); market was the only
stale row.

## Local verification (fourth count)

```text
tests/test_conditions_constraints.gd
  20 total | 20 passed | 0 failed

tests/test_market_constraints.gd
  37 total | 37 passed | 0 failed
```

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

## Tier-1 proof

The count fix alone put `test_market_sandbox` over the tier-1 240 s process
budget: the suite minted a dozen separate seeded worlds, and the Belgium seed
made every mint dearer. The second commit routes the PL-only sandbox verbs
through one shared seed; the repeat and forced-injection checks only compare two
runs, so they do not need distinct seeds. Clearance keeps its PL+LL pair and the
fuzz corpus and market fixture keep their own worlds.

PR checks after both commits (run 48445561433, head `e5b3e814`):

```text
tests pass 2m40s | build pass | static-lints pass | constraints-lint pass
e2e-smoke pass 3m15s | ux-vlm pass | ai-bench-report pass
```

## Notes

No production code changed. The scheduled tier-2 run after the squash merge is
the final confirmation; this page records the failing run, the cause, the speed
fix and the tier-1 proof.

## Tier-2 green (run 48464631953)

Manual tier-2 dispatch on `main` at the merged SHA `55c28062` completed with
conclusion **success**. Every job the failing runs named now passes:

```text
tests-full shard 1/4, 2/4, 3/4, 4/4   success
coverage-gate (merged 90%)            success
census (+ assert dispersion+budget)    success
movement-final                        success
ux-vlm-catalogue                      success
fuzz, shape-fuzz, match-clock-fuzz,
added-time-fuzz (Tier B)              success
alloy (all families, Tier C)          success
sticky ci-tier2 issue                 success
```

The gate is green on `main`; the issue acceptance is met. Ready for
verification.
