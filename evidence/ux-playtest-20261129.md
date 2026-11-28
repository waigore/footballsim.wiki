# UX playtest — 2026-11-29 (Android 411x914 dp + 640x360 dp · desktop 1600x900 + 3024x1648)

- Platform: Android 16 (API 36) emulator `sdk_gphone64_arm64`, **2400x1080 at
  420 dpi** (411x914 dp, landscape). Second pass after
  `wm size 1280x720; wm density 320` (**640x360 dp**).
- Build: debug APK exported from `45abda7` (`main`) by
  `tools/android_playtest.sh`, installed with `adb install -r --no-incremental`
  (streamed install answered `Success`); package `com.waigore.footballsim.debug`,
  app data cleared first (`pm clear`).
- Method: the real APK on the device, driven with `adb shell input tap` /
  `swipe` / `keyevent 4`; frames read with `adb exec-out screencap -p`. Every
  size below was measured off the frame with PIL (a 420 dpi frame is 2.625 px
  per dp, a 320 dpi frame is 2.0), never estimated by eye.
- Session: main menu → `START SIM` → fixture picker (`ALL` filter, MUN v MCI,
  both winner pills) → `◈ LEAGUE` encyclopedia league table (dragged to scroll)
  → Manchester City club page (scrolled to the position chart) → back →
  pre-match briefing → **one friendly to full time** (MUN 3 - 3 MCI, held
  `FULL TIME` card) → `MENU` → `SETTINGS` → `QUIT` confirm, dismissed with the
  phone's Back key → `NEW LEAGUE` wizard → `CREATE SEASON` → league hub
  (`Today's Fixtures`) → `NAV` drawer → `Europe` (entry lists and draw
  ceremony) → second size pass on the menu, picker, encyclopedia and hub.

## Clean passes worth recording

- **Settings, 411 dp**: `BACK`, the two 44 dp volume steps, the `MATCH HUD`
  switch and the three `MATCH VIEW` segments all draw at 44 dp or more, nothing
  clipped or overlapped, subtitle inside its row.
