# UX — League dashboard

| Field | Value |
|-------|-------|
| **Purpose** | Browse the whole league: table, leaders, clubs, results |
| **Entry** | Fixture picker → **◈ LEAGUE**; in-match bar → **LEAGUE** (or `L`); any club page's league crumb |
| **Exits** | `‹ BACK` / `Esc` (no crumb left) → returns to the picker or the paused match; `✕` |
| **Rules** | None — presentation only. Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Top bar | `‹ BACK`, `✕`, snapshot label |
| Header | `PREMIER LEAGUE · 2026-27`, club count and snapshot date |
| Crumb trail | Earlier pages; each crumb is a tap target |
| Body (scrolls) | League table (20 rows), top scorers, club index, latest results, in-sim scorers when matches exist |
| Season readings | While a save is open the table, the results (`LATEST RESULTS · SEASON`) and the in-sim scorer chart are the season's own; the real-world top scorers keep `· SNAPSHOT` |
| Footer | Input hint left, snapshot date right; scrollbar at the body's right edge |

## Actions

- Tap a table row, club chip, scorer or result → that club's or player's page.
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

## Platform notes

- The sheet draws in design space (main.gd scales it), so `24` is a real tap
  margin on a phone; the body is a 1160-unit document column on desktop.
- On a phone the header shrinks to 136 units and the table keeps the top of the
  screen; the same rows scroll.
