# Evidence — issue #2080

- Issue: https://github.com/waigore/footballsim/issues/2080
- PRs: https://github.com/waigore/footballsim/pull/2140 (merged), https://github.com/waigore/footballsim/pull/2147 (merged), https://github.com/waigore/footballsim/pull/2186 (merged), https://github.com/waigore/footballsim/pull/2208 (merged), https://github.com/waigore/footballsim/pull/2214 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on a local Linux worktree; shared match-engine geometry only, so desktop and mobile behaviour is unchanged.

## Expected

`tests/test_pitch_geometry.gd` drives pitch geometry through production sheets with no `TestMatchEnvelope` or `MatchEngine` reference; the seeded-match reproducibility check moves to `tests/test_engine_rules.gd`; `tests/test_match_restart_kicks.gd` drives `MatchRestartSheet` directly with explicit inputs; `tests/test_knockout_constraints.gd` drives `MatchDeciderSheet` directly with no `TestKnockoutEnvelope` or `MatchEngine` reference, and watched settlement runs through `LeagueSeasonWatch.record_decider`; and the dead `settle_watch` / `stats_*`, `pitch_*`, `restart_*`, `injury_outcome`, `bench_facts`, and knockout-envelope helpers leave the test support files.

## Proof

### Logs

```text
$ gd-tools test --timeout 120 tests/test_pitch_geometry.gd tests/test_engine_rules.gd
Total 80  Passed 80  Failed 0

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1030 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 695 churn (max 2880), 16 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/select_impacted_tests.py --base origin/main \
    scripts/sim/match_engine/pitch_sheet/match_pitch_sheet.gd \
    tests/test_pitch_geometry.gd
... tests/test_pitch_geometry.gd

$ grep -nE "TestMatchEnvelope|MatchEngine" tests/test_pitch_geometry.gd
(no matches)
```

### Restart kicks narrow door (PR #2147)

```text
$ gd-tools test tests/test_match_restart_kicks.gd
Total 12  Passed 12  Failed 0

$ gd-tools test --coverage --parallel 4 --timeout 240 <27 impacted suites>
Total 957  Passed 952  Failed 5 (five heavy suites hit the 240s cap under local load)
$ gd-tools test --timeout 600 tests/test_league_cups.gd tests/test_goal_highlights.gd tests/test_lineup_constraints.gd tests/test_match_report_constraints.gd tests/test_friendlies_flows.gd
Total 234  Passed 234  Failed 0

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (96% vs 80% required)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (861 .gd files, 5 hubs)

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 7 files (max 64), 982 churn (max 2880), 27 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ grep -nE "TestMatchEnvelope|MatchEngine" tests/test_match_restart_kicks.gd
(no matches)
```

### Bench and injury narrow door (PR #2186)

```text
$ gd-tools test --parallel 4 --timeout 600 <25 impacted suites>
Total 1168  Passed 1168  Failed 0 (435.56s)

$ gd-tools test --coverage --parallel 4 --timeout 600 tests/test_league_rules.gd \
    tests/test_lineup_constraints.gd tests/test_injury_replacement.gd \
    tests/test_turkey_registration.gd
Total 125  Passed 125  Failed 0

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (91% vs 80% required)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
$ python3 tools/lint/lint_no_comments.py
All in-scope .gd files are comment-free.
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (4 hubs)
$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 7 files (max 64), 269 churn (max 2880), 25 suites (max 80)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --parallel 4 --timeout 600 tests/test_league_rules.gd \
    tests/test_lineup_constraints.gd tests/test_injury_replacement.gd \
    tests/test_turkey_registration.gd
Total 126  Passed 126  Failed 0 (154.21s)
```

The first block is recorded on PR #2186; the last run is a fresh re-run on main before the #2080 revision PR.

### Decider narrow door (PR #2208)

