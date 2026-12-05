# UX playtest — 2026-12-05 (Linux, 1600x900 + 2560x1440)

- Platform: desktop Linux (X11, Xvfb :105), Godot 4.7.2.stable.official.ed1daf0bf
- Build / commit: `5fc6bf16` worktree (`docs(deferred): the audit re-ranks the backlog and adds the two cup gaps (#1206)`), main @ 2026-12-05
- How: `tools/launch_game.sh`, driven with `xdotool` keyboard/mouse into the real Godot window; frames read with ImageMagick `import`
- Session: main menu → SETTINGS → quit confirm → NEW LEAGUE (England Premier League + UEFA, every other nation `NOT IN THIS SAVE`, CONMEBOL shown off and disabled) → CREATE SEASON → first hub `3/FEB/2026` with a CONMEBOL Libertadores card → CONTINUE day-by-day → drawer → TABLES → CALENDAR (February) → `ADVANCE TO DATE` 17/FEB → June, again to `15/AUG/2026` (179 days) → `15/AUG/2026` GW1 hub → `WATCH` on Liverpool v Manchester United → pre-match briefing → **Liverpool 2–1 Manchester United played in-client to full time** (whistle `90:00 +03:21`; 35' F. Wirtz, 60' A. Isak, 77' B. Fernandes) → full-time card → hub (`413 OF 891 PLAYED`) → TABLES after GW1 → CALENDAR August → drawer → main menu, SETTINGS, quit confirm and NEW LEAGUE again at 2560x1440
- Sizes: every non-match surface read at 1600x900 and 2560x1440

## Findings

### F1 — A Europe-only league still ships CONMEBOL, so the season opens on 3/FEB/2026 with a Libertadores card

- Issue: https://github.com/waigore/footballsim/issues/1215
- Kind: bug (New League scope/seed)
- Surface: NEW LEAGUE wizard, the first TODAY'S FIXTURES hub, the league drawer, CALENDAR, at both window sizes.
- Steps:
  1. `NEW LEAGUE` → leave `ENGLAND` on `PREMIER LEAGUE - 1 LEAGUE` with `CUPS`, set Spain, Germany, Italy, Netherlands, Brazil and Argentina to `NOT IN THIS SAVE`.
  2. Leave `CONMEBOL CLUB COMPETITIONS (2026)` **unticked** — it reads `NEEDS A SOUTH AMERICAN NATION` and draws as an empty, disabled box.
  3. `SEASON START` = `EUROPE - JUL 2026`, `FIXTURES` = `GENERATED`, press `CREATE SEASON`.
- What happens: the hub opens on `3/FEB/2026 · 0 OF 543 PLAYED` with `UEFA NIGHT · LIBERTADORES · F1` and `Melgar v Danubio`, `Emelec v Academia Puerto Cabello`, `Guaraní v Blooming`. The save holds `conmebol = 'on'` and seeds `LIB` (6, from 2026-02-03), `REC` (2, from 2026-02-18) and `SUD` (16, from 2026-03-03) fixtures; the clock is pulled back to the earliest of them, six months before the chosen `EUROPE - JUL 2026` start. The drawer also offers a `CONMEBOL` tab.
- Why it matters: the first screen of a new save is the wrong confederation on the wrong date, and the pre-season run is ~190 empty days long. `LeagueConmebol.available()` is true whenever the `LIB` data exists, so `league_save_doors.gd:43` boots it even though `league_wizard_nations.gd:238` renders the toggle as off; `league_season_boot.gd:174-179` then moves the clock to the first `league_fixture` of that accidental competition.
- Screenshots:
  ![CONMEBOL toggle off and disabled in NEW LEAGUE](images/ux-20261205-f1-conmebol-off.png)
  ![First hub 3/FEB/2026 with UEFA NIGHT · LIBERTADORES · F1](images/ux-20261205-f1-firsthub-1600.png)
  ![The drawer carries CONMEBOL for the same save, 2560x1440](images/ux-20261205-f1-drawer-2560.png)
  ![CALENDAR opens on February 2026, six months before the picked start](images/ux-20261205-calendar-1600.png)

### F2 — The search field advertises the macOS Command key on Linux

- Issue: https://github.com/waigore/footballsim/issues/1216
- Kind: bug (copy)
- Surface: every search field — NEW LEAGUE, TODAY'S FIXTURES, LEAGUE TABLE, CALENDAR — at 1600x900 and 2560x1440.
- What happens: the hint reads `Search the world  /  ⌘K`. `search_overlay.gd:193` hard-codes the glyph for every non-touch build, while `search_focus.gd:236-238` accepts Ctrl or Meta, so the hint is the only wrong part.
- Expected: `CTRL K` on Linux/Windows, `⌘K` on macOS.
- Screenshots:
  ![The New League header at 1600x900](images/ux-20261205-f2-search-1600.png)
  ![The same field at 2560x1440](images/ux-20261205-f2-search-2560.png)

### F3 — `ADVANCE TO DATE` shows one static day total and cannot be stopped

- Issue: https://github.com/waigore/footballsim/issues/1217
- Kind: enhancement (feedback)
- Surface: CALENDAR, `ADVANCE TO DATE` on 15/AUG/2026 (179 days from 17/FEB/2026).
- What happens: the primary door locks into `◌ ADVANCING 179` and stays on that same string for the whole jump — the number is the size of the jump, not the days left — while the season clock walks one day at a time behind it. The run took 22 minutes of wall clock to cross the 179 days and there is no way to stop it part-way (no `Esc`, no cancel door). The only change on screen is the spinner.
- Proposal: tick the counter down (or read `ADVANCING 15/AUG/2026 · DAY 41 OF 179`) and let `Esc`/a cancel door settle on the current day.
- Screenshots:
  ![ADVANCING 179 at the start of the jump](images/ux-20261205-advancing-1600.png)
  ![The same string 20 minutes later, clock already deep into the run](images/ux-20261205-advancing-later-1600.png)

## Clean passes worth recording

- **Main menu, settings, quit confirm.** Both sizes: `START SIM` / `NEW LEAGUE` / `LOAD LEAGUE` / `SETTINGS` / `QUIT` with `ENTER`/`N`/`L`/`S`/`ESC`, footer `ENTER START SIM ESC QUIT`, `MENU MUSIC 70%`; settings has `MENU MUSIC` (slider + `-`/`+`, `0% MUTES THE MENU MUSIC - CROWD IS UNAFFECTED`), `MATCH HUD ON`, `MATCH VIEW HIGHLIGHTS / GOALS ONLY / FULL MATCH`; quit confirm reads `QUIT FOOTBALL SIM? · The game will close. · QUIT · CANCEL · ESC`.
- **TODAY'S FIXTURES after GW1.** `15/AUG/2026 · 413 OF 891 PLAYED`, ten `FT` rows in two columns, `Liverpool 2 - 1 Manchester United` among them; `CLICK A GAME TO SWITCH AUTO / WATCH` still reads `CONTINUE OPENS THE NEXT WATCH` once a `WATCH` is armed.
- **LEAGUE TABLE after one matchday.** Arsenal 1st on +5, Tottenham 20th on -5, zone bands 1-4 UCL, 5 UEL, 6 UECL, 18-20 relegation, `COMPACT · FULL · FORM`, `CLICK A COLUMN TO SORT · COLOURED BAND = PLACE`; all twenty rows fit at both sizes with no horizontal pan.
- **Drawer.** `HOLD A TEAM NAME TO MARK IT` (the #1126 fix holds), eleven items at both sizes.
- **The match.** Pre-match briefing (lineups, `OUT · 0`, both manager quotes, `CONTINUE IN 4s - SKIP HOLDS THE BRIEFING`, `SKIP`), then FULL MATCH at `8x` to the whistle. Full-time card: `FULL TIME · 2 - 1 · LIV - MUN · 35' F. WIRTZ · 60' A. ISAK · 77' B. FERNANDES · PRESS SPACE TO RETURN TO THE SEASON`; the bottom-right status correctly reads `FULL TIME - MATCH OVER` (no stale `SKIPPING` line, #1125 stays fixed).

  ![Full time, Liverpool 2-1 Manchester United at 1600x900](images/ux-20261205-ft-1600.png)
- **Type grows with the window.** `TODAY'S FIXTURES` title ink measured 15 px at 1600x900 and 23 px at 2560x1440 (1.53x), and captions/hints grow with it; nothing spilled out of its panel at either size. No `RUB-P1-07` failure on the non-match chrome.

## Method notes

- Host: X11 on llvmpipe with six parallel Godot test runs, load average 13-15 on 4 cores. The watched match ran at roughly 0.5-5x depending on the host load and `SKIP` state; crossing the match took about 100 minutes of wall clock. That is host throughput, not a game-speed finding — the `ADVANCE TO DATE` finding above is about the missing progress signal, not the wall-clock cost.
- The game window exited on its own after the 2560x1440 league pass (no error in the launch log and no crash entry). The relaunch at 2560x1440 came up as a 1600x900 window; it was resized with `xdotool` for the menu/settings/quit/New League captures.
- A 640x360 and a 960x540 window were used to raise the frame rate for the match; at those sizes the type is too small to read reliably in a capture, so every judgement above is from the 1600x900 and 2560x1440 frames.
- The match HUD's own sizing was not judged, per the skill scope.