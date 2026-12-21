# Evidence — issue #2082

- Issue: https://github.com/waigore/footballsim/issues/2082
- PRs:
  - https://github.com/waigore/footballsim/pull/2118 — six chain layers and thin leaf
  - https://github.com/waigore/footballsim/pull/2149 — boot returns `LeagueSeasonCore`, season-suite boot check
  - https://github.com/waigore/footballsim/pull/2150 — season mint fixture
  - https://github.com/waigore/footballsim/pull/2151 — market fixture
  - https://github.com/waigore/footballsim/pull/2152 — friendlies fixture
  - https://github.com/waigore/footballsim/pull/2154 — cup and UEFA fixtures
  - https://github.com/waigore/footballsim/pull/2155 — pristine seasons fixture
  - https://github.com/waigore/footballsim/pull/2156 — rollover fixtures and cup-rollover suite split
- Platform(s) exercised: Linux headless (shared sim code; desktop and mobile use the same code)

## Expected
`LeagueSeason` is a six-layer inheritance chain (core, clock, state door, interest, report, thin leaf). Every non-leaf layer owns real production methods, the leaf keeps two public entry points, boot and the seven domain test fixtures accept/return `LeagueSeasonCore` (or a higher chain layer), all existing callers keep working, and a focused unit check proves the chain inheritance.

## Proof
### Logs
```text
$ gh pr view 2118 --json state,mergedAt
MERGED 2026-12-20T23:57:11Z

$ gh pr list --state merged --search "2082" 
#2149 MERGED 2026-12-21T02:34:30Z  refactor(league): widen season boot onto the chain core
#2150 MERGED 2026-12-21T01:42:59Z  refactor(league): widen season mint fixture onto the chain core
#2151 MERGED 2026-12-21T02:12:45Z  refactor(league): widen market fixture onto the chain core
#2152 MERGED 2026-12-21T02:01:40Z  refactor(league): widen friendlies fixture onto the chain core
#2154 MERGED 2026-12-21T01:56:25Z  refactor(league): widen cup and UEFA fixtures onto the chain core
#2155 MERGED 2026-12-21T02:20:40Z  refactor(league): widen pristine seasons fixture onto the chain core
#2156 MERGED 2026-12-21T02:45:03Z  refactor(league): widen rollover fixtures onto the chain core

$ git log --oneline -8 origin/main
453f8985 refactor(league): widen rollover fixtures onto the chain core (#2156)
ed001524 refactor(league): widen season boot onto the chain core (#2149)
58440eda refactor(league): widen pristine seasons fixture onto the chain core (#2155)
c553e3f8 refactor(league): widen market fixture onto the chain core (#2151)
2eeeaf49 refactor(league): widen friendlies fixture onto the chain core (#2152)
b42836c0 refactor(league): widen cup and UEFA fixtures onto the chain core (#2154)
d6796b3c refactor(league): widen season mint fixture onto the chain core (#2150)
cbb364c4 refactor(league): invert LeagueSeason into a six-layer chain (#2118)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1035 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words.

$ gd-tools test --timeout 600 tests/test_league_season.gd
[OK] All 29 test(s) passed.

$ wc -l scripts/sim/league/league_season*.gd
  16 scripts/sim/league/league_season.gd
  52 scripts/sim/league/league_season_core.gd
  92 scripts/sim/league/league_season_clock.gd
  44 scripts/sim/league/league_season_state_door.gd
  47 scripts/sim/league/league_season_interest.gd
  56 scripts/sim/league/league_season_report.gd
```

Every fix PR merged with all required checks green: `static-lints`, `constraints-lint`, `tests`, `build`, `e2e-smoke`, `ux-vlm`, `ai-bench-report`, `automerge`.

| PR | Scope | Files / churn / suites | Checks |
|----|-------|------------------------|--------|
| #2118 | Chain layers + leaf | 7 / 533 / 15 | green, merged |
| #2149 | Boot + season-suite check | 2 / 20 / 9 | green, merged |
| #2150 | Season mint fixture | 1 / 14 / 15 | green, merged |
| #2151 | Market fixture | 1 / 10 / 9 | green, merged |
| #2152 | Friendlies fixture | 1 / 10 / 5 | green, merged |
| #2154 | Cup + UEFA fixtures | 2 / 22 / 4 | green, merged |
| #2155 | Pristine seasons fixture | 1 / 12 / 5 | green, merged |
| #2156 | Rollover fixture + suite split | 5 / 161 / 6 | green, merged |

## Notes
- The six chain files are `scripts/sim/league/league_season_core.gd` (52 lines), `league_season_clock.gd` (92), `league_season_state_door.gd` (44), `league_season_interest.gd` (47), `league_season_report.gd` (56), and the thin leaf `league_season.gd` (16). All are under the 400-line / 25-method caps.
- The leaf keeps two public methods (`create`, `open`); `season_mint.gd` public method count did not grow.
- `LeagueSeasonBoot` returns `LeagueSeasonCore` from `create` and `open`, and uses `LeagueSeasonCore.active` and `LeagueSeasonCore.COMPETITION_ORDER`. The shared state stays on the core root, so existing callers keep working unchanged.
- All seven fixtures accept `LeagueSeasonCore` and return `LeagueSeasonReport` where callers infer season methods: `season_mint.gd`, `pristine_seasons.gd`, `cup_mint.gd`, `uefa_mint.gd`, `market_fixture.gd`, `friendlies_fixture.gd`, `rollover_fixtures.gd`.
- The focused chain check in `tests/test_league_season.gd` verifies `LeagueSeason.new()` is every layer, each layer constructs, and the shared `active` / `COMPETITION_ORDER` roots stay in sync; #2149 added a check that `LeagueSeasonBoot.open` returns a core season.
- `fixtures_of()` is retired (it had no remaining callers).
- The rollover fixture PR split the heavy cup-rollover suite by fixture shape into four suites (`test_season_rollover_cups`, `test_season_rollover_europe`, `test_season_rollover_spain`, `test_season_rollover_supercups`) so each tier-1 suite stays inside the 240-second per-suite cap while keeping every assertion.
- Shared sim code only; pages rest on the same code with no platform-specific paths changed.

## For agents
- Refs #2082; parent #2077. Supersedes part of #1678; prerequisite for the LeagueSeason test-migration sub-issues (#2084, #2085).
- Merged PRs: #2118, #2149, #2150, #2151, #2152, #2154, #2155, #2156.
- Acceptance evidence: six chain files ≤400 lines / ≤25 methods; leaf public methods 2; boot + seven fixtures widened onto `LeagueSeasonCore` / `LeagueSeasonReport`; 118 production callers unchanged with `lint_arch.py` and `--check-complete` passing; chain inheritance check present in `tests/test_league_season.gd`; tier-1 green on every PR.
