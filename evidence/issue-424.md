# Evidence — issue #424

- Issue: https://github.com/waigore/footballsim/issues/424
- Parent: #420 — shipped by [PR #464](https://github.com/waigore/footballsim/pull/464); see [evidence/issue-420](issue-420).

## Expected

The snapshot tool ships `SA` and `SB` from ESPN (`ita.1` / `ita.2`), 20 clubs
each with valid 2026–27 calendars, the seed is rebuilt at a new `db_version` and
`verify` is green. The pair lands on top of the cups and the country-stable id
scheme that shipped while it was open: `ITA-` club ids, UUID players.

## Proof

```text
$ python tools/pl_snapshot.py seed --competition SA --season 2026
seeded SA: 20 clubs
$ python tools/pl_snapshot.py seed --competition SB --season 2026
seeded SB: 20 clubs
$ python tools/pl_snapshot.py fetch --source espn --season 2026 --competition SA
fetched SA: 380 fixtures
$ python tools/pl_snapshot.py fetch --source espn --season 2026 --competition SB --bump-version
fetched SB: 380 fixtures
$ python tools/pl_snapshot.py build && python tools/pl_snapshot.py verify
seed: 17 competitions, 354 clubs, 7905 players, starters 3894, db_version 14
verify: OK
```

One source for the run (ESPN, `snapshot_date` 2026-11-28). Ratings are the
game's own role-based estimates, exactly as every other competition ships them;
`#413`'s remap pass covers Italy once it lands.
