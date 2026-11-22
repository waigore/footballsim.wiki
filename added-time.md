# Added time

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | match clock |
| **Status** | live |
| **Code** | `scripts/sim/match_engine_clock.gd` |

## First half

The half plays to **45:00** and then its added time. The moment the clock reaches 45:00 the board goes up:

`added[0] = 20s + rand(0…50s) + min(100s, stoppages × 4s)`

`stoppages` counts dead-ball interruptions earned in that half — fouls, cards, corners, throw-ins, free kicks, penalties. First-half added time therefore lands in the **0:20–2:50** range and grows with how scrappy the half was.

## Second half

`added[1] = 90s + rand(0…90s) + min(120s, stoppages × 8s)`

The stoppage tally is **reset at half time**: each half earns only its own added time. Second-half added time lands in **1:30–5:00**.

## Interactions

- A restart taker never holds play up past the half's limit (`_restart_patience` clamps to `2700 + added[0]` / `5400 + added[1]`).
- The broadcast clock reads `45:00 +mm:ss` and `90:00 +mm:ss` once the limit is passed; the half only ends when added time is played out.
- The scoreboard label switches to **HALF TIME** / **FULL TIME** in the same tick the half ends.
