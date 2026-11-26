# UX playtest — 2026-11-27 (desktop, 1600x900 + 3024x1648)

- Platform: macOS 27.2 arm64, Godot 4.7.2 — two separate launches, **1600x900**
  and **3024x1648** (Retina).
- Commit: `2877899` on `main` (`fix(ui): phone layouts for the match bar, picker,
  drawer and encyclopedia (#298)`).
- Method: the real `res://scenes/main.tscn` was booted in-engine and driven with
  genuine `InputEventKey` / `InputEventMouseButton` objects through `main._input`,
  so every press went through the game's own hit tables and router. Frames were
  read from the live viewport (`RenderingServer.force_draw` → `ViewportTexture`).
  The host session was screen-locked, so no OS-level screenshot or synthetic
  input was possible; nothing here was forced by setting scene state.
  Each run kept its own save/cache/prefs paths so the parallel agent checkouts
  sharing one `user://` could not cross-talk.
- Session: main menu → `SETTINGS` (volume, `MATCH HUD`, match view) → `QUIT`
  confirm → fixture picker (all nine competition chips, last chip) → `LOAD`
  (empty) → `NEW LEAGUE` wizard (real fixtures) → league hub → drawer
  (`TABLES`, `FIXTURES`, `STATS`, `SYSTEM`, `TEAMS OF INTEREST`) → club page →
  player page → club long-press popup → **one league fixture watched to full
  time** → held `FULL TIME` card → hub after the whistle → `MATCH REPORT`. A
  second session ran a single friendly match to full time with every watch
  control (pause, 1x–4x, `H` goals only, `C` camera, `M` menu, `R` restart).

## Clean passes worth recording

- **Type scales with the window.** Measured ink height of the same strings at
  the two sizes: `TODAY'S FIXTURES` 10 px → 19 px (1.9×), the hub header line
  16 px → 28 px (1.75×), the table footer block 47 px → 87 px (1.85×), the
  picker footer 14/9/9 px → 24/19/18 px (for a window that grew 1.83× in
  height). Nothing sits at a fixed pixel size on the large sheet. Note the
  chrome scale itself stays 1.25 at both: 1600x900 is 800x450 density points and
  3024x1648 is 1512x824, both under the 900-point reference, so the growth comes
  from the viewport stretch rather than from `ChromeDensity`.
- Nothing clipped or overlapped at either size: the picker's nine-key legend
  wraps to three centred lines at 3024 and stays inside the window; the drawer,
  the wizard chips, the calendar grid (all seven columns) and the settings sheet
  all fit.
