# UX playtest — 2026-12-06 (macOS + Linux, 1600x900 + 2560x1440)

- Platform: desktop macOS 27.2.1 (Apple M5), Godot 4.7.2.stable.official — plus a second pass the same day on desktop Linux (X11 on Xvfb `:120`, llvmpipe), Godot 4.7.2.stable.official.ed1daf0bf
- Build / commit: `5e5fd12a` worktree (`refactor(ui): the HUD layout hands its break card and its stats geometry to their own modules (#1266)`), main @ 2026-12-06
- How: the real game scene (`scenes/main.tscn`) run at 1600x900 and 2560x1440; keyboard and mouse events injected into the live window through the game's own input path (`Input.parse_input_event`), frames read from the viewport texture. The host's screen was locked, so OS-level capture and synthetic clicks were not available; every judgement below is from the game's own rendered frames.
- Session: main menu → SETTINGS → quit confirm → NEW LEAGUE (England `PREMIER LEAGUE · 1 LEAGUE` + CUPS, every other nation `NOT IN THIS SAVE`, CONMEBOL shown off and disabled) → England floor picker → CREATE SEASON → hub `7/JUL/2026 · 0 OF 519 PLAYED` → drawer → TABLES → CALENDAR (July 2026) → STATS → hub → `WATCH` on Kauno Žalgiris v Levski Sofia (Champions League Q1, 1st leg) → pre-match briefing → KICK OFF → PAUSE/RESUME, hover a player, `FOLLOW` camera → `SKIP` to the whistle → **Kauno Žalgiris 0–2 Levski Sofia at 90:00 +03:09** → full-time card (stuck, F1) → the same league pass at 2560x1440
- Sizes: every non-match surface read at 1600x900 and 2560x1440. The project uses `window/stretch/mode="canvas_items"` with `aspect="expand"`, so the design space stays 1600x900 and the chrome scales 1.0x / 1.6x with the window; type grew with the window on every surface checked.

## Findings

### F1 — The full-time card never clears, so a watched match traps the session

- Issue: https://github.com/waigore/footballsim/issues/1274
- Kind: bug (blocker)
- Surface: the full-time card after a watched league fixture, 1600x900.
- What happens: the card reads `FULL TIME · 0 - 2 · KA - LS · 17' M. PETROV · 66' C. PAPP · PRESS SPACE TO RETURN TO THE SEASON`, and none of `SPACE`, `ENTER`, `ESC`, a left click on the card, or a left click on the fixture row behind it clears it. Instrumenting the running game: `LeagueResult.holding` is `true` before and after every one of those five inputs, with `menus.active() = true`, `prematch/wiki/select` closed and the HUD visible, so the handler is asked to dismiss and the hold comes back. Three watched matches (2-1, 1-0, 0-0) all ended the same way; the shot below is the frame taken after all five inputs and is pixel-identical to the one taken at the whistle.
- Why it matters: the season hub cannot be reached after watching a match, so the league loop dead-ends on its most important screen. The same card could be dismissed on `5fc6bf16` (see [ux-playtest-20261205](ux-playtest-20261205)), so this reads as a regression from the last day's HUD work.
- Screenshots:
  ![Full-time card at 1600x900](images/ux-20261206-f1-fulltime-1600.png)
  ![The same frame after SPACE, ENTER, ESC and two clicks](images/ux-20261206-f1-still-held-1600.png)

### F2 — The drawer marks TABLES and CALENDAR but nothing on Today's Fixtures

