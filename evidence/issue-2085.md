# Evidence — issue #2085

- Issue: https://github.com/waigore/footballsim/issues/2085
- PRs: https://github.com/waigore/footballsim/pull/2172 (merged), https://github.com/waigore/footballsim/pull/2174 (merged), https://github.com/waigore/footballsim/pull/2175 (open)
- Platform(s) exercised: headless test runner on Linux (test-only change; no gameplay or UI behaviour)

## Expected

From the issue: move the remaining suites off `LeagueSeason` onto the five chain layers, keep every layer at or below 13 direct suites, then retire the `league_season.gd` hub pin once the residual set fits. Only the batch PRs are expected on this page until the final pin-retirement batch lands.

## Proof

### Direct-suite counts (graph, `python tools/ci/dep_graph.py`)

| File | Before this run | After |
|------|-----------------|-------|
| `scripts/sim/league/league_season.gd` (1-hop) | 42 | 26 |
| `LeagueSeasonCore` | 5 | 10 |
| `LeagueSeasonClock` | 1 | 10 |
| `LeagueSeasonStateDoor` | 4 | 6 |
| `LeagueSeasonInterest` | 13 | 13 |
| `LeagueSeasonReport` | 2 | 2 |

- #2172 moved twelve interest, pulse, and wiki-interest suites onto `LeagueSeasonInterest`/`LeagueSeasonReport`.
- #2174 moved academy, development-tick, and wiki-development onto `LeagueSeasonCore`, and squad-list, squad-quota, and youth-intake onto `LeagueSeasonStateDoor`.
- #2175 moved the remaining five Core-batch suites onto `LeagueSeasonCore`, nine Clock-batch suites onto `LeagueSeasonClock`, and form guide plus position race onto `LeagueSeasonStateDoor`.

Every layer stays at or below the 13 headroom target; no new hub entry was added.

### Tests

```text
tests/test_academy_promotion.gd tests/test_development_tick.gd tests/test_wiki_development.gd
  36 tests passed

tests/test_squad_quota.gd tests/test_youth_intake.gd tests/test_squad_list.gd
  42 tests passed

#2175 migrated suites, parallel batch:
  test_lineup_constraints.gd test_player_form.gd test_reserve_teams.gd
  test_season_geometry_constraints.gd test_stamina_law.gd test_form_guide.gd
  test_jobs.gd test_market_loans.gd test_market_move.gd test_market_news.gd
  test_market_prize.gd test_market_ui.gd test_market_windows.gd
  test_position_race.gd test_clip_wait.gd
  285 tests passed

tests/test_market_registration.gd (rerun alone after parallel-load timeout)
  41 tests passed (240.48s)
```

### Lints

```text
python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python3 tools/lint/lint_no_comments.py
All 1039 in-scope .gd files are comment-free.

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 16 files (max 64), 156 churn (max 2880), 16 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

## Notes

The Report-batch suites, the StateDoor UI/wiki suites, the boot-budget move, and the final pin retirement with the `DR-20261210-05` wiki update are still open. The hub pin stays until the residual `league_season.gd` set fits; this page records progress, not completion.
