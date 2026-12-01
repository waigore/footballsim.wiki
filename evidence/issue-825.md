# Evidence — issue #825

- Issue: https://github.com/waigore/footballsim/issues/825
- PRs: https://github.com/waigore/footballsim/pull/877 (merged)
- Platform(s) exercised: headless Godot 4.7.2 test harness (desktop + mobile share
  this sim code; the change is match-engine and season-book only, with no UI path).

## Expected

From the issue: a defender who handles a shot in the box is shown a yellow (or
sent off on a second booking), the kick is taken from the penalty mark, a
handball outside the box never books, keepers stay exempt, and the same rules are
proved at tiers A/B/C.

## Proof

### Behaviour (Tier A engine tests)

```text
$ gd-tools test tests/test_handball_constraints.gd tests/test_handball_fuzz.gd tests/test_match_laws.gd

  test_handball_inside_the_box_is_a_penalty_on_the_mark      PASS
  test_handball_in_the_box_books_the_offender                PASS
  test_a_second_handball_yellow_sends_the_offender_off       PASS
  test_handball_outside_the_box_shows_no_card                PASS
  test_a_keeper_handling_in_his_own_area_is_not_a_handball   PASS
  test_seeded_handball_records_match_the_law                 PASS
  test_generated_boxes_place_every_penalty_on_the_mark       PASS
```

### Constraint stack (registry / plants / oracle / Alloy)

```text
$ python tools/check_handball_constraints.py --check --print-summary
3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_handball_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 7 plants, 1 controls, 5 alloy maps
$ python tools/check_handball_constraints.py --oracle scripts/sim/match_engine/handball_constraints.gd
(clean)
$ python tools/check_constraints_all.py --check
12 registries, 148 facts, 0 pending
$ python tools/check_alloy.py --jar alloy.jar --model tools/formal/handball/model.als --broken-from data/handball_plants.json
alloy: model.als clean and satisfiable; 5 broken variant(s) caught
```

## Notes

- Code: `match_engine_duels.gd` (`_award_handball` books the offender in the box
  and always starts the penalty on the mark; keepers are exempt).
- New domain: `HandballConstraints` (`scripts/sim/match_engine/handball_constraints.gd`),
  registry `data/handball_constraints.{json,md}`, plants
  `data/handball_plants.json`, Alloy model `tools/formal/handball/`, checker
  `tools/check_handball_constraints.py`.
- Tests: `tests/test_handball_constraints.gd` (Tier A + plants),
  `tests/test_handball_fuzz.gd` (Tier B), `tests/test_match_laws.gd` (engine).
- Docs / wiki: `docs/handball-constraints.md`; wiki
  [DR-20261201-05](https://github.com/waigore/footballsim/wiki/dr-20261201-05),
  [Handball](https://github.com/waigore/footballsim/wiki/handball),
  [Handball constraints](https://github.com/waigore/footballsim/wiki/Handball-constraints),
  [Open play](https://github.com/waigore/footballsim/wiki/open-play),
  [Restarts](https://github.com/waigore/footballsim/wiki/restarts),
  [Suspensions](https://github.com/waigore/footballsim/wiki/suspensions).
