# Evidence — issue #1363

- Issue: https://github.com/waigore/footballsim/issues/1363
- Sub-issues: #1364 (wiki), #1365 (data), #1366 (sim), #1367 (UX)
- PRs: pending
- Platform(s) exercised: macOS desktop headless seed/verify, the tier-1 impacted
  suites, the e2e smoke and the all-leagues smoke.

## Expected

Portugal ships as a ninth licensed nation: Liga Portugal 1 / Liga Portugal 2,
the Taça de Portugal, the Taça da Liga and the Supertaça, with B teams that never
promote and a live UEFA rank-7 access that reads domestic results and never the
Dutch play-off slot. A player can include Portugal in New League and play on
desktop and mobile.

## Proof

### Seed

```text
python tools/seed/pl_snapshot.py seed --competition LP1 --season 2026
seeded LP1: 18 clubs
python tools/seed/pl_snapshot.py seed --competition LP2 --season 2026
seeded LP2: 18 clubs
python tools/seed/pl_snapshot.py fetch --source espn --season 2026 --competition LP1
fetched LP1: 306 fixtures
python tools/seed/pl_snapshot.py cups --bump-version
TDP: 58 entrants {'R1': 24, 'R2': 16, 'R3': 18}
TDL: 8 entrants {'QF': 8}
SCO: 2 entrants {'F': 2}
python tools/seed/pl_snapshot.py uefa --bump-version
UCL/UEL/UECL rebuilt with the five real Portuguese clubs
python tools/seed/pl_snapshot.py build && verify
seed data/pl_seed.sqlite: 49 competitions, 1577 clubs, 30951 players, db_version 42
verify: OK
```

The five Portuguese UEFA entrants resolve to real clubs (FC Porto and Sporting
CP in UCL LP, Torreense in UEL LP, Benfica in UEL Q2, Braga in UECL Q2MP); LP2
carries Benfica B and Porto B with `reserve_of`.

### Suites

```text
tests/test_portugal_pyramid.gd  16 passed  (pair graph, rules, bands, two-leg drawn play-off,
                                             reserve skip, cohabitation drop, conditional swap,
                                             seeded replay, geometry balance)
tests/test_portugal_cups.gd     12 passed  (TDP stagger + two-leg semis + neutral final + UEL,
                                             TDL eight-club seeded field, SCO one match,
                                             pool rebuild, cup_of, seeded quarters)
tests/test_pl_seed.gd           the 49-competition seed, 580 clubs, 20 cups, 49 real UEFA entrants
tests/test_league_setup.gd      Europe's region carries Portugal
tests/test_league_sheets.gd     the wizard lists PORTUGAL
tests/test_market_windows.gd    nine associations with their codes
tests/test_season_geometry_constraints.gd, test_uefa_live_access.gd, test_league_season.gd,
tests/test_french_* test_dutch_* all green
```

The full tier-1 impacted selection (63 suites, 1319 tests) passes under
`--parallel 4` in about four minutes; the e2e smoke and the all-leagues smoke run
23 leagues including LP1/LP2.

### Formal verification

- `season-geometry`: `C-GEOM-04`, `C-GEOM-05`, `C-GEOM-08` prose mirrors name the
  Portuguese conditional swap, the Taça de Portugal / Taça da Liga / Supertaça
  pools and the rank-6 league-table fill; `check_season_geometry_constraints.py
  --check` and the cross-domain pass are green.
- `uefa-access`: the shipped rank-7 POR association and priors reproduce the
  season-one shape (`C-UEFA-09`); `test_uefa_live_access.gd` is green.

## Notes

ESPN has no `por.2`, so LP2 ships curated from `tools/seed/portugal_seed.py`; the
squads are synthesised like a cup stub's, never licensed. Wiki follow-up:
Season, Domestic cups and supercups, UEFA club competitions, Registration and
associations, [DR-20261208-06](dr-20261208-06).
