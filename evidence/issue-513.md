# Evidence — issue #513

- Issue: https://github.com/waigore/footballsim/issues/513
- PRs: [#530](https://github.com/waigore/footballsim/pull/530) (bus, hub state bag, season subscription, merged), [#584](https://github.com/waigore/footballsim/pull/584) (shell + encyclopedia on the bus, narrow host ports, merged)
- Platform(s) exercised: macOS arm64 at 1600x900 (captures); headless suites and e2e smoke

## Expected

From #513:

- Player-facing screens still work on desktop and mobile with no intentional
  rule changes.
- The league hub and other migrated surfaces do not treat the Control screen as
  the model.
- Views that show live sim data connect to season (or state) change signals
  rather than only manual refresh after actions.
- Hosts no longer poke broad `game.*` fields where a narrow port or signal
  suffices.

## Proof

### State off the screens

- `ShellUiState` (`scripts/ui/state/shell_ui_state.gd`) owns the menu shell's
  `screen`, `prev_screen`, `has_match`, `volume`, `hud_visible`, `match_mode`
  and `prefs_path`; `AppShell` forwards each field and announces every screen
  change on `UiBus.screen_changed`.
- `WikiUiState` (`scripts/ui/state/wiki_ui_state.gd`) owns the encyclopedia's
  nav stack and page data; `WikiScreen` forwards `stack`, `page_data` and `nav`.
- The hub's `LeagueUiState` landed with #530.

### Reactive views

- `WikiHost` binds the active season on open and refreshes an open page when the
  season emits `state_changed` / `match_recorded` (through `UiBus`).
- The league hub already follows the season (`test_an_open_hub_follows_the_season`).

### Narrow host ports

- `HostPort` and `MatchPort` back `LeagueHost`, `LeagueWatch`, `LeagueResult`,
  `MenuHost`, `PreMatchHost` and `WikiHost`. `grep` for
  `game.(paused|menus|hud_layer|sel_layer|chrome_scale|touch)` across those files
  returns nothing; the only `game.` use left is `game.add_child` for their own
  layer.

### Screenshots

1600x900, macOS arm64, `tools/theme_shots.gd`:

- [main menu](images/issue-513-main-menu-1600.png)
- [settings](images/issue-513-settings-1600.png)
- [quit confirm](images/issue-513-quit-confirm-1600.png)
- [league hub](images/issue-513-league-hub-1600.png)
- [pre-match briefing](images/issue-513-pre-match-1600.png)
- [encyclopedia](images/issue-513-encyclopedia-1600.png)

### Logs

```text
$ gd-tools test <impacted set>
929 passed, 1 failed (pre-existing: test_match_mode.test_skip_runs_..., fails on main too)

$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE OK ENG-MUN1 3-3 ENG-MCI1 seed=1000 ticks=338957

$ python3 tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

## Status

The triage items on the issue are done: the shell and encyclopedia ride the
bus, and every `*_host.gd` / `*_screen.gd` / `*_pages.gd` file is free of broad
`game.*` reach-ins. The Design Record [DR-20261128-37](dr-20261128-37) already
records the bus shape.

## Notes

The hub's views still read the `LeagueUiState` bag through `LeagueScreen`
forwarders; they read `state` directly once #514 gives them Control trees. The
fixture picker's `game.*` reach-ins remain with #514.
