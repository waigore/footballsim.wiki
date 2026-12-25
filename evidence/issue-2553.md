# Evidence — issue #2553

- Issue: https://github.com/waigore/footballsim/issues/2553
- PRs: https://github.com/waigore/footballsim/pull/2584
- Platform(s) exercised: headless Godot 4.7.2 UI tests across desktop (1651×900, 1600×900) and phone (913×411 touch design space), plus rendered captures at 1651×900

## Expected

On Set up teams of interest, the region chip and league chip grid are replaced by one compact nation-grouped league picker directly below QUICK SEARCH and directly above CLUBS. The closed row shows a flag and `<Nation> · <League>` at 34 px desktop / 44 px touch; opening it shows a scrollable popover with non-selectable nation headings and flags, active leagues in tier order (with Other for ungrouped leagues), up to 10 desktop / 7 touch rows, keyboard navigation that skips headings, and dismissal by Esc, Back or outside tap without raising ABANDON NEW SAVE?. A single-league save disables the row; quick search hides it and restores it at the last selected league when cleared; switching narrow tabs closes it. The New League wizard floor selects are unchanged.

## Proof

### Screenshots

Before at 1651×900 — `Europe` chip and the three-column grid of every active league chip pushing CLUBS down the sheet:

![Before: region and league chip grid at 1651x900](images/issue-2553-before-1651.png)

After at 1651×900 — one compact picker row, flag and `England · Premier League`, CLUBS directly below:

![After: closed league picker at 1651x900](images/issue-2553-after-closed-1651.png)

After at 1651×900 — open popover overlaying CLUBS with non-selectable nation headings and flags, the selected league highlighted, and a scroll indicator:

![After: open league picker popover at 1651x900](images/issue-2553-after-open-1651.png)

### Logs

```text
$ gd-tools test tests/test_league_setup.gd tests/test_ui_floor_controls.gd tests/test_ui_interest_board.gd tests/test_ui_start_board.gd
80 passed, 0 failed

$ gd-tools test --parallel 4 --timeout 240 \
    tests/test_league_interest_news.gd tests/test_league_interest_sagas.gd \
    tests/test_league_place.gd tests/test_league_setup.gd \
    tests/test_league_surface.gd tests/test_league_touch_targets.gd \
    tests/test_ui_floor_controls.gd tests/test_ui_interest_board.gd \
    tests/test_ui_league_drawer.gd tests/test_ui_start_board.gd
Total 232 | Passed 232 | Failed 0 | Skipped 0

$ python3 tools/lint/lint_no_comments.py
All 1366 in-scope .gd files are comment-free.
$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
$ tools/shots/run.gd --theme=ux_catalogue_shots --screens=league-setup --audit-geometry
GEOMETRY_AUDIT OK screens=1 findings=0

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1089 .gd files, 4 hubs)

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 12 files (max 64), 1042 churn (max 2880), 10 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes

- Added tests: `test_picker_groups_leagues_under_non_selectable_headings`, `test_picker_keyboard_moves_selects_and_closes`, `test_picker_dismisses_without_abandon_and_quick_search_hides_it`, `test_picker_picks_a_league_and_refreshes_clubs`, `test_picker_dims_for_a_single_league_save`, `test_picker_caps_visible_rows_for_desktop_and_touch`, `test_picker_scrolls_its_list_and_shows_an_indicator`, `test_picker_closes_when_the_narrow_tab_changes`, `test_ungrouped_active_league_lands_under_other_heading`, plus floor control / board coverage for headings, flags, opt-in cap and scroll indicator.
- Wiki follow-ups landed: [UX — League season](ux/league-season), [DR-20261225-09](dr-20261225-09), Design Records index and Design Changelog.
- The New League wizard's floor selects keep the default five-row cap with no headings or flags.
- Formal verification: N/A — pure UI layout and input control; no simulation rule or invariant.

### Live UX captures (37 catalogue screens)

The shared component change (`ui/**`) triggers every catalogue screen; these CI live captures are the exact files linked from the PR's UX screenshots table:

[custom-club-editor](images/issue-2553-custom-club-editor.png) · [custom-clubs](images/issue-2553-custom-clubs.png) · [custom-competition-editor](images/issue-2553-custom-competition-editor.png) · [custom-competitions](images/issue-2553-custom-competitions.png) · [encyclopedia](images/issue-2553-encyclopedia.png) · [fixture-picker](images/issue-2553-fixture-picker.png) · [league-afc](images/issue-2553-league-afc.png) · [league-afc-stage](images/issue-2553-league-afc-stage.png) · [league-calendar](images/issue-2553-league-calendar.png) · [league-conmebol](images/issue-2553-league-conmebol.png) · [league-cups](images/issue-2553-league-cups.png) · [league-europe](images/issue-2553-league-europe.png) · [league-hub](images/issue-2553-league-hub.png) · [league-interest](images/issue-2553-league-interest.png) · [league-interest-news](images/issue-2553-league-interest-news.png) · [league-jobs](images/issue-2553-league-jobs.png) · [league-jobs-pick](images/issue-2553-league-jobs-pick.png) · [league-news](images/issue-2553-league-news.png) · [league-placement](images/issue-2553-league-placement.png) · [league-player-interest](images/issue-2553-league-player-interest.png) · [league-podium](images/issue-2553-league-podium.png) · [league-pulse](images/issue-2553-league-pulse.png) · [league-rules](images/issue-2553-league-rules.png) · [league-setup](images/issue-2553-league-setup.png) · [league-stats](images/issue-2553-league-stats.png) · [league-system](images/issue-2553-league-system.png) · [league-table](images/issue-2553-league-table.png) · [league-transfers](images/issue-2553-league-transfers.png) · [load-league](images/issue-2553-load-league.png) · [main-menu](images/issue-2553-main-menu.png) · [match-hud](images/issue-2553-match-hud.png) · [match-hud-hidden](images/issue-2553-match-hud-hidden.png) · [match-report](images/issue-2553-match-report.png) · [new-league](images/issue-2553-new-league.png) · [pre-match](images/issue-2553-pre-match.png) · [quit-confirm](images/issue-2553-quit-confirm.png) · [settings](images/issue-2553-settings.png)