- #279 holds: the picker's key legend now lists `1`–`9` for the nine chips.
- #277 holds: `ENTER` at the in-match menu resumes the paused match.
- #276 holds: at full time `PAUSE`, `1x` and `SKIP` are painted dead.
- #278 holds for the table footer (verified on screen: `CLICK A COLUMN TO SORT ·
  COLOURED BAND = PLACE`, with the `UCL / UEL / UECL / RELEGATION` legend beside
  it). The hub caption's own `CLICK A GAME…` addendum did not print in this
  session (it needs a day the planner can suggest on), so it was not exercised.
  Two other loci were missed — see F3.
- #124 holds: a watched league fixture records its result, the hub row drops to
  `FT 0 - 0`, the header counts `1 OF 380 PLAYED`, and the held card's own hint
  reads `PRESS SPACE TO RETURN TO THE SEASON`.

![League hub at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-hub-1600.png)
![The same hub at 3024x1648 — the chrome and the type grow with the window](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-hub-3024.png)

## Findings

### F1 — The league table paints each place number on top of the zone band
- Kind: bug (contrast / overlap) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/308
- In the **FULL** reading (the desktop table) the place number starts at the
  row's left edge, which is exactly where the 4-unit zone band is drawn, so the
  rank digits sit inside the band instead of beside it. At 1600x900 the band
  occupies x=30–34 px and the digit's strokes land at x=31–34; rows 7 and below
  have no band and read cleanly.
- Measured contrast of `C_DIM` (the place ink) against the bands:
  **1.64:1** on the gold `ucl` band, **1.50:1** on the green promotion band,
  **1.27:1** on the blue `uecl` band — against **7.73:1** on the panel
  background. The top six places, the rows a player actually reads first, are
  the least legible on the sheet.
- The COMPACT reading is correct: `LeagueColumns.of()` indents the number by
  `POS_INDENT` (10) so it clears the band. Only the full-width rail forgot the
  indent.
- Locus: `scripts/ui/league_table_view.gd:187` returns `"pos_x": row.position.x`
  for FULL, while `_draw_row` (line 296) draws the band at `rect.position.x` with
  width 4.

![1600x900, brightened: the rank sits in the gold band](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f1-table-rank-1600.png)
![3024x1648, same rows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f1-table-rank-3024.png)

### F2 — Today's Fixtures leaves a blank kick-off gutter on real-fixture seasons
- Kind: bug (layout) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/309
- The planner's row prints the kick-off time at `x + 8` and then advances `x`
  by 60 unconditionally. A season built from the real snapshot stores
  `kickoff_time = ""` for every fixture, so nothing is printed there and the
  clubs start 60 design units in — a visible empty slot at the left of every
  pending row, on both window sizes.
- Measured first ink column: **105 px** (design 84) for the pending row against
  **41 px** (design 33) for the played result block that replaces it, i.e. the
  row's content jumps 52 design units left the moment the fixture is played.
  At 3024x1648 the same pair measures 193 px and 75 px.
- Locus: `scripts/ui/league_plan_rows.gd:38-44` (`var time := …` / `x += 60.0`),
  fed by `scripts/sim/fixture_calendar.gd:69` (`"kickoff_time": ""`).

![Pending row: a blank time slot before the clubs](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f2-hub-pending-row.png)
![The same row after full time: the block starts at the row's inset](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f2-hub-played-row.png)

### F3 — Desktop still says TAP in the System sheet and the club popup
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/310
- #278 split `TAP`/`CLICK` for the table footer and the hub caption; two more
  league loci still print the touch verb unconditionally at 1600x900 and
  3024x1648:
  - `SYSTEM` → `ADVANCE: FIXTURE DAYS`, hint `tap to switch to every day`
    (lowercase in a sheet whose other hints are also lowercase, but it is the
    only `tap` on a mouse screen).
  - The club long-press popup's footer, `TAP ELSEWHERE TO CLOSE`, on a popup a
    mouse reaches by holding the button.
- Locus: `scripts/ui/league_system.gd:51`, `scripts/ui/interest_menu.gd:124` —
  neither consults `touch`.

![System sheet: `tap to switch to every day`](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f3-system-advance.png)
![Club popup: `TAP ELSEWHERE TO CLOSE`](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f3-club-hold-popup.png)

### F4 — A held league FULL TIME card keeps a gold PLAY AGAIN door that cannot play again
- Kind: bug (dead control) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/311
- At the whistle the bar makes `PLAY AGAIN · R` the gold, active door (`active`
  is `over and spec[0] == "restart"`). Over a watched league fixture that door
  is inert, because the held card owns every event:
  - **`R` pressed:** nothing happens at all — `held=true`, phase `full_time`,
    clock unchanged, seed unchanged.
  - **`PLAY AGAIN` clicked:** the card is dismissed and the hub opens
    (`held=false`, `mode=hub`), seed unchanged — no replay.
- The card itself says `PRESS SPACE TO RETURN TO THE SEASON`, so the screen
  carries two contradictory promises, and the one that looks primary (gold, with
  a key hint) is the one that cannot work. #276 removed `PAUSE`/`SKIP` at the
  whistle but the restart door was left live in this state.
- Locus: `scripts/ui/hud_controls_band.gd:23-31` (restart is always active at
  full time) against `scripts/ui/league_result.gd:41-46` (a held card swallows
  every key but `SPACE`/`ENTER`/`ESC` and treats any left click as dismiss).

![Held card and the gold PLAY AGAIN door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f4-fulltime-card.png)
![The bar at 1600x900: PAUSE/1x/SKIP dead, PLAY AGAIN gold](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f4-bar-1600.png)

### F5 — The Stats sheet blames the filters on an unplayed season
- Kind: bug (copy / empty state) · Severity: polish
- Issue: https://github.com/waigore/footballsim/issues/312
- On day one of a new season, with `ALL` and `ALL MONTHS` selected and 0 of 380
  matchdays played, `PLAYED MATCHDAYS` prints `No matchdays match these
  filters.` — no filter is excluding anything; there is simply no played
  matchday yet. Under it `LEADERS · GOALS` prints its heading with no rows and
  no note, so the sheet ends on a dangling section.
- Locus: `scripts/ui/league_extra.gd:148-161` — the note fires whenever
  `reports` is empty (filters unread), and the leaders caption prints
  unconditionally.

![Stats at 1600x900: note blames filters, LEADERS is empty](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f5-stats-1600.png)
![The same sheet at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127-f5-stats-3024.png)
