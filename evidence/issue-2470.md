# Evidence — issue #2470

- Issue: https://github.com/waigore/footballsim/issues/2470
- PR: https://github.com/waigore/footballsim/pull/2485
- Platform(s) exercised: desktop 1600×900 and phone 411×914 design space (2× capture), Godot 4.7.2; generated season seed 2470; real game scene via `scenes/main.tscn`; gd-tools headless test suite

## Expected

Turning Watch off on a followed League Hub fixture opens a Watch-confirm sheet titled `STOP WATCHING?` with the default body `<HOME_ABBR> v <AWAY_ABBR> — choose how far this goes.` (or the watch-wins warning when both sides are followed, only one is selected, and the other still prefers Watch), single-line `THIS MATCH ONLY` and `ALL FOR <ABBR>` choice rows, `CONFIRM` (danger) and `CANCEL` (plain) doors, ≥44-unit rows and doors, reading-floor type, wrapped body/hint with a growing sheet, clamped width, keyboard/touch controls, and desktop hover that does not move keyboard focus. The wiki, Design Record and Design Changelog match.

## Proof

| Acceptance item | Proof |
|------------------|-------|
| Design Record page + Design Records index + Design Changelog | [DR-20261224-05](../dr-20261224-05), [Design Records](../design-records), [Design Changelog](../design-changelog) |
| Wiki Simulation rules / AI pages updated | [UX — League season](../ux/league-season), [UX](../ux), [Season](../season) |
| Behavior playable on desktop and mobile; `STOP WATCHING?`, visible choice rows, visible doors, ≥44-unit targets, wrapping body including the watch-wins warning, keyboard/touch controls | Screenshots below; `tests/test_ui_league_watch_confirm.gd` (title/door/option labels, 44-unit heights, resize width, watch-wins warning, narrow-phone wrapping and growth, Left/Right doors, desktop hover, touch tap-only, scrim press); `tests/test_league_surface.gd` (`test_desktop_hover_lights_the_watch_confirm_row_on_the_hub`) |
| UI matches UX layouts on the issue | Desktop default and warning captures; phone portrait default and warning captures (warning wraps to two lines, touch hint reads `TAP A CHOICE, THEN CONFIRM`, sheet stays on screen) |
| Code / tests: `TickButton` resize re-layout, `LeagueWatchConfirm` title/doors/roles/44-unit rows/reading floor/wrapped body + dynamic height/watch-wins warning/Left-Right doors/desktop hint/desktop hover, regression tests | `ui/components/tick_button.gd` (`NOTIFICATION_RESIZED` → `_layout()`); `scripts/ui/league_watch_confirm.gd`; `scripts/ui/league_watch_confirm_view.gd`; `scripts/ui/league_season_doors.gd` (`followed_sides` carries each side's Watch preference); `tests/test_ui_floor_controls.gd` (`test_the_tick_relays_out_when_its_container_resizes_it`); `tests/test_ui_league_watch_confirm.gd` (7 new regression tests) |

### Logs

```text
$ gd-tools test --coverage --parallel 4 --timeout 240 \
    tests/test_interest_long_press.gd tests/test_league_advance_date.gd \
    tests/test_league_busy.gd tests/test_league_interest_news.gd \
    tests/test_league_pulse_ui.gd tests/test_league_setup.gd \
    tests/test_league_sheets.gd tests/test_league_surface.gd \
    tests/test_league_surface_search.gd tests/test_multi_league.gd \
    tests/test_ui_floor_controls.gd tests/test_ui_league_drawer.gd \
    tests/test_ui_league_watch_confirm.gd tests/test_ui_start_board.gd \
    tests/test_ui_state.gd tests/test_ui_theme.gd \
    tests/test_europe_stage_board.gd tests/test_ui_table_board.gd
Total: 602  Passed: 602  Failed: 0  Skipped: 0  Duration: 412.58s
[OK] All 602 test(s) passed.

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
TOTAL: 254 changed lines, 244 covered, 10 uncovered (96%)
Patch coverage gate: PASS (96% vs 80% required)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1334 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

### Screenshots

Desktop 1600×900 — one followed side:

![Watch confirm desktop default](images/issue-2470-desktop-watch-confirm.png)

Desktop 1600×900 — two followed sides, only `ALL FOR IPS` ticked (watch-wins warning):

![Watch confirm desktop warning](images/issue-2470-desktop-watch-warning.png)

Phone 411×914 design space (2× capture) — tap hint:

![Watch confirm phone default](images/issue-2470-phone-watch-confirm.png)

Phone 411×914 design space (2× capture) — wrapped watch-wins warning, sheet grown to fit:

![Watch confirm phone warning](images/issue-2470-phone-watch-warning.png)

## Notes

Formal verification is N/A per the issue (pure UI/UX layout, copy, resize and input behavior; no simulation invariants changed). The captures come from the real `scenes/main.tscn` with a generated season (seed 2470): the first desktop/phone pair follows Manchester United only and opens `STOP WATCHING?` from its League Hub `WATCH` chip; the warning pair follows both Ipswich Town and Manchester United, ticks `ALL FOR IPS`, and shows the watch-wins warning before confirming. The shared `TickButton` change makes `ux-vlm` audit every catalogue screen, so the CI live captures for all 37 screens are stored beside this page as `images/issue-2470-<screen-id>.png` (for example [league-hub](images/issue-2470-league-hub.png)); two pre-existing short-row label overflows (`ChromeRhythm.row_baseline` and `EuropeStagePillView`) were fixed so that audit is clean.
