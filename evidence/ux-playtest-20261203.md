# UX playtest — 2026-12-03 (Linux, 1600x900 + 2560x1440)

- Platform: desktop Linux (X11, Xvfb :150), Godot 4.7.2.stable.official.ed1daf0bf
- Build: worktree of `eda8343b` (`docs(deferred): the coefficient design leaves the out list and three wiki claims lead the gaps (#1041)`), main @ 2026-12-03
- How: `tools/launch_game.sh` with a clean `XDG_DATA_HOME`, driven with `xdotool` keyboard/mouse into the real Godot window; frames read with ImageMagick `import`
- Session: main menu → settings → quit confirm → New League wizard (Premier League + English cups, generated fixtures, fixture days) → season created → Today's Fixtures hub → left drawer → TABLES → CALENDAR → armed `WATCH` on a UEFA Champions League Q1 tie → CONTINUE → **Lincoln Red Imps 0–0 Vardar played in-client to full time** (whistle at `90:00 +03:12`) → full-time card → hub with the day settled → calendar day list → MATCH REPORT → drawer → STATS, SYSTEM, CUPS, TRANSFERS → SYSTEM → MAIN MENU → RESUME SEASON → hub
- Sizes: every non-match surface read at 1600x900 and 2560x1440

## Findings

### F1 — A calendar day with two UEFA competitions prints both marks as `C…` and runs them together

- Issue: https://github.com/waigore/footballsim/issues/1049
- Kind: bug, minor
- Surface: CALENDAR, July 2026, day 7, 1600x900 and 2560x1440.
- What happens: day 7 carries **`C14C26`** and `40/40`. That is two league marks — Champions
  League Q1 (14 fixtures) and Conference League Q1 (26) — each built from the competition's
  first letter plus its fixture count, drawn with no separator (`LeagueCalendarBoard._marks_at`,
  `"%s%d" % [name.substr(0, 1), n]`). The two marks read as one word, and the letter cannot
  tell the competitions apart: both start with `C`. The month's only legend explains the
  counter pair (`FIXTURES PLAYED / TOTAL`), not the letters.
- Why it matters: the wiki's calendar spec asks for "a league mark when more than one is
  active" ([UX — League season](../ux/league-season)); on a mixed UEFA day the mark is
  unreadable, and 7 July is the first screen a new god-mode season shows.
- Screenshots:
  ![July 2026 calendar at 1600x900, day 7 reads C14C26](images/ux-20261203-calendar-1600.png)
  ![The day-7 cell enlarged](images/ux-20261203-f1-calendar-day7.png)
  ![The same month at 2560x1440](images/ux-20261203-calendar-2560.png)

### F2 — Today's Fixtures paints no AUTO / WATCH instruction line until suggestions unlock

- Issue: https://github.com/waigore/footballsim/issues/1050
- Kind: bug, minor (deviation from [DR-20261127-03](../dr-20261127-03))
- Surface: TODAY'S FIXTURES hub, 1600x900 and 2560x1440.
- What happens: the hub draws no line under the header on a fresh season. The design record
  says "the line under the header is the hint alone: `CLICK A GAME TO SWITCH AUTO / WATCH`
  on a desktop … or `CONTINUE OPENS THE NEXT WATCH` while a watch is pending". The hint is
  only built when `can_suggest` is true (`LeagueSheet.body_hint`), and `can_suggest` is
  `completed_matchdays >= SUGGEST_AFTER_ROUNDS`, so for the opening matchdays the hub paints
  nothing — exactly when a player first meets the `AUTO` buttons and has no way to know that
  clicking a row toggles it.
- Measured: on 9/JUL the list carried six pending rows with `AUTO` chips and the strip under
  the header (design y = 62…78) held no ink; the same is true on the settled 7/JUL day.
- Screenshots:
  ![Hub at 1600x900 with no hint under the header](images/ux-20261203-hub-1600.png)
  ![The header strip enlarged (empty under the title)](images/ux-20261203-f1-hub-header.png)
  ![The hub at 2560x1440](images/ux-20261203-hub-2560.png)

### F3 — Commented on open #970: pending rows keep the kick-off gutter but never print the time, and a settled row prints no `FT`

- Issue: https://github.com/waigore/footballsim/issues/970#issuecomment-7390790062
- Kind: bug (already filed; this run adds a fresh-season frame)
- Surface: TODAY'S FIXTURES, 9/JUL/2026 and 7/JUL/2026.
- What happens: the save holds `kickoff_time` `12:30`, `15:00`, `17:30` for the six Europa
  League Q1 ties on 9 July, yet every pending row reads only `Aluminij · Žilina  AUTO` with
  the reserved gutter left blank. The settled 7 July rows read `Lincoln Red Imps 0 – 0
  Vardar` with no `FT` token, so a settled row and a pending row differ only by the score.
- Screenshots:
  ![Pending rows with a blank left gutter](images/ux-20261203-hub-rows-1600.png)
  ![Settled rows, no FT token](images/ux-20261203-hub-results-1600.png)

## Clean passes worth recording

- **League loop end to end.** Created a season from the wizard, armed `WATCH` on
  `Lincoln Red Imps · Vardar` (Champions League Q1, first leg), pressed CONTINUE, watched the
  match in-client through both halves and took the whistle at `90:00 +03:12`, 0–0 (2 shots
  each, 1–0 on target, xG 0.27–0.15). The full-time card (`FULL TIME`, `0 – 0`, `LRI - VAR`,
  `PRESS SPACE TO RETURN TO THE SEASON`) matches the hub row and the match report.
- **Resume season works.** SYSTEM → MAIN MENU paints `RESUME SEASON` (`ENTER`) as the gold
  door and `ENTER` returns to the hub at the same day (this is the #805 fix).
- **Drawer, TABLES, CALENDAR, STATS, CUPS, TRANSFERS and SYSTEM** all read cleanly at both
  sizes. TABLES starts alphabetically at 0 played with zone bands and the `CLICK A COLUMN TO
  SORT · COLOURED BAND = PLACE` hint; STATS shows `MATCHDAY 1 · 7/JUL/2026 · 40 RESULTS` and a
  goals leaderboard; CUPS lists FA Cup (`7/NOV`, 80 clubs, FIRST ROUND), Carabao
  (`27/JUL`, PRELIMINARY ROUND) and Community Shield (`16/AUG`, FINAL).
- **Type scales with the window.** `CALENDAR` title ink measures 15 px at 1600x900 and 26 px
  at 2560x1440, so nothing here is the `RUB-P1-07` fixed-size failure.
- **Settings and the quit confirm** are unchanged and correct at both sizes: three rows,
  slider and switch take the window, `ESC` hint centered under the QUIT/CANCEL pair.

## Method notes

- The host was shared with two parallel Godot test runs; the match advanced at roughly 1–2×
  real time even with SKIP armed, so the full-time session took ~40 minutes of wall clock.
  That is host contention, not a game-speed finding.
- The game window exited once mid-session without a log line; the save was intact and
  reopened through LOAD LEAGUE, so no data was lost.
- The match HUD's own sizing was not judged, per the skill scope.
