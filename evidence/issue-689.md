# Evidence — issue #689

- Issue: https://github.com/waigore/footballsim/issues/689
- PRs: https://github.com/waigore/footballsim/pull/737 (merged)
- Platform(s) exercised: headless Linux (Godot 4.7, gd-tools). Shared sim; desktop
  and mobile build the same code.

## Expected

Every goal in an AUTO fixture's saved score is a goal event, with a scorer who was
still on the pitch at that minute. A side with nobody left never publishes a score
the report cannot attribute. Wiki: [Season](season) (synthetic reports and
outcomes), [Match report constraints](Match-report-constraints).

## Actual before this change

`MatchEvents._draw_goal` asked the picker for a scorer at a drawn minute and gave
up when the picker returned nobody (an empty selection, or every eligible player
had already left by that minute). The saved score is written separately by
`LeagueSeasonSim`, so the scoreline could hold a goal the event list never named.
An empty side asked for 3 goals emitted no goal events.

## Proof

### The draw and the save

- `MatchEvents._draw_goal` now, when the drawn minute leaves nobody on the pitch,
  retries at the latest minute a chosen player was still on (extra-time goals stay
  within 91–120). A goal is dropped only when the whole selection was already off
  by the first minute.
- `MatchEvents.side` passes which half the goal belongs to, so the retry stays in
  the right window.
- `LeagueSeasonSim._record` and `_record_league` reduce the saved score to the goal
  events actually written (`MatchEvents.reduce_score`), so the scoreline and the
  event list always agree.

### Runtime oracle

`MatchReportConstraints.scan("report")` now checks every played fixture: the goal
events on each side must number the saved score (`C-MATCH-14`, tiers A and B).

### Suites

```text
tests/test_match_report_constraints.gd   25 tests pass (goal-count oracle, plants)
tests/test_match_report_fuzz.gd          9 tests pass (Tier B short/empty sides)
tests/test_league_rules.gd               24 tests pass (short side, lone scorer)
impacted tier-1 set                      222 tests pass (373 s)
```

### Formal verification (issue requires it)

- `C-MATCH-14` added to `data/match_report_constraints.json`, its prose mirror
  `data/match_report_constraints.md`, this wiki page, and the ownership map.
- Tier A: `MatchReportConstraints._goal_count` scans every played fixture.
- Tier B: `test_match_report_fuzz.gd` sweeps sizes 0/1/3/5 over 40 seeds — every
  goal names an on-pitch player, a full side never loses a goal, and the reduced
  score equals the goal events.
- Plant `score_without_goal_events` proves the oracle has teeth; the `control_noop`
  must-miss control still passes.

### Checks

```text
python tools/check_match_report_constraints.py --check|--plants|--oracle|--self-test   pass
python tools/check_constraints_all.py --check                                       8 registries, 75 facts, 0 pending
e2e smoke (tools/e2e_smoke.gd)                                                      pass
all-leagues smoke (tools/smoke/all_leagues.gd)                                      pass
```
