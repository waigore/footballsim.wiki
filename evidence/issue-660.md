# Evidence — issue #660

- Issue: https://github.com/waigore/footballsim/issues/660
- PRs: https://github.com/waigore/footballsim/pull/704 (merged, squash commit 7719c69)
- Platform(s) exercised: sim-side only; desktop and mobile run the same code

## Expected

One house yellow table for every domestic league, with cut-offs that respect each
league's own length: 5/10/15 yellows ban 1/2/3 matches, the fifteen-card step's
cut-off is the league's last scheduled matchday (never a fixed 38), matchday 19
and 32 clamp down for a shorter league, cups and Europe never threshold on an
ordinary yellow, and at the season boundary yellow tallies reset while unserved
bans carry.

## Proof

### Registry and mirror

```text
$ python3 tools/check_availability_constraints.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_availability_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 8 plants, 1 controls, 5 alloy maps
$ python3 tools/check_constraint_ownership... (constraints-all)
8 registries, 72 facts, 0 pending
```

### Suites

```text
$ gd-tools test tests/test_availability_constraints.gd tests/test_availability_fuzz.gd \
    tests/test_season_availability.gd tests/test_season_rollover.gd \
    tests/test_cup_settle.gd tests/test_league_rules.gd
[OK] All 99 test(s) passed.
```

Named checks include a Championship player reaching fifteen on matchday 40 who
still takes the three-match ban, a Bundesliga player banned after five by
matchday 19, a league yellow ban never barring a cup XI, the PL/CH/BL cut-offs
(19/32/38, 19/32/46, 19/32/34), the boundary resetting tallies while keeping the
unserved ban, and every shipped league checking its own length.

### Tier C Alloy

```text
$ python3 tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/availability/model.als \
    --broken-from data/availability_plants.json
alloy: model.als clean and satisfiable; 5 broken variant(s) caught
```

The two new broken variants are `yellow_outside_league` (C-AVAIL-06) and
`fifteen_hardcoded` (C-AVAIL-07).

### Coverage

```text
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (93% vs 80% required)
```

## Notes

- Wiki: Suspensions, Multi-season, Season and Availability constraints updated,
  with design record DR-20261129-12.
- Sim-side only; no new chrome, so desktop and mobile run the same code.
