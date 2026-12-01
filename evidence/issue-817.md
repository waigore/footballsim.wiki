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
the header hairline (`league_extra.gd`) are gone.

## Body slice (PR pending)

The shared scroll body no longer paints, and its manual hit-rect registry is
gone. `league_body.gd` now keeps one invisible Control per layout item inside a
scrolling door layer: the body answers a press from that node geometry, and the
dev probes read the same tree the player sees.

The five market sheets that rode the paint hook are Control trees too:

| Screen | Board | Replaces |
|--------|-------|----------|
| Transfers | `MarketBoard` | `LeagueTransferSheet.draw_body` |
| Deal | `MarketBoard` | `LeagueDealSheet.draw_body` |
| War | `MarketBoard` | `LeagueWarSheet.draw_body` |
| Market news | `MarketBoard` | `LeagueNewsSheet.draw_body` |
| Cup draw | `CupDrawBoard` | `LeagueCupDrawSheet.draw_body` |

A new `SheetRow` widget (two leaves on a panel) backs every row kind, and the
hub's hint, empty-day note and SUGGEST WATCHES chip moved into `PlanRowStrip`,
so no league sheet paints a body.

Canvas points outside the HUD/pitch allowlist fall **4 → 0**. `ui-lint` reports
171 points in total against the fixed 180 ceiling with nothing outside the
allowlist — the state #516's ceiling flip waits for.

## Screenshots

| Screen | Image |
|--------|-------|
| League hub (doors from node geometry) | ![league hub](images/issue-817-hub-controls.png) |
| Transfers (MarketBoard) | ![transfers](images/issue-817-transfers-controls.png) |
| Deal (MarketBoard) | ![deal](images/issue-817-deal-controls.png) |
| Market news (MarketBoard) | ![market news](images/issue-817-news-controls.png) |
| League hub | ![league hub](images/issue-817-league-hub.png) |
| League hub, drawer out | ![hub drawer](images/issue-817-hub-drawer.png) |
| Encyclopedia league page | ![encyclopedia](images/issue-817-encyclopedia.png) |

The hub frame is `tools/ux_desktop_shots.gd`; the market frames are the same
scene walked through the transfer hub. Both under Xvfb at 1600x900.

## Checks

- `python tools/lint_ui.py` — canvas 171 (outside **0**); palette, fonts,
  hit-rects clean.
- `python tools/lint_arch.py` — OK.
- `python tools/lint_no_comments.py`, `lint_docs_words.py`, `lint_tools_hygiene.py` — OK.
- `gd-tools test` — league core (132), market/cup/europe/interest (139), chrome
  view (4), hud/interest batch (118) green; new `test_ui_league_chrome_view`
  covers the sink. `test_menu_nav` reports a pre-existing `save_meta` SQL error
  on clean `main` too (unrelated).
- `python tools/select_impacted_tests.py --check-complete` — impact map complete.
- Body slice: `gd-tools test` over the 28 impacted suites — 480 passed, 4m22s.
  `test_ui_body_board` (new) pins the market bodies, the hub hint/empty state,
  the row widget and that doors answer along the scroll.
