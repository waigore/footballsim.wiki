# Evidence — issue #27

- Issue: https://github.com/waigore/footballsim/issues/27
- PRs: https://github.com/waigore/footballsim/pull/44 (merged)
- Platform(s) exercised: macOS desktop, Android debug APK (arm64), headless tests

## Expected

A versioned SQLite seed ships in the repo, the game copies it to the cache and
replaces stale copies, and the match/setup load clubs and players from it.

## Proof

- `data/pl_seed.sqlite` (229 KB) + `data/pl_snapshot.json`; metadata carries
  `db_version`, `schema_version`, `season_label`, `snapshot_date`, `source`.
  See [issue-26-seed-verify.log](logs/issue-26-seed-verify.log).
- Cache copy/flush: `tests/test_pl_seed.gd` (`missing cache is copied`,
  `a seed version bump flushes the cache`), `PLDatabase.ensure_cache()`.
- Engine mapping: `TeamData.get_team` → `PLRepository.team`; the shard files are
  deleted. `tests/test_pl_seed.gd` asserts 20 clubs, 11 starters, a bench, kit
  colours and a style profile for every club; the whole suite plays matches.
- Platform: the APK carries `lib/arm64-v8a/libgdsqlite…so`, the
  `.gdextension` and `assets/data/pl_seed.sqlite`
  ([log](logs/issue-26-apk-contents.log)); desktop screenshots are on
  [evidence/issue-26](issue-26).

## Notes

Ratings are the game's dataset (OVRBase for MUN/MCI, estimates elsewhere); the
league table, fixtures and player figures are ESPN 2025-26.
