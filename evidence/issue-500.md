# Evidence — issue #500

- Issue: https://github.com/waigore/footballsim/issues/500
- Parent: #496 — shipped by [PR #507](https://github.com/waigore/footballsim/pull/507).
- Platform(s) exercised: macOS desktop; the seed is the one both desktop and
  mobile load (`res://data/pl_seed.sqlite`).

## Expected

`LL2` appears in the snapshot and the seed with unique ids and `verify` passing;
22 clubs and a 42-matchday calendar ship; B / filial clubs are identifiable for
the promotion gate.

## Proof

```text
$ python tools/pl_snapshot.py seed --competition LL2 --season 2026
seeded LL2: 22 clubs

$ python tools/pl_snapshot.py fetch --source espn --season 2026 --competition LL2 --bump-version
fetched LL2: 462 fixtures
snapshot 2026-27: 234 table rows, 4802 fixtures, 4474 season stat lines, db_version 18

$ python tools/pl_snapshot.py ratings --bump-version
ratings LL2: XI 174/242 (71.9%), squad 417/572 (72.9%)
ratings: 18405 sheet rows, db_version 19

$ python tools/pl_snapshot.py build
seed data/pl_seed.sqlite: 23 competitions, 586 clubs, 12257 players,
  17154048 bytes, db_version 19

$ python tools/pl_snapshot.py verify
seed: 23 competitions, 586 clubs, 12257 players, starters 6446, db_version 19
verify: OK
```

The 22 clubs, all `ESP-` except FC Andorra (`AND-AND1`, which carries its own
association the way Cardiff carries Wales):

```text
ESP-ALB1 Albacete        ESP-ALM1 Almería          ESP-BUR1 Burgos
ESP-CDS1 CD Sabadell     ESP-CAS1 Castellón        ESP-CEU1 Ceuta
ESP-CAD1 Cádiz           ESP-COR3 Córdoba          ESP-EIB1 Eibar
ESP-ELD2 Eldense         AND-AND1 FC Andorra       ESP-GIR1 Girona
ESP-GRA1 Granada         ESP-LPA2 Las Palmas       ESP-LEG1 Leganés
ESP-MLL1 Mallorca        ESP-CEL2 RC Celta Fortuna ESP-OVI1 Real Oviedo
ESP-RSO21 Real Sociedad II ESP-VLL1 Real Valladolid ESP-RSG1 Sporting Gijón
ESP-TEN1 Tenerife
```

Reserve sides, flagged with `club.reserve_of` (the senior club's id):

```text
ESP-CEL2  RC Celta Fortuna   reserve_of ESP-CEL1 (Celta Vigo, La Liga)
ESP-RSO21 Real Sociedad II   reserve_of ESP-RSO1 (Real Sociedad, La Liga)
```

- Calendar: 462 fixtures, 2026-08-14 → 2027-06-06, 42 rounds, all 22 clubs.
- Table: 22 rows from the ESPN standings at the snapshot date.
- Squads: 26 players a club, eleven starters; the Sofifa remap covers 174 of the
  242 Segunda starters and synthesizes the rest at the tier's own band.
- `verify` refuses a `reserve_of` that names no club, and refuses an expected
  filial whose flag is missing.

## Notes

`ratings` used to re-synthesize a stub club's squad from `_club_base`, which read
a UEFA entrant's league-phase place against a 20-club league and dropped every
UCL/UEL/UECL squad into the 50s on a second run. The pass now keeps a stub's
authored sub-stat sheet, so the seed is reproducible: every non-Spanish card in
`data/pl_snapshot.json` is byte-identical to the previous commit. Copa del Rey
entry pools are unchanged — #455 owns that handover, and the real clubs are in
place for it.

## Verification (review pass)

Re-checked on `main` after the fix merged:

```text
$ python tools/pl_snapshot.py verify
seed: 23 competitions, 586 clubs, 12257 players, starters 6446, db_version 19
verify: OK
```

| Acceptance item | Result |
|-----------------|--------|
| `LL2` in the snapshot/seed, verify passing, unique `ESP-*` ids | pass — 22 clubs, 586 total, no id collisions |
| 22 clubs and a 42-matchday calendar | pass — 462 fixtures; generated 42 rounds, ESPN feed 43 round labels |
| B / filial clubs identifiable for the promotion gate | pass — `reserve_of ESP-CEL1` / `ESP-RSO1`; the season skips them |
| Playable on desktop and mobile | pass — `tools/smoke/all_leagues.gd` plays 11 leagues, LL2 included |
| Wiki updated if rules change | pass — DR-20261128-33 plus a corrected shipped-game row |

`LeagueTiers.cascading_on([], "LL2")` returns `["LL", "LL2"]`, so starting a
save on La Liga 2 alone runs the pair, and `tests/test_spanish_pyramid.gd`
passes 16/16.
