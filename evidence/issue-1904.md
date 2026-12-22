# Evidence — issue #1904

- Issue: https://github.com/waigore/footballsim/issues/1904
- Container: https://github.com/waigore/footballsim/issues/1902
- PRs: https://github.com/waigore/footballsim/pull/2238 (merged), https://github.com/waigore/footballsim/pull/2246 (merged; champion-hosted `SPP` rule, db_version 69)
- Platform(s) exercised: headless Godot 4.7 on Linux; the seed is shared by desktop and mobile builds.

## Expected

The seed builds and verifies with `EKS`/`PL1`/`PP`/`SPP`. The five named `POL` UEFA stubs are gone, and real clubs hold the season-one Europe places (`UEL Q3MP = PP`). Market rules, `POL` windows, the champion's-ground `SPP`, the straight-to-penalties `SPP` rule, the `POL-POLR*` reserve stubs and the youth rows all exist.

## Proof

### Seed

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 78 competitions, 1994 clubs, 38956 players ... 'db_version': '69'
  competition_ids: ...,ABL,AL2,OFC,EKS,PL1,PP,SPP
verify: OK

EKS 18 clubs, PL1 18 clubs, PP 28 II/III liga stubs, POL-POLR* reserve stubs kept (8)
Named POL UEFA stubs: none left
UEFA POL: UCL Q2CH Lech Poznań, UCL Q2LP Górnik Zabrze, UEL Q3MP Jagiellonia Białystok (PP),
          UECL Q2MP Raków Częstochowa and GKS Katowice
SPP final: one leg, extra_time false, host "champion"
PP final: one leg with extra time, neutral at PGE Narodowy; winner -> UEL Q3MP
```

- `tools/seed/poland_seed.py` holds the curated `EKS`/`PL1` clubs, the ESPN aliases and the stubs.
- `data/market_rules.json`: `EKS` 2.0 / £18 / £19M, `PL1` 1.05 / £9 / £3M, `PP` £2.5M, `SPP` £800K.
- `data/market_windows.json`: `POL` (`PZPN`) 2026-07-01..09-09 and 2027-01-18..02-27, with matching rolling defaults.
- `data/youth_names.json`, `data/league_regions.json` and `data/league_setup_plants.json` have Poland rows.
- The champion's ground: #2246 adds the `"champion"` cup host rule and sets the `SPP` final to it (season one keeps the Lech Poznań prior).

### Tests

```text
$ gd-tools test tests/test_poland_seed.gd tests/test_pl_seed.gd
All 55 test(s) passed.
$ gd-tools test tests/test_multi_league.gd tests/test_league_sheets.gd tests/test_english_pyramid.gd
All 185 test(s) passed.
```

Play (play-offs, cup pools, Europe refill) is proven on [evidence/issue-1905](issue-1905), and the screens on [evidence/issue-1906](issue-1906).
