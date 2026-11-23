# Evidence — issue #26

- Issue: https://github.com/waigore/footballsim/issues/26 (container; sub-issues #27, #28, #29, #30)
- PRs: https://github.com/waigore/footballsim/pull/44 (code), https://github.com/waigore/footballsim/pull/45 (skill) (merged)
- Platform(s) exercised: macOS desktop (1600×900), Android debug APK on a phone-shaped emulator (arm64, 2400×1080), phone design space (2400×1080 @ 2.63)
- Design: [DR-20261123-01](dr-20261123-01) · UX: [league](ux/league-dashboard), [team](ux/team-dashboard), [player](ux/player-dashboard)

## Expected

A browsable Premier League encyclopedia (league ↔ club ↔ player) that opens
from setup and in-match, on desktop and phone, backed by one versioned SQLite
snapshot that the match engine also plays from, with in-sim stats written back.

## Proof

### Entry points

![The in-match bar carries a LEAGUE door](images/issue-26-match-league-door.png)

![The fixture picker carries a LEAGUE door and clickable club cards](images/issue-26-picker-league-door.png)

### League dashboard (desktop)

![League table, leaders, club index and results](images/issue-26-league-desktop.png)

### Team dashboard and player dossier

![Manchester United: season, tactical profile, squad, results](images/issue-26-team-desktop.png)

![Bruno Fernandes: attributes, 2025-26 season, career, in-sim ledger](images/issue-26-player-desktop.png)

![Goalkeeper variant: five keeper attributes](images/issue-26-keeper-desktop.png)

### Phone

![League dashboard in phone design space](images/issue-26-league-phone.png)

![Android debug APK: fixture picker with the LEAGUE door](images/issue-26-picker-android.png)

![Android debug APK: league dashboard from the cached seed](images/issue-26-league-android.png)

![Android debug APK: tapping a league row opens the club page](images/issue-26-club-android.png)

### Logs

Test suite (151 tests) — [issue-26-tests.log](logs/issue-26-tests.log)  
Docs + architecture lints — [issue-26-lints.log](logs/issue-26-lints.log)  
Seed verification — [issue-26-seed-verify.log](logs/issue-26-seed-verify.log)  
APK carries the SQLite library and the seed — [issue-26-apk-contents.log](logs/issue-26-apk-contents.log)

## Notes

- **#27** — `data/pl_snapshot.json` → `data/pl_seed.sqlite`, `db_version`
  stamped; `PLDatabase` copies the seed to `user://cache/pl_seed_v<N>.sqlite`
  and deletes older copies (`tests/test_pl_seed.gd` covers copy + flush). The
  shard files are gone; `TeamData` is a facade over `PLRepository`, and the
  engine builds its XI from the cached seed.
- **#28** — `WikiModel` (page data) + `WikiBody` (layout/draw) + wiki_screen
  (chrome, stack) + wiki_host (layer, pause/restore); doors on the picker, the
  control bar, the scoreboard chrome and the player card; crumb trail and back
  door; no hover-only path (`tests/test_wiki_*`).
- **#29** — full time writes one transaction to `sim_player_stat` /
  `sim_club_stat` through `PLSimStats.record_match`, once per match; dashboards
  read it back; a `db_version` bump drops it (`tests/test_pl_stats.gd`).
- **#30** — `update-pl-data-snapshot` skill + facades + catalog entry in a
  skills-only PR; it drives `tools/pl_snapshot.py fetch|build|verify` with one
  declared source.
- Snapshot: ESPN 2025-26 (table, 380 fixtures, player season lines) merged with
  the shipped rating dataset; career assists are absent from the source and
  print as a dash.
