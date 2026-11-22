# Handball

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | fouls / restarts |
| **Status** | live |
| **Code** | `scripts/sim/match_engine_play.gd` (`_award_handball`) |

## Trigger

A defender is handballing when his arm stops a **shot in flight**. The engine checks this where blocks are resolved: a defender within **1.75 m** of the ball while `ball.shot_team` is live and the ball is below **1.9 m**.

Each such block is a handball with probability **5.5 %** (`HANDBALL_P`). Around 4–7 blocks per match, that is roughly one handball every second or third game — the rest are legitimate body blocks.

## Decision

| Field position | Restart |
|----------------|---------|
| Inside the defender's own penalty area | **Penalty** to the attacking side |
| Anywhere else | **Free kick** to the attacking side at the point of contact |

The attacking side is `1 - defender.team`; possession flips to it immediately, and the ball's shot state is cleared so a later touch cannot credit the same shot.

## Bookkeeping

- `stats[defender.team]["handballs"]` and `defender.stats["handballs"]` increment.
- Event type `handball` with a commentary line naming the defender; the referee whistles and moves to the spot.
- Goalkeepers are exempt — handling in their own area is legal, and the block loop never considers them.
