# UX playtest — 2026-12-07

- Platform: desktop Linux (X11 on Xvfb, Mesa llvmpipe), Godot 4.7.2.stable.official.ed1daf0bf
- Build / commit: `5a2fd75f` (`docs(skills): point skill commands at the regrouped tools tree (#1329)`), main @ 2026-12-07
- How: the real game (`scenes/main.tscn`) launched at 1600x900 and at 2560x1440, driven with `xdotool` key and pointer events into the live window and captured with ImageMagick. Every judgement below is from those frames.
- Session: main menu → NEW LEAGUE (England `PREMIER LEAGUE · 1 LEAGUE` + cups, every other nation `NOT IN THIS SAVE`, UEFA on, `GENERATED`) → CREATE SEASON → hub `7/JUL/2026 · 0 OF 519 PLAYED` → drawer → TABLES → CALENDAR → STATS → TEAMS OF INTEREST → SYSTEM → LOAD LEAGUE → English Pyramid save → hub → `WATCH` on Burnley v Swansea City → CONTINUE → pre-match briefing → live match (pause/resume, speed keys, `SKIP`, hover a player) → **Burnley 1–0 Swansea City at 48:48, 2nd half** → the host process ended mid-match → same save reloaded, day completed in-client to `FT 1 – 1`, results board and match report read → CALENDAR `ADVANCE TO DATE` to 15/AUG/2026 → Premier League GW1 fixture list (Manchester City v Manchester United, Arsenal v Crystal Palace, …).
- Sizes: every non-match surface was read at 1600x900 (menu, settings, quit confirm, New League, Load League, hub, drawer, Tables, Calendar, Stats, Teams of Interest, System, pre-match briefing, match report, results). Menu, settings, quit confirm, Load League and the hub were re-read at 2560x1440 in a second launch of the same build; the second instance's process was cut while the drawer/Tables/Calendar re-read was being driven, so those three carry 1600x900 proof only. Type grew with the window on every surface compared (menu doors, settings rows and captions, quit copy, save rows, hub title and rows), and nothing clipped at the large size.

## Findings

### F1 — Away goals read the score the other way round in the match report

- Issue: https://github.com/waigore/footballsim/issues/1339
- Kind: inconsistency (copy)
- Surface: MATCH REPORT, both goal rows of the away column, 1600x900.
- What happens: the report header reads `Milton Keynes Dons 2 – 2 Burton Albion`, but Burton's two goal lines read `IT'S IN! G. Evans scores — Burton Albion 1-1 MK Dons. Level!` and `IT'S IN! Z. Scutt scores — Burton Albion 2-2 MK Dons. Level!`. The commentary builds its scoreline as *scoring club first* (`scripts/sim/commentary/commentary.gd:87`), so a home goal matches the header and an away goal inverts it. Reading down the two columns, the same match is `2-2` on the left and `1-1` / `2-2` with the clubs swapped on the right.
- Why it matters: every other surface in the save — scoreboard, hub, results, the report's own header — fixes home first. The flip makes the away column read as if Burton were at home, and a player following the feed has to re-map the clubs on every away goal.
- Screenshots:
  ![Report header — Milton Keynes Dons 2 – 2 Burton Albion](images/ux-20261207-f1-scoreline-1600.png)
  ![Away goal rows — 'Burton Albion 1-1 MK Dons' and 'Burton Albion 2-2 MK Dons'](images/ux-20261207-f1-away-goals-1600.png)

### F2 — Load League prints every competition instead of the league badge, so identical saves read identically

- Issue: https://github.com/waigore/footballsim/issues/1340
- Kind: inconsistency (spec + de-duplication)
- Surface: LOAD LEAGUE, save rows, 1600x900 and 2560x1440.
- What happens: `UX — League season` specifies one row per save with "its date, status and an active-league badge (`PL`, `LL`, `BL`, `BL2`, `PL+LL`)". The rows instead print the whole competition list — `PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO + NATIONAL LEAGUE` — and nothing else identifies a save. Two saves of the same pyramid and the same season date are therefore identical rows (`English Pyramid · 8/AUG/2026 · IN PROGRESS · PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO + NATIONAL LEAGUE` three times in the list, plus two identical `My League Sim` rows), with no "current" mark and no last-played time.
- Why it matters: the list is the only way back into a save, and a player with two runs of the same set-up cannot tell which row is theirs; the long string also spends the width the badge was meant to save.
- Screenshots:
  ![Two identical English Pyramid rows at 2560x1440](images/ux-20261207-f2-rows-2560.png)
  ![Load League at 1600x900](images/ux-20261207-load-1600.png)

## Watched but not filed

- The settings sheet's caption lines (`PLAYS ON THE MENU AND SETTINGS ONLY`, `0% MUTES THE MENU MUSIC · CROWD IS UNAFFECTED`, `ON SHOWS THE BARS · SCORE AND MATCH CARDS STAY`, the `0`/`100` scale marks) were present in one session and absent in another at the same 1600x900 window; the sheet also drew larger in the second. Not reproducible enough to file — the responsive state that drops them needs a deterministic case first.
- The hub header's `date · n OF m PLAYED` caption was likewise present on some loads and absent on others.
- The match HUD's own sizing was not judged (out of scope).

## Session note (environment)

The host runs four other Godot processes and sat at load average 9–16 on 4 vCPUs. With llvmpipe, the engine advanced ~2 match-seconds per wall second, so a 90-minute match needs ~40 minutes of wall time, and each game process was terminated by the host after 5–20 minutes. The watched fixture therefore reached **48:48 in the second half (1–0)** live, and the remaining fixtures were carried to full time by the game's own CONTINUE (hub `FT 1 – 1`, results board, match report). No sim result was taken from a headless tool.
