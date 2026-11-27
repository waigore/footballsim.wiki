# UX playtest — 2026-11-27 (desktop 1600x900 + 3024x1648; Android 411x914 dp + 640x360 dp)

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


---

# Second pass — Android (same day, emulator)

- Platform: Android 16 (API 36) emulator `sdk_gphone64_arm64`, **2400x1080 at
  420 dpi** (411x914 dp, landscape). One part of the pass was re-run after
  `wm size 1280x720; wm density 320` (**640x360 dp**) to judge the compact
  branch, the way the desktop pass judges two window sizes.
- Build: debug APK exported from `f4269ec` (`main`) by
  `tools/android_playtest.sh` and installed with `adb install -r
  --no-incremental` (streamed install answered `Success`); package
  `com.waigore.footballsim.debug`.
- Method: the real APK on the device, driven with `adb shell input tap` /
  `swipe` / `keyevent 4`; frames read with `adb exec-out screencap -p` and
  each press confirmed by diffing the next frame (the league-hub row probes
  used `scripts/tap_probe.py`). No game code or scene state was set for a
  screenshot.
- Session: main menu → `START SIM` → fixture picker (nine competition chips,
  arrows, both winner pills) → `KICK OFF` → pre-match briefing → **one friendly
  to full time** (0–0 at 95:00, held `FULL TIME` card) → `◈ LEAGUE` encyclopedia
  league table (opened, dragged, scrolled) → `MENU` → `SETTINGS` → `QUIT`
  confirm → `NEW LEAGUE` wizard (scrolled twice to `CREATE SEASON`) → league hub
  (`Today's Fixtures`, `TABLES`, `CALENDAR`) → `LOAD LEAGUE` → a league
  fixture's pre-match briefing.

## Clean passes worth recording

- **One design unit is one density point on this panel.** Measured ink heights
  match the authored size (a 13-unit tagline draws 24 px, a 64-unit wordmark
  120 px on a 420 dpi screen), which is the mapping `docs/android-debug.md`
  claims — so the sizing numbers below are dp and can be read directly.
- **The type floor holds.** Nothing paints below
  `ChromeDensity.read_size`'s 10-unit minimum; the smallest captions (picker
  hints, absence rows, hub `AUTO` chip, wiki column heads) are 10 dp and read
  at both sizes. This is the #126 contract, still green.
