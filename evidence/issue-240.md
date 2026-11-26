# Evidence — issue #240

- Issue: https://github.com/waigore/footballsim/issues/240
- PRs: https://github.com/waigore/footballsim/pull/250 (merged)
- Platform(s) exercised: headless Godot 4.7.2 season and sheet suites

## Expected

Both German tiers' regulations are encoded (18 clubs, 34 matchdays, 4/1/1
Europe for the Bundesliga, no Europe for 2.BL), the Relegation plays two legs
and settles a level aggregate on penalties, the podium reads `UP` / `PLO` /
`REL`, and the save's membership matches the outcome without starting a second
season.

## Proof

### The tie and the swap

```text
$ gd-tools test tests/test_german_relegation.gd
9 passed, 0 failed
```

The suite builds a fully played BL + BL2 season and reads it back:

- the tie is the 16th (BL) against the 3rd (2.BL), leg 1 at the top-flight
  club's ground and leg 2 at the second-tier club's;
- the same seed settles the same tie (both legs and the winner);
- a level aggregate goes to a shootout, which is deterministic and never
  finishes level;
- the movers are the two promoted, the two relegated and the playoff pair,
  with the 2.BL champion and runner-up named explicitly;
- the swap writes those clubs' tiers into the save (`competition_member` and
  `club.competition_id`), and applying it a second time is a no-op;
- the podium paints a European band of six and two direct drops for the
  Bundesliga, no Europe and two drops for the 2. Bundesliga, and the second
  tier's two promotion places;
- the table bands read `ucl`/`uel`/`uecl`/`playoff`/`relegation` for the
  Bundesliga and `promotion`/`playoff`/`relegation` for 2.BL, while the Premier
  League keeps exactly the bands it had (20th is the drop, 16th is not);
- the tie never runs for a save that runs only one tier or only England.

### No second season

A finished save stays `complete`; reading its podium again after the swap keeps
the same league order and finds the clubs in their new tiers.

### The rest of the suite

```text
$ gd-tools test <impacted selection>
441 passed, 0 failed

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK
```

Patch coverage for the change is 85% against the 80% floor.

## Notes

- Wiki follow-up done: [Season](season) documents the place bands, the two-leg
  playoff with no away goals, the membership swap and the no-rollover rule;
  DR-20261126-14 records the decision.
- The season UI for the tie itself (its own screen and door) is #241; the
  encyclopedia hubs are #243; the match-sim coverage is #242.
