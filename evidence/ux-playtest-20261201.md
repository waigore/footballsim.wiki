# UX playtest — 2026-12-01 (macOS arm64, 1600x900 + 3024x1964)

- Platform: macOS 27.2 arm64, Godot 4.7.2, desktop build from `0ee43e3`
  (`refactor(market): peel repair floors, release, and shed marks under the soft
  ceiling (#793)`) on `branch orc/daily-ux-playtest-…`, one commit behind
  `origin/main` `9b28390`.
- Method: the real `res://scenes/main.tscn` booted in-engine and driven through
  the game's own input router (`main._input` with genuine `InputEventMouse*` /
  `InputEventKey` objects placed at on-screen coordinates), so every press went
  through the same hit tables a player's click or key press does; frames were
  read from the live viewport at both sizes. The host session was **screen-locked
  for the whole run** — `screencapture` returned "could not create image from
  display" and `ioreg` reported `CGSSessionScreenIsLocked = true` — so no OS
  screenshot or synthetic OS input was possible, and the window's own viewport
  was the only truthful reading surface. This is the same path the 2026-11-30
  desktop run used.
- Session: main menu → `SETTINGS` → quit confirm (`Esc`, cancel) → `START SIM`
  picker (`Esc` back) → `NEW LEAGUE` wizard (UEFA off, `BACK` and `Esc` both
  return to the menu) → `LOAD LEAGUE` (save list) → **league season**: hub
  (`Today's Fixtures`) → left drawer → `TABLES`, `CALENDAR`, `STATS`,
  `TEAMS OF INTEREST`, `TRANSFERS`, `SYSTEM` → encyclopedia league page →
  armed a fixture row `WATCH` → briefing → **one league fixture to full time**
  (`0-1`, goal at 90:00, half-time card at `45:00 +01:20`) → held full-time card
  → `SPACE` back to the hub with the result stored → `SYSTEM` → `MAIN MENU`.
  Every non-match surface was re-shot at 3024x1964 beside its 1600x900 frame.

## Clean passes worth recording

- **League loop end to end.** Arm a fixture row
  ([`WATCH` chip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-hub_watched_row-16.png)), open it, briefing,
  kick off, `4` for 8x, `SKIP` held to the whistle, full-time card, `SPACE`
  returns to the hub with `AVL 2-0 FUL`-style sparkline — here `0-1` with the
  scorer listed under the winning side — and the header counter moves
  `0 OF 423 PLAYED` upward; the goal banner at
  [90:00 `+02:53`](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_goal-16.png) and the
  [full-time card](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_full_time-16.png) both read off the
  same score the hub then stores. Nothing dead-ended.
- **Progress survives leaving the season.** Advanced a day (12 of 458 played),
  `SYSTEM` → `MAIN MENU`, then `LOAD LEAGUE` → the same save reopened at
  `12 of 458`. The session's definition of "leaving" does not lose work.
- **`BACK` at the hub root is inert by design.** `LeagueDoors.can_back` is
  false on the hub, `BACK` paints disabled, and `BACK` / `Esc` / `M` all leave
  the season on the hub rather than ending it — exactly
  [DR-20261125-18](dr-20261125-18) ("BACK is the season's own page history").
  Not filed as a defect.
- **Calendar weekday alignment is correct.** August 2026 opens on a Saturday,
  and `day:2026-08-01` lands in column 6 (the last column) with `02`…`08`
  following left-to-right across the next row. Not a grid bug.
- **The wizard's pinned door works once it is scrolled to.** With the body at
  `max_scroll` the `FIXTURES` / `ADVANCE` rows sit above the pinned
  `CREATE SEASON` bar, the `REAL FIXTURES` and `EVERY DAY` chips take a click,
  and `MORE BELOW` clears at the last row.
- **Empty states read correctly**: `TEAMS OF INTEREST` says "No teams yet —
  search above, or long-press a team name anywhere." with `0 PINNED`; `STATS`
  says "No matchday has been played yet."
- **No clipping or overlap** on the menu, settings, quit confirm, fixture
  picker, pre-match briefing, full-time card, table, calendar, transfers or
  encyclopedia at either size. Full-time card's `PAUSE` / `SIM` / `SKIP` paint
  dead and `PLAY AGAIN` takes the gold underline, as designed.

## Legibility pass (`RUB-P1-07`, non-match chrome, two window sizes)

Measured, not eyeballed. The chrome is laid out in a design space and upscaled:

- 1600x900 → `ChromeDensity.window_points()` `(800, 450)`, `non_match_scale()`
  **1.25**, `TypeDensity` 1.25.
