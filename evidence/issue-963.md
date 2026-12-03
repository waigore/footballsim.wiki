# Evidence — issue #963

- Issue: https://github.com/waigore/footballsim/issues/963
- PRs: https://github.com/waigore/footballsim/pull/988 (merged `992a0d3`)
- Platform(s) exercised: Linux headless (Godot 4.7.2); shared sim, no UI-only path.

## Expected

Every fixture carries one named condition that the auto scoreline and the watched
match both price; a neutral final is flattened the same on both paths; the census
and the envelope pass with weather on; `docs/deferred.md` moves weather out of
Match Out; the `conditions` registry and prose mirror agree.

## Proof

### Logs

Registry and ownership pass:

```text
$ python tools/check_conditions_constraints.py --check --print-summary
6 predicates, 6 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_constraints_all.py --check
16 registries, 183 facts, 0 pending
```

Conditions oracle and resolver:

```text
$ gd-tools test tests/test_conditions_constraints.gd
8 passed
```

Weather-weighted envelope (clear and weather both inside every band and the
pre-tune 1X2 drift gate):

```text
$ gd-tools test tests/test_poisson_model.gd tests/test_census_stats.gd
28 passed
```

Impacted league and engine suites:

```text
$ gd-tools test tests/test_finishing.gd tests/test_match_laws.gd tests/test_extra_time.gd ...
143 passed
$ gd-tools test tests/test_league_cups.gd tests/test_league_europe.gd tests/test_league_season.gd ...
126 passed
$ gd-tools test tests/test_goal_highlights.gd ... tests/test_pre_match.gd ...
256 passed
```

## Notes

- The resolver is pure over the save seed, fixture id and kickoff; the oracle
  walks the call sites and re-prices a planted literal.
- The watched bundle and the auto model are both built from
  `LeagueCupTie.conditions_for`, which merges the neutral flatten into the same
  value.
- The census mixes the ladder across the seed grid and compares dispersion against
  the grid's λ mixture; the heavy census run is the tier-2 workflow.
