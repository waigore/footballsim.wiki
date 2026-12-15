# Added time

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | match clock |
| **Status** | live ([DR-20261201-07](dr-20261201-07)) |
| **Code** | `scripts/sim/match_engine/match_engine_clock.gd`, `match_engine_decider.gd` |

## Stoppage catalog (post-2022)

A referee credits the delays the Laws now measure, once per interruption. The
board then reflects a real half: long when there are goals, knocks, bookings and
subs, short when play rolls through ordinary restarts.

Each of these earns **exactly one** credit when it happens in that half:

| Credit | Rule |
|--------|------|
| Goal celebration | The goal credits; the kick-off that follows never does. |
| Injury | When a player is assessed and leaves or is replaced, the injury credits once — including through its replacement. |
| Card | Yellow, second yellow or red credits when the card is the head of the interruption; the free kick or penalty that follows adds nothing. |
| Substitution | A change that delays the restart credits once. A change that is the injury replacement is the same interruption as the injury, so it does not credit again. |
| Significant restart delay | A held throw-in, goal kick, corner or free kick whose extra hold reaches 2.4 s before that half's board is posted earns one credit — in either half, whatever the score ([DR-20261215-04](dr-20261215-04)). |

**Never credited:** open play, kick-offs, penalties, and routine throw-ins,
corners and free kicks whose hold stays under 2.4 s. A single interruption
credits at most once: a card, injury or substitution at the dead ball already
credits it, so a long hold after one adds nothing; a held restart itself
credits at most once across its 0.3 s steps. Once a half's board is posted at
45:00 or 90:00, held restarts during added time or extra time earn no credit.
A single interruption that awards a card and a free kick or penalty earns
**one** credit, not two.

## First half

The half plays to **45:00** and then its added time. The moment the clock reaches 45:00 the board goes up:

`added[0] = 20s + rand(0…50s) + min(100s, credits × 4s)`

`credits` counts the catalog interruptions earned in that half. First-half added time therefore lands in the **0:20–2:50** range and grows with how much the half was actually held up.

## Second half

`added[1] = 90s + rand(0…90s) + min(120s, credits × 8s)`

The tally is **reset at half time**, and the second-half board is announced when
the clock reaches **90:00**, so only the second half's own credits count.
Second-half added time lands in **1:30–5:00**.

## Extra time

When a tie that must be won reaches extra time, each fifteen-minute period has its own board ([DR-20261129-03](dr-20261129-03)):

- First extra period: `added[2] = 20s + rand(0…40s)` → roughly **0:20–1:00**
- Second extra period: `added[3] = 15s + rand(0…35s)` → roughly **0:15–0:50**

The stoppage tally **resets when extra time begins** and again when the second extra period starts, so neither period inherits the ninety's count (or the other period's). Extra-time boards do not add a stoppage term today; the reset still keeps the clock honest if that ever changes.

## Interactions

- A restart taker never holds play up past the half's limit (`_restart_patience` clamps to `2700 + added[0]` / `5400 + added[1]`).
- A penalty awarded in a period is taken before the whistle: the limit is a floor, not a wall. The clock may read past it and the posted board is unchanged by the wait ([Restarts](restarts), [Match clock constraints](match-clock-constraints), [DR-20261201-08](dr-20261201-08)).
- The broadcast clock reads `45:00 +mm:ss` and `90:00 +mm:ss` once the limit is passed; the half only ends when added time is played out. Extra time reads `91:00–105:00` and `106:00–120:00` the same way.
- The scoreboard label switches to **HALF TIME** / **FULL TIME** in the same tick the half ends.
- A late leading side with time-wasting above 0.25 holds restarts to at least `patience × time-wasting` (see [Restarts](restarts)); crossing 2.4 s shows a referee-watch commentary cue and adds one `significant_restart` credit.

## Constraints

The catalog and the board formulas are
[Added time constraints](added-time-constraints) (`C-ADDED-01..07`). The
extra-time bench grant is [Substitutions constraints](substitutions-constraints)
(`C-SUB-05`). The period extension for a pending penalty is
[Match clock constraints](match-clock-constraints) (`C-CLOCK-01..04`).
