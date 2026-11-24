# UX playtest — 2026-11-25

- Platform: desktop macOS 15 (Apple silicon, Retina 3024x1964 px panel)
- Build: `e45b340` (`orc/daily-ux-playtest-ux-playtest-agent-1/20261124T170011172566Z`, from `main`)
- Window sizes judged: 1600x900 px (default) and 3024x1648 px (fullscreen-sized)
- Scope: main menu, settings, quit confirm, fixture picker, league hub / table /
  calendar / report / System sheet, encyclopedia, one **watched league fixture
  played to full time in the viewer**, plus a single-match 90-minute match for
  the broadcast full-time card
- Method: the game window was driven through the play scene's own input router
  (`main._input`) with real `InputEventKey` / `InputEventMouseButton` objects, and
  frames were read back from the live viewport, because the desktop session was
  screen-locked (no window-server capture or synthetic input available).

## Findings

### F1 — QUIT in the season System sheet asks a confirmation nobody can see
- Issue: https://github.com/waigore/footballsim/issues/123
- Kind: bug
- Severity: major
- The System sheet lives on CanvasLayer 32; the menu shell that owns the quit
  confirmation is on CanvasLayer 30. Pressing `QUIT` therefore raises the dialog
  *behind* the season sheet: the season sheet stays on top, undimmed, and only a
  faint ghost of the red `QUIT` / grey `CANCEL` buttons bleeds through the near
  black backdrop. `Esc` and a tap on where `CANCEL` is drawn both go to the
  season screen instead — measured state after `QUIT`: `shell_screen=confirm`,
  `shell_layer=30`, `league_layer=32`, still identical after `Esc` and after a
  tap on the cancel rect; a second `Esc` finally lands on the season screen and
  drops back to the hub with the game still running. From a player's view the
  sheet freezes and `QUIT` does nothing.
- Screenshots:
  ![System sheet with QUIT raised, the dialog is behind it](images/ux-20261125-f1-confirm-under-sheet.png)
  ![Crop: ghosted QUIT / CANCEL through the sheet](images/ux-20261125-f1-confirm-ghost-crop.png)

### F2 — A watched league fixture's result is never shown in the viewer
- Issue: https://github.com/waigore/footballsim/issues/124
- Kind: inconsistency
- Severity: major
- Watching a marked fixture to full time never shows the `FULL TIME` card or a
  final score anywhere in the broadcast: the season assumes the screen the frame
  the whistle goes. Measured at the exact full-time frame: `phase=full_time`,
  `hud_visible=false`, `league_open=true`, `paused=true` — for the next six
  frames and beyond. The hub that replaces it does not show the result either:
  the played row still reads `12:30 BHA v BRE WATCH` with no scoreline, and the
  chip still says `WATCH` (state behind it is `status=played`, `2-0`,
  `watched=1`). The only way to learn the score is the table's spray of numbers
  or opening the match report. A single (non-league) match at full time does
  show the card — that path is fine.
- Screenshots:
  ![Full-time frame of a watched league fixture: hub, no FT card](images/ux-20261125-f2-hub-at-whistle.png)
  ![Played fixture row still reads WATCH and carries no score](images/ux-20261125-f2-hub-row-still-watch.png)
  ![Single-match full time does show the card](images/ux-20261125-f2-single-match-ft-card.png)

### F3 — Roundup scorer lines do not say which club scored
- Issue: https://github.com/waigore/footballsim/issues/125
- Kind: enhancement
- Severity: minor
- The results roundup lists both sides' scorers in one comma run with no club
  marker and no ordering, so a reader cannot tell who scored for whom, e.g.
  `CRY 3 – 1 MUN  ·  J. Mateta 7', Y. Pino 6', M. Cunha 23', J. Mateta 58'` —
  three of those are Palace, one is United. Minutes are also not sorted
  (`7', 6'`), because events are stored side by side rather than by minute.
- Screenshots:
  ![Roundup with unlabelled scorer runs](images/ux-20261125-f3-roundup.png)

### F4 — Sub-10-unit captions are hairlines and do not grow with the window
- Issue: https://github.com/waigore/footballsim/issues/126
- Kind: bug (legibility)
- Severity: minor
- Design Record: [DR-20261124-03](dr-20261124-03) (non-match type comfort and
  viewport scale); `RUB-P1-07`.
- A handful of non-match captions are authored below the 10-unit floor the
  reading scale was tuned for, and `ChromeDensity` adds no headroom for them:
  - the calendar day-cell fixture counter is **7** design units (`0/10`, `10/10`)
    and its glyphs are about six device pixels tall in a 40-pixel cell corner —
    an illegible smudge unless a screenshot is zoomed;
  - the hub's `TOP-6` watch hint is **8** units;
  - the hub's `AUTO` / `WATCH` chip label, the hub side-table `CLUB` caption, the
    calendar quick-row labels and the System sheet's row hints are **9** units.
  In the default 1600x900 window a 10-unit caption already reads about 6.3 pt;
  these land at 4.4–5.7 pt, and they stay that size on the fullscreen-sized
  window because `chrome_scale` is clamped to the 1.25 floor on this Retina
  panel (measured `chrome_scale=1.250` at **both** 1600x900 and 3024x1648; a
  10-unit caption in the header meta line measures 8 px on the small window and
  14 px on the large one only because the whole layer is stretched 1.89x — the
  design-space size never changes). Everything else on these sheets reads
  comfortably at both sizes.
- Screenshots:
  ![Calendar at the default window](images/ux-20261125-f4-calendar-small.png)
  ![Calendar at the fullscreen-sized window](images/ux-20261125-f4-calendar-panel.png)
  ![Day-cell counter zoomed](images/ux-20261125-f4-calendar-cell-zoom.png)
  ![System sheet row hints](images/ux-20261125-f4-system-small.png)

## Clean surfaces

Main menu, settings, quit confirm from the menu, fixture picker, league hub,
league table (compact and full), match report, encyclopedia: type legible, no
clipping, no overlap, no dead control found at either window size. The full-time
card of a plain single match reads correctly (`FULL TIME / 3 – 5 / MUN – MCI /
PRESS R TO PLAY AGAIN`).