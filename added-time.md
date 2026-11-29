# Added time

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | match clock |
| **Status** | live |
| **Code** | `scripts/sim/match_engine/match_engine_clock.gd`, `match_engine_decider.gd` |

## First half

The half plays to **45:00** and then its added time. The moment the clock reaches 45:00 the board goes up:

`added[0] = 20s + rand(0…50s) + min(100s, stoppages × 4s)`

`stoppages` counts dead-ball interruptions earned in that half — fouls, cards, corners, throw-ins, free kicks, penalties. First-half added time therefore lands in the **0:20–2:50** range and grows with how scrappy the half was.

## Second half

`added[1] = 90s + rand(0…90s) + min(120s, stoppages × 8s)`

The stoppage tally is **reset at half time**: each half earns only its own added time. Second-half added time lands in **1:30–5:00**.

## Extra time

When a tie that must be won reaches extra time, each fifteen-minute period has its own board ([DR-20261129-03](dr-20261129-03)):

- First extra period: `added[2] = 20s + rand(0…40s)` → roughly **0:20–1:00**
- Second extra period: `added[3] = 15s + rand(0…35s)` → roughly **0:15–0:50**

The stoppage tally **resets when extra time begins** and again when the second extra period starts, so neither period inherits the ninety's count (or the other period's). Extra-time boards do not add a stoppage term today; the reset still keeps the clock honest if that ever changes.

## Interactions

- A restart taker never holds play up past the half's limit (`_restart_patience` clamps to `2700 + added[0]` / `5400 + added[1]`).
- The broadcast clock reads `45:00 +mm:ss` and `90:00 +mm:ss` once the limit is passed; the half only ends when added time is played out. Extra time reads `91:00–105:00` and `106:00–120:00` the same way.
- The scoreboard label switches to **HALF TIME** / **FULL TIME** in the same tick the half ends.

## Constraints

The extra-time bench grant is [Substitutions constraints](substitutions-constraints)
(`C-SUB-05`).
