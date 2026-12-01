# Evidence — issue #512 (UI architecture container)

- Issue: https://github.com/waigore/footballsim/issues/512
- Sub-issues: [#513](https://github.com/waigore/footballsim/issues/513) (bus),
  [#514](https://github.com/waigore/footballsim/issues/514) (Controls),
  [#515](https://github.com/waigore/footballsim/issues/515) (Theme),
  [#516](https://github.com/waigore/footballsim/issues/516) (arch-lint),
  [#517](https://github.com/waigore/footballsim/issues/517) (docs)
- Design: [DR-20261128-37](dr-20261128-37)
- PRs (representative, all merged): #518 (docs + REQ/RUB), #528, #537 (Theme),
  #530 (bus + hub), #536, #582, [#869](https://github.com/waigore/footballsim/pull/869)
  (arch-lint), #754, #756, #759, #763, #778, #787, #788, #796 (Controls slices),
  #823, #835, #867 (the last painted chrome)
- Platform(s) exercised: Linux headless for the checks below (`main` at
  `3f5160d`); playability read from the desktop run of
  [ux-playtest-20261201](ux-playtest-20261201) and the Android emulator run of
  [ux-playtest-20261130](ux-playtest-20261130)

## Expected outcome

- Non-match player-facing chrome is a Godot Control tree built from reusable
  widgets under `ui/components/`; the same screens stay playable at 1600x900 and
  on a phone.
- State lives in `scripts/ui/state/` objects carried by `UiBus`; an open hub
  follows `LeagueSeason.state_changed` / `match_recorded` without a manual
  refresh.
- `ui/themes/footballsim.tres` is the only palette; the surviving chrome helpers
  read it, and the canvas constants are generated from it.
- Custom paint survives only in the HUD, the pitch and the pre-match pitch.
- `tools/lint_ui.py` fails a PR for new painted chrome, a palette fork, a manual
  hit-rect registry, a pull-only season view, or a total canvas score over the
  fixed budget.

## Status

| Workstream | Issue | State | Evidence |
|------------|-------|-------|----------|
| Design record + REQ/RUB | #517 | merged (#518) | [dr-20261128-37](dr-20261128-37) |
| Theme source of truth | #515 | merged (#528); the encyclopedia and picker follow (#537) | [theme frames](#theme-frames) |
| Reactive bus + state | #513 | merged (#530): bus, hub state bag, season subscription; the wiki and shell surfaces, the host port and the forwarders follow | `test_ui_state.gd` |
| Controls + widgets | #514 | merged per screen: `ui/components/` has 18 widgets and every non-match screen is a Control tree (#754 … #867) | the suite below |
| arch-lint gates | #516 | merged (#536 rules, #582 added-file coverage, #869 ceiling) | `canvas points: 171 (outside allowlist: 0; fixed ceiling 180)` |

## Final checks

The container's remaining work was verification, not code. On `main` `3f5160d`:

```text
$ python tools/lint_ui.py --self-test
self-test: 5 bad samples caught, 3 good samples allowed, 6 budget samples checked

$ python tools/lint_ui.py
canvas points: 171 (outside allowlist: 0; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

$ python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ XDG_DATA_HOME=<clean scratch> gd-tools test --parallel 4 tests/test_ui_*.gd \
    tests/test_ux_parity.gd tests/test_chrome_density.gd tests/test_type_density.gd \
    tests/test_sheet_pointer.gd tests/test_league_ui.gd tests/test_league_touch_targets.gd \
    tests/test_wiki_screen.gd tests/test_menu_nav.gd
[OK] All 430 test(s) passed.
```

37 suites, 430 tests. The only `_draw` overrides left in the UI roots are
`scripts/ui/hud.gd`, `scripts/ui/hud_player_card.gd`,
`scripts/ui/pre_match_pitch.gd`, `scripts/view/pitch_view.gd` and
`scripts/view/actor_layer.gd` — all on the allowlist in
`tools/arch_ui_budget.txt`. `scenes/main.tscn` is the only scene in the repo, so
every screen is assembled from Controls in code rather than from a painted
canvas.

The suite needs a clean Godot user dir locally: the shared `user://saves`
directory holds `.sqlite` files from other runs that carry no `save_meta` table,
and `test_menu_nav` reads that directory and reports
`SQL error: no such table: save_meta`. With a fresh `XDG_DATA_HOME` the same
suite is green, so the failure belongs to the shared profile, not to the UI.

## Playability

- Desktop: [ux-playtest-20261201](ux-playtest-20261201) walks the main menu,
  settings, quit confirm, New League wizard, load list, the league hub, drawer,
  tables, calendar, stats, teams of interest, transfers, system, the
  encyclopedia and one watched league fixture to full time — at 1600x900 and
  3024x1964.
- Mobile: [ux-playtest-20261130](ux-playtest-20261130) walks the same non-match
  loop on an Android 16 emulator at 411 dp, including tap-driven tables and the
  scroll bodies; `test_league_touch_targets` keeps the touch sizes in CI.

## Theme frames

1600x900, macOS arm64, `tools/theme_shots.gd`:

- [main menu](evidence/images/ui-arch-20261128-main-menu-1600.png)
- [settings](evidence/images/ui-arch-20261128-settings-1600.png)
- [quit confirm](evidence/images/ui-arch-20261128-quit-confirm-1600.png)
- [fixture picker](evidence/images/ui-arch-20261128-fixture-picker-1600.png)
- [pre-match briefing](evidence/images/ui-arch-20261128-pre-match-1600.png)
- [league hub](evidence/images/ui-arch-20261128-league-hub-1600.png)
- [league table](evidence/images/ui-arch-20261128-league-table-1600.png)
- [league calendar](evidence/images/ui-arch-20261128-league-calendar-1600.png)
- [encyclopedia](evidence/images/ui-arch-20261128-encyclopedia-1600.png)
- [match HUD](evidence/images/ui-arch-20261128-match-hud-1600.png)
- [match HUD hidden](evidence/images/ui-arch-20261128-match-hud-hidden-1600.png)
- [picker on the shared palette](evidence/images/ui-arch-wiki-20261128-fixture-picker-1600.png)
- [encyclopedia on the shared palette](evidence/images/ui-arch-wiki-20261128-encyclopedia-1600.png)

## Notes

- The canvas budget is fixed, not a ratchet: raising 180 needs a new Design
  Record. `tools/arch_ui_budget.txt` and DR-20261128-37 carry the same number.
- Sim cost is untouched and the sim never imports UI (`arch-lint`
  `sim_packages`), so both architecture gates pass together.
