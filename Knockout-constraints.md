# Knockout constraints

The watched knockout tie's decider: the round's own rule decides on the pitch,
the engine owns the result, and every reading of that tie agrees. This page is
the prose view. The machine view is `data/knockout_constraints.json`, and this
file mirrors the wiki page, so both move in the same change.

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | sandbox and tests now; debug builds assert |
| B | Seeded property fuzz | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/knockout/` | CI tier 2, never the merge gate |

## The predicates

| ID | Meaning | Tiers |
|----|---------|-------|
| C-KO-01 | A decided tie's aggregate is the sum of its played leg scores: the engine's watched result is the only one recorded, and no decider goal is drawn a second time. | A, B, C |
| C-KO-02 | A watched deciding leg plays extra time only when its round's rule allows it, takes kicks at ninety only in a round without extra time, never does either in a first leg, and only when the aggregate before it is level. | A, B |
| C-KO-03 | A deciding leg's fixture row and its tie row name the same 120-minute score, extra-time flag, shootout score and winner. | A |
| C-KO-04 | Shootout takers are the players on the pitch at the final whistle, best first with the keeper last, each takes once before any repeat, a short side takes no extra kick, and the auto path names takers from the club's own XI with the same per-taker chance. | B, C |
| C-KO-05 | A round whose rule is host=draw pairs the clubs in draw order with the first club drawn at home; a differing tier never swaps the pairing, so the early FA Cup rounds no longer force the lower division club home. | A, B |
| C-KO-06 | Every installed tie in a round whose rule is host=neutral carries the round's named venue on both its cup tie row and each of its fixture rows. | A, B |
| C-KO-07 | A neutral tie is settled with no home-advantage term: its Poisson home and away multipliers give both clubs the same expected goals as the neutral baseline, and the watched engine turns its home advantage off. | A, B |

## The defects this domain fixes

- **A watched result nobody watched.** A watched cup or continental deciding
  leg used to record the engine's 90-minute score, then re-draw extra time and
  the shootout from the save seed, so the bracket could crown a winner the
  player never saw. The engine now owns the decider: its extra-time goals, its
  shootout tally and its winner land in the fixture row and the tie.
- **Straight-to-pens rounds playing extra time.** A watched Carabao early round
  that ends level used to play extra time, then take kicks, when the round's own
  rule says kicks at full time. The engine gained a straight-to-kicks mode, and
  the watched leg takes kicks at 90 with no extra period and no extra-time bench
  grant.
- **Two shootout laws.** The engine and `LeagueShootout` picked takers and
  chances differently, so an auto tie and a watched tie between the same clubs
  could settle differently. One law (`ShootoutLaw`) now names the takers,
  their order and the chance, and a short side takes no extra kick.
- **Readings that disagreed.** The fixture row stored goals only, so the match
  report could not print pens. The fixture row now carries `pens_home`,
  `pens_away` and `tie_winner`, and the report, the bracket, the Europe reading
  and the podium read them.
- **A forced home side and fake neutrals.** The FA Cup early rounds forced the
  lower-tier club home, and a `neutral` round only changed wiki copy while the
  tie still showed the drawn home club's ground and the sim still gave it a home
  edge. The early rounds now draw first-ball home, and a neutral round stores its
  named venue and strips the home advantage in the Poisson draw and the watched
  engine.

## Plants and dispatch

`data/knockout_plants.json` names every known-defect plant once: `name`,
`expected` `C-*` ids, `scope` and `sql`. A plant flagged `miss` is the must-miss
control: its SQL touches no checked row, so it must never report its id.

The runtime oracle exposes `KnockoutConstraints.scan(scope)` and is dispatched
on the rollover commit through `ConstraintOracles.after("rollover", …)`. The
seeded fuzz lives in `tests/test_knockout_fuzz.gd`. The tier-C Alloy model at
`tools/formal/knockout/` proves the tie and taker law; its broken variants
produce a counterexample on CI tier 2.

## Where the rules live

- The engine decider: `scripts/sim/match_engine/match_engine_decider.gd`.
- The watched record path: `LeagueSeasonWatch.record_engine`.
- The shared shootout law: `scripts/sim/shared/shootout_law.gd`.
- The auto and watched tie settler: `LeagueCupTie.record_auto` and
  `LeagueCupTie.record_engine` (the UEFA state delegates to both).
- Hosting: `LeagueCup.host_order` pairs the clubs and names the host end;
  `LeagueCupTie.install_round` stamps the round's venue on the tie and its
  fixtures; `LeagueCupTie.neutral_modifiers` flattens the Poisson home edge for a
  neutral round and is merged into the one conditions value both scoreline paths
  read; `TestPlants` drives the hosting plants off the fresh
  `competition.rules` row.

## For agents

- Registry: `data/knockout_constraints.json`; mirror: this page.
- Checker: `python tools/check_knockout_constraints.py --check --print-summary`,
  `--plants`, `--oracle scripts/sim/league/knockout_constraints.gd`,
  `--alloy tools/formal/knockout/model.als`.
