# Evidence — issue #670

- Issue: https://github.com/waigore/footballsim/issues/670
- PRs: https://github.com/waigore/footballsim/pull/700 (merged 2026-11-29)
- Platform(s) exercised: sim-side only (no new chrome). Checker and GDScript
  suites on macOS arm64; Tier C with Alloy 6.2.0 on JDK 21. CI tier 1 (ubuntu)
  runs the registry lint; CI tier 2 (ubuntu) runs the Alloy model.

## Expected

Stand up the availability constraint domain in the market / lineup shape:
suspensions, injuries, the OUT list and the boundary outcome, with a registry
and prose mirror, plants, a Tier A oracle, a Tier B seeded fuzz and a Tier C
Alloy model. The player must never see a wrong OUT list or a ban that never
serves.

## Proof

### Registry and prose mirror

```text
$ python3 tools/check_availability_constraints.py --self-test
self-test: the bad registry, plant, oracle and model shapes were caught
$ python3 tools/check_availability_constraints.py --check --print-summary
5 predicates, 5 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_availability_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 6 plants, 1 controls, 3 alloy maps
$ python3 tools/check_availability_constraints.py --oracle scripts/sim/league/availability_constraints.gd
$ python3 tools/check_availability_constraints.py --alloy tools/formal/availability/model.als
(no output — both exit 0)
```

The plants cover each named predicate (a ban on no known competition, an
injury scoped to one competition, an OUT row that does not apply, a zero-match
ban, an injury that survives the boundary) plus one must-miss control.

### Tier A and Tier B

```text
$ gd-tools test tests/test_availability_constraints.gd tests/test_availability_fuzz.gd tests/test_season_availability.gd
[OK] All 56 test(s) passed.
```

The suite proves a cup ban never empties the league XI, an injury applies in
every competition, the OUT list is the rows that apply, AUTO and WATCH settle
the same events into the same rows against two restored saves, and the boundary
keeps bans (with their matches), clears injuries and empties `league_discipline`.
The Tier B fuzz draws injury and ban masks from a fixed seed and repeats the
scoping, body-wide and OUT invariants across 30 iterations.

### Tier C Alloy

```text
$ python3 tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/availability/model.als \
    --broken-from data/availability_plants.json
alloy: model.als clean and satisfiable; 3 broken variant(s) caught
```

The three broken variants (`ban_leaks`, `injury_scoped`,
`boundary_injury_survives`) each remove one fact and produce a counterexample.

### Coverage and lints

```text
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (85% vs 80% required)
```

`lint_docs_words`, `lint_no_comments`, `lint_arch`, `lint_tools_hygiene`,
`lint_data_ids` and `select_impacted_tests --check-complete` pass.

## Notes

- The domain owns `C-AVAIL-01`…`C-AVAIL-05`; `C-AVAIL-05` cites `C-ROLL-02`
  for the boundary order rather than restating it.
- The yellow cut-off / last-matchday predicates stay on #660. The seam's
  ownership map reserves only `C-AVAIL-01`…`05`, so this domain does not claim a
  predicate the map does not own; they become `C-AVAIL-06` / `C-AVAIL-07` when
  #660 lands.
- The settle and rollover dispatch hook lands with the shared hook in #676.