- 3024x1964 → window `(3024, 1648)` (the menu bar clamps the height), viewport
  `1651x900`, `window_points()` `(1512, 824)`, `non_match_scale()` **1.25**,
  `TypeDensity` 2.29.

The scale is **1.25 at every desktop size tested** — 1280x800, 1600x900,
1920x1080, 2560x1440, 3024x1964, 3840x2160 — because `scale_for` clamps to
`maxf(BASE * max(window_points.y, REF_H) / REF_H, BASE, MAX)` and a Retina panel
reports half as many *points* as pixels, so 824 points still sits under the
900-point reference. Everything below is the same finding as open
[#803](https://github.com/waigore/footballsim/issues/803); see F4.

Ink-height measurement of the wizard's `SAVE NAME` caption (a 10-unit line,
which `ChromeDensity.MIN_READ` lifts to the floor) from the two saved frames:

| Window | Caption ink height | Device px per design unit |
|--------|--------------------|---------------------------|
| 1600x900 | 9 px | 1.00 |
| 3024x1964 | 16 px | 1.83 |

So the glyphs do grow in *pixels* when the window grows — that half of
`RUB-P1-07` holds on desktop — but they do **not** grow in *points*: at
`1.25 / 2.0` a 10-unit caption is 6.2 screen points on this panel at both sizes.
That is the #803 defect, already filed, and it is what F4 comments on rather
than duplicating.

## Findings

### F1 — `CREATE SEASON` covers the `FIXTURES` row, so `REAL FIXTURES` is unclickable and clicking it starts a season instead

