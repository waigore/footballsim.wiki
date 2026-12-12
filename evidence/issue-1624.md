# Evidence — issue #1624

- Issue: https://github.com/waigore/footballsim/issues/1624
- PRs: https://github.com/waigore/footballsim/pull/1629 (merged)
- Container: [evidence/issue-1621](issue-1621)

## Expected

Stop `FixtureScheduleIndex` sorting the whole season on every collision probe
and batching its SQL writes.

## Proof

- `build` records today's colliding cells in a `dirty` map. `first()` sorts only
  those keys, so the probe is O(collisions) instead of O(fixtures).
- `occupy`/`release` keep the dirty map exact, including the supercup
  reservation extra.
- `move` records the target in a pending map; `apply`/`reschedule` call
  `flush` once, which issues a single `update_many` (one transaction) instead of
  an autocommit per move.

Order is unchanged: dirty keys are visited by sorted date then sorted club, the
same order the old full scan used, so (date, club) resolution is identical.

```text
max queries=48948 apply=1 scan=1 resync=1 wall=4840ms
```

## Notes

`tests/test_fixture_scheduler.gd` and `tests/test_fixtures_constraints.gd`
cover the resolved calendar and C-FIX compliance; both pass on the merged tree.
