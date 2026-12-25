# UX — Team dashboard

| Field | Value |
|-------|-------|
| **Purpose** | Everything about one club: identity, season, tactics, squad, results, sim record |
| **Entry** | Fixture picker club card (**VIEW CLUB ›**); in-match scoreboard club name; league table row / club chip; a player page's club chip |
| **Exits** | `‹ BACK`/`Esc` → previous page, then out to the picker or match; `✕` |
| **Top bar** | `‹ BACK`, `✕` and the global search field, centred and clear of the doors ([UX §Global search](ux#global-search)) |
| **Rules** | None — presentation only. Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Competition chip | The competition the club plays in, at the top of the page; tap to walk to its hub ([DR-20261126-01](dr-20261126-01)) |
| Header | Club accent bar, `ABBR · NICKNAME`, club name, stadium · city · manager; a manager chip under the competition chip opens his page. The chip reads the current seat: the seated manager's name, or `VACANT · CARETAKER <name>` linking to the caretaker while the club searches, or a club with no seat falls back to its seeded manager ([DR-20261127-09](dr-20261127-09), [DR-20261203-06](dr-20261203-06)); while a league season is open, a `FOLLOW` door (`FOLLOWING`, gold, on the shortlist) beside `‹ BACK`. The door is absent with no save loaded |
| Season block | Position, points, played, W/D/L, goals for/against, capacity, formation — `SEASON · IN PLAY` while the club's competition is in the bound save, `SEASON · NOT IN THIS SAVE` with `—` values for an inactive competition, otherwise the snapshot's (`SEASON · … SNAPSHOT`) |
| Position race | `POSITION · n FIXTURE DAYS` and a chart of the club's place after every day the competition has played ([DR-20261224-03](dr-20261224-03), [DR-20261128-10](dr-20261128-10)). The header band carries `BEST n` top-left, a gold `● NOW` legend and `WORST n` top-right; `POS` sits above the `1` and club-count y ticks; the bottom band reads `DAY 1`, centred `FIXTURE DAYS` and `NOW`. The current place sits in gold after a gold dot at the line's end; the line takes the club's accent colour and draws a dot per played day. The chart is 116 units on desktop and 96 on a compact phone, and every caption is at least 10 units |
| Tactical profile | Eight style bars (possession … aggression) from the club's snapshot style |
| Squad | Shirt number, name, position, overall — every row opens the player. In the shared `FULL` attribute reading ([DR-20261128-20](dr-20261128-20)) the table gains `PAC SHO PAS DRI DEF PHY` after `OVR`, with the `SIMPLIFIED` / `FULL` door under the section head. While a league season is open and somebody is out, the table gains a `STATUS` column: `INJ` or `BAN`; a `BAN` names the competition that serves it (`BAN · CHAMPIONSHIP`), then the day he is back (`BACK 5/SEP/2026`, the league's date form — [UX](ux#date-display)), `BACK AFTER SEASON` when a later season serves it, or `LAPSES AT SEASON END` when it has nowhere to be served. Fit players keep the cell empty; a squad with nobody out keeps the four-column table |
| Academy | `ACADEMY · n YOUTH` directly below `SQUAD` for a non-stub club, read-only. Desktop shows three grade columns — `FACILITIES`, `COACHING`, `MENTORING` — each `n / 5 · WORD` (`1 POOR`, `2 BASIC`, `3 AVERAGE`, `4 GOOD`, `5 ELITE`) with its wrapped one-line meaning, then full-width `GROWTH SPEED`, `DECLINE AFTER PEAK`, `NEW YOUTH POTENTIAL`, `MENTOR BOOST` and `PLAYERS WITH A MENTOR NOW` rows with wrapped values, then the mentor rule note and the what-doesn't-change note. A compact phone stacks each grade as `FACILITIES · n / 5 · WORD` with its meaning and each effect as label over value. Below sits the youth table sorted by potential (`PLAYER`, `ROLE`, `AGE`, `OVR`, `POT`, `PHASE`, `ACTION`) whose rows open the player and carry a touch-safe `PROMOTE` button in the last cell (`LIST FULL` / `TOO YOUNG` when blocked). A club with no youth reads `NO ACADEMY PLAYERS — NEXT INTAKE AT SEASON ROLLOVER`. Omitted for a stub club ([Player development](player-development), [DR-20261208-07](dr-20261208-07), [DR-20261225-07](dr-20261225-07)) |
| Results | The club's most recent fixtures with scores — only games already played: `RESULTS` while a save is bound, otherwise `RESULTS · SNAPSHOT`; an inactive competition reads `NOT SIMULATED IN THIS SAVE` ([DR-20261224-04](dr-20261224-04)) |
| Next fixtures | The fixtures the club still has to play, soonest first — `NEXT FIXTURES` while a save is bound, otherwise `NEXT FIXTURES · SNAPSHOT`, or `NOT SIMULATED IN THIS SAVE` for an inactive competition. One row per fixture: date and `HOME v AWAY`, with the gameweek (`GW 12`) beside the date while a save is open — the snapshot ships its schedule without gameweeks, so that column is absent rather than reading `GW 0`. A fixture ahead never carries a score |
| Season scorers | Shown once the club has simulated scorers, under `SEASON SCORERS`; the old `IN FOOTBALLSIM` prefix is dropped while a save is bound |

## Actions

- Squad row → player page; result row → the opponent's page; a fixture ahead →
  the opponent's page too, so the next game is one tap from the club that plays
  it ([DR-20261125-10](dr-20261125-10)). The manager chip opens his page, which
  reads the same profile the dugout runs on ([DR-20261127-09](dr-20261127-09)).
- `FOLLOW` / `FOLLOWING` marks or unmarks the club on the open season's Teams of
  Interest shortlist — its games then stay on Watch ([Season](season),
  [DR-20261125-09](dr-20261125-09)). A page opened outside a season carries no door.
- Holding the page's own title does the same thing, without leaving the page:
  the same card the season's lists raise ([DR-20261125-12](dr-20261125-12)).
- Crumb trail shows the path taken (e.g. `PREMIER LEAGUE › MUN`).
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No sim matches yet | The in-sim block is absent rather than an empty table |
| Snapshot missing a figure | A dash, never a zero |
| No results yet | The results block says `NO RESULTS YET · PLAY A GAMEWEEK TO START THE RECORD` |
| Not in this save | `RESULTS` and `NEXT FIXTURES` each say `NOT SIMULATED IN THIS SAVE`; the season block reads `SEASON · NOT IN THIS SAVE` with dashes |
| Fewer than two fixture days | The position race has no section and no chart: one played day is a dot, not a race |
| Nothing left to play | The fixtures block says `NO FIXTURES LEFT · THE SEASON IS COMPLETE` (a save) or `NO FIXTURES LEFT · THE SNAPSHOT ENDS HERE` (no save) |
| Club followed | The header door reads `FOLLOWING` in gold; with no season open the door is not drawn |
| Someone out | The squad table carries a `STATUS` column with the kind, the competition a ban is served in, and the day he is back (or `LAPSES AT SEASON END`); a fit player's cell is empty and a squad with nobody out has no status column at all |

## Platform notes

- Bars scale with the body width; chart labels stay at the 10-unit reading
  floor so captions remain legible on a phone.
- Long Academy notes, grade meanings and effect values wrap to their measured
  height instead of trimming with an ellipsis, on desktop and compact phones.
- The header uses the club's own colour lightened for the eyebrow, keeping
  contrast on dark kits.
