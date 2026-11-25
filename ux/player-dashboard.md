# UX — Player dashboard

| Field | Value |
|-------|-------|
| **Purpose** | One player: rating shape, real-world season, career, what he has done in Footballsim |
| **Entry** | Squad row on a club page; **PROFILE ›** on the in-match player card |
| **Exits** | `‹ BACK`/`Esc` → club page (or match); club chip → club page; `✕` |
| **Rules** | None — presentation only. Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Header | Club abbreviation, player name, `CLUB · POSITION · #NUMBER · AGE · NATIONALITY` |
| Summary | Overall, position, role, height, starting XI or bench |
| Attributes | Six bars (Pace…Physical) or five keeper bars (Diving…Speed) |
| Season | Apps, starts, goals, assists, minutes, cards — the 2026-27 snapshot |
| Career | Apps, goals, assists (best effort; a dash where the source has none) |
| In Footballsim | Apps, goals, assists, shots, passes, average rating once recorded. While a season is open it is the save's own line — `IN FOOTBALLSIM · SEASON`: apps, goals, assists, cards (the season keeps no per-match shots or rating) |
| Club chip | Tap to walk to the club page |
| Competition chip | The competition the player's club plays in, under the club chip; tap to walk to that hub ([DR-20261126-01](dr-20261126-01)) |

## Actions

- The club chip and the competition chip are the links out of the page besides back.
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No real-world season line | “No real-world season line in the snapshot — ratings are the game's dataset” |
| No career totals | “No career totals in the snapshot” |
| No sim matches | “No matches recorded yet — play a match to start this ledger” |
| No season line | In a season, a player who has not played reads “No season line yet — he has not played in this save” |

## Platform notes

- Attribute bars use the club colour on the fill, so the page still reads as
  that club's dossier.
- Every number on the page is a snapshot value or a Footballsim value and is
  labelled as such; the sim never silently overwrites the real-world figure.