- Issue: https://github.com/waigore/footballsim/issues/1275
- Kind: bug (inconsistency)
- Surface: the league drawer, opened from `TODAY'S FIXTURES` and from `TABLES`, 1600x900.
- What happens: with `TODAY'S FIXTURES` open, every drawer row is flat grey — no gold plate, no gold icon, no left accent bar on the current page. Open `TABLES` and reopen the drawer: `TABLES` gets the full active treatment. `scripts/ui/league_view.gd:7` maps `MODE_HUB` (and `MODE_REPORT`) to the pose name `fixtures`, while the drawer rows in `scripts/ui/league_panel.gd:6` carry the pose `hub`, so the comparison never matches.
- Why it matters: the drawer is the only league-wide navigation; the two pages you live on (fixtures and a match report) are the two it will not mark.
- Screenshots:
  ![Drawer on Today's Fixtures — no active row](images/ux-20261206-f2-drawer-fixtures.png)
  ![The same drawer on Tables — TABLES is marked](images/ux-20261206-f2-drawer-tables.png)

### F3 — `CUPS NEED A LEAGUE` is unreadable at 1600x900

- Issue: https://github.com/waigore/footballsim/issues/1276
- Kind: bug (legibility, `RUB-P1-07`)
- Surface: NEW LEAGUE, the `CUPS` cell of every nation that is not in the save, at 1600x900 and 2560x1440.
- What happens: the reason line is painted at `REASON_SIZE = 8` (`ui/components/tick_button.gd:10`) inside a 40-unit row. At 1600x900 the ink is about 6 px tall and the string reads as `CUPS NEED A LIFE`; the same cell is crisp at 2560x1440. The row's own `CUPS` label (10 units) is legible, so it is the second line that fails.
- Why it matters: it is the only explanation for why the cups tick is disabled, and it is the kind of 8 px caption `REQ-P1-07` exists to keep off non-match chrome.
- Screenshots:
  ![The cups cell at 1600x900 — the reason is a grey blur](images/ux-20261206-f3-cups-1600.png)
  ![The same cell at 2560x1440 — legible](images/ux-20261206-f3-cups-2560.png)

### F4 — The quit confirmation ignores ENTER and never shows which button is focused

- Issue: https://github.com/waigore/footballsim/issues/1278
- Kind: bug (dead keyboard affordance)
- Surface: `QUIT FOOTBALL SIM?`, main menu, 1600x900 and 2560x1440 (Linux pass).
- What happens: the card shows `QUIT FOOTBALL SIM?`, `The game will close.`, a red `QUIT`, `CANCEL`, and one hint: `ESC`. `ENTER` does nothing at all — the card stays, no button reacts — while a left click on the red `QUIT` exits immediately. Neither button draws a focus ring, so the red one reads as the default that `ENTER` should hit. `scripts/ui/app_shell_input.gd:85-100` routes `KEY_ESCAPE` for `SCREEN_CONFIRM` and then falls through to the menu/settings branches, so no `ENTER` path reaches the confirm card; `START A NEW SEASON?` shares the card and the behaviour.
- Why it matters: every other surface names its key (`ENTER START SIM`, `ENTER KICK OFF`, `ESC BACK`), and this is the one modal that asks a destructive yes/no question. A keyboard-only player must reach for the mouse to quit.
- Screenshots:
  ![Quit confirm at 1600x900](images/ux-20261206-p2-quitconfirm-1600.png)
  ![The same modal at 2560x1440](images/ux-20261206-p2-quitconfirm-2560.png)

### F5 — Today's Fixtures says "No fixtures on this day" once a day's matches are all played

- Issue: https://github.com/waigore/footballsim/issues/1279
- Kind: bug (copy / empty state)
- Surface: TODAY'S FIXTURES at 21/AUG/2026, 2560x1440, and that day's CALENDAR cell.
- What happens: after `ADVANCE TO DATE` settles on 21/AUG/2026 the header reads `21/AUG/2026 · 412 OF 867 PLAYED` and the board is empty with `No fixtures on this day — CONTINUE moves the clock.` That day holds one scheduled fixture — the Premier League opener, Arsenal v Coventry — and it was already settled 3-0 in the save. The CALENDAR agrees: `21` carries no `played/total` chip at all while neighbouring days carry `0/0` and `CUP 1` chips, so a played-out day is indistinguishable from a blank one.
- Why it matters: the hub is what the player reads right after an advance, exactly when they want to know what they missed. "No fixtures" reads as a data problem, not "matchday done".
- Screenshots:
  ![Empty board on 21/AUG/2026 with 412 of 867 played](images/ux-20261206-p2-hub-empty-2560.png)
  ![The 21 cell carries only the day number](images/ux-20261206-p2-calendar-cell-21aug.jpg)

## Clean passes worth recording

- **Main menu, settings, quit confirm.** Both sizes: `START SIM` / `NEW LEAGUE` / `LOAD LEAGUE` / `SETTINGS` / `QUIT` with `ENTER`/`N`/`L`/`S`/`ESC`, footer `ENTER START SIM ESC QUIT`, `MENU MUSIC 70%`; settings keeps `MENU MUSIC` (slider, `-`/`+`, `0% MUTES THE MENU MUSIC - CROWD IS UNAFFECTED`), `MATCH HUD ON`, `HIGHLIGHTS / GOALS ONLY / FULL MATCH`; quit confirm `QUIT FOOTBALL SIM? · The game will close. · QUIT · CANCEL · ESC`.
- **New League.** Spain, Germany, Italy, Netherlands and France still read `NOT IN THIS SAVE` and can be added from their floor dropdowns; England opens a five-floor list (`PREMIER LEAGUE · 1 LEAGUE` … `National League · 5 Leagues`); `CREATE SEASON` is the one clear CTA. `MORE BELOW` is the list's fade hint, not an overlap.
- **The CONMEBOL leak from #1215 does not reproduce.** With South America unticked, the new save opens on `7/JUL/2026 · 0 OF 519 PLAYED` with `UEFA NIGHT · CHAMPIONS LEAGUE · 01` and `… CONFERENCE LEAGUE · 01` only. ![Hub 1600](images/ux-20261206-hub-1600.png) ![Hub 2560](images/ux-20261206-hub-2560.png)
- **Today's Fixtures.** `ALL (40) / UCL (14) / UECL (26)`, one heading per section with the right column continuing it, every row carrying time, both clubs and an `AUTO`/`WATCH` door; `CLICK A GAME TO SWITCH AUTO / WATCH` holds.
- **League table.** Twenty rows with position bands and `OVERALL / HOME / AWAY` groups, `COMPACT · FULL · FORM`, `CLICK A COLUMN TO SORT · COLOURED BAND = PLACE`; all twenty rows fit at both sizes. ![Tables 2560](images/ux-20261206-table-2560.png)
- **Calendar.** July 2026 grid with per-day marks (`UCL14 · UECL26`, `0/40`), `ALL / UCL / UEL / UECL` filters and the July fixture lists. ![Calendar 1600](images/ux-20261206-calendar-1600.png)
- **Pre-match briefing.** Both lineups on a pitch map, `PREFERRED 4-1-4-1` / `3-4-1-2`, `OUT · 0 · NO ABSENCES`, both manager quotes, `MATCHDAY BRIEFING`, `CONTINUE IN 8 s - SKIP HOLDS THE BRIEFING`, `SKIP`. ![Pre-match 1600](images/ux-20261206-prematch-1600.png)
- **The match.** Highlights at `24x`: PAUSE/RESUME, speed keys, `HIGHLIGHTS`, `SKIP`, `WIDE`/`FOLLOW`, `LEAGUE`, `MENU`, hover card, half-time card (`HALF TIME · 0 - 1 · KA - LS · 17' M. PETROV · SECOND HALF STARTS SHORTLY`) and the FT card. `SKIP` reached full time at roughly 24x with the clock and score staying honest (`90:00 +03:09`). The match HUD's own sizing was not judged, per scope. ![Match HUD 1600](images/ux-20261206-match-1600.png)

- **Second pass (Linux, Xvfb, `5e5fd12a`).** `ADVANCE TO DATE` now counts down and can be stopped: `STOP · 44` → `STOP · 43` … `STOP · 1` across a 44-day jump from 8/JUL to 21/AUG/2026, then `ADVANCED TO 21/AUG/2026` — DR-20261206-01 lands. TRANSFERS lists the eight nations `OPEN · CLOSES 2026-09-01` with the `The window has not moved yet.` feed empty state. The drawer reads `LEAGUE / NAVIGATION` with ten items and `HOLD A TEAM NAME TO MARK IT`. `Search the world / CTRL K` names the Linux key on every surface (#1216 stays fixed). A `PREMIER LEAGUE - GW 2` day lists ten fixtures with `AUTO` doors. The START SIM friendly MUN v MCI played to `FULL TIME · 2 - 0 · MUN - MCI · 12' B. ŠEŠKO · 61' B. ŠEŠKO · PRESS R TO PLAY AGAIN`, identical at 1600x900 and 2560x1440; `SKIP` → `STOP` on the bottom bar while the skip ran. ![Full time 1600](images/ux-20261206-p2-ft-1600.png) ![Full time 2560](images/ux-20261206-p2-ft-2560.png)
- **Type grew with the window on the Linux pass too**: NEW LEAGUE title ink 15 px at 1600x900 → 22 px at 2560x1440 (chrome 1.25 → 1.6, `ChromeDensity.MAX`), menu title 86 px → 138 px; nothing spilled out of a panel at either size.

## Method notes

- The host's display was locked for the whole run, so `screencapture` returned nothing; the game was driven and read in-engine instead. Input is the game's real event path, not direct handler calls: key events through `Input.parse_input_event` and clicks through the same screen-to-design mapping the mouse uses, at the door rect the game itself lays out.
- The macOS and 2560x1440 passes were separate cold starts, each creating its own save; the load list was left as it was.
- Wall-clock pacing is host throughput, not a game-speed finding: `SKIP` moved ~24 match-minutes per wall-minute once armed, and the full 90 minutes took about four minutes at 1600x900.
- Linux pass (same day, second agent): X11 on Xvfb `:120` at llvmpipe, 4 cores, load average 9-12. The client exited on its own three times (twice mid-match, once on the fixture picker) with no fatal line in `godot.log`; each time it was relaunched and the run finished a match to full time, so it is not filed as a UX defect here.
- Reading the live save with `sqlite3` while the game was advancing produced `database is locked` write failures in the game log; the save was left alone afterwards. F5's evidence is the on-screen counters plus pre-advance reads.
