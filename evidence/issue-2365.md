# Evidence — issue #2365

- Issue: https://github.com/waigore/footballsim/issues/2365
- PRs: https://github.com/waigore/footballsim/pull/2679 and https://github.com/waigore/footballsim/pull/2680 (both merged)
- Platform(s) exercised: Linux headless Godot 4.7.2 test harness (shared desktop/mobile sim code)

## Expected
Simulate Swedish football: Allsvenskan (`ASV`) and Superettan (`SUP`) on the April–November calendar year, the 2026 two-stage promotion/relegation play-off, the 64-club all-in-R1 Svenska Cupen (`SVC`) on the August–May Europe cycle with no Super Cup, SvFF tiebreakers, the SvFF matchday homegrown rule (≥50% homegrown, max 9 non-homegrown) for AI/player squads, Swedish job/youth entries, and cross-cycle June UEFA access (`SWE` rank 20) reading the finished `ASV` archive table plus the `SVC` winner.

## Proof
### Runtime tests
```text
gd-tools test tests/test_sweden_rules.gd
=> 13 passed (cup pool, cycle rollover, homegrown, bench, ladder, play-off)

gd-tools test tests/test_season_geometry_constraints.gd
=> 32 passed

gd-tools test tests/test_market_constraints.gd tests/test_season_geometry_constraints.gd
=> 57 passed

gd-tools test tests/test_sweden_seed.gd tests/test_norway_cycle.gd tests/test_norway_ladder.gd tests/test_norway_rules.gd tests/test_korea_season.gd tests/test_korea_market.gd tests/test_japan_market.gd tests/test_australia_season.gd tests/test_uefa_live_access.gd tests/test_season_rollover.gd tests/test_season_rollover_europe.gd tests/test_league_cups.gd tests/test_lineup_constraints.gd tests/test_scotland_pyramid.gd tests/test_greece_non_eu.gd tests/test_turkey_registration.gd tests/test_czech_lineup.gd tests/test_match_floor.gd tests/test_jobs.gd tests/test_youth_intake.gd --parallel 4
=> 292 passed
```

### Constraint / formal registry
```text
python tools/constraints/check.py --domain market --check --alloy tools/formal/market/model.als
=> 84 predicates, 84 with tiers, 0 deferred, 73 plants, 1 controls, 41 alloy maps

python tools/constraints/check.py --domain season_geometry --check --alloy tools/formal/season_geometry/model.als
=> 30 predicates, 30 with tiers, 0 deferred

python tools/constraints/check.py --domain rollover --check --alloy tools/formal/rollover/model.als
=> 2 predicates, 2 with tiers, 0 deferred

python tools/constraints/check.py --domain uefa_access --check --alloy tools/formal/uefa_access/model.als
=> 11 predicates, 11 with tiers, 0 deferred

python tools/constraints/check.py --all --check
=> 38 registries, 429 facts, 0 pending

python tools/constraints/run_constraints_lint.py
=> All 38 domains and the cross-domain pass passed.
```

### Repository gates
```text
python tools/lint/lint_arch.py --require-rules-tests
=> arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python tools/lint/lint_no_comments.py
=> All 1425 in-scope .gd files are comment-free.

python tools/lint/lint_docs_words.py
=> All 41 docs ≤ 500 words.

python tools/lint/lint_query_ceilings.py
=> Query ceiling guard OK.

python tools/ci/select_impacted_tests.py --check-complete
=> graph impact complete (1131 .gd files, 4 hubs)

python tools/lint/lint_pr_size.py --base origin/main --estimate
=> PR #2679: 26 files, 57 impacted suites; PR #2680: 14 files, 40 impacted suites — both under cap
```

## Notes
- `ASV`/`SUP` run on the generalized Sweden calendar cycle; December rollover leaves the August–May European season and its index untouched, and `SVC` stays on the Europe cycle with no Super Cup.
- `sweden_playoff` runs `SUP` 3rd v 4th over two legs then the winner v `ASV` 14th over two legs (Superettan side hosts leg one, `ASV` 14th hosts leg two), skipped when `SUP` is inactive; 2-up/2-down direct swap and closed `SUP` floor hold.
- SvFF matchday homegrown rule is enforced by `MarketSweden` in AI lineup selection (`LineupSheetCap`), bench naming (`MatchBenchSheet` via league bench rules), and lineup constraints; seeded fuzz tail proves legal sheets and the drafting ceiling.
- Formal: `C-ELIG-23` (A, B) and `C-GEOM-31` (A, plant `sweden_playoff_geometry`, `GeometrySwedenScopes`) registered in JSON + prose mirror + ownership + listing; `C-ROLL-01` wording updated for the Swedish calendar year; existing Alloy drift gates stay green.
- Wiki sub-issue #2368 is resolved; UI surfaces belong to UX sub-issue #2367.
- Sim-only issue: no UI screenshots needed; landed as merged PRs #2679 (cycle/cup/UEFA/market) and #2680 (play-off/homegrown/C-GEOM-31), split to keep tier-1 shards under the 8-minute wall.
