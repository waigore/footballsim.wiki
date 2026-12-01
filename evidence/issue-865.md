# Evidence — issue #865

- Issue: https://github.com/waigore/footballsim/issues/865
- PRs: https://github.com/waigore/footballsim/pull/894 (merged)
- Platform(s) exercised: headless Godot 4.7.2 test harness (desktop and mobile
  share this sim code; the change is match-engine and season-book only, with no
  UI path).

## Expected

From the issue:

- One DOGSO geometry at the whistle: victim in the opponents' half, attacking
  progress past the shipped `0.62 × length` band, at most one opponent between
  him and that goal line, **keeper included**. One outfielder plus the keeper is
  not DOGSO.
- Outside the defender's own box, a DOGSO foul is always a straight red and a
  free kick (no chance roll).
- Inside that box, the same geometry is a yellow and a penalty; a prior yellow
  becomes a second-yellow send-off on the existing card path.
- Non-DOGSO fouls keep the ~11% yellow (and second yellow → red).
- AUTO keeps its synthetic card priors; watched DOGSO cards reach the report and
  season book like today's foul cards.

## Proof

### Behaviour (Tier A + engine)

```text
$ gd-tools test tests/test_fouls_constraints.gd tests/test_fouls_fuzz.gd tests/test_match_laws.gd

  test_a_last_man_foul_outside_the_box_is_a_straight_red                PASS
  test_a_last_man_foul_inside_the_box_is_a_yellow_and_a_penalty         PASS
  test_a_second_box_last_man_foul_sends_the_man_off                     PASS
  test_one_outfielder_plus_the_keeper_is_not_a_last_man_foul            PASS
  test_the_keeper_alone_behind_is_a_last_man_foul                       PASS
  test_an_ordinary_foul_never_takes_the_straight_red                    PASS
  test_seeded_foul_records_match_the_law                                PASS
  test_the_clean_registry_reads_four_predicates                         PASS
  test_a_planted_counter_breach_trips_its_predicate                     PASS
  test_the_corpus_holds_a_must_miss_control                             PASS

All 60 test(s) passed.
```

### SEED probe — 8 watched matches with the oracle enabled

```text
$ godot --headless --path . --script res://tools/fouls_evidence_probe.gd
matches=8 fouls=59 foul_cards red=1 yellow=5 breaches=0
```

The watched engine now shows straight reds on last-man fouls (previously ~1 in
10 outside the box and none inside it) and the oracle recorded no breach.

### Constraint stack (registry / plants / oracle / Alloy)

```text
$ python tools/check_fouls_constraints.py --self-test
self-test: the fouls registry, plant, oracle and model shapes were caught
$ python tools/check_fouls_constraints.py --check --print-summary
4 predicates, 4 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_fouls_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps
$ python tools/check_fouls_constraints.py --oracle scripts/sim/match_engine/fouls_constraints.gd
(clean)
$ python tools/check_constraints_all.py --check
15 registries, 166 facts, 0 pending
$ python tools/check_alloy.py --jar alloy.jar --model tools/formal/fouls/model.als --broken-from data/fouls_plants.json
alloy: model.als is clean and satisfiable; 6 broken variant(s) caught
```

### Lints

```text
$ python tools/lint_docs_words.py         All 29 docs ≤ 500 words.
$ python tools/lint_no_comments.py        All 642 in-scope .gd files are comment-free.
$ python tools/lint_arch.py               arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

## Notes

- Code: `match_engine_duels.gd` (`_award_foul` reads the keeper-aware cover and
  applies the one geometry: always-red outside the box, yellow/second-yellow and
  a penalty inside; the ordinary roll is always consumed so the RNG stream is
  stable).
- New domain: `FoulConstraints` (`scripts/sim/match_engine/fouls_constraints.gd`),
  registry `data/fouls_constraints.{json,md}`, plants `data/fouls_plants.json`,
  Alloy model `tools/formal/fouls/`, checker `tools/check_fouls_constraints.py`.
- Tests: `tests/test_fouls_constraints.gd` (Tier A + plants),
  `tests/test_fouls_fuzz.gd` (Tier B), `tests/test_match_laws.gd` (engine).
- Docs / wiki: `docs/fouls-constraints.md`; wiki
  [DR-20261201-12](https://github.com/waigore/footballsim/wiki/dr-20261201-12),
  [Foul constraints](https://github.com/waigore/footballsim/wiki/foul-constraints),
  [Open play](https://github.com/waigore/footballsim/wiki/open-play),
  [Match](https://github.com/waigore/footballsim/wiki/match),
  [Suspensions](https://github.com/waigore/footballsim/wiki/suspensions).
