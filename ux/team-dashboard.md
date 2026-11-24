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
| Header | Club accent bar, `ABBR · NICKNAME`, club name, stadium · city · manager; while a league season is open, a `FOLLOW` door (`FOLLOWING`, gold, on the shortlist) beside `‹ BACK`. The door is absent with no save loaded |
| Season block | Position, points, played, W/D/L, goals for/against, capacity, formation — the open season's row (`SEASON · IN PLAY`) while a save is bound, otherwise the snapshot's (`SEASON · … SNAPSHOT`) |
| Tactical profile | Eight style bars (possession … aggression) from the club's snapshot style |
| Squad | Shirt number, name, position, overall — every row opens the player |
| Results | The club's most recent fixtures with scores: the season's played ones (`RESULTS · SEASON`) while a save is bound, otherwise the snapshot's |
| In Footballsim | Record (P/W/D/L/GF/GA/PTS) and scorer chart, shown only once a match is recorded; in a season the record is already in the season block, so only the season scorer chart is appended |

## Actions

- Squad row → player page; result row → the opponent's page.
- `FOLLOW` / `FOLLOWING` marks or unmarks the club on the open season's Teams of
  Interest shortlist — its games then stay on Watch ([Season](season),
  [DR-20261125-09](dr-20261125-09)). A page opened outside a season carries no door.
- Crumb trail shows the path taken (e.g. `LEAGUE › MUN`).
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No sim matches yet | The in-sim block is absent rather than an empty table |
| Snapshot missing a figure | A dash, never a zero |
| No results yet | The results block says `NO RESULTS YET · PLAY A GAMEWEEK TO START THE RECORD` |
| Club followed | The header door reads `FOLLOWING` in gold; with no season open the door is not drawn |

## Platform notes

- Bars scale with the body width; labels stay at 9 units so the numbers remain
  the visual anchor on a phone.
- The header uses the club's own colour lightened for the eyebrow, keeping
  contrast on dark kits.
