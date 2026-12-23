# Evidence — issue #2358

- Issue: https://github.com/waigore/footballsim/issues/2358 (container https://github.com/waigore/footballsim/issues/2356)
- PRs: https://github.com/waigore/footballsim/pull/2374 (open, squash auto-merge armed)
- Rules: [DR-20261223-01](dr-20261223-01); wiki work on #2357
- Platform(s) exercised: Linux headless Godot 4.7 + Python seed tools; the seed is shared by every platform

## Expected

Seed 3F Superliga (`DSL`) and Betinia Liga (`DSL2`) with the 22 + 10 6/6 splits, the 58-club DBU Pokalen (`DBP`) over 34 `DEN-*` stubs, Danish market and window rows, and replace the four `DEN` UEFA stubs with real Superliga clubs while keeping the frozen rank-16 access-list counts. All 24 league clubs must have full rated squads.

## Proof

### Snapshot verify

```text
seed data/pl_seed.sqlite: 102 competitions, 2328 clubs, 45907 players, db_version 75
verify: OK
```

### Seed facts (SQLite)

```text
DSL clubs 12, fixtures 132 (22 pre-split rounds), 2026-07-24..2027-05-30, home 11 each
DSL2 clubs 12, fixtures 132 (22 pre-split rounds), 2026-07-24..2027-05-30, home 11 each
DSL rules: 12 clubs / 32 matchdays / split_after 22 / bands [6, 6] / relegation_places 2
DSL2 rules: 12 clubs / 32 matchdays / split_after 22 / bands [6, 6] / promotion_places 2 / floor_places 2
tiebreak_order: points, gd, gf, away_gf, name (both tiers, template + seed)
DBP: 58 entrants — R1 52 (6 DSL bottom six + 12 DSL2 + 34 DEN stubs), R2 6 (DSL top six);
     R1/R2/R16 single-leg lower hosting, QF/SF two legs draw hosting, F neutral Parken 2027-05-06
DBP: no Danish Super Cup
DEN UEFA entrants: AGF (UCL Q2CH), Midtjylland (UEL Q2), Nordsjælland (UECL Q2MP), Copenhagen (UECL Q2MP);
     all four stub=0 and competition_id=DSL; DEN-DENR* reserve stubs retained
market: multiplier DSL 1.8 / DSL2 0.9; ticket_price DSL 17 / DSL2 8; pool DSL 16000000 / DSL2 2000000; cup DBP 1500000
windows: DEN / DBU summer 2026-06-15..2026-09-02, winter 2027-01-02..2027-02-02
sheet squads: 10 DSL + 2 DSL2 clubs read from fc_sheet.csv; the other 12 league clubs synthesised
all 24 clubs: >=18 players, >=2 keepers, every player rated (>0 ovr) with a card and nationality
```

### Tests

```text
tests/test_denmark_seed.gd, test_league_rules, test_market_windows, test_pl_seed,
test_pl_stats, test_competition_projection: [OK] 154 passed
test_uefa_live_access, test_korea_seed, test_japan_seed: [OK] 32 passed
test_league_sheets, test_league_season, test_league_cup_ui, test_ui_start_board,
test_ui_table_board, test_competition_projection_rollover: green locally
```

### Formal verification

```text
$ python3 tools/lint/lint_market_rows.py
market rows: OK (102 seeded competitions)

$ python3 tools/constraints/run_constraints_lint.py --workers 4
All 36 domains and the cross-domain pass passed.
36 registries, 397 facts, 0 pending
```

## Notes for Sim (#2359)

- `EuropePlayoffs` / `LeagueEuropePicks.ASSOCIATION_LEAGUE` / `LeagueEuropeEntries.ASSOCIATION_LEAGUE`
  do not name DEN yet; the seed carries the rank-16 binding and real entrants, while the Danish
  European play-off field, split locks and cup-pool runners land on the Sim sub-issue.
- `LeagueCup.COUNTRY_LEAGUES` / `LEAGUE_TIER` and cup-pool rows for Denmark are also left to Sim.
- Docs updated in the data PR: `docs/data.md`, `docs/deferred.md`, `docs/requirements.md`.
