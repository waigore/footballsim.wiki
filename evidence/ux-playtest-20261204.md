# UX playtest — 2026-12-04 (Linux, 1600x900 + 2500x1400)

- Platform: desktop Linux (X11, Xvfb :91), Godot 4.7.2.stable.official.ed1daf0bf
- Build / commit: `9283158b` worktree (`test(speed): one boot per leaf module family (#1116)`), main @ 2026-12-04
- How: `tools/launch_game.sh`, driven with `xdotool` keyboard/mouse into the real Godot window; frames read with ImageMagick `import`
- Session: main menu → settings → quit confirm → New League wizard (Premier League + UEFA, generated fixtures, fixture days) → a new season → Today's Fixtures → drawer → TABLES → CALENDAR → WATCH armed on a Champions League Q1 tie → CONTINUE → **Kauno Žalgiris 2–2 Levski Sofia watched in-client to full time** (whistle `90:00 +03:46`, three own goals among the four) → full-time card → hub (40 of 519 played) → MATCH REPORT → TABLES → club page → EUROPE → STATS → CALENDAR again → a Europa League Q1 tie armed, started, and left with MENU → wedged hub → SYSTEM → MAIN MENU → RESUME MATCH → MAIN MENU → RESUME SEASON → wedged hub
- Sizes: every non-match surface read at 1600x900 and 2500x1400

## Findings

### F1 — Leaving a watched match with MENU wedges the season on FINISHING THE WATCHED MATCH

- Issue: https://github.com/waigore/footballsim/issues/1124
- Kind: bug / regression of closed #969
- Surface: TODAY'S FIXTURES hub, 9/JUL/2026, after `MENU` (M) from a live watched tie.
- Steps: arm `WATCH` on `Qarabağ · Dynamo Kyiv` (EUROPA LEAGUE · Q1), press `CONTINUE`, let the
  match start (`12:30`), then press `M`.
- What happens: the hub comes back with the header
  `9/JUL/2026 · 45 OF 519 PLAYED · FINISHING THE WATCHED MATCH`. The `CONTINUE` button takes the
  click (pressed twice, 15 s apart) but nothing happens — the counter stays at 45 of 519 and the
  day never advances. The watched fixture still prints its kick-off gutter (`12:30`) and a gold
  `WATCH` chip, exactly like an unplayed row: no live clock, score or `LIVE` token, even though the
  tie is running. `RESUME SEASON` from the main menu lands on the same wedged hub.
- Recovery: SYSTEM → MAIN MENU → `RESUME MATCH` (the gold `ENTER` door) → the match resumes.
- Why it matters: the `MENU` door is the second obvious way out of a match, and it leaves the
  session unable to advance. #969 fixed the `LEAGUE`/`Esc` path (`FINISHING THE WATCHED MATCH`
  finish-behind-hub) but the `MENU` path still strands the season.
- Screenshots:
  ![Wedged hub after MENU, 1600x900](images/ux-20261204-f1-stuck-1600.png)
  ![The watched row still reads 12:30 … WATCH, no live state](images/ux-20261204-f1-row.png)
  ![The same wedged header at 2500x1400](images/ux-20261204-f1-stuck-2500.png)
  ![Main menu offers RESUME MATCH, the only recovery](images/ux-20261204-f1-resume-menu-1600.png)

### F2 — Full time keeps the stale `SKIPPING · TO FULL TIME` status line

- Issue: https://github.com/waigore/footballsim/issues/1125
- Kind: bug (stale status), minor
- Surface: full-time card, both sizes.
- What happens: the match reaches the whistle and the HUD switches to the full-time state —
  `FULL TIME`, `2 - 2`, `PRESS SPACE TO RETURN TO THE SEASON`, `PLAY AGAIN` — but the bottom-right
  status still reads `SKIPPING · TO FULL TIME`, and the skip control is still labelled `STOP`.
  Nothing is being skipped any more; the line is left over from the skip that finished the match.
- Expected: clear the skip status at the whistle (drop the line, or read `FULL TIME`), and return
  the skip control to `SKIP`.
- Screenshots:
  ![Bottom-right still says SKIPPING · TO FULL TIME on the full-time card](images/ux-20261204-f2-ft-status.png)
  ![Full-time card, 1600x900, 2-2 with the stale status line](images/ux-20261204-ft-1600.png)

### F3 — The drawer footer tells a desktop mouse user to LONG-PRESS

