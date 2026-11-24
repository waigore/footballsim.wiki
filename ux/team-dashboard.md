# UX — Team dashboard

| Field | Value |
|-------|-------|
| **Purpose** | Everything about one club: identity, season, tactics, squad, results, sim record |
| **Entry** | Fixture picker club card (**VIEW CLUB ›**); in-match scoreboard club name; league table row / club chip; a player page's club chip |
| **Exits** | `‹ BACK`/`Esc` → previous page, then out to the picker or match; `✕` |
| **Rules** | None — presentation only. Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Header | Club accent bar, `ABBR · NICKNAME`, club name, stadium · city · manager |
| Season block | Position, points, played, W/D/L, goals for/against, capacity, formation — the open season's row (`SEASON · IN PLAY`) while a save is bound, otherwise the snapshot's (`SEASON · … SNAPSHOT`) |
| Tactical profile | Eight style bars (possession … aggression) from the club's snapshot style |
| Squad | Shirt number, name, position, overall — every row opens the player |
| Results | The club's most recent fixtures with scores: the season's played ones (`RESULTS · SEASON`) while a save is bound, otherwise the snapshot's |
| In Footballsim | Record (P/W/D/L/GF/GA/PTS) and scorer chart, shown only once a match is recorded; in a season the record is already in the season block, so only the season scorer chart is appended |

## Actions

- Squad row → player page; result row → the opponent's page.
- Crumb trail shows the path taken (e.g. `LEAGUE › MUN`).
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No sim matches yet | The in-sim block is absent rather than an empty table |
| Snapshot missing a figure | A dash, never a zero |
| No results yet | The results block says `NO RESULTS YET · PLAY A GAMEWEEK TO START THE RECORD` |

## Platform notes

- Bars scale with the body width; labels stay at 9 units so the numbers remain
  the visual anchor on a phone.
- The header uses the club's own colour lightened for the eyebrow, keeping
  contrast on dark kits.