- **Quit confirm, 411 dp**: `QUIT FOOTBALL SIM? / The game will close. / TAP
  CANCEL TO STAY` renders whole; the phone's Back key dismisses it instead of
  closing the game (#368 holds).
- **League hub, 411 dp and 640x360 dp**: header (`BACK`, `NAV`, title,
  `7/JUL/2026 · 0 OF 380 PLAYED`, `CONTINUE`), section groups, `AUTO` chips and
  the partially visible next row all fit; the top-right `CONTINUE` survives the
  narrow size. Fixture row pitch measured **141 px = 54 dp** (#369 holds).
- **Encyclopedia table rows, 411 dp**: row pitch **129 px = 49 dp** (#274
  holds); the body drags and the scrollbar tracks.
- **Pre-match briefing, 411 dp**: both team sheets, `OUT · 0 / NO ABSENCES`,
  manager quotes and `KICK OFF IN 5 s · SKIP HOLDS THE BRIEFING` are complete;
  `BACK`, top-right `KICK OFF` and bottom `SKIP` are all ≥44 dp.
- **Match HUD, 411 dp**: nine doors in one row, every caption complete, the
  speed door cycling (`SIM` → `2x`), the stats card and possession bar inside
  their panels. At full time `PAUSE`, `SIM` and `SKIP` paint dead and `PLAY
  AGAIN` takes the gold underline (#276 holds).
- **New League, 411 dp**: `CREATE SEASON` now rides a fixed bottom bar and a
  `MORE BELOW` cue marks the rest (#372 holds); every league chip selects.
- **Europe, 411 dp**: the draw ceremony is one drag below the entry cards and
  `RUN THE DRAW · UCL · Q1` becomes fully visible; `2 MORE DRAWS WAITING`
  follows it.

![Main menu at 411 dp](images/ux-20261129-android-menu-411.png)
![League hub at 411 dp](images/ux-20261129-android-hub-411.png)
![The same hub at 640x360 dp](images/ux-20261129-android-hub-640.png)
![Match HUD at 411 dp](images/ux-20261129-android-match-411.png)

## Findings

### F1 — The encyclopedia competition strip shrinks to one letter, so twenty competitions cannot be told apart
- Issue: https://github.com/waigore/footballsim/issues/556
- Kind: bug (layout / copy) · Severity: major
- The league page's competition strip packs every competition into one row of
  equal cells. At **411 dp** the twenty cells are 111 px (42 dp) wide and
  `WikiChrome.fit` cuts each label to its first two characters plus `…`:
  `2.BL · BL · C… · LA… · LA… · L1 · L2 · NL · PL · SE… · SE… · FA… · CA… ·
  C… · C… · S… · DF… · DF… · C… · S…`.
  Four chips read `C…` (Championship, Champions League, Conference League,
  Coppa?), two read `LA…`, two `SE…`, two `DF…`, two `S…` — the strip no longer
  names the competition it opens.
- At **640x360 dp** the same twenty cells are 78 px (39 dp) wide and every
  label collapses to a single letter: `2… · B… · C… · L… · L… · L… · L… · N… ·
  P… · S… · S… · F… · C… · C… · C… · S… · D… · D… · C… · S…`. The selected
  `PL` chip is only findable by its gold accent bar.
- The same cells are **26 units tall** (`WikiPageStrip.H = 26.0`): measured
  68 px at 411 dp = 26 dp and 62 px at 640x360 dp = 31 dp, both under the 44 dp
  the app holds itself to elsewhere (#369 raised the picker chips to 44).
- Locus: `scripts/ui/wiki_page_strip.gd:62` (`layout` falls back to
  `_equal_row` when the short labels still overflow) and `:79`
  (`label_for` → `WikiChrome.fit`); `H = 26.0` at line 6. Nothing widens the
  strip into two rows or scrolls it horizontally once the competition count
  outgrows one row.

![The strip at 411 dp: two letters and an ellipsis](images/ux-20261129-android-strip-411.png)
![The same strip at 640x360 dp: one letter and an ellipsis](images/ux-20261129-android-strip-640.png)
![The league page the strip belongs to, 411 dp](images/ux-20261129-android-table-411.png)

### F2 — The fixture picker's club-count caption is cut mid-word, so it never reaches "CLUBS"
- Issue: https://github.com/waigore/footballsim/issues/557
- Kind: bug (copy / layout) · Severity: minor
- The picker's gold caption is `TeamSelect.clubs_line(ids.size(), " + ".join(names))`,
  i.e. `"<count> <competitions> CLUBS"`. On a phone neither half survives:
  - **411 dp**: `234 PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO +
    NATIONAL LEAGUE + LA LIGA + BUNDESLIGA + 2. BUNDESLIGA + SERIE A + SERIE B
    + LA LIGA 2 CL…` — the sentence stops inside the word `CLUBS`.
  - **640x360 dp**: `234 PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE
    TWO + NATIONAL LEAG…`.
- The leading `234` is the club count, but with `CLUBS` cut off it reads as part
  of the competition name (`234 PREMIER LEAGUE …`), so the line says nothing.
- Locus: `scripts/ui/team_select.gd:221` (`clubs_line`) fed by
  `scripts/ui/league_chrome.gd:241`, painted through the header caption fit.

![411 dp: the caption stops inside "CLUBS"](images/ux-20261129-android-picker-411.png)
![640x360 dp: it stops at "NATIONAL LEAG…"](images/ux-20261129-android-picker-640.png)

### F3 — The full-time card names four of six scorers and its "+2" does not say which club scored
- Issue: https://github.com/waigore/footballsim/issues/558
- Kind: enhancement · Severity: minor
- The friendly finished **MUN 3 - 3 MCI** with six goals. The compact card lists
  four of them across two lines and appends a bare `+2`:
  `MUN 2' AMAD · MUN 32' B. ŠEŠKO` / `MCI 51' E. HAALAND · MUN 63' M. CUNHA +2`.
- Because the compact branch joins both clubs into one list
  (`hud_banners_band.gd:122-133`, `_entry(…, true)`), the reader cannot tell
  whether the missing two goals were United's or City's without doing the
  arithmetic against the 3 - 3 score. The desktop branch prints home and away
  scorers in separate columns with their own `+N`.
- Proposal: carry the club on the overflow marker (`+2 MCI`) or drop the marker
  and let the score line speak; #125 already established that a scorer line
  should name its club.

![The held full-time card at 411 dp](images/ux-20261129-android-ft-411.png)

### F4 — The league table's column headings scroll away from its rows
- Issue: https://github.com/waigore/footballsim/issues/559
- Kind: enhancement · Severity: minor
- The `# CLUB P W D L GF GA PTS` header is the body's first row, so the first
  drag removes it: after one swipe at 411 dp the page shows positions 3-8 as
  nine unlabelled numbers per row (`3 Manchester City 11 7 1 3 22 14 22`) while
  `LEAGUE TABLE` and the header are gone.
- A phone shows six rows at a time, so most of a table read is browsed without
  headings; the desktop sheet holds twenty rows and hides the same problem.
- Locus: `scripts/ui/wiki_body.gd:138-146` appends the `thead` row into the
  scrolling row list rather than painting it above the body.

---

## Desktop run — macOS, 1600x900 + 3024x1648

- Platform: macOS 27.2 arm64, Godot 4.7.2, desktop build from `cf3d0b1`
  (`docs(deferred): clear Spanish pair and season-two UEFA entrants (#542)`) on `main`.
- Method: the real `res://scenes/main.tscn` booted in-engine and driven with genuine
  `InputEventKey` / `InputEventMouseButton` objects through `main._input`, so every
  press went through the game's own hit tables and router; frames were read from the
  live viewport. The host session was screen-locked, so no OS screenshot or synthetic
  input was possible, and no scene state was written directly to move the session on.
  Each run used its own Godot user dir.
- Session: main menu (hover `NEW LEAGUE`) → `SETTINGS` → `QUIT` confirm (Esc, cancel)
  → `START SIM` picker → `NEW LEAGUE` wizard (defaults: Premier League + England cups
  + UEFA, generated calendar) → `CREATE SEASON` → hub → drawer → `TABLES` (settled)
  → club page → hub → `CALENDAR` → hub → arm a `CHAMPIONS LEAGUE · Q1` row (`WATCH`)
  → `CONTINUE` briefing → kick off → **one UEFA tie watched to full time** (`8x`,
  highlights; pause, hover, names probed) → held `FULL TIME` card → hub with the
  result. The same non-match surfaces were then re-shot at 3024x1648.

### Desktop legibility pass (`RUB-P1-07`)

- 1600x900 runs on a 1600x900 canvas with the chrome scale at 1.25 (design space
  1280x720); 3024x1648 keeps the scale at 1.25 on a 1651x900 canvas (design space
  1320.8x720) and upscales it 1.83x to the window, so every caption lands ~1.8x
  larger in pixels.
- Menu, settings, quit confirm, wizard, picker, hub, drawer, table, calendar, club
  page and the pre-match briefing were compared side by side: captions, hints and
  secondary copy stay inside their panels at both sizes and nothing is painted at a
  fixed pixel size. The match overlay's own sizing is not judged.

### Desktop clean passes worth recording

- Drawer closes on navigation: after `TABLES` the panel slides out and the table's
  `#`/`CLUB` columns are fully visible with no overlap.
- Table, calendar and club page are clean at both sizes: rank + place bands + full
  club names; the calendar carries the `FIXTURES PLAYED / TOTAL` legend (#382's fix
  is in); AFC Bournemouth's page renders season, finances and the currency toggle
  without clipping.
- The pre-match `CONTINUE IN 10 s` countdown really does kick the watch off when
  left alone.
- Watch → whistle → record: Drita 0–0 KuPS (UCL Q1, 1st leg) played to
  `90:00 +04:06` in highlights at 8x; the held `FULL TIME` card lists the scoreline
  and its return prompt; dismissing it returns to the hub where the same row reads
  `FT · Drita · KuPS · 0–0` with both yellow cards. `CHANGE TEAMS` is painted
  disabled for the league watch (#418 holds).

![Desktop main menu, 1600x900](images/ux-20261129-menu-1600.png)
![Desktop league hub, 1600x900](images/ux-20261129-hub-1600.png)
![The same hub at 3024x1648 — type and chrome grow with the window](images/ux-20261129-hub-3024.png)
![Match HUD while watching](images/ux-20261129-match-hud-1600.png)
![Held full-time card](images/ux-20261129-full-time-1600.png)
![Hub after the whistle: the watched tie is FT](images/ux-20261129-hub-after-ft-1600.png)
![League table, settled](images/ux-20261129-table-1600.png)
![Calendar with the played/total legend](images/ux-20261129-calendar-1600.png)
![Club page in the encyclopedia](images/ux-20261129-club-1600.png)
![Pre-match briefing](images/ux-20261129-prematch-1600.png)

### Desktop findings

#### D1 — The picker's `ALL` footer runs the club count into the league list

- Kind: bug (copy/format) · Severity: minor
- Issue: duplicate of #557 (same `clubs_line` caption, same locus
  `scripts/ui/team_select.gd:221` fed by `scripts/ui/league_chrome.gd:241`); desktop
  evidence added to that issue. The first report on this run's page listed it as F1;
  the issue raised for it (#560) was closed in #557's favour.
- At 1600x900 and 3024x1648 the whole sentence fits and reads
  `234 PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO + NATIONAL LEAGUE + LA LIGA + BUNDESLIGA + 2. BUNDESLIGA + SERIE A + SERIE B + LA LIGA 2 CLUBS`:
  the count is glued to the first competition and `CLUBS` trails the list.

![Picker at 1600x900](images/ux-20261129-picker-1600.png)
![The ALL footer line](images/ux-20261129-f1-picker-foot.png)
![The same picker at 3024x1648](images/ux-20261129-picker-3024.png)

#### D2 — A Q1 first leg is captioned `MATCHDAY 1`; the HUD then drops the round

- Kind: inconsistency · Severity: minor
- Issue: https://github.com/waigore/footballsim/issues/561
- The same Drita v KuPS tie is labelled three ways:
  - hub header `UEFA NIGHT · CHAMPIONS LEAGUE · Q1`, row sub-label `1st Leg`;
  - briefing `CHAMPIONS LEAGUE · MATCHDAY 1 · 7/JUL/2026 · 12:30`;
  - match HUD `CHAMPIONS LEAGUE · ATT. 17,000` (no round at all).
- A first qualifying round tie is a two-legged tie, not a matchday.
- Locus: `MatchBilling.caption()` always emits `"%s · MATCHDAY %d"` for non-friendly
  fixtures, defaulting the matchday to 1 when the fixture has none.

![Hub label for the same tie](images/ux-20261129-f2-hub-head.png)
![Briefing header](images/ux-20261129-f2-brief-head.png)
![HUD competition line](images/ux-20261129-f2-hud-head.png)

#### D3 — `0 OF 380 PLAYED` does not move when a cup tie is played

- Kind: enhancement · Severity: polish
- Issue: https://github.com/waigore/footballsim/issues/562
- After the watched UEFA tie is recorded (`FT · Drita · KuPS · 0–0` on the same
  sheet) the hub header still reads `7/JUL/2026 · 0 OF 380 PLAYED`. The 380 is the
  Premier League's fixture count; the cup and UEFA fixtures listed beside it are not
  in the number, and nothing says so.

![Header counter beside the played row](images/ux-20261129-f3-head.png)
![The played row](images/ux-20261129-f3-row.png)

### Desktop smaller observations (not filed)

- The hub repeats an identical competition header after each kickoff slot (12:30
  Champions League Q1 → 12:30 Conference Q1 → 15:00 Champions League Q1) with no time
  marker on the header, so the list looks duplicated.
- The HUD's `ATT.` prints the home club's stadium capacity (Drita 17,000 is the
  seed's capacity), so every match is a full house — likely placeholder data.
- The hub's `BACK` is painted as a live door at the stack root even though #169 makes
  it intentionally inert.
- A league watch keeps a disabled `CHANGE TEAMS` door; disabled, so recorded rather
  than filed (#418's fix).