- Issue: [#804](https://github.com/waigore/footballsim/issues/804)
- Kind: bug
- Surface: `NEW LEAGUE` wizard, every desktop window size tested (1280x720,
  1920x1080, 2560x1440, 3024x1964 all resolve to the same 1280x720 or
  1320.8x720 design viewport, so the same geometry).
- What happens: the wizard's body clips its scroll at the pinned bar, but the
  `FIXTURES` row (`REAL FIXTURES` / `GENERATED`, design `y` 664…704) is drawn
  **inside** the pinned `CREATE SEASON` rect (`y` 668…714, 240x46 at `24,668`),
  so the row peeks out from under the door and no part of it can be hit. The
  measured hit test at the row's centre returns `create`, not `mode:real`; the
  `ADVANCE` row at `y` 716 is wholly past the body's bottom edge and returns
  nothing.
- Why it matters: the row is the only control for `REAL FIXTURES` vs
  `GENERATED`, and the pinned door is painted directly over it — the two
  controls compete for the same pixels. Clicking where `REAL FIXTURES` is drawn
  does not switch the mode; it **creates the season** on the default
  `GENERATED` setting. Confirmed: `calendar_mode` read `generated` before the
  click and the season existed immediately afterwards.
- Screenshots (1600x900 and 3024x1964):
  ![wizard at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-wizard-16.png)
  ![wizard at 3024x1964](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-wizard-30.png)
  ![after clicking where REAL FIXTURES is drawn: a season exists](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f1-click_real_fixtures_created_season-16.png)
- Fixed in [#831](https://github.com/waigore/footballsim/pull/831): the bar
  holds the `FIXTURES` and `ADVANCE` rows with the door, so the door sits below
  the chips and every control answers its own press. Proof on
  [evidence/issue-804](issue-804).

### F2 — `SYSTEM → MAIN MENU` with a live season offers no way back to it; the menu has no `RESUME` door for a season

- Issue: [#805](https://github.com/waigore/footballsim/issues/805)
- Kind: enhancement (inconsistency with the match's own exit)
- Surface: `SYSTEM` sheet → `MAIN MENU`, then the main menu.
- What happens: leaving a season to the menu keeps it loaded
  (`league.season` still `my-league-sim-25`) and its progress is intact, but
  `AppShell.has_match` stays false, so the menu paints the cold-start five-door
  column (`START SIM · NEW LEAGUE · LOAD LEAGUE · SETTINGS · QUIT`) with no
  `RESUME` door and `START SIM` (`ENTER`) as the gold door. The only route back
  is `LOAD LEAGUE` and finding the same save in the list.
- Why it matters: the match has a first-class resume door and a documented
  round trip ([DR-20261126-19](dr-20261126-19)); the season, which is the
  longer-lived thing, does not. A player who takes `MAIN MENU` for a moment is
  shown a cold-start menu and has to navigate the load list to get back to
  where they were — and `NEW LEAGUE` over the live season silently starts a
  second season while the first stays in memory.
- Screenshots:
  ![the fresh hub before leaving](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f2-a_fresh_hub-16.png)
  ![the season System sheet](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-system-16.png)
  ![the menu afterwards: no RESUME door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f2-surf-menu_no_return-16.png)
  ![reopened the only way available: LOAD LEAGUE](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f2-d_reopened_via_load-16.png)

### F3 — Not filed: `BACK` at the hub root is inert

`LeagueDoors.can_back` is false on the hub and `BACK` paints disabled; `BACK`,
`Esc` and `M` all stay on the hub. That is [DR-20261125-18](dr-20261125-18)
exactly ("`BACK` is the season's own page history … stop at its root"), so it
is the specified behaviour, not a defect. Recorded here because a playtest that
does not read the record would file it.

![BACK disabled on the hub root](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f3-hub_back_inert-16.png)

### F4 — Duplicate of open #803: the same contracts live on desktop

- Commented on [#803](https://github.com/waigore/footballsim/issues/803)
  ([comment](https://github.com/waigore/footballsim/issues/803#issuecomment-7288494852))
  with the desktop measurements; no second issue opened.
- Measured on this panel: `non_match_scale()` is 1.25 at 1280x800, 1600x900,
  1920x1080, 2560x1440, 3024x1964 and 3840x2160, so a 10-unit caption is 12.5
  device px = **6.2 screen points** at every one of them, and the `SAVE NAME`
  caption's ink grew 9 px → 16 px in pixels but stayed at the same point size.
  #803 recorded the phone side of the same clamp (`window_points()` reports
  below the 900-point reference, the `maxf` pins the scale at 1.25). This run
  adds the desktop half: a Retina panel reports 824 points at 3024x1648, still
  under the reference, so **the desktop never crosses the clamp either**.
- Not re-filed, and the match HUD's own sizing is out of scope per
  [DR-20261124-03](dr-20261124-03) clause 3.
- Screenshots (the same caption at both sizes):
  ![wizard type at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f4-wizard_type-16.png)
  ![wizard type at 3024x1964](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-f4-wizard_type-30.png)

## Filed issues

| Finding | Issue | Labels |
|---------|-------|--------|
| F1 | [#804](https://github.com/waigore/footballsim/issues/804) | `resolved` (fixed in #831) |
| F2 | [#805](https://github.com/waigore/footballsim/issues/805) | `todo` `enhancement` |
| F3 | not filed (by design, DR-20261125-18) | — |
| F4 | commented on [#803](https://github.com/waigore/footballsim/issues/803) | — |

## Surface index (both sizes)

| Surface | 1600x900 | 3024x1964 |
|---------|----------|-----------|
| Main menu | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-menu-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-menu-30.png) |
| Settings | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-settings-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-settings-30.png) |
| Quit confirm | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-quit_confirm-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-quit_confirm-30.png) |
| Fixture picker | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-picker-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-picker-30.png) |
| New League wizard | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-wizard-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-wizard-30.png) |
| League hub | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-hub-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-hub-30.png) |
| Left drawer | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-drawer-16.png) | — |
| League table | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-table-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-table-30.png) |
| Calendar | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-calendar-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-calendar-30.png) |
| Stats | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-stats-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-stats-30.png) |
| Teams of interest | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-interest-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-interest-30.png) |
| Transfers | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-transfers-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-transfers-30.png) |
| Encyclopedia | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-encyclopedia-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-surf-encyclopedia-30.png) |
| Pre-match briefing | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-prematch-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-prematch-30.png) |
| Match kick-off | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_kickoff-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_kickoff-30.png) |
| Half time card | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_half_time-16.png) | — |
| Full time card | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_full_time-16.png) | [30](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-match_full_time-30.png) |
| Hub after the whistle | [16](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-hub_result_recorded-16.png) | — |

## Later the same day — desktop Linux (1600x900 and 2560x1440)

- Platform: desktop Linux, Godot 4.7.2, commit `cbbc844` (`feat(goal): re-enact AUTO goal clips under the AI`).
- How it was driven: the desktop window, keyboard and mouse, through `tools/launch_game.sh`. Frames below are grabs of that window.
- Session: main menu, settings, New League wizard, a new season ("My League Sim"), the league hub, the table (Compact and Full), the calendar, a played fixture's match report, and the day's results list. Separately, Start Sim → Manchester United vs Manchester City at Old Trafford, watched in the client to the whistle.
- Match to full time: Manchester United 1–0 Manchester City. B. Šeško 44'. Clock at the whistle `90:00 +02:43`. Full-time card held on screen.
  ![full-time card, 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-ft-1600.png)

