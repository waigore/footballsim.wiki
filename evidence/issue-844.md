# Evidence — issue #844

- Issue: https://github.com/waigore/footballsim/issues/844
- PRs: https://github.com/waigore/footballsim/pull/850 (merged)
- Platform(s) exercised: desktop render at 1600x900 (xvfb, shipped seed db_version 22) and headless sim on Linux. Android was not exercised: this environment has no `adb`, emulator or attached device (#818 records the same gap), and the change is seed data plus one shared draw-note string in the same Control tree every platform renders.

## Expected

FA Cup rounds 1–5 hand the tie to the club drawn first, whatever the tiers; the
quarter-final draws the same way and the semi-finals and final stay neutral. The
other cups keep their existing lower-tier hosting. The cup page says so.

## Proof

### Screenshots

The FA Cup page at FIRST ROUND, drawn from the shipped seed: the draw note reads
`THE FIRST CLUB DRAWN HOSTS`.

![FA Cup draw note](images/issue-844-draw-note.png)

The installed first round: forty ties, drawn from the season seed.

![FA Cup first-round bracket](images/issue-844-r1-bracket.png)

### Logs

Round rules and host order from the shipped seed (headless probe, db_version 22).
`ENG-ARS1` is Premier League, `ENG-ALD1` is National League, so the pair is an
unequal-tier pair:

```text
PROBE FAC R1 host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC R2 host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC R3 host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC R4 host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC R5 host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC QF host=draw first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC SF host=neutral first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE FAC F host=neutral first=["ENG-ARS1", "ENG-ALD1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE EFLC R1 host=lower first=["ENG-ALD1", "ENG-ARS1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE EFLC R3 host=lower first=["ENG-ALD1", "ENG-ARS1"] second=["ENG-ALD1", "ENG-ARS1"]
PROBE note FAC R1=THE FIRST CLUB DRAWN HOSTS
PROBE note FAC QF=THE FIRST CLUB DRAWN HOSTS
PROBE note EFLC PR=NORTH AND SOUTH POTS  ·  THE FIRST CLUB DRAWN HOSTS
PROBE note CS F=A NEUTRAL VENUE
PROBE FAC R1 ties=40
```

A draw round keeps the pair in both orders (no tier swap); a `lower` round hands
both orders to the lower-tier club, so the Carabao and the other cups are
unchanged.

Formal verification (`C-GEOM-06`, tiers A and B):

```text
$ python tools/check_season_geometry_constraints.py --check
6 predicates, 6 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_season_geometry_constraints.py --plants
7 plants, 1 controls, 5 alloy maps
$ python tools/check_constraints_all.py --check
11 registries, 134 facts, 0 pending
```

Test run (gd-tools, shipped seed db_version 22):

```text
66 passed, 0 failed  (test_season_geometry_constraints, test_season_geometry_fuzz,
                      test_league_cups, test_league_cup_ui, test_pl_seed)
```

Tier-1 impact suites: 46 + 45 + 105 + 66 tests passed.

## Notes

- `tools/cup_seed_data.py` sets FAC R1–R5 to `host: draw`; the snapshot and the
  shipped seed were rebuilt and `db_version` moved 21 → 22 so a cached seed
  refreshes.
- `WikiCup.draw_note` now names the host for a `draw` round instead of falling
  through to the generic line, so the page reads `THE FIRST CLUB DRAWN HOSTS`.
- Wiki follow-up done: Domestic cups (draw table and the host paragraph) and
  Season geometry constraints (`C-GEOM-06`).
- `e2e_smoke.gd` timed out at 66:30 in 212 s twice on this host while its load
  average was ~9 on 4 cores with other agents' Godot runs; the match itself is a
  league fixture untouched by this change.