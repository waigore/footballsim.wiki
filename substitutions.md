# Substitutions

In-match replacements chosen by each club's AI manager under IFAB limits. Parent: [Match](match). Managers are described in [AI](ai); their tactics board is [Live tactics](tactics).

## Rules (current)

| Rule | Value |
|------|-------|
| Who decides | The club's real manager (`MatchManager`), from fatigue, cards and game state |
| When | At a stoppage (any dead ball), at half-time, or when an injury forces one |
| Limit | **5** changes per side per match (`subs_left`, `SUB_LIMIT`) |
| Windows | **3** stoppages per side (`SUB_WINDOWS`); two changes at the same stoppage share one window |
| Half-time | A free window: changes at the interval do not consume one |
| Who off | The manager's pick — usually the most tired run-out outfielder; defenders are likelier when chasing; booked players carry a small nudge. Never a player already brought on |
| Who on | Bench entry matching the role family when possible; otherwise the best available outfield body |
| Emergency keeper | If no on-field keeper remains and a bench keeper exists, he comes on. This change is exempt from the **window** count (it still spends one of the five), so a side is never left without a keeper |

A substitute inherits the replaced player's role, formation slot and position; stamina resets to 1.0. The engine emits a `substitution` event with the manager's name and the window number.

## Injury changes

An [injured](injuries) player leaves at once. The manager's replacement uses a normal change and a normal window (half-time free). With no change or no window left, the player goes off and the side plays short — the referee does not add a special injury window. Either way he takes no further part: the match report never lists a card, goal or assist for him after the minute he went off.

## Timing

- Managers may change from the second half onward unless an injury forces one earlier.
- There is **no fixed-minute schedule**; the old home 62/71/80 and away 58/68/78 lists are retired.
- A typical match sees two or three changes per side, spread across the second half.

## Out of scope

- Concussion substitutions and additional permanent concussion replacements.
- Extra allotted stoppage for injuries beyond the global second-half added-time formula ([Added time](added-time)).
- Player-triggered substitutions (the viewer watches; it does not manage).
