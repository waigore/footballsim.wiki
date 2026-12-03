# Injuries

The stamina a body carries into a fixture, and how it drains, is stated once on [Match](match#stamina) ([Stamina constraints](stamina-constraints)); the fatigue-injury roll picks the side's most fatigued outfield player and reads `0.25 + 0.55 × (1 − stamina)`.

In-match law, and the season that carries it. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | availability / substitutions |
| **Status** | live ([DR-20261125-14](dr-20261125-13)) |
| **Code** | `scripts/sim/match_engine_rules.gd` (`_tick_injuries`, `_injure`), `scripts/sim/season_availability.gd` |

## Causes (in match)

| Cause | Rule |
|-------|------|
| Fatigue | One roll every **45 s** of play picks a side with probability **0.6 %**; that side's most fatigued outfield player pulls up with **25 % + 55 % × (1 − stamina)**. |
| Bad challenge | **5 %** of fouls also injure the victim. |

Both feed the same path: tired legs late in the match are the likeliest to break down, so injuries cluster in the second half.

## Consequence (in match)

An injured player **never continues**:

1. He is marked `injured`, counted in `stats[team][\"injuries\"]`, and an `injury` event names him.
2. If the side has a change left **and** a window is available **and** the bench has cover for his role, a substitute comes straight on into his slot (same role, formation slot and position). This spends one of the five changes and one window, exactly as any other change ([C-SUB-04](substitutions-constraints)).
3. Otherwise he leaves and the side plays a man short for the rest of the match.

The substitute is a fresh body at full stamina; the injured player cannot return.

The injury and its replacement are **one** interruption, so the added-time board credits it once ([Added time](added-time), [DR-20261201-07](dr-20261201-07)).

The **report** obeys the same rule, on both paths. A watched match writes only
what the engine did with the bodies still on the pitch, and an auto-simmed one
draws its exits first: no synthetic row — card, goal or assist — names a player
at or after the minute he went off, and a sent-off player is held to it as well.
The season's card and goal totals are read from those rows, so a man who has left
is never credited again. The scoreline is unaffected: the Poisson sample still
owns how many goals there are, and a goal only moves to a player still on.

## Season carryover

A body that goes down in **any** fixture — league, domestic cup or Europe — is
out of the **season**, not only the match
([DR-20261125-14](dr-20261125-14), [DR-20261128-34](dr-20261128-34)). An injury
is body-wide: it keeps the player out of every competition in the calendar until
his return date, while a ban belongs to the competition that booked it
([Suspensions](suspensions)).

| Severity | Days out (hidden) | Share |
|----------|-------------------|-------|
| Knock | 3–9 | 55 % |
| Muscle | 10–28 | 28 % |
| Ligament | 29–84 | 13 % |
| Severe | 85–240 | 4 % |

- The exact day count is **hidden**: the player reads a return in weeks or
  months (`1 WEEK`, `3 WEEKS`, `4 MONTHS`) on the pre-match briefing, and the day
  he is back (`BACK 5/SEP/2026`) on the club and player encyclopedia pages. The
  count and its expected date stay in the save
  (`league_absence.days_left`, `due_on`).
- Each injury carries its own **recovery rate** (0.8–1.2), drawn when it lands.
  Every calendar advance — every Continue that moves the date — heals each open
  injury by the days that passed × its rate: fast healers come back early, slow
  ones late, and no injury ever jumps.
- The return date always follows the live days left. When a tick brings a body
  to its return day, the row is deleted that step and the player is eligible
  again, subject to any ban or registration rule.
- Open injuries are **not cleared at the season boundary**. A body still owing
  days when the season ends stays out into the new season, and the same
  day-based tick keeps running across the boundary until the days reach zero.
- The auto path (Poisson) synthesises injuries at the engine's own rate
  (**22 %** a side per fixture) so an auto-simmed season loses players the way a
  watched one does; the event is graded by the same table.
- An injured player is **unavailable in every competition**: the expected XI
  skips him ([Season — Lineups](season)), and the briefing lists him under `OUT`
  for whichever fixture is next, league or cup. The body-wide and OUT predicates
  are [Availability constraints](availability-constraints).

## Interactions

- Injuries never carry a card: `red` stays false, so no card marker is drawn.
- A side without a keeper is repaired first: a bench keeper comes on (one change, no window), or, with no bench keeper or change left, the highest-`def` remaining on-field outfielder takes the gloves at the next dead ball for no cost. The goal is never left open ([DR-20261201-06](dr-20261201-06)).
- Replay snapshots store the `injured` flag and the injury timer, so a rewind resumes the same injury state.
- A club with fewer than eleven fit bodies fields who it has: the remaining
  slots take the best ruled-out players, so a side kicks off with anywhere from
  seven to eleven. A side with fewer than seven able bodies never kicks off: it
  forfeits 0–3, or two short sides is a 0–0 void with no points, and a side
  knocked below seven mid-match abandons it at once ([DR-20261201-11](dr-20261201-11)).
