# Injuries

The stamina a body carries into a fixture, and how it drains, is stated once on [Match](match#stamina) ([Stamina constraints](stamina-constraints)); the fatigue-injury roll runs only in open play, picks the side's most fatigued outfield player and reads `0.25 + 0.55 × (1 − stamina)`.

In-match law, and the season that carries it. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | availability / substitutions |
| **Status** | live ([DR-20261125-14](dr-20261125-13)) |
| **Code** | `scripts/sim/match_engine_rules.gd` (`_tick_injuries`, `_injure`), `scripts/sim/season_availability.gd` |

## Causes (in match)

| Cause | Rule |
|-------|------|
| Fatigue | One roll every **45 s of open play** — never while a dead ball is waiting to be taken — picks a side with probability **0.6 %**; that side's most fatigued outfield player pulls up with **25 % + 55 % × (1 − stamina)**. The keeper slot, card keeper or stand-in, is never selected. |
| Bad challenge | **5 %** of fouls injure the fouled player when the foul is given; the restart stays the foul's own free kick or penalty. |

Both feed the same path: tired legs late in the match are the likeliest to break down, so injuries cluster in the second half.

## Consequence (in match)

An injured player **never continues** and never returns. One knock is one injury:

1. He is marked `injured`, counted in `stats[team][\"injuries\"]`, and exactly one `injury` event names him. He earns no card, goal or assist at or after the minute he goes off.
2. The replacement follows the same law as any other change: the unused named-bench body in his job group with the highest condition-adjusted overall, or the best unused outfield body when that group is empty. He enters at his own carried condition, not fresh, into the same role, formation slot and position ([Substitutions](substitutions), [C-SUB-04](substitutions-constraints), [C-SUB-08](substitutions-constraints)).
3. An outfielder's replacement spends one change and one window, in the first half too. An open-play knock starts its own stoppage, so it never borrows an earlier window; two knocks spend two. A change or a window is spent only when a body actually comes on.
4. An injured keeper skips the outfield window check: with a change left and an unused bench keeper he comes on at once (one change, no window); otherwise the stand-in takes the gloves at the dead ball for no change and no window ([DR-20261201-06](dr-20261201-06)).
5. With no replacement he leaves and the side plays short for the rest of the match. The single injury line names the real reason — no change left, no stoppage left, or no eligible bench body — and the real headcount, never a hard-coded ten.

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
- The days-out row is drawn **once when the fixture settles**, from the table
  above, seeded from the fixture seed and the player's identity: the same save
  rebuilds the same return. One player gets at most one injury row per fixture
  ([C-AVAIL-14](availability-constraints)).
- The auto path (Poisson) synthesises injuries at the engine's own rate
  (**22 %** a side per fixture) so an auto-simmed season loses players the way a
  watched one does; the event is graded by the same table, and the injured
  player is credited with nothing at or after his exit minute.
- An injured player is **unavailable in every competition**: the expected XI
  skips him ([Season — Lineups](season)), and the briefing lists him under `OUT`
  for whichever fixture is next, league or cup. The body-wide and OUT predicates
  are [Availability constraints](availability-constraints).

## Interactions

- Injuries never carry a card: `red` stays false, so no card marker is drawn.
- A side without a keeper is repaired first: a bench keeper comes on (one change, no window), or, with no bench keeper or change left, the highest-`def` remaining on-field outfielder takes the gloves at the next dead ball for no cost. A foul-injured keeper is covered before the foul's kick is taken. The goal is never left open ([DR-20261201-06](dr-20261201-06)).
- Replay snapshots store the `injured` flag and the injury timer, so a rewind resumes the same injury state.
- A club fields only eligible, fit bodies: an injured or suspended player is
  never fielded as a fallback and never sits on the named bench. With eleven or
  more fit bodies the side fields eleven; with seven to ten it kicks off short
  with every fit body and an empty bench; with fewer than seven it never kicks
  off, forfeiting 0–3 (or a 0–0 void when both are short, with pending bans in
  that competition served one match for both sides). A side knocked below seven
  mid-match abandons at once ([DR-20261217-01](dr-20261217-01),
  [DR-20261201-11](dr-20261201-11)).
