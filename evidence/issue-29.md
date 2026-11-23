# Evidence — issue #29

- Issue: https://github.com/waigore/footballsim/issues/29
- PRs: https://github.com/waigore/footballsim/pull/44 (merged)
- Platform(s) exercised: headless tests, macOS desktop

## Expected

A finished match is written to the cached database and shown on the club and
player dashboards beside the snapshot figures, without stalling the UI; a seed
version bump clears the ledger.

## Proof

- `PLSimStats.record_match(engine)` writes every player line and both club
  records in one transaction at full time (`main.gd`, once per match).
- `tests/test_pl_stats.gd`: ratings, a recorded 2–1 (apps, goals, passes, W/D/L,
  points), accumulation across matches, the dashboards reading the ledger, and
  the cache flush dropping it.
- `tests/test_wiki_entry.gd`: a full-time frame writes the ledger once and a
  second frame does not double it.

## Notes

The write is a single SQLite transaction of ~24 rows; no frame work beyond that.
Container evidence: [evidence/issue-26](issue-26).
