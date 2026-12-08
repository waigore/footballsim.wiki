# UX playtest — 2026-12-08

- Platform: desktop macOS 27.2.1 (Apple M5, 3024x1964 panel at screen scale 2.0), Godot 4.7.2.stable.official.ed1daf0bf
- Build / commit: `5a2fd75f` (`docs(skills): point skill commands at the regrouped tools tree (#1329)`), main @ 2026-12-08
- How: the real game scene (`scenes/main.tscn`) run at 1600x900 and at 2560x1440. The host's screen was locked, so OS capture and synthetic clicks were not available; keyboard and mouse events were injected into the live window through the game's own input path (`Input.parse_input_event`) and every frame below is the game's own rendered viewport.
- Sizes: the project stretches `canvas_items` from a 1600x900 design space, so the chrome scale is 1.0 at both windows and the design canvas is drawn 1.0x / 1.6x. Every non-match surface was read at both window sizes.
- Session (1600x900): main menu → SETTINGS → quit confirm (`ESC` cancels) → `START SIM` fixture picker → NEW LEAGUE (England Premier League + UEFA defaults, every other nation `NOT IN THIS SAVE`) → CREATE SEASON → Today's Fixtures `7/JUL/2026 · 0 OF 519 PLAYED` → drawer → TABLES (FULL, COMPACT and FORM; sorted a column) → CALENDAR → STATS → hub → click the `Kauno Žalgiris v Levski Sofia` row to switch it from AUTO to WATCH → CONTINUE → pre-match briefing (`CHAMPIONS LEAGUE · 01 · 1ST LEG · 7/JUL/2026 · 12:30`) → KICK OFF → 8x, GOALS ONLY, SKIP to the whistle → **Kauno Žalgiris 1–0 Levski Sofia at 90:00 +02:32** (O. Novaković 75') → full-time card → SPACE back to the season → hub shows the row at `FT 1 – 0` and `40 OF 519 PLAYED` → match report → TABLES → club page (AFC Bournemouth) → ESC back.
- Second pass (2560x1440): the same league loop on a fresh season; **Kauno Žalgiris 1–2 Levski Sofia at 90:00 +02:58**, full-time card, hub, report, club page.

## Findings

### F1 — The FULL league table draws its group captions on the column headers, so `P` and `W` cannot be read

- Issue: https://github.com/waigore/footballsim/issues/1334
- Kind: bug (overlap / legibility, `RUB-P1-07`)
- Surface: TABLES → FULL reading, at 1600x900 and 2560x1440 on a Retina desktop.
- What happens: the `OVERALL` and `HOME` captions are drawn on the same line as the column headers. At 1600x900 `OVERALL` reads as `OVERAVL` and the `P` and `W` headers under it are illegible; `HOME` is partially overprinted too. At 2560x1440 the caption is narrower and only the `P` header is still crowded. The COMPACT reading (`P W D L GF GA…`) has no group captions and is clean, and the FORM reading is clean.
- Measured in the running game at 1600x900: `ChromeDensity.min_units() = 20` (screen density 2.0, chrome 1.0, window stretch 1.0), so `read_size(7) = read_size(8) = 20`. The `OVERALL` caption label sits at y = 64 with height **24** — its 20-unit type's minimum — while the header cells sit at y = 76 with height 12, so the caption grows 12 units past its band and covers the header row. At 2560x1440 the reading floor is 13 units, so the caption is short enough to clear `W` but still meets `P`.
- Why it matters: the FULL reading is the only one that carries the home/away split, and the first three numeric headers of every group are unreadable on a Retina desktop. `REQ-P1-07` asks that non-match type stay inside its panels; here the reading floor pushes a caption out of its 12-unit band.
- Screenshots:

  ![FULL table at 1600x900 — OVERALL sits on the P/W headers](images/ux-20261208-f1-table-1600.png)
  ![The same header at 3x — OVERALL is garbled and P/W are lost](images/ux-20261208-f1-head-1600.png)
  ![FULL table at 2560x1440 — P is still crowded, W clears](images/ux-20261208-f1-table-2560.png)
  ![The same header at 2560x1440, zoomed](images/ux-20261208-f1-head-2560.png)
  ![COMPACT at 1600x900 — no captions, headers clean](images/ux-20261208-f1-compact-1600.png)

No other finding was filed this run.

## Surfaces read at both sizes