- Issue: https://github.com/waigore/footballsim/issues/1126
- Kind: bug (copy, same class as closed #278 / #310), minor
- Surface: left drawer footer, 1600x900 and 2500x1400.
- What happens: the footer reads `LONG-PRESS A TEAM NAME TO MARK IT` on desktop. The action is a
  press-and-hold with the mouse, and every other desktop hint on the league chrome says `CLICK`
  (`CLICK A GAME TO SWITCH AUTO / WATCH`, `CLICK A COLUMN TO SORT`). "Long-press" is touch
  vocabulary and was the string #278/#310 did not catch.
- Expected: `HOLD A TEAM NAME TO MARK IT` (or `CLICK AND HOLD`).
- Screenshots:
  ![Drawer with the LONG-PRESS footer, 1600x900](images/ux-20261204-drawer-1600.png)
  ![Footer at native size](images/ux-20261204-f3-drawer-foot.png)
  ![The same drawer at 2500x1400](images/ux-20261204-drawer-2500.png)

### F4 — Today's Fixtures has no competition filter on a European night

- Issue: https://github.com/waigore/footballsim/issues/1127
- Kind: enhancement
- Surface: TODAY'S FIXTURES hub, 7/JUL/2026 (40 ties: Champions League Q1 + Conference League Q1)
  and 9/JUL/2026 (Europa League Q1).
- What happens: the hub stacks every tie of the day in one two-column scroll with no way to filter
  by competition, while the CALENDAR one screen away already carries `ALL · UCL · UEL · UECL`
  chips. On the opening UEFA night the player pages past 40 rows of clubs they cannot manage to
  find a single row to arm.
- Proposal: put the calendar's competition chips on the hub header (with `ALL`), filtering the
  grouped list in place; keep the per-competition section headers.
- Screenshots:
  ![Hub carrying 40 UEFA ties in one scroll, 1600x900](images/ux-20261204-hub-1600.png)
  ![The same hub at 2500x1400](images/ux-20261204-hub-2500.png)
  ![Calendar already filters by competition](images/ux-20261204-calendar-1600.png)

## Clean passes worth recording

- **Main menu, settings, quit confirm.** Both sizes read cleanly: `RESUME MATCH` / `RESUME
  SEASON` / `START SIM` / `NEW LEAGUE` / `LOAD LEAGUE` / `SETTINGS` / `QUIT` with `ENTER`/`R`/`T`/
  `N`/`L`/`S`/`ESC`; settings has `MENU MUSIC 70%` (slider + `-`/`+`), `MATCH HUD ON`, `MATCH
  VIEW GOALS ONLY · HIGHLIGHTS · FULL MATCH`; the quit confirm says `QUIT FOOTBALL SIM? · The
  game will close. · QUIT · CANCEL · ESC`.
- **TABLES.** 20 clubs, all-zero pre-season, zone bands at 1–4 (UCL), 5 (UEL), 6 (UECL) and 18–20
  (relegation) matching the `UCL · UEL · UECL · RELEGATION` legend; `COMPACT · FULL · FORM` and
  `CLICK A COLUMN TO SORT · COLOURED BAND = PLACE` at both sizes. FULL fits the window at 1600x900
  and 2500x1400 with no horizontal pan.
- **CALENDAR.** July 2026, `UCL14 · UECL26` on day 7 and `40/40` — the #1049 fix holds (separator
  and competition abbreviations). The day list below carries the results as cards with scorers,
  own goals and cards.
- **Club page.** Brentford at both sizes: `SEASON · IN PLAY` (position 4, 0 played, preferred
  4-2-3-1) and `FINANCES` (£100.4M cash, £27.3M budget, £26.2M wage bill, £105.0M FFP, reputation
  39), GBP/EUR/USD toggle, `DATA · 3/DEC/2026`.
- **EUROPE.** Three cards (Champions League, Europa League, Conference League) in QUALIFYING 01
  with next dates and clubs left, plus the `DRAW CEREMONY` strip and tonight's results.
- **One match to full time.** Kauno Žalgiris 2–2 Levski Sofia (Champions League Q1, 1st leg),
  whistle at `90:00 +03:46`: 5' M. Petrov, 52' and 74' M. Lindqvist (OG), 79' O. Murphy (OG);
  shots 3–10, on target 0–4, xG 0.15–0.44. The result landed on the hub as `FT · Kauno Žalgiris
  2 - 2 Levski Sofia` (40 of 519 played) and the MATCH REPORT lists every event with a `PLAY`
  door.
- **Type scales with the window.** `LEAGUE TABLE` title ink measured 15 px at 1600x900 and 23 px
  at 2080x1170; captions and hints grow with it, so no surface here is the RUB-P1-07 fixed-size
  failure.

## Method notes

- Host: Xvfb on llvmpipe with parallel Godot test runs. The sim ran at roughly 1× real time and
  `SKIP` at ~0.65×, so the first match to full time took about 45 minutes of wall clock; that is
  host throughput, not a game-speed finding. The second tie was still in the first half after
  three minutes at 2500x1400, so it was left mid-play for F1.
- Move the window to (0,0) before resizing past the Xvfb screen: a 2560-wide window at +480
  makes `import -window` capture only the visible 2080x1170 slice, which reads like a clipped
  table. Re-tested at 2500x1400 at the origin: TABLES, CALENDAR and the club page fit.
- Chrome scale measured: 1.25 at 1600x900 and 1.6 at 2500x1400 (capped by `ChromeDensity.MAX`).
- The match HUD's own sizing was not judged, per the skill scope.