Menu, settings, the fixture list, the compact table, an empty Teams of Interest page, the pre-match briefing, and the full-time card were readable at the size they were checked. Settings was checked at both window sizes and the type grew with the window. The match broadcast HUD is out of scope ([DR-20261124-03](dr-20261124-03)).

These layout bugs are separate from the type-size clamp already filed as #803.

### L1 — New League piles three captions on one spot

- Issue: [#898](https://github.com/waigore/footballsim/issues/898)
- Kind: bug
- Where: New League wizard, 1600x900 and 2560x1440.
- What happens: above Premier League, the words LEAGUES, ENGLAND, and SAVE NAME occupy the same spot. The name field itself ("My League Sim") is fine. The tiny "GOD-MODE SEASON SETUP" line in the top right is small but still readable, so it is not its own bug.
- Why it matters: the player cannot tell the section heading from the field caption.
  ![wizard at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-wizard-1600.png)
  ![wizard at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-wizard-2560.png)

### L2 — The pinned fixture bar covers the league list, and scrolling draws it twice

- Issue: [#899](https://github.com/waigore/footballsim/issues/899)
- Kind: bug
- Where: New League wizard, both window sizes, and again after scrolling at 1600x900.
- What happens: Real fixtures, Generated, Fixture days, Every day, and Create season are pinned over Serie A and Serie B, so those two leagues cannot be clicked. After a scroll, that same bar is drawn a second time over the next row. The row underneath is clipped: the visible fragment reads like "PETITIONS (2026/27)" where the UEFA competitions heading should be. "MORE BELOW" is a small gold hint and does not reveal a clean list.
- Why it matters: Italy's leagues and the competitions below them are not a list the player can use. This is the pinned bar sitting on the leagues, which is a different overlap from the one fixed in #804 (that one was Create season sitting on the fixture chips).
  ![scrolled wizard, controls drawn twice](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-wizard-scrolled.png)

### L3 — Full league table runs off the right edge

- Issue: [#900](https://github.com/waigore/footballsim/issues/900)
- Kind: bug
- Where: League table, Full, at 1600x900 and 2560x1440.
- What happens: Full repeats the column set three times (played, won, drawn, lost, goals for, goals against, goal difference, points). The third set is cut off at the right edge at both sizes; it stops mid goals-for / goals-against. The group titles Overall, Home, and Away are not readable — only the column letters show. Compact fits one column set and the club names, and is fine.
- Why it matters: Full is the view that is supposed to show home and away, and the player cannot see the end of it or which group a column belongs to.
  ![full table at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-table-1600.png)
  ![full table at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-table-2560.png)

### L4 — Calendar draws the month grid on top of the fixture list

- Issue: [#901](https://github.com/waigore/footballsim/issues/901)
- Kind: bug
- Where: Calendar, July 2026, at 1600x900 and 2560x1440.
- What happens: an empty grid of day boxes sits at the top, with weekday letters only over the right-hand columns (T W T F S). Below that, the day's fixture list is painted on the same lines as the day numbers and the small counts (for example 13 and 14 sit on a Champions League row, and "CUP 2" / "0/2" sit on another). July 2026 starts on a Wednesday, so the letters and the numbers are not in the day cells.
- Why it matters: the player cannot read a date and its matches as one cell.
  ![calendar at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-cal-1600.png)
  ![calendar at 2560x1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-cal-2560.png)

### L5 — A match report is drawn twice and the copy runs off the window

- Issue: [#902](https://github.com/waigore/footballsim/issues/902)
- Kind: bug
- Where: match report for Universitatea Cluj 3–0 Ferencváros, 9 July 2026, at 1600x900.
- What happens: the score and the goal lines are painted twice, side by side. The right-hand copy is cut off at the window edge (the score reads "3 -" and then stops). The left copy has the Play chips. The same goal commentary is repeated down the page.
- Why it matters: the report is the place a player checks who scored, and half of it is off the screen.
  ![match report at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-report-1600.png)

### L6 — The results list clips the away club on the right

- Issue: [#903](https://github.com/waigore/footballsim/issues/903)
- Kind: bug
- Where: the day's results list, 14 July 2026, at 1600x900.
- What happens: the right-hand column of the two-column results grid runs off the window. Sabah's 0–4 win shows the opponent as "Kí" with the rest of the name past the edge. The left column's names, including Žalgiris on the row above, fit.
- Why it matters: a result the player cannot read the away club for.
  ![results list at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261201-linux-results-1600.png)