- **The match HUD at 411 dp.** Nine doors in one row with every caption
  complete and unclipped — `PAUSE / SIM / HIGHLIGHTS / SKIP / FOLLOW / LEAGUE /
  RESTART / MENU / TEAMS`. The speed door is live and shows its value (`1x` →
  `2x` after a tap). The held card read `FULL TIME / 0 - 0 / TAP PLAY AGAIN`
  and the state line `FULL TIME · MATCH OVER` (#275 holds).
- **Settings at 411 dp.** `−`/`+` 44x44 dp, `MATCH HUD` switch 96x44 dp, three
  44 dp mode segments, `BACK` 116x44 dp: every control at or above 44 dp, no
  clipping, both sizes.
- **The picker's labels are complete** at both sizes: `ALL PL CHAMP L1 L2 NL LL
  BL 2.BL`, `ALLOW DRAW`, `EXTRA TIME & PENS`, both club cards, both footers.
- **Overflow scrolls** (#69 holds): the New League wizard scrolls on a drag, and
  the encyclopedia body scrolls (four club rows visible once the chips scroll
  off the top).
- **No duplicate of #273's form bug:** on `NEW LEAGUE` the NAV plate sits clear
  of the form's chips and their presses all select (probed at 411 dp).

## Findings

### F6 — The phone's Back key closes the game from every screen, mid-match included
- Kind: bug · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/368
- One `keyevent 4` ends the process wherever the player is: the main menu, the
  fixture picker, the pre-match briefing, and a running match. There is no
  confirmation, no return to the sheet underneath, and nothing is saved: after
  relaunching, the menu offers `START SIM` only (no `RESUME MATCH`) and the
  match in progress is gone.
- Measured, `pidof com.waigore.footballsim.debug` empty and
  `dumpsys window | grep mCurrentFocus` on
  `com.google.android.apps.nexuslauncher` after a single Back press:
  - from the fixture picker (briefing one second from kick-off): process gone;
  - from a live match at `01:01` 1st half: process gone;
  - same press on the main menu: process gone.
- Locus: no back handling exists anywhere. `project.godot` sets no
  `application/config/quit_on_go_back` and no script handles
  `NOTIFICATION_WM_GO_BACK_REQUEST`, so Godot's default (quit) applies to every
  screen. Note the desktop keeps a confirm dialog for the same action
  (`QUIT FOOTBALL SIM? / The game will close.`), which the phone's Back gesture
  bypasses.

![A live match one press before the Back key ended the process](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-back-before.png)

### F7 — Touch targets on the picker and the league hub are 22–32 dp, not 44+
- Kind: bug · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/369
- #204/#274 fixed the two rows they named (league table, encyclopedia table).
  The rest of the non-match chrome is still authored at desktop pitch and the
  compact branch never raises it:

  | Surface | Control | Authored | Measured on device |
  |---------|---------|----------|--------------------|
  | Fixture picker | league chip (`ALL … 2.BL`) | `PICKER_CHIP_H` 24, 8 gap | 24 dp tall, 8 dp apart |
  | Fixture picker | `ALLOW DRAW` / `EXTRA TIME & PENS` | `WINNER_H` 24 | 24 dp tall |
  | League hub | fixture row (opens the briefing) | `ROW_H` 26 + 5 gap | pitch 81 px = 31 dp |
  | League hub | `AUTO`/`WATCH` chip (own door) | 68 x 22 | 22 dp tall |
  | Pre-match briefing | `BACK`, `KICK OFF` | 32 | 83 px = 32 dp |
  | Encyclopedia | `‹ BACK`, `✕` | 30 (compact) | 30 dp |
  | Load League | save `✕` delete | 40 x 32 | 32 dp |

- The picker packs all nine chips into one row on a phone, so each chip is
  87 x 24 dp with 8 dp of air; the two winner pills are 24 dp. A thumb aimed at
  `EXTRA TIME & PENS` sits on two controls at once, and on the hub a row and its
  `AUTO`/`WATCH` chip are a 31 dp band, so a confirm tap on one fixture's toggle
  can land on the fixture above or below (which sims instead of being watched).

![Nine 24 dp chips in one row at 411 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-picker-chips.png)
![The 24 dp winner pills](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-picker-pills.png)
![Pre-match `BACK` and `KICK OFF` at 32 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-prematch-header.png)
![Hub rows at 31 dp pitch with 22 dp `AUTO` chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-hub-auto-chips.png)

### F8 — The encyclopedia league table opens showing one club of twenty
- Kind: bug (surfacing) · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/370
- At 411 dp the encyclopedia body is `411 - 150 - 34 = 227` units tall. Above
  the table sit the eight competition chips (two rows of 34), the `LEAGUE TABLE`
  heading (30) and a note (24) — **140 of the 227 units**. Club rows are 49
  units since #274, so the table opens with **one complete row** (a second is
  clipped by the body's bottom edge); four rows are reachable once the chips
  scroll off the top, which is 3+ screens of dragging for a 20-club table.
- Measured at 411 dp: club-name ink at 852–872 px, next row at 981 px (129 px =
  49 dp pitch), body bottom 990 px. Font/pixels: the same at 640x360 dp.
- Locus: `scripts/ui/wiki_screen.gd` (`body_rect`, fixed `header` 150/168) with
  `scripts/ui/wiki_body.gd` (chips `per := 4 if compact`, `row_h = TAP_ROW_H`).
  Nothing shrinks the chip block or the header once the sheet is the phone's.

![Opened league page at 411 dp: chips, heading, one club](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-wiki-table-411.png)
![The same page at 640x360 dp: still one row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-wiki-table-360.png)

### F9 — The league's NAV plate covers the hub's own rows
- Kind: bug · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/371
- On the hub the floating drawer door (`NAV`, 48x48 at design x 16, centred on
  the viewport) is painted over the list it opens: it hides the kick-off time
  and the first characters of the club name on whichever row sits at mid-screen
  — `ottingham Forest`, `ottenham Hotspur` — and presses there open the drawer
  instead of the row. The same plate covers the calendar's `9` day cell.
- Measured at 411 dp: plate rect x 42–168 px, y 477–603 px; fixture rows span
  x from 63 px with the kick-off time drawn at 84 px, so the plate covers the
  time column and ~40 px of the club column on the two rows it crosses.
  #273 accepted this plate over the *body's* rows ("the rows scroll under it");
  this report is about it cutting row content, not about the form it used to
  sit on.
- Locus: `scripts/ui/league_panel.gd` (`tab_rect` touch branch, `TAB_INSET` 16)
  against `scripts/ui/league_plan_sheet.gd` / `league_sheet.gd` rows that start
  at the body's own margin.

![The NAV plate over the third fixture row and its kick-off time](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-nav-over-rows.png)
![The same plate over the calendar's day cell](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-nav-over-calendar.png)

### F10 — New League opens with `CREATE SEASON` below the fold and no scroll affordance
- Kind: enhancement · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/372
- The wizard lays its rows out from `HEADER + 30` down: name field, nine league
  chips over three country groups, the fixtures/advance rows and `CREATE
  SEASON` total ~620 units on a 411-unit screen. It opens mid-list — `GERMANY`
  is cut at the bottom edge with its chips missing — and there is no scrollbar,
  gutter cue or "more below" marker. The primary action needs two full swipes to
  appear, and a first-time player sees a form that ends at `GERMANY`.
- The sheet does scroll (#69), so this is discoverability, not reachability.

![Opened wizard: cut at GERMANY, no CREATE SEASON](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-newleague-open.png)
![After two swipes: CREATE SEASON reachable](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-newleague-scrolled.png)

## Legibility pass at two phone sizes

Menu and picker were captured at 411 dp and again at 640x360 dp. Type is
density-mapped at both (nothing sits at a fixed pixel size), every caption stays
inside its panel, and the compact/short branches both draw the whole door column
— nothing clipped, nothing overlapping.

![Main menu at 411 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-menu-411.png)
![Main menu at 640x360 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261127a-menu-360.png)
