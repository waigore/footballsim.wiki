# Evidence — issue #1104 (South America + CONMEBOL)

- Container: https://github.com/waigore/footballsim/issues/1104
- Sub-issues: #1105 (wiki/DR), #1106 (data seed), #1107 (domestic sim), #1108 (CONMEBOL), #1109 (UX), #1110 (formal verification)
- PRs (all merged into `main`): #1118 (docs), #1121 (seed, merged as 43fa6225), #1122, #1128, #1129, #1133
- Platform(s): macOS arm64 desktop; headless suites on Linux CI.

## Expected

Brazil (Série A/B) and Argentina (Primera División/Nacional) play their frozen
2026 laws with their domestic cups, the three CONMEBOL competitions run beside
UEFA on one forward-moving clock with a chosen Season Start, two separate rail
entries (`EUROPE`, `CONMEBOL`) appear only when each is active, and the new
invariants are proved at tiers A/B/C.

## Proof

### Seed (`python tools/pl_snapshot.py verify`)

```text
seed: 38 competitions, 1134 clubs, 22546 players, starters 12474, db_version 34
verify: OK
```

| Competition | Clubs | Competition | Clubs |
|---|---:|---|---:|
| BSA / BSB | 20 / 20 | LIB | 47 entrants |
| APD / APN | 30 (15+15) / 36 (18+18) | SUD | 56 entrants |
| CDB / CAR | 92 / 64 | REC | 2 |
| SCB / SCA | 2 / 2 | ranking / Promedio priors | 122 / 30 |

### Formal verification

```text
python tools/check_conmebol_access_constraints.py --check --plants --oracle ... --print-summary
7 predicates, 7 with tiers, 0 deferred, 6 plants, 1 controls, 5 alloy maps

python tools/check_alloy.py --model tools/formal/conmebol_access/model.als \
  --broken-from data/conmebol_access_plants.json
alloy: model.als clean and satisfiable; 5 broken variant(s) caught

python tools/run_constraints_lint.py
All 22 domains and the cross-domain pass passed.
```

`C-SETUP-04` (Season Start default/override) and `C-SETUP-05` (regional toggle)
are registered and proved; `C-GEOM-02` is generalised to per-confederation;
`C-ROLL-01/02` state the single- vs two-continent scoping.

### Tests

```text
gd-tools test tests/test_sa_pyramid.gd tests/test_sa_season.gd \
  tests/test_sa_conmebol.gd tests/test_season_rollover.gd \
  tests/test_league_setup.gd tests/test_pl_seed.gd tests/test_league_europe.gd
[OK] All 104 test(s) passed.
```

The South America family boots cover the CBF wins-before-GD order, the 4/4 and
2/2 swaps, Argentina's Annual/Promedio tables and bottom-overlap fallback, the
Season Start default, the per-hemisphere rollover (the finishing hemisphere
advances while the other stays live and the clock never moves backward), the
group stage composing to 32 clubs / 96 fixtures, and the CONMEBOL oracle
catching a short group.

### UX

- New League renders `SOUTH AMERICA` with `CONMEBOL CLUB COMPETITIONS (2026)`
  and a `SEASON START` row (`EUROPE · JUL 2026` / `SOUTH AMERICA · JAN 2026`).
- The left rail shows `EUROPE` and `CONMEBOL` as two conditional rows.
- A CONMEBOL hub and 8-group board read the sim.
- The `ux-vlm` job passed on the merged PRs; the catalogue registers
  `league-conmebol`.
