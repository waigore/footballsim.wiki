# UX — Manager dashboard

| Field | Value |
|-------|-------|
| **Purpose** | One manager: his club, the board his side carries into kick-off, and the temperament that runs the dugout |
| **Entry** | The manager chip under a club page's header; crumb trail back to the club |
| **Exits** | `‹ BACK`/`Esc` → club page; club chip → club page; `✕` |
| **Rules** | [Match AI](match-ai) — the profile's temperament, levers and shape. This page only reads them ([DR-20261127-09](dr-20261127-09)) |

## Regions

| Region | Contents |
|--------|----------|
| Header | Club abbreviation, the manager's name, `CLUB · STADIUM · CITY` |
| Competition chip | The competition his club plays in; tap to walk to that hub ([DR-20261126-01](dr-20261126-01)) |
| Board | `FORMATION` and `MENTALITY` — the two figures `Tactics.from_team` hands the match, so the page cannot disagree with kick-off |
| Temperament | Five bars, `REACTIVE`, `STUBBORN`, `RISK`, `PATIENCE`, `SUB STYLE`, on the same 0–100 scale the player page uses, then his one-line trait in the note under them |
| Preferred levers | The levers his profile lists, in caps and dot-separated — what he reaches for when he changes the game |
| Club chip | Tap to walk back to the club page |

## Actions

- The club chip and the competition chip are the links out of the page besides back.
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No authored temperament | The page keeps the name, club and board, and says `NO TEMPERAMENT RECORDED · THIS CLUB PLAYS THE LEAGUE'S DEFAULT` — it never draws a made-up bar |
| Snapshot club | The five leagues outside the Premier League ship a real manager name and no temperament; the page reads the name and the note, nothing else |

## Platform notes

- The bars are the page's own reading, not the club's tactical profile: they come
  from the manager's profile, so a phone and a desktop draw the same five.
- The levers line is one note, never a wrapping paragraph, so the block below it
  keeps its place on the touch pitch.