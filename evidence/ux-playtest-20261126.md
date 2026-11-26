# UX playtest — 2026-11-26 (Android and desktop)

- Platform: Android 16 (API 36) emulator `sdk_gphone64_arm64`, **2400x1080**
  landscape at **420 dpi** (411x914 dp) — the main pass — and **1280x720 at
  320 dpi** (360x640 dp) for the short-handset layout.
- Build: debug APK `godot --headless --export-debug "Android Debug"` from `main`
  at `af21aac`, installed with `adb install -r`.
- Method: the live game was driven with `adb shell input tap|swipe` and read with
  `adb exec-out screencap`; no headless harnesses.
- Session: main menu → fixture picker → league table → club page (scrolled to the
  end) → single match **watched to full time** (MUN 0–1 MCI, Foden 57') →
  pre-match briefing → settings (music drag 40→80%, `MATCH HUD` off) → quit
  confirm → New League wizard → created a season → hub → drawer → calendar →
  `CONTINUE` → results → scrolled results. The app was backgrounded and resumed
  once at full time and once mid-match; both kept their state and the match clock
  advanced 4 s over a 20 s background.

## Findings

### F1 — On a normal phone the menu doors climb over the wordmark and hide the tagline
- Kind: bug (layout) · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/199
- With a match in progress (six doors) the `START SIM` panel starts at y=209 px,
  the wordmark's baseline ends at y=211 px and the whole
  `PREMIER LEAGUE MATCH SIMULATOR` tagline sits behind the panel: the menu reads
  title → button with no tagline at all. With five doors the tagline is cut in
  half by the same panel.
- At 360x640 dp the short layout drops the tagline and does not overlap, so this
  is the compact-but-not-short band (400–620 dp) — exactly a modern handset held
  in landscape.
- Cause, from the code: `menu_screen.door_rects()` slides `top` up on a compact
  viewport, while `menu_screen.draw()` keeps the wordmark and tagline at their own
  offsets.

![Six doors: the tagline is gone and the wordmark runs into the panel](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-a1-menu-6doors.png)
![Five doors: the tagline is cut in half](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-a1-menu-5doors.png)
![Crop: the panel edge crosses the tagline](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-a1-tagline-zoom.png)
![Same build at 360x640 dp: no overlap, the tagline is simply omitted](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-a1-menu-short-360dp.png)

### F2 — The venue name runs out of the gap and over both club cards
- Kind: bug (layout) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/200
- `OLD TRAFFORD` is centred in the narrow column between the home and away cards
  with no width limit, so it starts over the left card and ends over the right
  card at both phone sizes, cutting through both card borders.

![Venue text crossing both cards](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-b1-picker.png)
![Crop of the centre column](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-b1-venue-zoom.png)
![The same overflow at 360x640 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-b1-picker-short.png)

### F3 — The New League save name cannot be edited on a phone: no keyboard ever opens
- Kind: bug · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/201
- Tapping the `SAVE NAME` field highlights it (gold border) and the field accepts
  hardware keystrokes, but the on-screen keyboard never appears: after the tap
  `dumpsys input_method` reports `mInputShown=false` and
  `mServedView=org.godotengine.godot.GodotGLRenderView` — Godot never attaches its
  edit view, so there is no IME to type into. `adb shell input text "Heroes"`
  appended `HEROES` to `League 1`, so the field is live; only touch typing is
  missing. A touch-only player can keep the default name but cannot rename a save.

![Field focused, no keyboard](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-c1-save-name-tapped.png)
![Hardware key injection reaches the field ("League 1HEROES")](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-c2-save-name-typed.png)

### F4 — With the match HUD off, full time says "TAP RESTART" and there is no RESTART
- Kind: bug (inconsistency) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/202
- Settings → `MATCH HUD` → `OFF` hides the whole control bar. At full time the
  card still reads `TAP RESTART TO PLAY AGAIN`, but `RESTART` is in the hidden
  bar and tapping the card itself does nothing (verified: the clock stays at
  `90:00 +04:38`, `FULL TIME` still on screen). The only way on is the small
  `SHOW HUD` door in the lower left.
- The settings row itself reads `MATCH HUD: ON` above `HIDES THE BARS · SCORE AND
  MATCH CARDS STAY`, which points the opposite way from its own switch.

![Settings: MATCH HUD off](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-d1-match-hud-off.png)
![Full time with the bar hidden: the prompt has no door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-d2-ft-card-bar-hidden.png)
![Same full time with the HUD on](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-d3-full-time-hud-on.png)

### F5 — Touch hints still talk about keys
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/203
- Every league/encyclopedia page footer on the phone reads
  `TAP A ROW TO OPEN · DRAG OR KEYS SCROLL` — `KEYS` on a device with no
  keyboard. The desktop branch of the same hint already switches its verb
  (`CLICK …`), so only the touch string is wrong. The hint also shows on club
  pages whose visible rows are stat rows, not links.

![League table footer on the phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-e1-table-footer.png)
![The same hint at 360x640 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-e1-table-short.png)

### F6 — Two touch targets are far below Android's 48 dp minimum
- Kind: enhancement · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/204
- League table rows are **63 px = 24 dp** tall (row pitch measured between
  dividers), so a finger covers two rows and mis-taps open the wrong club.
- The league hub's only navigation handle — the drawer tab that opens
  Today's Fixtures / Tables / Calendar / Teams of Interest / Stats / System — is a
  **24x40 px = 9x15 dp** sliver flush against the left screen edge, inside the
  gesture inset on real handsets. It has no label, and a tap or swipe elsewhere on
  the left edge does nothing.

![Row pitch: 63 px between dividers](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-e1-table-row-pitch.png)
![Drawer handle with its measured size](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-f1-drawer-handle-zoom.png)
![The drawer it opens](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-f1-hub-drawer.png)

## Clean / not filed

- Non-match type: at both phone sizes every caption stays inside its panel, and
  the phone chrome draws at roughly one design unit per density point, so the
  smallest painted captions (league footers, row hints) measure about 10 dp of
  type — the design's 10-unit floor, not a hairline. The match HUD's own sizing
  was left alone and is not judged here.
- Full-time card, match stats, scoreboard, commentary and the two-team results
  cards read correctly on the phone; the results event icons (goal ring, card
  bar, cyan sub cross) are distinguishable without a legend.
- Club page, calendar grid, results cards, settings, quit confirm, the pre-match
  briefing and the league hub all scroll and fit; music slider drag, drawer,
  `CONTINUE`, `BACK`/`X` and the drawer pages all respond to touch.
- Background/resume pauses the sim (4 s of match clock over a 20 s background).
- Noted but not filed: club-page tab chips name the same club `ARS` when inactive
  and `ARSENAL` when active; the commentary ticker still badges its last line
  `LIVE` under the `FULL TIME` card.

## Second Android run — 6e3555d, 2400x1080 + 1280x720

- Platform: same emulator, **2400x1080 at 420 dpi** (411x914 dp), re-checked at
  **1280x720 at 320 dpi** (360x640 dp).
- Build: debug APK exported from `main` at **`6e3555d`** with `tools/android_playtest.sh`,
  installed with `adb install`.
- Method: the live game driven with `adb shell input tap` and read with
  `adb exec-out screencap`. Text and control sizes were measured from the pixels;
  the NAV plate was mapped by tapping a grid of points and diffing each frame.
- Session: main menu → fixture picker → New League wizard → encyclopedia league
  table → club pages → pre-match briefing → one single match **watched to full
  time** (MUN 0–0 MCI) → full-time card.
- This pass re-walked the surfaces F1–F6 touched, to check the fixes landed, and
  then went after the wizard and the encyclopedia.

### F11 — The match bar's speed door reads "SIMx" while a replay view is simming
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/265
- The speed door is labelled by `"%sx" % speed_label(game)` and `speed_label()`
  returns the word `SIM` whenever the match is fast-forwarding, so the door reads
  **SIMx** — a word with a multiplier stuck on it — while the state line directly
  above it correctly says `HIGHLIGHTS · SIMMING 24x`. The door is the only control
  that names the speed, and it names it illegibly.
- The state line and the door disagree about the same fact on the same frame.

![The control bar: SIMx on the speed door, HIGHLIGHTS · SIMMING 24x above it](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-a1-hud.png)
![Crop: the door's label](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-a1-simx-zoom.png)

### F12 — The picker's SELECT FIXTURE title sits behind the league chips
- Kind: bug (layout) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/266
- On the phone the picker's heading band and its league chips are laid out from
  the same top edge: the heading is painted at `vp.y * 0.195` and the 24-unit
  chips at `vp.y * 0.155`, so the `SELECT FIXTURE` title is only readable in the
  gaps between pills. On the short layout the heading is behind them entirely.

![Picker: the title runs behind the league chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-b1-picker.png)
![Crop: the heading band and the chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-b2-picker-head.png)
![Same screen at 360x640 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-b3-picker-short.png)

### F13 — The league drawer's NAV plate sits on top of the New League form's first league chip
- Kind: bug (layout) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/273
- On the New League wizard the nav plate is painted over the form. Its tap box
  overlaps the left end of the `PREMIER LEAGUE` chip, so a press there opens the
  drawer instead of choosing the league.
- Mapped by probing a grid of points and diffing each frame on a 2400x1080
  landscape screen: x 60–160 at y 480–600 → **drawer**; x 190–250 at y 480–600 →
  **nothing**; x 220–250 at y 420–450 → **chip selects**. The painted square and
  the area that answers a tap are not the same rectangle, both straddle the chip.
- Cause: `league_panel.tab_rect()` centres the door on the viewport at `TAB_INSET`
  and knows nothing about the sheet's rows, so on a form it lands on a control.

![The wizard with the PREMIER LEAGUE chip and the NAV plate's box outlined](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-i1-nav-over-chip.png)
![The New League wizard on the phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-i0-wizard.png)

### F14 — The encyclopedia's table rows are half a fingertip tall, so taps land on the wrong club
- Kind: bug (touch target) · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/274
- Club rows on the encyclopedia's league page measure **63 px = 24 dp** apart at
  420 dpi, so a finger covers two rows. Aiming by eye, presses at the second and
  third rows opened Arsenal and Brighton — the row above each of them.
- This is the same defect #204 fixed for the league surface's own table
  (`TAP_ROW_H := 49.0` for touch), still live in the shared encyclopedia painter:
  its row height depends only on whether the sheet is compact and never asks
  whether the device is a phone.

![Row bands marked at the measured 63 px pitch](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-h1-wiki-rows.png)
![The league page's rows at 2400x1080](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-f1-table.png)
![The same rows at 360x640 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-f3-table-short.png)

### F15 — At full time the state line still says "HIGHLIGHTS · SIMMING 24x"
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/276 — the Android instance was filed as #275 and closed into it (same locus, and #276 also covers the stale `PAUSE`/`SKIP` doors)
- The full-time card reads `FULL TIME / 0 - 0 / TAP RESTART TO PLAY AGAIN`, and
  the line above the control bar still says `HIGHLIGHTS · SIMMING 24x` in the
  simming tone, with the ticker still adding lines.
- The state line's wording is chosen from the paused flag and the match view only,
  so a match stopped because it finished is indistinguishable from one that is
  fast-forwarding. On the desktop, where the same match runs on `LIVE` rather than
  a simming speed, the same line reads `HIGHLIGHTS · LIVE` (F17, desktop run 2).

![Full time: the card and the state line disagree](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-e1-ft.png)
![Crop: the state line under the full-time card](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-and2-e1-ft-state.png)

### Second Android run — clean / not filed

- The main menu's title block and door column no longer collide (#199 holds) at
  either size, and the tagline survives.
- The venue line stays inside the picker's gap (#200 holds); league chips, pills
  and footer all fit.
- The league table on the hub side now scrolls with thumb-sized rows (#204 holds);
  only the encyclopedia's copy of the table is still small.
- The pre-match briefing's pitch, names and footer fit at both sizes; labels sit
  clear of the markers.
- Club page headers fit at 2400x1080: `BHA · THE SEAGULLS`, the club name, the
  stadium line and the `X` all read cleanly with nothing clipped or overlapping —
  the suspected season-range overlap from an earlier pass does not reproduce.
- Pressing the third table row (MCI's band, y=803) opened **Brighton**, the row
  above it — a third confirmation of F14.
- The full-time card, 0–0 score, `RESTART` and the `LEAGUE` door all respond to
  touch.
- Not filed: every cold start raised a `System UI isn't responding` dialog before
  the menu painted. It is a software-GL emulator artifact, not reproducible
  headless, so it is not a product bug — but it is worth one check on a real
  handset.

## Desktop run — macOS arm64, 1600x900 + 2560x1440

- Platform: desktop macOS 27.2 (Apple M5), Godot 4.7.2 `gl_compatibility`; project at `ceae351e`.
- Method: the real game scene was launched and driven with keyboard and pointer events into the
  running window, and frames were read back from the viewport the window paints. This host's screen
  was locked, so OS screen capture and OS input were unavailable; the harness only delivers input and
  reads the frame — no scene state is forced.
- Session: main menu (five and six doors, `RESUME MATCH`) → settings (menu music, `MATCH HUD`,
  all three match views) → quit confirm → New League wizard (typed name, `REAL FIXTURES`) → hub →
  drawer: Today's Fixtures, Tables, Calendar, Teams of Interest (search + add Arsenal), Stats, System
  → club page (scrolled through the squad) → player page → pre-match briefing → **league fixture
  watched to full time** (ARS 3–0 COV; 74' Ødegaard, 77' Havertz, 86' Saka) → hub after full time →
  match report → fixture picker → second single match (ARS v COV).
- Legibility: every non-match surface below was captured at 1600x900 and again at 2560x1440.

### F7 — A real-fixtures season labels one weekend's ten games with five different gameweeks
- Kind: bug · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/206
- With `FIXTURES: REAL FIXTURES` the hub announces `21/AUG/2026 · GW 5 · 0 OF 380 PLAYED`, but the
  save's fixtures put `2026-08-21` in GW 5, `2026-08-22` in GW 4, 4, 36, 18 and 30, and `2026-08-23`
  in GW 2, 32 and 3. Each gameweek does hold ten fixtures, so the table stays consistent — the round
  labels are shuffled against the real dates, and a gameweek's ten games span months.
- The snapshot's dates themselves look like a real calendar (220 Saturday, 90 Sunday fixtures, ten
  games spread Fri–Mon), so the dates are not the problem: the round rebuild is
  (`fixture_calendar.gd` `real_rows()` takes the round from a circle-method decomposition and only
  orders those rounds by mean date).
- Read-only check on the save:
  `select kickoff, group_concat(matchday) from league_fixture group by kickoff` →
  `2026-08-22 | 4,4,36,18,30`.

![Hub: GW 5 on 21/AUG/2026 with one match played](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f7-hub.png)
![Calendar: 1, 6, 3 … fixtures per day, and the days do not share a gameweek](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f7-calendar.png)
![Stats: MATCHDAY 5 with one result](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f7-stats.png)

### F8 — The pre-match table place always ends in TH
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/207
- Arsenal in 2nd reads `4-2-3-1 · 2TH`; 1st and 3rd would read `1TH` and `3TH`. The suffix is
  hard-coded (`scripts/ui/pre_match.gd:210`), so only places ending in 4–9, 0 and the teens are right.

![Formation line: 4-2-3-1 · 2TH](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f8-ordinal.png)
![Away side: 4-2-3-1 · 7TH — correct by coincidence](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f8-ordinal-away.png)

### F9 — The player page explains the data pipeline instead of explaining the player
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/208
- `SEASON · SNAPSHOT` reads `NO REAL-WORLD SEASON LINE IN THE SNAPSHOT · RATINGS ARE THE GAME'S
  DATASET`; `CAREER · BEST EFFORT` reads `NO CAREER TOTALS IN THE SNAPSHOT`; `IN FOOTBALLSIM ·
  SEASON` reads `NO SEASON LINE YET · HE HAS NOT PLAYED IN THIS SAVE`. "Snapshot", "season line" and
  "the game's dataset" are working names, not player copy.

![Player page notes](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f9-player.png)

### F10 — One single match is "FRIENDLY" on the briefing and Premier League in the HUD
- Kind: bug (inconsistency) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/209
- A picker-started match tags itself `FRIENDLY · SINGLE MATCH`, its briefing paragraph says "for
  matchday 1 of the Premier League", and the live HUD says `PREMIER LEAGUE - ATT. 60,704`.

![Pre-match: FRIENDLY tag with a Premier League briefing line](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f10-prematch.png)
![The same match's broadcast line](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-f10-hud.png)

### Desktop legibility pair — 1600x900 and 2560x1440

Main menu:

![Main menu at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-menu-1600.jpg)
![Main menu at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-menu-2560.jpg)

Settings:

![Settings at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-settings-1600.jpg)
![Settings at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-settings-2560.jpg)

League hub:

![League hub at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-hub-1600.jpg)
![League hub at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-hub-2560.jpg)

League table:

![League table at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-table-1600.jpg)
![League table at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-table-2560.jpg)

Calendar:

![Calendar at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-calendar-1600.jpg)
![Calendar at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-calendar-2560.jpg)

Fixture picker:

![Fixture picker at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-picker-1600.jpg)
![Fixture picker at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-picker-2560.jpg)

### Desktop run — clean / not filed

- `BACK` at the season root is inert on purpose and painted dimmed (the BACK strip's mean luminance
  is 20.5 there against 34–35 on sheets that can go back), so it is a disabled door, not a dead one.
- Calendar day cells print a bare `played/total` fraction (`0/1`, `0/6`) with no legend, and the
  weekday headers are single letters (`S M T W T F S`). Not filed separately: read on their own the
  fractions are merely terse, and they only look broken while F7's gameweek labels are shuffled.
- The fixture row's first press arms `WATCH`, the second opens the match; the chip's label carries
  the state, so the two-step reads as deliberate.
- Legibility: the same caption line measures 14.4 px tall at 1600x900 and 23 px at 2560x1440 — 1.6%
  of window height at both sizes — so non-match type scales with the window (`RUB-P1-07`). No caption
  left its panel and nothing overlapped at either size across menu, settings, wizard, hub, table,
  calendar, picker, club page and competition hub. The match overlay's own sizing was not judged.
- Full time: `PRESS SPACE TO RETURN TO THE SEASON` works and lands on the hub with the result in the
  row and the table; the match report's goal minutes and names matched the save exactly.

## Desktop run 2 — macOS arm64, 1600x900 + 2560x1440

- Platform: desktop macOS 27.2, Godot 4.7.2, project at `6e3555d`.
- Method: the real scene (`scenes/main.tscn`) was booted in-engine and driven with genuine
  `InputEvent`s — pointer motion, clicks and key presses — through the game's own input routing;
  every frame was read back from the viewport texture. This host has no Accessibility grant, so OS
  input and OS screen capture were unavailable; the harness only delivers input to the running
  window and reads the frame, and each click is resolved by the game's own `button_at()` hit-test,
  so every door pressed is the door a player would press. No scene state is forced.
- Session: main menu → settings → quit confirm → fixture picker (chips, keys `1`–`5`, both window
  sizes) → pre-match briefing → one match watched at 1x then fast-simmed to full time → in-match
  menu (sixteen key presses) → New League → hub → drawer → Tables → Calendar → Stats → System →
  match report → Load League → a second picker at 2560x1440.
- Numbering continues at F17: F11–F16 are cited by the Android issues #265 and #266 and are not on
  this page.

### F17 — A finished match still calls itself LIVE and keeps its PAUSE and SKIP doors
- Kind: bug (inconsistency) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/275 (filed from this run as #276, closed as a duplicate once the Android issue turned up)
- The right-aligned play-state line is the live one. `state_label()`
  (`scripts/ui/hud_roster_band.gd:148`) branches on `game.paused`, `game.mode` and
  `game.fast_mode`, never on `engine.phase`, so under the whistle card it still prints
  `HIGHLIGHTS  ·  LIVE` in the live green. Read out of the running game at `phase=full_time`:
  `state=HIGHLIGHTS  ·  LIVE`.
- The control bar keeps `PAUSE / SPACE`, `8x / 1-4`, `HIGHLIGHTS / H` and `SKIP / S` over a match
  that has ended: PAUSE stamps `PAUSED` on the finished match, and SKIP has nothing left to skip.
- The pulsing `SIMULATING  ·  NEXT CHANCE` chip is correctly gone at full time (it is gated on
  `game.fast_mode`, which the engine drops), so it is the state line and the doors that go stale.

![FULL TIME with the live state line and the live control bar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f17-fulltime.png)
![Zoom: HIGHLIGHTS · LIVE under the whistle card, PAUSE and SKIP still offered](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f17-status-zoom.png)
![Zoom: the bar still sells PAUSE / 8x / HIGHLIGHTS / SKIP at 95' FULL TIME](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f17-controls-zoom.png)

### F18 — The in-match MENU's highlighted key walks out of the match, and no key walks back in
- Kind: bug (inconsistency) · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/277
- Opened mid-match, the menu lists `RESUME MATCH` second with no key hint, while `START SIM` is the
  gold primary and carries `ENTER` (`scripts/ui/menu_screen.gd:194-196`, `door_ids()` at line 86).
- Pressing `ENTER` there opens the fixture picker — verified on the running game, `select=true`
  immediately after the press — so the one advertised key leaves the match that is paused behind
  the menu.
- `ESC` offers only the quit confirm. Sixteen keys were tried at that menu (`escape r p enter space
  m tab backspace 0 u c h l t n s`): `n`, `s` and `l` open other sheets, and no key resumes. A
  keyboard-only player who presses `M` cannot get back to their match.

![The in-match menu: RESUME MATCH has no key, START SIM is the ENTER door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f18-menu-inmatch.png)

### F19 — The desktop league chrome tells a mouse user to TAP
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/278
- The league table's footer sentence is `TAP A COLUMN TO SORT · COLOURED BAND = PLACE`, painted
  unconditionally (`scripts/ui/league_table_chrome.gd:26`, drawn at line 70) at both window sizes.
- The hub caption adds `· TAP A GAME TO SWITCH AUTO / WATCH` whenever the season is far enough along
  to suggest (`scripts/ui/league_sheet.gd:124`).
- Two screens away the same desktop build says the opposite — the fixture picker's footer reads
  `CLICK THE ARROWS OR USE ← →`. This is the mirror of #203, where the phone was told about keys.

![League table footer on desktop: TAP A COLUMN TO SORT](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f19-table-footer.png)

### F20 — The picker footer advertises "1/2/3 LEAGUE" over five chips and five working keys
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/279
- The footer line reads `ENTER KICK OFF · TAB RANDOM · 1/2/3 LEAGUE · ESC MENU`
  (`scripts/ui/league_chrome.gd:119`), while `_draw_league_chips()` lays out five chips: `ALL`,
  `PREMIER LEAGUE`, `LA LIGA`, `BUNDESLIGA`, `2. BUNDESLIGA`.
- `team_select.gd:176-178` maps `KEY_1`–`KEY_9` onto that row: `1` is ALL, `2`–`5` are the four
  leagues and `6`–`9` clamp onto the last. Pressing `4` moves the gold chip to `BUNDESLIGA` and `5`
  to `2. BUNDESLIGA` — neither is advertised, and `1` is advertised as a league when it is ALL.
- The clubs line below the hint does read the whole pool: `76 PREMIER LEAGUE + LA LIGA + BUNDESLIGA
  + 2. BUNDESLIGA CLUBS`.

![Picker footer: 1/2/3 LEAGUE beside a five-chip row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f20-picker-footer.png)
![The five chips the legend is describing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f20-picker-chips.png)

### F21 — The Load League row prints the save's raw status token
- Kind: bug (copy) · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/280
- The save row reads `22/AUG/2026 · in_progress · PREMIER LEAGUE`.
  `scripts/ui/league_start_sheet.gd:183` interpolates `str(save["status"])` straight into player
  copy, and `scripts/data/league_save.gd:67` stores `in_progress`, so every unfinished save shows
  snake_case in a list a player reads.

![Load League: in_progress between the date and the league badge](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f21-load-row.png)

### F22 — The stats month stepper's forward chevron belongs to nothing
- Kind: bug (layout) · Severity: polish
- Issue: https://github.com/waigore/footballsim/issues/281
- The filter row places `<` at x=24, the month label in a 130-wide left-aligned box at x=64, `>` at
  x=200, then `GOALS` at x=250 and `ASSISTS` at x=328 (`scripts/ui/league_extra.gd:111-123`).
- `ALL MONTHS` is about 70 px wide, so the `>` floats some 65 px past the text and 50 px from GOALS
  and reads as that chip's arrow. The label is a bare caption while both chevrons are panels, so the
  three do not read as one control.

![Stats filters: the right chevron sits nearer GOALS than ALL MONTHS](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126b-f22-stats-filters.png)

### Desktop run 2 — clean / not filed

- Legibility: the same caption measures 14 px at 1600x900 and 24 px at 2560x1440 — 1.6 percent of
  window height at both — so non-match type scales with the window (`RUB-P1-07`). Menu, settings,
  quit confirm, picker, briefing, hub, table, calendar, stats, system dialog, report and Load League
  all rendered without a clipped caption at either size.
- Data: the picker's `76 CLUBS` matches the seed (`BL 18, BL2 18, LL 20, PL 20`) and the runtime
  cache.
- The fixture row's WATCH two-step, the drawer, the report and the System dialog all behaved; the
  hub's `CONTINUE OPENS THE NEXT WATCH` caption switched correctly once a watch was armed.
- The fixture picker's `SELECT FIXTURE` heading is clipped on desktop as well. That is #266's
  defect, so it is reported there as a comment (with the wide-branch arithmetic) rather than as a
  finding here.