| Surface | 1600x900 | 2560x1440 |
|---------|----------|-----------|
| Main menu (doors, hints, `MENU MUSIC`) | clean; footer and door hints are 12 units and read | clean; type grows with the window |
| Settings (music, HUD, match view) | clean; captions at the 10-unit floor | clean |
| Quit confirm | clean; `ENTER QUIT · ESC CANCEL`, ESC returns to the menu | clean |
| Fixture picker (chips, teams, KICK OFF) | clean | clean |
| NEW LEAGUE wizard | clean; scrolls with `MORE BELOW` | clean |
| League hub / Today's Fixtures | clean; WATCH chip is gold with a left accent, hint switches to `CONTINUE OPENS THE NEXT WATCH` | clean |
| Drawer (Nav) | active row marked, no clipping | clean |
| TABLES (FULL) | **F1** | **F1** (milder) |
| TABLES (COMPACT / FORM) | clean | clean |
| CALENDAR | clean; month, chips, `0/40` counts and legend all fit | clean |
| STATS | clean (empty state before a matchday) | clean |
| Pre-match briefing | clean; both squads, formations, `NO ABSENCES` | clean |
| Live match HUD | out of scope (broadcast overlay keeps its own sizing) | out of scope |
| Full-time card | clean; score, scorer, `PRESS SPACE TO RETURN TO THE SEASON`, SPACE works | clean |
| Match report | clean; score line, scorer, event list | clean |
| Hub after the whistle | clean; `FT 1 – 0` chip, counter `40 OF 519 PLAYED` | clean |
| Encyclopedia club page | clean; season/finance/coefficient panels, squad list | clean |

## Notes

