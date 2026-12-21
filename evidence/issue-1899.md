# Evidence — issue #1899

- Issue: https://github.com/waigore/footballsim/issues/1899
- Container: https://github.com/waigore/footballsim/issues/1897
- PRs: https://github.com/waigore/footballsim/pull/2196 (merged), https://github.com/waigore/footballsim/pull/2210 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS; seed data is shared by desktop and mobile builds.

## Expected

The seed builds and verifies with `ABL`/`AL2`/`OFC` and no Austrian Super Cup; FC Liefering, Rapid Wien II, Sturm Graz II and Austria Wien II link to their seniors via `reserve_of`; the five named `AUT` UEFA stubs are gone and real clubs hold the rank-13 places (`UEL Q3MP = OFC`, `UECL Q2MP #1 = playoff`); market rules, `AUT` windows, the neutral Wörthersee Stadion final and youth rows exist.

## Proof

### Seed

```text
$ python3 tools/seed/seed.py pl-snapshot verify
seed: 74 competitions, 1935 clubs, 37894 players ... 'db_version': '67' ...
  competition_ids: ...,CZ1,CZ2,CZC,ELS,OBO,NMC,ABL,AL2,OFC
verify: OK

Austrian clubs by competition: ABL 12, AL2 16, OFC 40 Regionalliga stubs (+4 generic AUT-AUTR UEFA reserve stubs, same as every shipped nation)
reserve_of: AUT-LIE1 -> AUT-RBS2, AUT-RAPB1 -> AUT-RAP1, AUT-STGB1 -> AUT-STU1, AUT-AWIB1 -> AUT-AWI1
Named UEFA stubs AUT-LAS1, AUT-SG1, AUT-RBS1, AUT-AW1, AUT-RW1: absent
```

- `tools/seed/cup_seed_data.py` `OFC`: 64 clubs, single leg, extra time and penalties, neutral final at the Wörthersee Stadion; Austria is in the no-super-cup list.
- `data/market_rules.json`: `ABL` 2.1 / £22 / £20M, `AL2` 1.1 / £11 / £3.5M, `OFC` £2.5M; Austria in `eu_nationalities` with no non-EU cap.
- `data/market_windows.json`: `AUT` (`ÖFB`) real 2026-06-23..09-03 and 2027-01-03..02-08, generated 06-23..09-03 / 01-03..02-08.
- `data/youth_names.json`, `data/league_regions.json`, `data/league_setup_plants.json`: Austria rows.

### Tests

```text
$ gd-tools test tests/test_pl_seed.gd tests/test_austria_seed.gd tests/test_multi_league.gd \
    tests/test_market_windows.gd tests/test_competition_projection.gd tests/test_ui_league_drawer.gd
Total 154  Passed 154  Failed 0
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete
```

Reserve links behave in play (promotion pass-down, senior-entered drop, refill to 16) — see [evidence/issue-1900](issue-1900).
