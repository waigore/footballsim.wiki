# Evidence — issue #681

- Issue: https://github.com/waigore/footballsim/issues/681
- PRs: https://github.com/waigore/footballsim/pull/703 (merged)
- Platform(s) exercised: macOS arm64 (headless suite), Alloy 6.2.0 (local pinned jar)

## Expected

A second yellow in one match is a red. A background (AUTO) match report never
shows one player booked twice with no send-off, the player leaves the pitch for
later goals and assists, and the background path and the watched path ban and
accumulate the same way.

## Proof

### The draw

`MatchEvents.side` used to draw cards in one flat loop that only blocked the same
minute and player twice. It now keeps one booking per player and turns the next
into a red marked `second_yellow`, at a later minute, and adds that player to the
exit set so later goals never name him. The watched path marks its second-yellow
red the same way, and the flag is stored in `match_event.second_yellow`.

### Settle parity

Both paths count a second yellow as two yellows and a red through one
`SeasonAvailability.discipline_grade`, so the ban grade (`second_yellow`) and
yellow accumulation agree.

| Check | Result |
|-------|--------|
| `tests/test_match_report_constraints.gd` (registry, plants, oracle) | pass |
| `tests/test_match_report_fuzz.gd` (Tier B seeded corpus) | pass |
| `tests/test_season_availability.gd` (settle fold + accumulation parity) | pass |
| `tests/test_match_laws.gd`, `test_league_rules.gd`, `test_goal_highlights.gd` | pass |
| `test_cup_settle.gd`, `test_league_season.gd`, `test_league_save.gd` | pass |

### Formal verification

The send-off facts join the existing `match-report` domain as `C-MATCH-09`
(a second yellow is a red send-off with an earlier booking and removes the
player) and `C-MATCH-10` (at most one yellow per player), both tiers A, B and C.
The tier-C Alloy model lives at `tools/formal/match_report/`.

```text
$ python tools/check_match_report_constraints.py --check --print-summary
10 predicates, 10 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_match_report_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 9 plants, 1 controls, 2 alloy maps

$ python tools/check_match_report_constraints.py --alloy tools/formal/match_report/model.als
(no output — every tier-C id is declared)

$ python tools/check_alloy.py --jar alloy.jar --model tools/formal/match_report/model.als \
    --broken-from data/match_report_plants.json
alloy: model.als clean and satisfiable; 2 broken variant(s) caught

$ python tools/check_constraints_all.py --check
8 registries, 72 facts, 0 pending
```

## Notes

- Plant probes: `double_booking` (C-MATCH-10) and `second_yellow_with_no_first`
  (C-MATCH-09), beside the domain's existing plants and the must-miss control.
- Alloy broken variants: `double_yellow` and `second_yellow_with_no_first`, each
  producing a counterexample.
