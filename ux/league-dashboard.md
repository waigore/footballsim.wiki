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
| Top bar | `‹ BACK`, `✕`, snapshot label | The top bar also carries the global search field, centred and clear of the doors ([UX §Global search](ux#global-search)).
| Header | `PREMIER LEAGUE · 2026-27`, club count and snapshot date. On a phone the title shares the door row and the competition index becomes the header's own strip, so the body keeps the table ([DR-20261128-06](dr-20261128-06)) |
| Crumb trail | Earlier pages; each crumb is a tap target, and a league crumb names its competition |
| Competition index | A chip per competition the database carries: the league being read is the gold badge (no press), every other one opens its own hub ([DR-20261126-01](dr-20261126-01)). On desktop it is the first block of the body |
| Body (scrolls) | League table (every club of this competition, each named in full — [DR-20261128-13](dr-20261128-13)), top scorers, club index, latest results, in-sim scorers when matches exist. Every table names its clubs in full; a name wider than its cell is shortened with an ellipsis |
| Season readings | While a save is open the table, the results (`LATEST RESULTS · SEASON`) and the in-sim scorer chart are the season's own; the real-world top scorers keep `· SNAPSHOT` |
| Footer | Input hint left, snapshot date right; scrollbar at the body's right edge |

## Actions

- Tap a table row, club chip, scorer or result → that club's or player's page.
- Tap another competition's chip → that competition's hub: its own table, scorers, clubs and results. With one competition in the file the index is the single badge for the page being read.
- Wheel / trackpad pan / drag / `W`–`S` / arrows / `PgUp`–`PgDn` / `Home`–`End` scroll; the list is never paginated.
- No hover-only control: every row and crumb is a tap, the footer prints the
  keys, and the body scrolls on touch.

## States

| State | Feedback |
|-------|----------|
| Empty cache | The sheet refuses to open a page it cannot build; the picker still lists clubs |
| No in-sim matches | The in-sim section is absent (not an empty table) |
| No results yet | The results block says `NO RESULTS YET · PLAY A GAMEWEEK TO START THE RECORD` instead of an empty table |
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
