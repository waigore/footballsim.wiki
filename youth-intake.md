# Youth intake

Squads must be replenished and the player pool must have an exit, or a save that
runs season after season fills with the same faces and the free-agent list grows
without bound. Each rollover every club generates **2–8 youth players** into its
**academy**, and ageing **retires** the oldest. The development curve, the
separate academy roster and promotion are [Player development](player-development)
([DR-20261208-07](dr-20261208-07)); retirement is [Multi-season](multi-season).
The screens live in [UX — Transfer hub](transfer-hub).

## Intake

At each rollover, every active non-stub club generates 2–8 youth into its
academy, weighted by reputation. A **new save** also seeds a Season 0 cohort so
academies are populated on Day 1.

| Property | Rule |
|----------|------|
| Count | 2–8 per club, weighted by `reputation` |
| Age | 16–18 |
| Overall | drawn from a tier distribution |
| `roster` | `'academy'`, `squad = 'academy'`, no senior shirt number |
| Contract | **none** — an academy player carries no senior contract |
| Registration | **none** — no senior 25 slot, U21 list or permit until promotion |
| `homegrown_club_id` | the generating club |
| Potential | above the starting overall, scaled by the sum of club Facilities and Coaching |

- Names come from `data/youth_names.json` by nationality, picked
  deterministically — a fixed seed produces the same names.
- **Rollover intake is hemisphere-scoped.** On a two-continent save only clubs in
  the finishing hemisphere's competitions generate youth, so no club intakes
  twice for one season.
- A youth develops on the monthly curve from the day he signs and appears on his
  club's `ACADEMY` hub, not on the senior `SQUAD`
  ([Player development](player-development)).
- **Intake never drops a boy.** Because academy youth claim no senior slot,
  intake cannot overfill the senior list; a club's academy absorbs the whole
  class.

### Potential scaling

Facilities and Coaching have equal weight. Let `F` = Facilities and `C` =
Coaching (each `1..5`):

- `room = clamp((F + C − 2) / 8, 0, 1)`
- `low = round(8 + 14 × room)`
- `high = low + 4`

A new youth's potential starts `+low` to `+high` above his starting overall,
capped at `99`, with a `1 in 25` chance of `+6` more. At `1+1` that is
`+8 to +12`; at `3+3`, `+15 to +19`; at `5+5`, `+22 to +26`. How many youth
arrive in an intake comes from club **reputation**, not these grades.

**CONMEBOL nation floor.** South American youth still keep their nation
potential profile applied as `max(grade_potential, nation_target)`: `80–92` for
Brazil and Argentina, `78–90` for Uruguay, Colombia, Ecuador and Chile, and
`76–88` for Paraguay, Peru, Bolivia and Venezuela.

These figures and grade words are shown to the player in Custom Club Wizard
the Academy step (Step 8) and on the Team Dashboard Academy block
([Player development](player-development), [DR-20261225-08](dr-20261225-08)).

## Promotion

A promoted academy player joins the senior squad with a three-year contract, a
senior shirt, and a domestic and UEFA registration; a U21-exempt call-up uses 0
slots ([Player development](player-development) §Promotion and graduation).

## Graduation and retirement

- **Graduation:** an academy player still unpromoted at **21** gets one AI merit
  check at rollover, then graduates to **free agency** if not promoted, keeping
  academies realistically sized.
- **Retirement:** age 35+ chance `0.4 + 0.15 × (age − 35)`, certain at 40. A
  retiring player frees his contract and every registration and leaves the
  market ([Multi-season](multi-season)).

## What the player reads

A new season's academy shows its intake on the club `ACADEMY` hub with ages,
overall and potential; a promoted player moves to `SQUAD`; a graduated player
becomes a free agent; and the news feed names each promotion.

## For agents

- Code: `scripts/sim/market/youth_intake.gd` (Season 0 cohort and scoped
  rollover), `scripts/sim/market/academy_promotion.gd` (promotion and
  graduation), `scripts/sim/development/` (the curve and potential), the name
  data in `data/youth_names.json`.
- Rules and code by #1358; the theme is #1356.

## South American name pools and potential profiles (DR-20261222-02)

All ten CONMEBOL nations ship dedicated first/last name pools in `data/youth_names.json` and nationality mappings in `YouthIntake`. South American academy intakes also apply nation youth-potential ceiling profiles in `DevelopmentSeed` (80–92 for Brazil and Argentina, 78–90 for Uruguay/Colombia/Ecuador/Chile, 76–88 for Paraguay/Peru/Bolivia/Venezuela) so South American academies reliably produce high-potential teenagers.

## Custom clubs (DR-20261222-04)

A [custom club](custom-clubs) brings its own academy grades (facilities,
coaching, mentoring, each 1–5). Stature fills them in by default (Minnow 1 up to
Giant 5) and any grade the player sets wins. They are written before the new
save's academy is seeded, so the Season 0 cohort and development curves use them
straight away.
