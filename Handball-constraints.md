# Handball constraints

Handball is an arm stopping a shot in flight. Where it lands decides the restart
and the card; the keeper is exempt in his own area. The machine view is
`data/handball_constraints.json`; the repo mirrors this page at
`data/handball_constraints.md`, so both move in the same change.

The engine's `_award_handball` builds the record and the oracle judges it: an
inside-the-box offence must award a penalty on the mark and book the offender, an
outside-the-box offence is a restart only, and a keeper's own-area handling is
never punished.

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only (`HandballConstraints`) | on every awarded handball |
| B | Seeded fuzz (`tests/test_handball_fuzz.gd`) | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/handball/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-HANDBALL-01 | Every handball inside the defender's own penalty area awards a penalty placed on the penalty mark, never at the point of contact. | A, B, C |
| C-HANDBALL-02 | Every box handball books the offender: a yellow, or a second yellow send-off when already booked; a handball outside the box never books. | A, B, C |
| C-HANDBALL-03 | A goalkeeper is never the offender of a handball in his own area: his handling there is never punished and never booked. | A, B, C |

## Where the rules live

- The trigger, the restart kinds and the house rule: [Handball](handball).
- The card path: [Open play](open-play).
- What the card costs: [Suspensions](suspensions).

## For agents

- Registry: `data/handball_constraints.json`; mirror: `data/handball_constraints.md`.
- Checker: `python tools/check_handball_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/match_engine/handball_constraints.gd`,
  `--alloy tools/formal/handball/model.als`.
- Domain id `handball`; family token `HANDBALL`. Owns `C-HANDBALL-01…03`. It
  cites none of the season facts and keeps a separate registry.
