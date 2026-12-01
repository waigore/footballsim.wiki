# Match clock constraints

The clock's named invariants around the end of a period. The machine view is
`data/match_clock_constraints.json`; the repo mirrors this page at
`data/match_clock_constraints.md`, so both move in the same change.

The clock's limit is a floor, not a wall. When a penalty is awarded in a period
it is taken before the whistle, with the clock reading past the limit and the
posted added-time board unchanged. After the kick the period ends at the first
of the ball stopping, the ball going out of play, or any player other than the
defending goalkeeper playing it — there is no rebound follow-up — and a goal
from the kick ends the period with no kick-off. A taker may not play the ball
twice before another player touches it. Only penalties extend a period; every
other pending restart still ends it as before.

## The predicates

| ID | Meaning | Tiers |
|----|---------|-------|
| C-CLOCK-01 | A period never ends while a penalty awarded in it is pending: the whistle waits for the kick, and every awarded penalty produces a penalty_taken event in that period. | A, B, C |
| C-CLOCK-02 | An extended period's end clock is at or after its limit, and the extension never changes the added-time board that was posted when the penalty was awarded. | A, B, C |
| C-CLOCK-03 | After an end-of-period penalty is taken the period ends at the first of the ball stopping, the ball going out of play, or any player other than the defending goalkeeper playing the ball; a goal from that kick ends the period with no kick-off. | A, B, C |
| C-CLOCK-04 | No goal is credited to a penalty taker from his own second touch before another player has touched the ball. | A, B, C |

## Checker

```bash
python tools/check_match_clock_constraints.py --check --print-summary
python tools/check_match_clock_constraints.py --plants --print-summary
python tools/check_match_clock_constraints.py --oracle scripts/sim/match_engine/match_clock_constraints.gd
python tools/check_match_clock_constraints.py --alloy tools/formal/match_clock/model.als
```

Tier A is `MatchClockConstraints.audit(scope, engine)`, dispatched from the
period-penalty path and enabled only in tests. Tier B is
`tests/test_match_clock_fuzz.gd`. Tier C is `tools/formal/match_clock/`; each
broken variant ends a period on a pending penalty, moves the board, or lets a
rebound or second touch score.

The engine keeps the rule in `match_engine_period_penalty.gd`: the clock's
`_tick_clock_end` holds the period open while a penalty is pending or live, and
the end-of-period kick resolves on the strict Law 14 completion rule.

The sim does not model retakes for encroachment or keeper movement; that is an
explicit simplification. See [DR-20261201-08](dr-20261201-08).

Do not carry IDs in `.gd` comments; the registry is the machine view.
