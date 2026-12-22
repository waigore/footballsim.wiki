# Evidence — issue #2275

- Issue: https://github.com/waigore/footballsim/issues/2275
- PRs: https://github.com/waigore/footballsim/pull/2336 (open)
- Platform(s) exercised: Linux headless UI robot on phone landscape (913x411, seed 1401) and phone portrait (411x914, seed 1402); desktop (1600x900, seed 1400) unaffected; CI tier-1 tests, ux-vlm and UI robot on the PR

## Expected
All non-match interactive controls on touch viewports meet the 44-design-unit height floor, and no interactive controls overlap.

## Cause
Several league touch surfaces still used desktop-sized hit rects on phone viewports:
- Club and player name zones (long-press doors) on the hub, table, rules, stats and calendar were text-height rects and could be narrower than 28 units.
- Search fields on Teams of Interest, Players of Interest and League Setup, the new-league name field, the stats team field, matchday rows and leader rows, and the cup REVEAL DRAW chip stayed at their desktop heights.

## Fix
- Added `ResultLabels.touch_zone`: on touch it expands a name-zone rect to the 44-unit tap height (anchored downward inside its card) and the 28-unit minimum width. Away names grow left so they clear row toggles.
- Wired the touch flag through the league plan cards, table rows, rules rows, calendar cards and plan row strip, keeping desktop rects unchanged.
- Raised the remaining league touch controls with `UiChrome.tap_h` (search fields, new-league name field, stats field/rows/leaders, cup draw chip).
- Removed the 15 `#2275` entries from `tools/e2e/ui_robot/known_findings.json`.

## Proof
### Tests
`gd-tools test` passed for the touched UI suites and the remaining impacted suites, including new phone tap-floor assertions in:
- `tests/test_ui_plan_rows.gd` (name zones meet the floor and clear the toggle)
- `tests/test_ui_calendar_board.gd` (calendar name zones)
- `tests/test_ui_table_board.gd` (table name zones in compact and full)
- `tests/test_league_rules_ui.gd` (rules name zones)
- `tests/test_ui_stats_board.gd` (stats field, matchday and leader rows)
- `tests/test_ui_cups.gd` (draw chip inside its card)
- `tests/test_ui_start_board.gd`, `tests/test_ui_interest_board.gd`, `tests/test_ui_player_interest.gd` (fields and rows)

### UI robot
Phone landscape:
```text
UI_ROBOT viewport=phone_landscape seed=1401 visited=29 findings=37 wall=74.4s
UI_ROBOT OK visited=29/33 findings=0 wall=74.4s
```

Phone portrait:
```text
UI_ROBOT viewport=phone_portrait seed=1402 visited=29 findings=39 wall=103.5s
UI_ROBOT OK visited=29/33 findings=0 wall=103.5s
```

### Screenshots
![league-hub](images/ux-issue2275-league-hub.png)
![league-table](images/ux-issue2275-league-table.png)
![league-rules](images/ux-issue2275-league-rules.png)
![league-calendar](images/ux-issue2275-league-calendar.png)
![league-stats](images/ux-issue2275-league-stats.png)
![league-cups](images/ux-issue2275-league-cups.png)
![league-interest](images/ux-issue2275-league-interest.png)
![league-player-interest](images/ux-issue2275-league-player-interest.png)
![league-setup](images/ux-issue2275-league-setup.png)
![new-league](images/ux-issue2275-new-league.png)
![load-league](images/ux-issue2275-load-league.png)
![match-report](images/ux-issue2275-match-report.png)

## Notes
No wiki follow-ups or formal-verification tasks are listed on this issue. The screenshots are the fresh desktop captures used by the PR ux-vlm gate; the touch behaviour is proved by the UI robot runs and unit tests above.
