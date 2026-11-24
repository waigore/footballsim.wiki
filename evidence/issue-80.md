# Evidence — issue #80

- Issue: https://github.com/waigore/footballsim/issues/80
- PRs: https://github.com/waigore/footballsim/pull/85
- Platform(s) exercised: macOS desktop (Godot 4.7.2, Metal), real render
  against a generated season with 8 matchdays played; headless layout suite at
  the project's 1600×900 design space and the phone design space.

## Expected

Clicking a club row on the season hub table or the full **TABLE** pose opens
that club's team page. **BACK** and **MENU** still leave the season as
documented, and `ux/league-season` says a club row is a door to the team page.

## Proof

### Screenshots

| Pose | Before the fix | After the fix |
|------|----------------|---------------|
| Hub with the wide table column | pressing a row closed the season | [hub](images/issue80-hub.png) |
| Hub club row → team page | main menu | [team page](images/issue80-hub-row-team-page.png) |
| `BACK` from that page | — | [hub again](images/issue80-hub-back.png) |
| Full table | — | [table](images/issue80-table.png) |
| Table club row → team page | main menu | [team page](images/issue80-table-row-team-page.png) |
| `BACK` from that page | — | [table again](images/issue80-table-back.png) |
| Team page squad, scrolled | — | [squad](images/issue80-team-page-squad.png) |
| `✕` from the page | — | [table again](images/issue80-close-back-to-table.png) |

### Logs

```text
$ timeout 180 godot --path . --script res://tools/league_club_shots.gd
SHOT issue80_hub
HUB row club:CHE
SHOT issue80_hub_row_team_page
OPEN page={ "page": "team", "id": "CHE" } league_open=false
SHOT issue80_hub_back
BACK league_open=true mode=hub
SHOT issue80_table
TABLE row club:CHE
SHOT issue80_table_row_team_page
OPEN page={ "page": "team", "id": "CHE" }
SHOT issue80_table_back
BACK mode=table
SHOT issue80_team_page_squad
SHOT issue80_close_back_to_table
CLOSE mode=table league_open=true
EXIT season=club-row-evidence
```

```text
$ gd-tools test tests/test_league_ui.gd
  Total  Passed  Failed  Skipped  Duration
     24      24       0        0     0.79s
[OK] All 24 test(s) passed.

$ gd-tools test --coverage $python tools/select_impacted_tests.py --base origin/main
    142     142       0        0     4.69s
[OK] All 142 test(s) passed.

$ python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05).

$ python tools/lint_docs_words.py
All 12 docs ≤ 500 words.
```

## Notes

- The row id (`club:<club_id>`) now emits `club_requested` from the league
  screen; **BACK** and **MENU** are untouched, so the documented exits still
  behave as before (proved by the same suite and by `MENU` in the last
  screenshot pair).
- The encyclopedia already restored the fixture picker underneath itself; the
  league is now a second "surface underneath" case (`WikiHost.from_league`), so
  `‹ BACK`, `Esc` and `✕` all put the season back on the pose it was showing,
  with the match still paused.
- The scrolled-row case still proves the row drawn under the pointer is the one
  that opens — now it also proves it opens the right club's page.
- Wiki follow-up done: `ux/league-season` lists the club-row door in the hub and
  table rows, the browse flow, and the actions table.
