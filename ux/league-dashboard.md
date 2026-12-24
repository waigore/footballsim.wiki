# UX — League dashboard

| Field | Value |
|-------|-------|
| **Purpose** | Browse the whole league: table, leaders, clubs, results |
| **Entry** | Fixture picker → **◈ LEAGUE** (opens the default competition, the Premier League in the shipped seed); in-match bar → **LEAGUE** (or `L`); any club page's league crumb; another competition's chip on a hub |
| **Exits** | `‹ BACK` / `Esc` (no crumb left) → returns to the picker or the paused match; `✕` |
| **Rules** | None — presentation only. Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Top bar | `‹ BACK`, `✕`. The top bar also carries the global search field, centred and clear of the doors ([UX §Global search](ux#global-search)). |
| Header | `PREMIER LEAGUE · 2026-27`, club count, and while a save is bound the state — `<N> CLUBS · IN PLAY`, `COMPLETE` or `NOT IN THIS SAVE` — with no snapshot label or date; with no save open, the snapshot date. On a phone the title shares the door row and the competition index becomes the header's own strip, so the body keeps the table ([DR-20261128-06](dr-20261128-06)) |
| Crumb trail | Earlier pages; each crumb is a tap target, and a league crumb names its competition |
| Competition index | A chip per competition the database carries: the league being read is the gold badge (no press), every other one opens its own hub ([DR-20261126-01](dr-20261126-01)). On desktop it is the first block of the body |
| Body (scrolls) | League table (every club of this competition, each named in full — [DR-20261128-13](dr-20261128-13)), one top scorers block, club index, latest results. Every table names its clubs in full; a name wider than its cell is shortened with an ellipsis |
| Season readings | While a save is open the table, `TOP SCORERS`, `LATEST RESULTS` and the subtitle state are the save's own; the duplicate `FOOTBALLSIM · IN-SIM SCORERS` block and all snapshot labels are dropped. An inactive competition reads `NOT SIMULATED IN THIS SAVE` in all three blocks; an active league with no goals reads `NO SCORERS YET · PLAY A GAMEWEEK TO START THE RECORD`. Without a save the snapshot keeps its `· SNAPSHOT` labels ([DR-20261224-03](dr-20261224-03)) |
| Footer | Input hint left, `SAVE · <D/MMM/YYYY>` (save clock) right while a save is bound, otherwise the snapshot date right; scrollbar at the body's right edge |

## Actions

- Tap a table row, club chip, scorer or result → that club's or player's page.
- Tap another competition's chip → that competition's hub: its own table, scorers, clubs and results. With one competition in the file the index is the single badge for the page being read.
- Wheel / trackpad pan / drag / `W`–`S` / arrows / `PgUp`–`PgDn` / `Home`–`End` scroll; the list is never paginated.
- No hover-only control: every row and crumb is a tap, the footer prints the
  keys, and the body scrolls on touch.
- An overflowing body leaves 24 design units of clear air past its last item (or past the right edge of the last column when it pans sideways); a fitting body adds nothing and does not scroll, and the scrollbar thumb tracks the padded end ([DR-20261224-07](dr-20261224-07)).

## States

| State | Feedback |
|-------|----------|
| Empty cache | The sheet refuses to open a page it cannot build; the picker still lists clubs |
| No in-sim matches | The in-sim section is absent (not an empty table) |
| No results yet | The results block says `NO RESULTS YET · PLAY A GAMEWEEK TO START THE RECORD` instead of an empty table |
| No scorers yet | An active competition with no goals says `NO SCORERS YET · PLAY A GAMEWEEK TO START THE RECORD` |
| Not in this save | An inactive competition's table, top scorers and latest results each say `NOT SIMULATED IN THIS SAVE`; the subtitle says `NOT IN THIS SAVE` |
| Scrollable | Thin scrollbar appears only when content exceeds the body |
| Narrow strip | When the competition names will not fit one row of a phone's band, the chips fall back to their short names (`2.BL`, `CHAMP`, `NL`) rather than ellipsizing; the strip never takes more than two rows |

## Platform notes

- The sheet draws in design space (main.gd scales it), so `24` is a real tap
  margin on a phone; the body is a 1160-unit document column on desktop.
- On a phone the header is measured from what it draws — the doors, the crumb
  band (or the title), then the competition strip — so it lands about 84 units
  and the table keeps the top of the screen: five club rows at 411 dp, four at
  640 × 360, seven on a 914 × 514 window. The competition index moves into that
  band; the same rows scroll ([DR-20261128-06](dr-20261128-06)).
- A desktop header stays a fixed 168 units with the 34-unit title and the chips
  opening the body.
