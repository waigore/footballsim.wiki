# Evidence — issue #239

- Issue: https://github.com/waigore/footballsim/issues/239
- PRs: https://github.com/waigore/footballsim/pull/248 (merged)
- Platform(s) exercised: headless Godot 4.7.2 engine and season suites; snapshot
  tool on Python 3.11

## Expected

The shipped seed lists the Bundesliga and 2. Bundesliga with complete 2026-27
clubs, squads, tables, fixtures and player lines; `verify` passes; a season can
start on the German pair; the wiki and requirements note the wider licensed
snapshot set.

## Proof

### The seed

```text
$ python tools/pl_snapshot.py build
seed data/pl_seed.sqlite: 4 competitions, 76 clubs, 1822 players, 1011712 bytes, db_version 7

$ python tools/pl_snapshot.py verify
seed: 4 competitions, 76 clubs, 1822 players, starters 836, metadata
  {'schema_version': '2', 'db_version': '7', 'season_label': '2026-27',
   'snapshot_date': '2026-11-26', 'source': 'ESPN',
   'competition_ids': 'PL,LL,BL,BL2', ...}
verify: OK
```

Per competition, read back from the snapshot:

```text
BL  clubs 18  table rows 18  fixtures 306  played 90   2026-08-28 .. 2027-05-22
BL2 clubs 18  table rows 18  fixtures 306  played 108  2026-08-07 .. 2027-05-23
BL  table top: (1, BL-DOR, 10 games, 24 pts) (2, BL-FCB, 22) (3, BL-SCF, 22)
BL2 table top: (1, BL2-BSC, 12 games, 34 pts) (2, BL2-FCN, 24)
players 468 per tier, every one with an ESPN id; 359 season stat lines each
clubs without a manager: none
```

`db_version` moved 6 → 7, so the cache and the in-sim ledger reset once.
Ratings for the existing PL and La Liga squads were not touched by the run.

### A German season starts

```text
$ gd-tools test tests/test_german_season.gd
3 passed, 0 failed
```

The suite creates a BL + BL2 save on the real calendar and asserts 612
fixtures, two 18-club tables, 34 matchdays and two direct relegation places per
tier; a generated Bundesliga calendar is also 34 matchdays; and repeated
Continue settles fixtures from both tiers without crossing the ledgers.

### The rest of the seed still holds

```text
$ gd-tools test <impacted selection> tests/test_pl_seed.gd tests/test_pl_stats.gd \
    tests/test_poisson_model.gd tests/test_kits.gd tests/test_managers.gd \
    tests/test_team_data.gd
425 passed, 0 failed
```

Seed, competition, picker, wizard and save writing expectations were moved from
two competitions / forty clubs to four / seventy-six, and the German hubs,
league filters and club counts are asserted there.

## Notes

- Wiki follow-up done: [Season](season) names the German pair in the shipped
  set and its 34-matchday, 18-club rules; DR-20261126-13 records the data
  decision.
- Deferred: the promotion/relegation graph, the Relegation playoff and the
  2.BL podium are #240; the season UI and match-sim coverage are #241/#242.
- Status: ready for review; merged in #248.
