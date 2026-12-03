# Substitutions

A substitute enters at his own carried condition, not fresh, so a tired bench body is not a reset ([Match](match#stamina), [Stamina constraints](stamina-constraints)).

In-match replacements chosen by each club's AI manager under IFAB limits. Parent: [Match](match). Managers are described in [AI](ai); their tactics board is [Live tactics](tactics).

## Rules (current)

| Rule | Value |
|------|-------|
| Who decides | The club's real manager (`MatchManager`), from fatigue, cards and game state |
| When | At a stoppage (any dead ball), at half-time, or when an injury forces one |
| Named bench | The match's own cap from the competition rules (nine in the FA Cup, twelve where the regulations allow it); only those players may come on |
| Limit | The match's own changes per side (`subs_left`, `sub_limit`): **5** unless the competition says otherwise |
| Windows | The match's own stoppages per side (`window_limit`): **3** unless the competition says otherwise; two changes at the same stoppage share one window |
| Half-time | A free window: changes at the interval do not consume one |
| Extra-time breaks | Both breaks after 90 and after the first extra period are free: changes there spend no stoppage |
| Who off | The manager's pick — usually the most tired run-out outfielder; defenders are likelier when chasing; booked players carry a small nudge. Never a player already brought on |
| Who on | Bench entry matching the role family when possible; otherwise the best available outfield body |
| Emergency keeper | If no on-field keeper remains and a bench keeper exists, he comes on. This change is exempt from the **window** count (it still spends one of the five), so a side is never left without a keeper |
| Stand-in keeper | With no bench keeper or no change left, the keeper slot is refilled at the next dead ball by the highest-`def` remaining on-field outfielder (ties `phy`, `overall`, shirt number). The promotion spends neither a change nor a window, and the side plays on with ten |

The keeper slot is never empty. The XI names its keeper before kick-off (see [Season — Lineups](season)) and the engine reads the gloves from that slot, not from the card's position, so a stand-in keeper keeps every keeper behaviour: he stands in goal, takes goal kicks and the punt, may handle in his own area, is never a challenge target, is skipped by the fatigue-injury roll, is last in the shootout order and is credited with his saves. His saves use his own card's glove bars. Whenever the slot empties, the bench keeper or the stand-in above fills it ([DR-20261201-06](dr-20261201-06)).

A substitute inherits the replaced player's role, formation slot and position; stamina resets to 1.0. The engine emits a `substitution` event with the manager's name and the window number. At a break the card also names the break (`at the interval`, `at the extra-time break`), as a normal interval change does.

## Extra time bench budget

A competition's own regulations decide what extra time adds. The engine stores one `bench` block per competition (a round may override it) and reads it at match setup. The extra change and/or stoppage is granted only when extra time actually begins, so a round that settles on penalties after 90 grants nothing. Unused changes and stoppages carry into extra time.

| Competition | Named | Changes | Stoppages | Extra time adds |
|-------------|-------|---------|-----------|-----------------|
| FA Cup (FAC) | 9 | 5 | 3 | +1 change, +1 stoppage |
| Carabao Cup (EFLC) | 9 | 5 | 3 | +1 change, +1 stoppage (only rounds that play extra time) |
| Community Shield (CS) | 9 | 5 | 3 | none (penalties after 90) |
| Copa del Rey (CDR) | 12 | 5 | 3 | +1 change, +1 stoppage |
| Supercopa (SCE) | 12 | 5 | 3 | +1 change, +1 stoppage |
| DFB-Pokal (DFBP) | 9 | 5 | 3 | +0 change, +1 stoppage |
| DFL-Supercup (DFLS) | 9 | 5 | 3 | none (penalties after 90) |
| Coppa Italia (CI) | 12 | 5 | 3 | +1 change, +1 stoppage |
| Supercoppa Italiana (SCI) | 12 | 5 | 3 | +1 change, +1 stoppage |
| UEFA Champions/Europa/Conference League | 12 | 5 | 3 | +1 change, +1 stoppage (the leg that can settle the tie) |
| Leagues (default) | 9 | 5 | 3 | none |

The live-tactics board's three-change cap is unchanged: extra time grants bench changes and stoppages, never a fourth board change.

## Injury changes

An [injured](injuries) player leaves at once. The manager's replacement uses a normal change and a normal window (half-time free). With no change or no window left, the player goes off and the side plays short — the referee does not add a special injury window. Either way he takes no further part: the match report never lists a card, goal or assist for him after the minute he went off. A red card or an injury that takes a side below seven on the pitch ends the match at once as an abandon ([Match](match), [DR-20261201-11](dr-20261201-11)); the side off the pitch never keeps a lead.

## Timing

- Managers may change from the second half onward unless an injury forces one earlier.
- There is **no fixed-minute schedule**; the old home 62/71/80 and away 58/68/78 lists are retired.
- A typical match sees two or three changes per side, spread across the second half.

## Out of scope

- Concussion substitutions and additional permanent concussion replacements.
- Extra allotted stoppage for injuries beyond the global second-half added-time formula ([Added time](added-time)).
- Player-triggered substitutions (the viewer watches; it does not manage).

## Constraints

The bench, change and window budget is proved by
[Substitutions constraints](substitutions-constraints); the injury-substitution
window is `C-SUB-04`.
