# Evidence — issue #1880

- Issue: https://github.com/waigore/footballsim/issues/1880
- Parent: [#1878](https://github.com/waigore/footballsim/issues/1878)
- PRs (all merged): [#1891](https://github.com/waigore/footballsim/pull/1891), [#1938](https://github.com/waigore/footballsim/pull/1938), [#1939](https://github.com/waigore/footballsim/pull/1939), [#1941](https://github.com/waigore/footballsim/pull/1941)
- Platform(s) exercised: headless gd-tools + seed verify + constraints checks (Linux); desktop and mobile share the same seed

## Expected

Turkey's domestic game is seeded and ready for the sim and UI: Süper Lig
(`TSL`, 18 clubs) and 1. Lig (`TL1`, 20 clubs) with their rules rows, the
54-club Türkiye Kupası (`TK`) and January four-team Süper Kupa (`TSK`) with
neutral venues, explicit `TSL`/`TL1`/`TK`/`TSK` market rows and TFF transfer
windows, Turkey youth names, and the five `TUR` UEFA stubs superseded by real
clubs in the season-one rank-10 Europe places.

## Proof

### Seed build and verify

`tools/seed/turkey_seed.py` feeds `tools/seed/pl_snapshot.py`, including
`seed_turkey_lower` for the Turkish pyramid. The shipped snapshot verifies
with `TSL`, `TL1`, `TK` and `TSK` in the competition list:

```text
$ python3 tools/seed/seed.py pl-snapshot verify
seed: 68 competitions, 1813 clubs, 35474 players, starters 19943,
metadata {..., 'competition_ids': '...,TSL,TL1,TK,TSK,GSL,GSL2,GFC,GSC,CZ1,CZ2,CZC', ...}
verify: OK
```

### Pyramid, cups and neutral venues

```text
$ gd-tools test tests/test_pl_seed.gd
45 passed, 0 failed
```

The Turkish seed tests cover:

- `TSL` 18 clubs, 34 matchdays, three direct relegations, head-to-head
  tiebreak flag; `TL1` 20 clubs, 38 matchdays, two automatic promotions, the
  five-place `turkey_playoff` band, a closed floor of four and the same
  head-to-head flag.
- `TK` as a seven-round cup (`R1`, `R2`, `R32`, `R16`, `QF`, `SF`, `F`) with
  the 54-club stagger (16 `TUR-*` stubs, 20 `TL1`, 18 `TSL`), no duplicate
  entrants, a neutral final at the Atatürk Olympic Stadium and a UEL
  play-off place for the winner.
- `TSK` as a January four-team tournament with two neutral semi-finals (Konya
  Büyükşehir Stadium) and the Atatürk Olympic Stadium final, with four
  `TSL` prior clubs.
- Five live `TUR` UEFA entrants (`GAL`/`FEN` in UCL, `TRA`/`BJK` in UEL,
  `SBA` in UECL) with zero Turkish UEFA stub entrants remaining.
- Explicit market rows: `TSL` 2.3 multiplier / £20 ticket / £24M pool, `TL1`
  1.1 / £10 / £4M, `TK` £3M cup prize, `TSK` £1M supercup prize, plus the
  28-slot detail and `14 (10+4)` / `8 (6+2)` / 14 / 18 registration caps.

### TFF transfer windows and youth names

```text
$ gd-tools test tests/test_market_windows.gd
14 passed, 0 failed
```

`TUR` resolves the TFF association with real 2026-27 dates
(`2026-06-30..2026-09-12` and `2027-01-02..2027-02-06`) and rolling
`06-30..09-12` / `01-02..02-06` windows, with no `permit_min_ovr` entry.
`data/youth_names.json` carries the `Turkey` youth name list used by youth
intake.

### Formal verification

```text
$ python3 tools/constraints/check.py --domain market --check --print-summary
78 predicates, 78 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps

$ python3 tools/constraints/check.py --domain season_geometry --check --print-summary
13 predicates, 13 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --domain uefa_access --check --print-summary
11 predicates, 11 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --all --check --strict
35 registries, 375 facts, 0 pending
```

`C-DATA-01` owns the explicit market-row rule for every seeded domestic
competition (`TSL`, `TL1`, `TK`, `TSK`) and `C-GEOM-13` owns Turkey's 1. Lig
pyramid and play-off geometry; the UEFA access predicates cover the live
season-one `TUR` places. The prose mirror and ownership map list the same
predicates.

## Notes

All #1880 data tasks are merged and verified: seed and UEFA stub supersession
(#1891), Turkish tier templates and name pools (#1938), season competition
order (#1939), and TFF transfer windows (#1941). The wiki follow-up is owned
by the resolved [#1879](https://github.com/waigore/footballsim/issues/1879);
sim and UX parity are covered by [#1881](issue-1881) and
[#1882](issue-1882).
