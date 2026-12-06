# Handball

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | fouls / restarts |
| **Status** | live ([DR-20261122-03](dr-20261122-03), booking and mark by [DR-20261201-05](dr-20261201-05)) |
| **Code** | `scripts/sim/match_engine/match_engine_duels.gd` (`_award_handball`) |

## Trigger

A defender is handballing when his arm stops a **shot in flight**. The engine checks this where blocks are resolved: a defender within **1.75 m** of the ball while `ball.shot_team` is live and the ball is below **1.9 m**.

Each such block is a handball with probability **5.5 %** (`HANDBALL_P`). Around 4–7 blocks per match, that is roughly one handball every second or third game — the rest are legitimate body blocks.

## Decision

| Field position | Restart | Card |
|----------------|---------|------|
| Inside the defender's own penalty area | **Penalty** to the attacking side, taken from the **penalty mark** | **Yellow**; a second yellow when already booked |
| Anywhere else | **Free kick** to the attacking side at the point of contact | None |

The attacking side is `1 - defender.team`; possession flips to it immediately, and the ball's shot state is cleared so a later touch cannot credit the same shot.

The kick is always placed on the penalty mark (`PEN_D` at the defending goal's end, halfway across), never at the contact point — contact only decides the offence. The booking rides the same foul card path, so an already-booked offender is sent off and faces the penalty with his side a man short.

## House rule

This softens the Laws' red for denying a goal. The trigger is a chance block, not a deliberate punch, so outside the box a handball stays a restart only and never books.

## Bookkeeping

- `stats[defender.team]["handballs"]` and `defender.stats["handballs"]` increment.
- Event type `handball` with a commentary line naming the defender; the referee whistles and moves to the spot.
- A box handball writes a `card` event into the engine log, the report and the season book like a foul booking ([Suspensions](suspensions)).
- Goalkeepers are exempt only for a ball they are allowed to catch in their own
  area — never a teammate's kick or direct throw-in, never a re-handle after
  their release, and never outside the area ([DR-20261206-04](dr-20261206-04)).
  A back pass, a teammate's throw-in or a re-handle is an **indirect free kick**
  to the other side, not this penalty path; an eight-second hold is a corner.
- The auto path (Poisson and the synthetic report) stays scoreline-only and never invents a handball.

The restart, mark, card and keeper exemption are [Handball constraints](handball-constraints) (`C-HANDBALL-01..03`); the keeper's own handling set is [Match phase constraints](match-phase-constraints) (`C-PHASE-27..33`).
