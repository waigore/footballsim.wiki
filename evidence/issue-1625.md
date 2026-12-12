# Evidence — issue #1625

- Issue: https://github.com/waigore/footballsim/issues/1625
- PRs: https://github.com/waigore/footballsim/pull/1627,
  https://github.com/waigore/footballsim/pull/1628 (merged)
- Container: [evidence/issue-1621](issue-1621)

## Expected

Trim `LineupSelection.apply_all` SQL churn and cache thrash: epoch-key
`PLDatabase.table_exists`, prefetch club data for the lineup loop, and stop
autocommitting inside the loop.

## Proof

- `PLDatabase.table_exists` keys its cache on `db_epoch` and drops it on DDL,
  which removes the `sqlite_master` re-read after every write (12,839 at boot).
  `tests/test_boot_write_budget.gd` pins that a repeated probe costs no query,
  a plain write keeps the cache, and `CREATE`/`DROP` invalidate it.
- `LineupSelection.apply_all` prefetches every active club's senior roster in one
  batched query and prepares all teams before the loop, so the old per-club
  SELECT is gone.
- `write()` issues one `CASE` update per club instead of one `update_many` query
  per player.

## Notes

Team and club dictionaries keep coming from `PLRepository`, which already caches
them per epoch; prefetching them again would only duplicate that cache, so the
roster prefetch is the club data the write path needed.
