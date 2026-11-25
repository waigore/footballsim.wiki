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
