# Evidence — issue #2077

- Issue: https://github.com/waigore/footballsim/issues/2077
- PRs (all merged):
  - #2080 match engine narrow doors — https://github.com/waigore/footballsim/pull/2140, https://github.com/waigore/footballsim/pull/2147, https://github.com/waigore/footballsim/pull/2186, https://github.com/waigore/footballsim/pull/2208, https://github.com/waigore/footballsim/pull/2214
  - #2081 duel/keeper doors, retire `attr_envelope.gd` — https://github.com/waigore/footballsim/pull/2123
  - #2082 `LeagueSeason` six-layer chain — https://github.com/waigore/footballsim/pull/2118, https://github.com/waigore/footballsim/pull/2149, https://github.com/waigore/footballsim/pull/2150, https://github.com/waigore/footballsim/pull/2151, https://github.com/waigore/footballsim/pull/2152, https://github.com/waigore/footballsim/pull/2154, https://github.com/waigore/footballsim/pull/2155, https://github.com/waigore/footballsim/pull/2156
  - #2083 match engine narrow doors and folds — https://github.com/waigore/footballsim/pull/2218, https://github.com/waigore/footballsim/pull/2220, https://github.com/waigore/footballsim/pull/2221, https://github.com/waigore/footballsim/pull/2222, https://github.com/waigore/footballsim/pull/2224
  - #2084 domain-fixture test migration — https://github.com/waigore/footballsim/pull/2158, https://github.com/waigore/footballsim/pull/2159, https://github.com/waigore/footballsim/pull/2160, https://github.com/waigore/footballsim/pull/2161, https://github.com/waigore/footballsim/pull/2164, https://github.com/waigore/footballsim/pull/2165, https://github.com/waigore/footballsim/pull/2166, https://github.com/waigore/footballsim/pull/2167, https://github.com/waigore/footballsim/pull/2169, https://github.com/waigore/footballsim/pull/2170, https://github.com/waigore/footballsim/pull/2171
  - #2085 retire the `league_season` hub pin — https://github.com/waigore/footballsim/pull/2172, https://github.com/waigore/footballsim/pull/2174, https://github.com/waigore/footballsim/pull/2175, https://github.com/waigore/footballsim/pull/2182
- Platform(s) exercised: headless Linux test runner and CI on `main` (`916eed66`); game-code/test refactors only, no player-visible changes.

## Expected

From the container acceptance: all six sub-issues completed and verified; the hub allowlist holds exactly four foundation hubs and `--check-complete` passes; `attr_envelope.gd`, `knockout_envelope.gd`, and `watch_envelope.gd` are gone while `match_envelope.gd` keeps only the three allowed watched-match probes; size/lint caps hold; and `DR-20261210-05` records the four-hub ceiling.

## Proof

### Sub-issues

All six tracked sub-issues (#2080, #2081, #2082, #2083, #2084, #2085) are closed with the `resolved` label. Each sub-issue has its own evidence page with the merged PR list and test/lint runs.

### Hub allowlist and graph selection (on `main`)

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (920 .gd files, 4 hubs)
```

`tools/arch/arch_test_hubs.toml` measures exactly four foundation hubs:

| Hub file | Pinned suites |
|----------|---------------|
| `scripts/data/pl_db.gd` | 15 |
| `tests/support/scratch.gd` | 14 |
| `tests/support/season_mint.gd` | 15 |
| `scripts/ui/ui_theme.gd` | 15 |

`scripts/sim/league/league_season.gd` is no longer pinned.

### Envelope cleanup

```text
$ git ls-files | grep -E 'envelope\.gd$'
tests/support/match_envelope.gd

$ grep -rn "TestMatchEnvelope" tests/ --include='*.gd'
tests/test_league_season.gd
tests/test_league_cups.gd
tests/test_friendlies_flows.gd
```

`attr_envelope.gd`, `knockout_envelope.gd`, and `watch_envelope.gd` are deleted; `match_envelope.gd` has only the three allowed watched-match drive-once consumers.

### Lints (on `main`)

```text
$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

$ python3 tools/lint/lint_no_comments.py
All 1113 in-scope .gd files are comment-free.
```

### Wiki Design Record

`DR-20261210-05` now records the achieved four-foundation-hub ceiling (`pl_db`, `scratch`, `season_mint`, `ui_theme`) and notes that the `league_season` pin retired with #2085.

## Notes

The container is complete: every sub-issue is closed and verified, the hub allowlist is down to four foundation hubs, the temporary match-engine envelopes are retired, and the design record records the achieved ceiling. Wiki tasks for the container are done on this page plus `DR-20261210-05`.
