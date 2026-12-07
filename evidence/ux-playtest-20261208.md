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
