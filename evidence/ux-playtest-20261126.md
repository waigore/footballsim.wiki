# UX playtest — 2026-11-26 (Android)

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
