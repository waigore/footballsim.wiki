# Evidence — issue #2085

- Issue: https://github.com/waigore/footballsim/issues/2085
- PRs: https://github.com/waigore/footballsim/pull/2172 (merged), https://github.com/waigore/footballsim/pull/2174 (merged), https://github.com/waigore/footballsim/pull/2175 (merged), https://github.com/waigore/footballsim/pull/2182 (open — auto-merge armed)
- Platform(s) exercised: headless test runner on Linux (test-only change plus CI allowlist and wiki; no gameplay or UI behaviour)

## Expected

From the issue: move the remaining suites off `LeagueSeason` onto the five chain layers, keep every layer at or below 13 direct suites, retire the `league_season.gd` hub pin, and record the achieved four-hub foundation ceiling in `DR-20261210-05`.

## Proof

### Direct-suite counts (graph, `python tools/ci/dep_graph.py`)

| File | Before #2182 | After #2182 |
|------|--------------|-------------|
| `scripts/sim/league/league_season.gd` (1-hop) | 26 | 10 |
| `LeagueSeasonCore` | 10 | 13 |
| `LeagueSeasonClock` | 10 | 13 |
| `LeagueSeasonStateDoor` | 6 | 7 |
| `LeagueSeasonInterest` | 13 | 13 |
| `LeagueSeasonReport` | 2 | 11 |
| `LeagueSeasonBoot` | 6 | 6 |

From the 110 direct suites when #2085 was filed, the merged batches leave 10 on `league_season.gd` (≤13). Measured hubs: 5 → **4** (`scripts/data/pl_db.gd`, `tests/support/scratch.gd`, `tests/support/season_mint.gd`, `scripts/ui/ui_theme.gd`).

- #2172 moved twelve interest, pulse, and wiki-interest suites onto `LeagueSeasonInterest`/`LeagueSeasonReport`.
- #2174 moved academy, development-tick, and wiki-development onto `LeagueSeasonCore`, and squad-list, squad-quota, and youth-intake onto `LeagueSeasonStateDoor`.
- #2175 moved the remaining five Core-batch suites onto `LeagueSeasonCore`, nine Clock-batch suites onto `LeagueSeasonClock`, and form guide plus position race onto `LeagueSeasonStateDoor`.
- #2182 moved the last sixteen suites: entity search, Greece registration, and boot budget onto `LeagueSeasonCore`; jobs UI, league rules UI, and UI state onto `LeagueSeasonClock`; UI menu screen onto `LeagueSeasonStateDoor`; and league panel, wiki season, plus the seven report/match suites onto `LeagueSeasonReport`. It also deleted the `scripts/sim/league/league_season.gd` pin from `tools/arch/arch_test_hubs.toml`.

Every layer stays at or below the 13 headroom target; no new hub entry was added.

### Tests

```text
#2172, #2174, #2175 batches:
  interest/pulse suites: 12 suites passed
  academy/development/squad suites: 36 + 42 tests passed
  core/clock/state-door batch: 285 tests passed
  test_market_registration.gd (rerun alone after parallel-load timeout): 41 tests passed

#2182 migrated suites plus test_impact_map.gd (parallel 4):
  test_boot_budget.gd test_entity_search.gd test_goal_highlights.gd
  test_greece_registration_ui.gd test_jobs_ui.gd test_league_panel_ui.gd
  test_league_rules_ui.gd test_match_floor.gd test_match_report_constraints.gd
  test_match_storylines.gd test_pre_match.gd test_season_availability.gd
  test_storyline_constraints.gd test_ui_menu_screen.gd test_ui_state.gd
  test_wiki_season.gd test_impact_map.gd
  514 tests passed (397.63s)
```

### Lints

```text
python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 4 hubs)

python3 tools/ci/dep_graph.py --fan-out --threshold 16
-- 712 files with direct test consumers; 4 over 15

python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python3 tools/lint/lint_no_comments.py
All 1039 in-scope .gd files are comment-free.

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 17 files (max 64), 176 churn (max 2880), 17 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

## Notes

Once #2182 merges, all issue tasks are done: the `league_season.gd` hub pin is retired with 10 residual direct suites (≤13), every `LeagueSeason` chain layer is at or below 13, `--check-complete` and `dep_graph.py` both measure exactly four foundation hubs, and `DR-20261210-05` records the achieved ceiling. Ready for verification.