- The held full-time card dismissed with one SPACE at both sizes (the 2026-12-06 regression, #1274, stays fixed).
- Skipping stops at each goal clip and at half-time on purpose; the half-time card reads `SECOND HALF STARTS SHORTLY` and the second half resumed 4 s later without input.
- The calendar opens on the current date's week, so the month's first row (1–4 July) is scrolled up out of view; that read as intentional.

---

# Android emulator pass (same day)

- Platform: Android API 36.1 emulator (`Medium_Phone_API_36.1`), 2400x1080 landscape at 420 dpi, plus the same device at 3200x1440 for the large read
- Build / commit: debug APK exported locally from `c63abb6f` (`fix(sim): goals read the score in fixture order (#1396)`) with `tools/e2e/android_playtest.sh`
- How: the real APK, driven with `adb shell input tap/swipe` in screen pixels and captured with `adb exec-out screencap`. Every judgement below is from those frames; the engine log carried no script errors during play.
- Session: main menu → SETTINGS → quit confirm → NEW LEAGUE → LOAD LEAGUE (every listed save predates the clock, so each row lands on the wizard with `This save predates the day-by-day clock. Start a new league.`) → CREATE SEASON → UEFA night board → WATCH Iberia 1999 v Ararat-Armenia → live HUD (pause, 1x→2x, FOLLOW→WIDE, HIDE HUD / SHOW HUD, SIM) → **Iberia 1999 1–2 Ararat-Armenia at 90:00 +03:02** → full-time card with scorers and stats → LEAGUE drawer → TABLES → CALENDAR → STATS → TRANSFERS → NEWS section → JOBS → EUROPE → DRAW → CUPS → SYSTEM → TEAMS OF INTEREST → (at 3200x1440) RESUME MATCH → LEAGUE door → encyclopedia league table → AFC Bournemouth → squad → D. Petrović.
- Sizes: the large read (3200x1440) covers the main menu, the New League wizard, the full-time card and the three encyclopedia pages. Everything else was read at 2400x1080 only; this pass does not claim two-size legibility for those.

## Coverage (Android)

| id | Status | Proof (2400x1080) | Proof (3200x1440) | Notes |
|----|--------|-------------------|-------------------|-------|
| main-menu | visited | ![menu](images/ux-20261208-android-main-menu-2400.png) | ![menu large](images/ux-20261208-android-main-menu-3200.png) | seven doors once a season exists |
| settings | visited | ![settings](images/ux-20261208-android-settings-2400.png) | — | volume stepper, HUD toggle and three view chips all respond |
| quit-confirm | visited | ![quit](images/ux-20261208-android-quit-confirm-2400.png) | — | dismissed with CANCEL |
| new-league | visited | ![wizard](images/ux-20261208-android-new-league-2400.png) | ![wizard large](images/ux-20261208-android-f1-new-league-3200.png) | glance only; **F-A1** at both sizes |
| load-league | visited | ![load](images/ux-20261208-android-load-league-2400.png) | — | stale saves route to the wizard; **F-A1** |
| league-hub | visited | ![board](images/ux-20261208-android-fixture-board-2400.png) | — | day board, `TAP A GAME TO SWITCH AUTO / WATCH` |
| league-table | visited | ![table](images/ux-20261208-android-league-table-2400.png) | — | **F-A2**, **F-A3** |
| league-calendar | visited | ![calendar](images/ux-20261208-android-calendar-2400.png) | — | cell counts legible up close, cryptic at rest |
| league-stats | visited | ![stats](images/ux-20261208-android-stats-2400.png) | — | **F-A2** |
| league-system | visited | ![system](images/ux-20261208-android-system-2400.png) | — | **F-A2** |
| league-interest | visited | ![interest](images/ux-20261208-android-interest-2400.png) | — | **F-A2**; empty state is actionable |
| league-europe | visited | ![europe](images/ux-20261208-android-europe-2400.png) | — | **F-A2**, **F-A5**; draw sheet captured, **F-A4** |
| league-transfers | visited | ![transfers](images/ux-20261208-android-transfers-2400.png) | — | **F-A2** |
| league-news | visited | ![news](images/ux-20261208-android-transfers-news-2400.png) | — | NEWS section only; `OPEN FEED` did not open the feed (see notes) |
| league-jobs | visited | ![jobs](images/ux-20261208-android-jobs-2400.png) | — | **F-A2**; four empty states and two contract rows |
| encyclopedia | visited | — | ![league](images/ux-20261208-android-encyclopedia-league-3200.png) ![club](images/ux-20261208-android-encyclopedia-team-3200.png) ![player](images/ux-20261208-android-encyclopedia-player-3200.png) | PL table on to AFC Bournemouth on to D. Petrović; **F-A1** on the player title |
| fixture-picker | visited | ![board](images/ux-20261208-android-fixture-board-2400.png) | — | AUTO/WATCH chip per row |
| pre-match | **not reached** | — | — | no briefing appeared on this path: CONTINUE went straight into the watched match, and the match-detail rows carry no kick-off door |
| match-hud | visited | ![hud](images/ux-20261208-android-match-hud-2400.png) | — | PAUSE / 1x / HIGHLIGHTS / SKIP / FOLLOW / LEAGUE / RESTART / MENU / TEAMS |
| match-hud-hidden | visited | ![hidden](images/ux-20261208-android-match-hud-hidden-2400.png) | — | `SHOW HUD` brings it back |
| match-report | visited | ![ft](images/ux-20261208-android-match-report-2400.png) | ![ft large](images/ux-20261208-android-match-report-3200.png) | scorers, stats, `TAP TO RETURN TO THE SEASON` |
| league-cups | visited | ![cups](images/ux-20261208-android-cups-2400.png) | — | Tier B; FA Cup, Carabao Cup, Community Shield |
| league-conmebol | n/a — door hidden | — | — | no CONMEBOL door in the drawer |
| league-podium | n/a — not reachable | — | — | season not complete |

## Findings (Android pass)

### F-A1 — The search button covers the tail of the sheet title, so `NEW LEAGUE` reads `NEW LEA…`

- Checklist id: new-league, load-league, encyclopedia
- Kind: bug (overlap, `RUB-P1-07`)
- Issue: https://github.com/waigore/footballsim/issues/1409
- What happens: on the wizard header the gold title starts at the left and the magnifier button is drawn over its last characters. At 2400x1080 the readable text is `NEW LEA` and `LOAD LE`; at 3200x1440 it is `NEW LEAGUE` with the button sitting on `GUE`. On the player page the same lane puts the search field over the player name (`D. PE…`). The drawer and the day board, which use the left-aligned lane, are clean.
- Why it matters: the title is the only thing on the header and the overlap eats it; on the player page it eats the player's name.
- Screenshots:
  ![Wizard header at 2400x1080 — NEW LEA](images/ux-20261208-android-f1-header-title-2400.png)
  ![The same header at 3200x1440 — the search button sits on GUE](images/ux-20261208-android-f1-new-league-3200.png)
  ![Load League header at 2400x1080 — LOAD LE](images/ux-20261208-android-load-league-2400.png)

### F-A2 — Every league sheet loses its title on the phone layout, so TABLES and TRANSFERS open unnamed

- Checklist id: league-table, league-stats, league-system, league-interest, league-europe, league-transfers, league-jobs, league-cups
- Kind: missing affordance (orientation)
- Issue: https://github.com/waigore/footballsim/issues/1410
- What happens: the phone chrome draws `BACK`, `NAV` and the magnifier, then nothing — no `TABLES`, `STATS`, `SYSTEM`, `JOBS`, `CUPS`, `TRANSFERS`, `EUROPE` or `TEAMS OF INTEREST` heading, and the body has no heading of its own (the tables screen starts at `# CLUB`, the system sheet at `QUICK SAVE`, the jobs hub at `VACANCIES`).
- Why it matters: the drawer is the only place that names the sheet, and it is closed once the sheet opens; STATS and JOBS then look alike at a glance.
- Screenshots:
  ![Tables — BACK, NAV, search, then the grid](images/ux-20261208-android-league-table-2400.png)
  ![Transfers — no title above WINDOWS](images/ux-20261208-android-transfers-2400.png)
  ![System — no title above QUICK SAVE](images/ux-20261208-android-system-2400.png)
  ![Jobs — no title above VACANCIES](images/ux-20261208-android-jobs-2400.png)

### F-A3 — The league table's column header scrolls away, leaving unlabelled columns

- Checklist id: league-table
- Kind: bug (legibility, phone)
- Issue: https://github.com/waigore/footballsim/issues/1411
- What happens: the header row (`# CLUB P W D L GF GA GD PTS`) is the first row of the scrolling body. One swipe and it is gone; positions 4–10 are then a grid of zeros with no column labels, and the sheet has no scrollbar or position cue.
- Why it matters: the table's meaning lives in the column order, and 20 rows do not fit a 1080-tall phone.
- Screenshots:
  ![Table at rest — header present](images/ux-20261208-android-league-table-2400.png)
  ![After one swipe — header gone, columns unlabelled](images/ux-20261208-android-league-table-scrolled-2400.png)

### F-A4 — `SKIP THE DRAW` sits on top of the pairing list and hides a team name

- Checklist id: league-europe (draw)
- Kind: bug (overlap)
- Issue: https://github.com/waigore/footballsim/issues/1412
- What happens: the `SKIP THE DRAW` button is drawn over rows 7 and 8 of the pairing list, so the home club of the `Víkingur Reykjavík` tie is unreadable behind it; the ninth tie is cut by the bottom edge.
- Why it matters: the draw is the moment you read the ties, and one tie is unreadable at that moment.
- Screenshots:
  ![Draw sheet — SKIP THE DRAW over the list](images/ux-20261208-android-draw-2400.png)
  ![Lower rows zoomed — the home club behind the button](images/ux-20261208-android-f4-draw-overlap-2400.png)

### F-A5 — The Europe sheet's own action (`RUN THE DRAW · UCL · Q1`) is below the fold on landing

- Checklist id: league-europe
- Kind: enhancement (layout)
- Issue: https://github.com/waigore/footballsim/issues/1413
- What happens: the sheet lands with three competition cards and the `DRAW CEREMONY` button half cut by the bottom edge, and nothing says the body scrolls (the wizard at least prints `MORE BELOW`). Scrolling reveals `RUN THE DRAW`, `3 MORE DRAWS WAITING` and the `TONIGHT` results.
- Why it matters: the only action on the sheet is invisible until the user guesses that a static-looking list scrolls.
- Screenshots:
  ![Europe landing — the draw button cut by the edge](images/ux-20261208-android-europe-2400.png)

### F-A6 — The header magnifier does nothing on the league sheets

- Checklist id: league-table, league-stats, league-cups, match-report
- Kind: bug (dead control)
- Issue: https://github.com/waigore/footballsim/issues/1414
- What happens: tapping the search button (between `NAV` and `CONTINUE`) on TABLES, STATS, CUPS and the match detail produces no frame change at all — five taps across three sheets, verified by pixel diff. `NAV` beside it and `BACK` to its left respond on the same frames.
- Why it matters: the icon is the only route into entity search on a device with no keyboard, so search is unreachable on the phone.
- Screenshots:
  ![Cups — the magnifier between NAV and CONTINUE](images/ux-20261208-android-cups-2400.png)

## Watched but not filed (Android)

- `OPEN FEED` in the transfers NEWS section did not open the feed on two taps; BACK and the rows on the same sheet were flaky in that same window (one BACK worked, the next did not) and recovered later, so no issue was filed.
- The day board ignores `BACK` (it is the root screen) and `TAP A GAME TO SWITCH AUTO / WATCH` only works on the row's right-hand chip; a tap on the row body does nothing. Reads like intent, but it cost several attempts.
- Calendar day cells print `UCL14 · UECL26` and `40/40` with no spaces and no label for the pair; legible zoomed (checked at 4x), cryptic at rest.
- The match status line reads `HIGHLIGHTS · SIMMING 24x` (`scripts/ui/hud_roster_band.gd:198`) while the banner says `SIMULATING`; noted, not filed.
- Android has no second window size in the desktop sense; the large read was `adb shell wm size 3200x1440` at the same density. Type and chrome scaled by exactly 1.33x (menu highlight band 117 px → 156 px), so the surface grows with the viewport rather than leaving hairline type on a big sheet.
