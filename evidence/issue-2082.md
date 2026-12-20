# Evidence — issue #2082

- Issue: https://github.com/waigore/footballsim/issues/2082
- PRs: https://github.com/waigore/footballsim/pull/2118 (chain layers and boot), https://github.com/waigore/footballsim/pull/2119 (season mint fixtures), https://github.com/waigore/footballsim/pull/2120 (domain fixtures)
- Platform(s) exercised: Linux headless (shared sim code; desktop and mobile use the same code)

## Expected
`LeagueSeason` becomes a six-layer inheritance chain (core, clock, state door, interest, report, thin leaf). Every non-leaf layer owns real production methods, the leaf keeps two public entry points, boot and the domain test fixtures accept/return `LeagueSeasonCore` (or a higher chain layer), all existing callers keep working, and a focused unit check proves the chain inheritance.

## Proof
### Logs
```text
$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1027 in-scope .gd files are comment-free.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (861 .gd files, 5 hubs)

$ gd-tools test --timeout 240 tests/test_league_season.gd
28 passed, 0 failed, 0 skipped (47.65s)

$ python3 tools/lint/lint_pr_size.py --base refactor/2082-league-season-chain --estimate
PR size: 4 files (max 64), 48 churn (max 2880), 24 suites (max 38)
```

## Notes
- The six chain files are `scripts/sim/league/league_season_core.gd`, `league_season_clock.gd`, `league_season_state_door.gd`, `league_season_interest.gd`, `league_season_report.gd`, and the thin leaf `league_season.gd`.
- The new season-suite check verifies `LeagueSeason.new()` is every layer, each layer constructs, and the shared `active` / `COMPETITION_ORDER` roots stay in sync.
- `fixtures_of()` is retired (it had no remaining callers).
- Pages rest on the same shared sim code; no platform-specific paths changed.

## For agents
- Refs #2082; parent #2077. PRs stacked: #2118 → #2119 → #2120.
- Acceptance: six chain files ≤400 lines / ≤25 methods; leaf public methods 2; fixtures accept `LeagueSeasonCore` and return `LeagueSeasonReport` where callers infer season methods; `league_season.gd` hub pin untouched until #2085.
