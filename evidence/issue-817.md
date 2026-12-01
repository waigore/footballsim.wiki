# Evidence — issue #817 (Controls migration: remaining league chrome)

- Issue: https://github.com/waigore/footballsim/issues/817
- Parent: [#512](https://github.com/waigore/footballsim/issues/512); predecessor [#514](https://github.com/waigore/footballsim/issues/514)
- PRs: https://github.com/waigore/footballsim/pull/823 (merged);
  https://github.com/waigore/footballsim/pull/835 (merged — chrome slice)
- Platform(s): desktop (Linux, 1600x900); phone pose in the board suites (913x411).

## Expected

The last painted league chrome moves to Control trees: the match report, the
New League wizard, the Load sheet, the Europe stage and draw, the shared
scroll cue and the pinned bar. Layout rects and hit-testing stay the same;
only HUD and pitch keep custom paint.

## Slices landed

| Surface | Board | Replaces |
|---------|-------|----------|
| Match report | `ReportBoard` | `draw_body`, `LeagueReportCompact.draw` |
| New League wizard | `StartBoard` | `draw_wizard_body`, `_draw_switch` |
| Load sheet | `StartBoard` | `draw_load_body` |
| Europe stage | `EuropeStageBoard` | `draw_body`, `LeagueEuropeTable.paint` |
| Europe draw | `EuropeDrawBoard` | `draw_body` |
| Pinned bar | `PinnedStrip` | `LeagueChrome.pinned_door` |

The shared scroll body's "MORE BELOW" cue is Controls now, and the league
field caret paint is gone (the start board draws its own).

Canvas points outside the HUD/pitch allowlist fall **20 → 7**:

| File | Points | What remains |
|------|--------|--------------|
| `league_body.gd` | 4 | the paint hook + `button_rects` registry (next slice) |
| `league_screen_pages.gd` | 1 | the scrim fill behind the sheets |
| `league_screen.gd` | 1 | the `_draw` that runs the chrome pass |
| `league_extra.gd` | 1 | the header hairline rule |

The remaining seven were the shared scroll body, its `_draw` chrome pass, the
scrim and the header hairline; a follow-up slice converts those, then the
market sheets (transfers/deal/war/news/cup-draw) that still ride the paint
hook.

## Chrome slice (PR #835, merged)

The league header, the hairline under it and the full-sheet scrim are a Control
tree now. A new `LeagueChromeView` pools `ColorRect`/`Panel`/`Label` children;
`UiChrome.panel/text/text_c/text_r` and `LeagueExtra.header`/`hairline` emit
into it when the target is that sink, so every sheet's `draw_*_chrome` runs
unchanged but paints Controls. `LeagueScreen._draw` is gone; the chrome pass
runs from `refresh()`.

Canvas points outside the HUD/pitch allowlist fall **7 → 4**:

| File | Points | What remains |
|------|--------|--------------|
| `league_body.gd` | 4 | the body paint hook + `button_rects` registry (next slice) |

The scrim (`league_screen_pages.gd`), the `_draw` pass (`league_screen.gd`) and
the header hairline (`league_extra.gd`) are gone. The one outstanding file,
`league_body.gd`, is the body paint hook and the manual hit-rect registry — the
next slice.

## Screenshots

| Screen | Image |
|--------|-------|
| League hub | ![league hub](images/issue-817-league-hub.png) |
| League hub, drawer out | ![hub drawer](images/issue-817-hub-drawer.png) |
| Encyclopedia league page | ![encyclopedia](images/issue-817-encyclopedia.png) |

Captured with `godot --path . --resolution 1600x900 --script res://tools/ux_desktop_shots.gd`
under Xvfb.

## Checks

- `python tools/lint_ui.py` — canvas 175 (outside 4); palette, fonts, hit-rects clean.
- `python tools/lint_arch.py` — OK.
- `python tools/lint_no_comments.py`, `lint_docs_words.py`, `lint_tools_hygiene.py` — OK.
- `gd-tools test` — league core (132), market/cup/europe/interest (139), chrome
  view (4), hud/interest batch (118) green; new `test_ui_league_chrome_view`
  covers the sink. `test_menu_nav` reports a pre-existing `save_meta` SQL error
  on clean `main` too (unrelated).
- `python tools/select_impacted_tests.py --check-complete` — impact map complete.