```text
$ gd-tools test --parallel 4 --timeout 600 tests/test_knockout_constraints.gd \
    tests/test_engine_rules.gd tests/test_match_engine_fuzz.gd tests/test_match_floor.gd \
    tests/test_match_mode.gd tests/test_hud_chrome.gd tests/test_match_laws.gd \
    tests/test_match_phase_constraints.gd
Total 624  Passed 624  Failed 0

$ gd-tools test --coverage --parallel 4 --timeout 600 <ten affected suites>
Total 656  Passed 656  Failed 0
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (91% vs 80% required)

$ python3 tools/ci/select_impacted_tests.py \
    scripts/sim/match_engine/decider_sheet/match_decider_sheet.gd
tests/test_knockout_constraints.gd

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
$ python3 tools/lint/lint_no_comments.py
All 1083 in-scope .gd files are comment-free.
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (900 .gd files, 4 hubs)
$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 11 files (max 64), 1007 churn (max 2880), 24 suites (max 80)
estimate: under cap — OK to open one PR for this diff
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.

$ grep -nE "TestMatchEnvelope|TestKnockoutEnvelope|MatchEngine" \
    tests/test_knockout_constraints.gd
(no matches)
```

### Live pitch-query delegation (PR #2214)

```text
$ gd-tools test --timeout 120 tests/test_pitch_geometry.gd
Total 21  Passed 21  Failed 0

$ gd-tools test --parallel 4 --timeout 600 tests/test_goal_highlights.gd \
    tests/test_match_phase_constraints.gd tests/test_match_restart_kicks.gd \
    tests/test_match_stats.gd tests/test_pitch_geometry.gd
Total 286  Passed 286  Failed 0 (35.67s)

$ gd-tools test --coverage --timeout 120 tests/test_pitch_geometry.gd
Total 21  Passed 21  Failed 0
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (100% vs 80% required)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
$ python3 tools/lint/lint_no_comments.py
All 1091 in-scope .gd files are comment-free.
$ python3 tools/ci/select_impacted_tests.py --base origin/main \
    scripts/sim/match/pitch_queries.gd
tests/test_pitch_geometry.gd
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (904 .gd files, 4 hubs)
$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 70 churn (max 2880), 1 suites (max 80)
suites: tests/test_pitch_geometry.gd
estimate: under cap — OK to open one PR for this diff
```

## Notes

- This pass covers the pitch-geometry narrow door and dead-code sweep in #2080: `MatchPitchSheet` now owns the in-flight ball reach/intercept and defensive-line queries with explicit inputs, and `tests/test_pitch_geometry.gd` tests them directly alongside `PitchQueries`. PR #2140 is merged.
- PR #2147 moves restart taker selection, penalty arrangement, and kickoff/throw-in/goal-kick/corner/free-kick/penalty math onto `MatchRestartSheet`; `MatchEngine` delegates to it and `test_match_restart_kicks` drives the sheet directly. It is merged.
- PR #2186 moves named-bench assembly and injury outcome resolution onto `MatchBenchSheet`; `test_lineup_constraints` and `test_league_rules` drive it directly. It is merged.
- PR #2208 (merged) moves the extra-time decision, shootout order and resolution, and decider snapshot state onto `MatchDeciderSheet`; `MatchEngine` and watched settlement delegate to it, `test_knockout_constraints` drives it directly, the neutral home-edge check moves to `test_engine_rules`, and `tests/support/knockout_envelope.gd` is deleted.
- All #2080 code slices are delivered and merged on main. PR #2208 landed as `37259fe2` and `tests/support/knockout_envelope.gd` is gone from `origin/main`.
- PR #2186 proof logs are recorded above (bench and injury narrow door, merged).
- PR #2214 (merged as `31451a51`) delegates live `PitchQueries` ball path, reach/intercept, and defensive-line queries to `MatchPitchSheet`, moves the sheet to `scripts/sim/shared/` so `match -> shared` is a declared sim package edge, and adds a `PitchQueries.defensive_line` wrapper test. All required CI checks passed.
- Formal verification is N/A for this behaviour-neutral extraction.
