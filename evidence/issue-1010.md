# Evidence — issue #1010

- Issue: https://github.com/waigore/footballsim/issues/1010 (container, covers #1011–#1014)
- PRs: https://github.com/waigore/footballsim/pull/1065 (merged `8df7556`); UX podium
  https://github.com/waigore/footballsim/pull/1062 (merged `eb939c9`)
- Platform(s) exercised: Linux headless (Godot 4.7.2) seed, sim, chrome and CI; the
  shared `league` code is the desktop and mobile path, no desktop-only branch.

## Expected

The Netherlands ships as one linked pyramid — Eredivisie (18) over Eerste Divisie
(20) — obeying the eight settled decisions (D1–D8) in #1010:

- the standing seven-club nacompetitie (three round-1 ties, the Eredivisie 16th
  entering round 2, two legs, no away goals, the Eredivisie club hosting the
  second leg), the 2025/26 one-off only as season one's prior;
- four period titles read from the archived fixtures at settle, a place
  substituted inside its own period, Jong sides blocked by `reserve_of`, seeds by
  final place, the period breaks carried as `period_rounds` data;
- the cup-dependent European play-off (a UCL cup winner sends the 5th out and the
  field reads 6–9; a mid-table winner leaves the rest plus 9th), with the band
  still painting and a named reason when UEFA is off;
- the Dutch cup fallback naming the 5th and the `playoff` access slot kind;
- the ER bands 3/1/0 plus `ECL PLAY-OFF`, the Eerste Divisie floor reading
  `RELEGATED` only with the amateur chain deferred;
- KNVB Beker and Johan Cruijff Schaal on the shared cup engine, the Schaal at the
  champion's ground;
- the swap conditional so the play-off winner never drops behind `mini()`.

## Proof

### CI (merged commit `8df7556`)

```text
tests              success
constraints-lint   success
build              success
ux-vlm             success
static-lints       success
e2e-smoke          success
```

### Seed

```text
$ python tools/pl_snapshot.py build
seed data/pl_seed.sqlite: 27 competitions, 885 clubs, 17220 players, db_version 29
$ python tools/pl_snapshot.py verify
verify: OK
```

ED carries the four Jong sides (`NED-JAJ1`, `NED-JAZ1`, `NED-JPS1`, `NED-UTJ1`)
with `reserve_of` into the Eredivisie; the six NED UEFA entrants are real ER
clubs (PSV under `NED-PSV1`); rank 6 access reads 2 UCL LP, 3rd UCL Q3, the KNVB
Beker to the UEL LP (`cup` slot), 4th to UEL Q2, and the play-off winner to UECL
Q2 (`playoff` slot).

### Sim

```text
$ gd-tools test tests/test_dutch_pyramid.gd
25 passed
$ gd-tools test tests/test_uefa_seed.gd tests/test_uefa_live_access.gd
11 passed
```

The Dutch suite runs a full pair end to end: two calendars, the period tables and
honours, the seven-club nacompetitie, the conditional swap (equal branches, the
winner up), the European play-off (played and skipped), the KNVB/JCS season, and
the geometry scans (`C-GEOM-04`, `C-GEOM-07`, `C-GEOM-08`) green on a clean pair.

### Wiki

Season, Domestic cups and supercups, UEFA club competitions, Season geometry
constraints, [DR-20261203-08](dr-20261203-08), Design Changelog and
`docs/requirements.md` name the Dutch chain and widen the licensed-data non-goal.
