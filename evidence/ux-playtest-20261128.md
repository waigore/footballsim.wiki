# UX playtest — 2026-11-28 (desktop, 1600x900 + 3024x1648)

- Platform: macOS 27.2 arm64, Godot 4.7.2, desktop build from `4e2c69b`
  (`feat(wiki): the club page opens its manager… (#373)`) on `main`.
- Method: the real `res://scenes/main.tscn` was booted in-engine and driven with
  genuine `InputEventKey` / `InputEventMouseButton` objects through `main._input`,
  so every press went through the game's own hit tables and router. Frames were
  read from the live viewport (`RenderingServer.force_draw` → `ViewportTexture`).
  The host session was screen-locked, so no OS-level screenshot or synthetic
  input was possible; nothing was forced by setting scene state. Every run used
  its own save/cache/prefs paths so the parallel agent worktrees sharing one
  `user://` could not cross-talk.
- Session: main menu (hover on `NEW LEAGUE`) → `SETTINGS` (volume track, match
  view chip) → `QUIT` confirm (Esc, cancel) → `START SIM` fixture picker (hover,
  Esc) → `NEW LEAGUE` wizard (typed save name, generated fixtures, `CREATE
  SEASON`) → league hub → drawer → `TABLES` → club page → competition page →
  `CALENDAR` → hub → **one league fixture watched to full time** (`8x`,
  `HIGHLIGHTS`, `SKIP`) → held `FULL TIME` card → results list → `MATCH REPORT`
  → hub after the whistle. The same surfaces were then re-shot at **3024x1648**
  (hub, table, club page, competition page, calendar, teams of interest, stats,
  system → `MAIN MENU`, menu, settings, quit confirm, fixture picker).
- A later `LOAD LEAGUE` pass re-opened a fixture from this session through the
  calendar to re-check finding F1 (screenshots below).

![Main menu at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-menu-1600.png)
![The same menu at 3024x1648 — chrome and type grow with the window](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-menu-3024.png)

## Clean passes worth recording

- **Type scales with the window.** `ChromeDensity` stays at 1.25 at both sizes
  (1600x900 is 800x450 density points, 3024x1648 is 1512x824), and the canvas is
  then upscaled 1.83x at 3024 (viewport 1651x900 inside a 3024x1648 window).
  Menu, settings, quit confirm, fixture picker, hub, table, calendar,
  encyclopedia and the full-time card were compared side by side: nothing is
  painted at a fixed pixel size on the large sheet and nothing clips or overlaps
  at either size (`RUB-P1-07`).
- Picker at 3024: all nine competition chips and the three footer lines still
  fit on one row / three centred lines.
