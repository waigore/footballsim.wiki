# Evidence — issue #2288

- Issue: https://github.com/waigore/footballsim/issues/2288 (container https://github.com/waigore/footballsim/issues/2285)
- PRs:
  - https://github.com/waigore/footballsim/pull/2352 (calendar-year cycle, Final A/B split, GF-first ladder)
  - https://github.com/waigore/footballsim/pull/2355 (K League 2 play-off ladder, promotion-relegation ties)
  - https://github.com/waigore/footballsim/pull/2372 (Korea Cup pool)
  - https://github.com/waigore/footballsim/pull/2373 (Korea Cup redraw on the Korean rollover, crown)
  - https://github.com/waigore/footballsim/pull/2375 (foreign caps C-ELIG-22, Asian bands)
  - https://github.com/waigore/footballsim/pull/2380 (C-GEOM-22/23, C-GEOM-12 and C-ROLL-01 extensions)
- Rules: [DR-20261222-08](dr-20261222-08) (wiki step #2286); no new DR
- Platform(s) exercised: desktop (Linux headless Godot 4.7); sim modules are shared by desktop and mobile, no platform branches

## Expected

Korea-only and mixed saves play full K League seasons and roll over in December. K League 1 locks Final A / Final B after matchday 33 with no cross-group movement; tables rank goals scored before goal difference. K League 1 12th and K League 2 1st swap; both promotion-relegation ties run without away goals. The March–November Korea Cup crowns one winner. Matchday foreign caps are 5 (K1), 4 (K2) and 4 (cross-tier play-offs), foreign goalkeepers allowed.

## Proof

| Acceptance | Proof |
|------------|-------|
| Korea-only and mixed saves, December rollover | `test_korea_season`: triple round robins on the calendar year; Korea-only save rolls to a new year in December; mixed save rolls Korea without moving Europe |
| Final A/B after matchday 33, no cross-group movement | `test_korea_season::test_final_a_and_b_lock_after_matchday_thirty_three`; `test_korea_geometry` split drift caught (C-GEOM-12) |
| GF before GD | `test_korea_season::test_goals_scored_rank_before_goal_difference` |
| 12th ↔ 1st swap, both ties without away goals | `test_korea_pyramid` (ladder, cross-tier ties, Korea-only and mixed swaps); C-GEOM-22 oracle + 120-bracket fuzz + plant `korea_playoff_away_goals` + Alloy `kleague_away_goals` |
| Korea Cup crowns one winner | `test_korea_cup` (pool staggered over four rounds, rebuild, crown and redraw on the Korean rollover); C-GEOM-23 + plant `korea_cup_outsider` |
| Foreign caps 5 / 4 / 4, foreign GK allowed | `test_korea_market` (law, 240-trial seeded fuzz through `LineupSheetCap.limited`, clean Korean world, plant `elig_kleague_cross_cap`); C-ELIG-22 Alloy |
| No size-allowlist or consumer-cap violations | `lint_arch` OK and `select_impacted_tests --check-complete` OK on every PR |

### Tests (local, narrow)

```text
test_korea_market            4/4    test_market_constraints        25/25
test_korea_cup               4/4    test_conditions_constraints    21/21
test_korea_geometry          4/4    test_season_geometry_constraints 32/32
test_competition_projection 25/25
```

Full tier-1 impacted selections and patch coverage ran green in CI on each PR.

### Formal verification

```text
$ python3 tools/formal/alloy_check.py --model tools/formal/market/model.als --broken-from data/market_plants.json
alloy: model.als clean and satisfiable; 40 broken variant(s) caught
$ python3 tools/formal/alloy_check.py --model tools/formal/season_geometry/model.als --broken-from data/season_geometry_plants.json
alloy: model.als clean and satisfiable; 13 broken variant(s) caught
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.
```

Registry mirrors: [Season geometry constraints](Season-geometry-constraints) (C-GEOM-12, 22, 23), [Market constraints](Market-constraints) (C-ELIG-22), [Rollover constraints](Rollover-constraints) (C-ROLL-01).

## Notes for UX (#2289)

- Seasons are year-labelled (solo Korean saves read `2026`, not `2026/27`).
- Bracket round names are `PLAY-OFFS` and `PROMOTION-RELEGATION`; tie labels `PLAY-OFF n` and `PROMOTION-RELEGATION n`.
- Cross-tier ties carry `away_goals_rule` (false) and `foreign_cap` (4); `away_goals` stays the aggregate.
- Asian bands: ACL Elite league stage for K1 top 2, preliminary stage for 3rd, ACL Two group stage for the Korea Cup winner (or K1 4th); `CompetitionProjectionKorea.notes` carries the cup-off copy.
- The league table split divider in `league_table_view` is still Austria-only; Final A / Final B needs it.
- The drawing-of-lots seed is `md5` of `save_seed|season_index|<comp>_LOTS|club` in code; the wiki spec words it slightly differently.
