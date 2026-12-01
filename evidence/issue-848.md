# Evidence — issue #848

- Issue: https://github.com/waigore/footballsim/issues/848
- PRs: https://github.com/waigore/footballsim/pull/854 (merged)
- Platform(s) exercised: headless Godot 4.7.2 (Linux), sim only

## Expected

`C-KO-04` gains a Tier A check: the knockout oracle reports the predicate when
the shootout takers break the law — a repeated taker, a keeper kicking before
the last kick, a short side taking an extra kick — and the auto path names
takers from the club's own XI in the same order.

## Proof

### Logs

The oracle, registry, plant corpus and Alloy model:

```text
python tools/check_knockout_constraints.py --check --plants \
    --alloy tools/formal/knockout/model.als \
    --oracle scripts/sim/league/knockout_constraints.gd --print-summary
  4 predicates, 4 with tiers, 0 deferred, 7 plants, 1 controls, 2 alloy maps
python tools/check_constraints_all.py --check
  11 registries, 142 facts, 0 pending
python tools/check_knockout_constraints.py --self-test
  self-test: the knockout registry, plant, oracle and model shapes were caught
```

The impacted suites (tier 1):

```text
gd-tools test --coverage --parallel 4 --timeout 240 \
  tests/test_extra_time.gd tests/test_impact_map.gd \
  tests/test_knockout_constraints.gd tests/test_knockout_decider.gd \
  tests/test_league_cups.gd tests/test_league_europe.gd \
  tests/test_match_phase_constraints.gd tests/test_knockout_fuzz.gd
  92 tests, 0 failed
```

New tests in `tests/test_knockout_constraints.gd`:

```text
test_the_engine_shootout_obeys_the_takers_law      passed
  (a full engine shootout audits green; each side's keeper is last)
test_a_planted_taker_breach_trips_its_predicate    passed
  (a repeated taker is reported as C-KO-04)
test_a_planted_breach_trips_its_predicate          passed
  (plants repeat_taker, keeper_first, short_side_extra are caught;
   the miss control stays green)
```

## Notes

- Tier A is `KnockoutConstraints.scan("shootout", state)`: the taker order is
  best first with the keeper last, every taker takes once before any repeat,
  the planned kick count is the law's short-side limit and no side kicks after
  the shootout is decided. `LeagueSeasonWatch.record_engine` runs it for a
  watched tie that goes to kicks, and `scan("knockout")` checks the auto XI
  order (own XI, keeper last, strength order, unique takers) for every cup tie
  decided on penalties.
- Registry row `C-KO-04` now reads `A, B, C` in `data/knockout_constraints.json`
  and the prose mirrors (`data/knockout_constraints.md`,
  `docs/knockout-constraints.md`, `docs/deferred.md`), with no deferred block.
- Tier B (`tests/test_knockout_fuzz.gd`) and Tier C
  (`tools/formal/knockout/model.als` plus `broken/repeat_taker.als`) are
  unchanged and still green.