- Wizard at 1600x900: all nine league chips, both fixture modes, both advance
  modes and `CREATE SEASON` are visible without scrolling (the Android twin of
  this is #372).
- Drawer: `LEAGUE NAVIGATION`, six entries and the `LONG-PRESS A TEAM NAME TO
  MARK IT` hint are fully visible at both sizes.
- Hub → watched row → `CONTINUE` opens the pre-match briefing (#100 holds).
- Hover states repaint: the menu door under the pointer picks up its gold
  outline, the picker arrows and `AUTO`/`WATCH` chips do too.
- Hub `BACK` at the stack root does nothing and `ESC` does nothing. That is the
  behaviour #169 asked for (BACK disabled at the root, leave via System →
  `MAIN MENU`), so it is recorded here rather than filed — though the door is
  still painted as a live control.
- Match to full time: `FULL TIME` card (score, scorers, stats, `PRESS SPACE TO
  RETURN TO THE SEASON`), league results list, match report and the held-card
  dismissal all render correctly at both sizes. The result was recorded
  (`1 OF 380 PLAYED`).

![League hub at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-hub-1600.png)
![League hub at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-hub-3024.png)
![Drawer](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-drawer-1600.png)
![Table at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-table-1600.png)
![Table at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-table-3024.png)
![Calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-1600.png)
![Calendar at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-3024.png)
![Teams of interest at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-interest-3024.png)
![Stats at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-stats-3024.png)
![System at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-system-3024.png)
![Settings at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-settings-1600.png)
![Quit confirm at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-confirm-1600.png)
![Fixture picker at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-picker-1600.png)
![Fixture picker at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-picker-3024.png)
![New League wizard](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-wizard-1600.png)
![Club page in the encyclopedia](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-encyclopedia-club-1600.png)
![Competition page at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-encyclopedia-league-3024.png)
![Pre-match briefing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-prematch-1600.png)
![Match HUD while watching](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-match-hud-1600.png)
![Full-time card](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-full-time-1600.png)
![League results after the whistle](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-results-1600.png)
![Match report](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-report-1600.png)

## Findings

### F1 — One goal can vanish between the full-time card and the match record

- Kind: bug (the same match reads two different scorelines and a scorer list
  that adds up to neither) · Severity: major
- Issue: https://github.com/waigore/footballsim/issues/380
- The watched fixture stored **Aston Villa 3 – 3 Liverpool**. At the whistle the
  live `FULL TIME` card listed six scorers, including an early **38' Watkins**
  goal for Aston Villa (that card was not retained as a still; the surviving
  evidence is the stored record and the two sheets below).
- After the whistle:
  - the fixture's stored result is **3 – 3**, but the `match_event` table holds
    only **five** goal rows (Torres 55' own goal, McGinn 56', Guessand 74',
    Isak 83', Isak 90') — the 38' Aston Villa goal never reaches the record;
  - the **calendar's result card** for the same fixture, built from those
    events, reads **Aston Villa 2 – 3 Liverpool**;
  - the **match report** reads **Aston Villa 3 – 3 Liverpool** and lists the
    same five goal lines, and its own running captions already say
    `LIV 1-1 AVL` at 55' with no first goal listed above it.
- So one screen states 3–3, another states 2–3, and neither scorer list totals
  its own scoreline. Re-verified after `LOAD LEAGUE` → calendar → day → report
  for the same fixture.
- Likely locus: the live `engine.events` ring in
  `scripts/sim/match_engine_presentation.gd` (appends and `pop_front()`s past
  600 entries) and the `engine_events` filter in
  `scripts/sim/league_highlights.gd` (skips any event whose `player_id` is not
  in `engine.by_id`) — either can drop an early goal before `match_event` is
  written; the card then recounts goals from the surviving events while the
  fixture keeps its real score.
- Wiki alignment: rules are silent on report completeness; P2 asks that
  presentation not contradict the sim, which this does.

![Calendar result card: Aston Villa 2 – 3 Liverpool, five goal lines](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-f1-day-card.png)
![Match report for the same fixture: Aston Villa 3 – 3 Liverpool with the same five lines](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-f1-report.png)
![The same report at 3024x1648](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-f1-report-3024.png)

### F2 — `SKIP` moves the match on by about two seconds a press

- Kind: bug (a control that does not do what its label promises) · Severity:
  major
- Issue: https://github.com/waigore/footballsim/issues/381
- The HUD bar offers `SKIP · S` while a match is running. In three runs at `8x`
  highlights, five presses moved the match clock by **11.5 s, 11.7 s and
  12.4 s** — roughly 2.3–2.5 s of match time per press, so skipping a half
  would take about 1,200 presses.
- Likely locus: `scripts/view/match_playback.gd` — `skip()` asks
  `advance_ticks(60 * 10)` (ten match minutes) but `advance_ticks` breaks out
  of the loop as soon as it has spent 9 ms and has run at least three ticks,
  which is ~2 s of match time.
- Wiki alignment: rules silent; P5 (`REQ-P5-06`) asks for no hidden outcomes and
  no hitches, and the control reads as an escape hatch it is not.

![The match bar: `SKIP · S` next to PAUSE / SIM / HIGHLIGHTS](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-hud-controls.png)

### F3 — Calendar day counters `0/10` / `10/10` have no legend

- Kind: enhancement · Severity: polish
- Issue: https://github.com/waigore/footballsim/issues/382
- Every fixture day in the month grid carries a small counter (`0/10` before
  the day is played, `10/10` after). Nothing on the sheet says what it counts —
  the hub's own wording is `0 OF 380 PLAYED`, while the calendar prints a bare
  `0/10`, so a player has to infer "fixtures played that day".
- Proposal: add the word once — a footer caption such as `10 FIXTURES · PLAYED /
  TOTAL`, a short legend beside the month, or a hover title on the counter.

![August 2026 with 0/10 and 10/10 day counters](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-1600.png)

## Smaller observations (not filed)

- The wizard's save-name field starts filled with `My League Sim`; clicking it
  and typing appends instead of replacing, so the save ends up
  `My League SimWINTER LEAGUE`. The table header then prints it hard-truncated
  without an ellipsis (`My League SimWINTER LEAG · 15/AUG/2026`).
- Pre-season, the table's ordering is neither alphabetical nor by anything a
  player can see; it resolves once a matchday is played.
- The hub keeps its `BACK` door painted like a live control at the stack root
  even though #169 makes it intentionally inert.

## Issues filed

- #380 — F1, a watched match can lose a goal between the full-time card and the record
- #381 — F2, `SKIP` moves the match on by about two seconds a press
- #382 — F3, calendar day counters need a legend