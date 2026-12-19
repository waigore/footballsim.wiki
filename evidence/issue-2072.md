# Evidence — issue #2072

- Issue: https://github.com/waigore/footballsim/issues/2072
- PRs: https://github.com/waigore/footballsim/pull/2095 (merged), https://github.com/waigore/footballsim/pull/2111 (merged)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261219-05
- Platform(s) exercised: headless Godot engine (the same match engine runs on
  desktop and mobile; no platform-specific code or UI changed)

## Expected

Once a goal is scored in a watched match or a goal highlight clip, the ball
stays on the turf inside the conceding goal's net for the entire 3.4-second
celebration: the net is 2.1 m deep and 7.32 m wide with a 0.35 m inset from the
drawn back and side netting, the ball rebounds with 0.25 normal restitution and
0.45 tangential damping, the mouth stops at the goal line, and both ends, side
swaps, own goals, end-of-period penalties and goal highlight clips behave the
same way. Penalty shootouts and AUTO scoreline matches are unchanged.

## Proof

### Logs

Live goal trajectory (seed 2072, normal-power shot into the right goal; net
bounds depth `0.00..1.75 m`, lateral `±3.31 m`):

```text
SCORE [1, 0] PHASE goal GOAL {"assist":"","assist_key":"","conceded_by":1,"minute":1,"own_goal":false,"penalty":false,"scorer":"D. Dalot","team":0}
NET bounds: depth 0.00..1.75 m lateral -3.31..3.31 m
T=00.02 tick=  1 ball=(105.65, 37.22, z=0.00) vel=(5.98, 1.79) depth=0.65 lateral=3.22
T=00.12 tick=  7 ball=(105.98, 37.31, z=0.00) vel=(2.64, -0.44) depth=0.98 lateral=3.31  <-- NET REBOUND
T=00.50 tick= 30 ball=(106.49, 37.22, z=0.00) vel=(2.22, -0.37) depth=1.49 lateral=3.22
T=00.73 tick= 44 ball=(106.75, 37.18, z=0.00) vel=(-0.49, -0.15) depth=1.75 lateral=3.18  <-- NET REBOUND
T=01.00 tick= 60 ball=(106.70, 37.16, z=0.00) vel=(-0.25, -0.07) depth=1.70 lateral=3.16
T=01.50 tick= 90 ball=(106.68, 37.16, z=0.00) vel=(0.00, 0.00) depth=1.68 lateral=3.16
T=02.00 tick=120 ball=(106.68, 37.16, z=0.00) vel=(0.00, 0.00) depth=1.68 lateral=3.16
T=02.50 tick=150 ball=(106.68, 37.16, z=0.00) vel=(0.00, 0.00) depth=1.68 lateral=3.16
T=03.00 tick=180 ball=(106.68, 37.16, z=0.00) vel=(0.00, 0.00) depth=1.68 lateral=3.16
CELEBRATION ticks=205 bounces=2 worst_depth=1.75 worst_lateral=3.31 phase=restart breaches=[]
```

Goal highlight clip frames (synthesized clip, seed 2072; goal frames only):

```text
CLIP frames=89 goal_frame=71 scorer=B. Mbeumo
frame= 71 t=5.92 ball=(105.34, 32.19, z=0.00) depth=0.34 lateral=1.81
frame= 72 t=6.00 ball=(105.59, 32.14, z=0.00) depth=0.59 lateral=1.86
frame= 76 t=6.33 ball=(106.56, 31.97, z=0.00) depth=1.56 lateral=2.03
frame= 80 t=6.67 ball=(106.60, 31.88, z=0.00) depth=1.60 lateral=2.12
frame= 84 t=7.00 ball=(106.44, 31.83, z=0.00) depth=1.44 lateral=2.17
frame= 88 t=7.33 ball=(106.35, 31.79, z=0.00) depth=1.35 lateral=2.21
CLIP containment: goal frames inside depth 0.00..1.75 lateral <=3.31; worst depth=1.75 worst lateral=2.21
```

Automated checks:

```text
$ python3 tools/constraints/check.py --all --check
35 registries, 371 facts, 0 pending

$ python3 tools/constraints/check.py --domain match_phase --check --plants --oracle scripts/sim/match_engine/match_phase_constraints.gd --alloy tools/formal/match_phase/model.als
39 predicates, 39 with tiers, 0 deferred, 49 plants, 1 controls, 36 alloy maps

$ CI on PR #2095 (engine + C-PHASE-37): static-lints, constraints-lint, tests (18 suites, 4m19s),
  build, e2e-smoke, ai-bench-report and ux-vlm all passed; patch-coverage gate passed.
$ CI on PR #2111 (renderer shared constant): static-lints, constraints-lint, tests (1 suite, 1m53s),
  build, e2e-smoke, ai-bench-report and ux-vlm all passed; patch-coverage gate passed.
```

No screenshots: this change touches ball physics and the shared goal-depth
constant, not a screen, panel, HUD or control layout (issue UX layouts: N/A).

## Notes

- Code: `GOAL_D = 2.1 m` and the `0.35 m` inset live once in `MatchPitchSheet`;
  the match engine mirrors `GOAL_D` and `PitchPaint` reads it (PR #2111), so the
  drawn net and simulated net share one depth. Scoring-tick clamping, per-tick
  55% rolling, damped back/side rebounds and the goal-line mouth stop are in the
  engine.
- Formal verification: `C-PHASE-37` is in the registry, prose mirrors (repo and
  wiki), plant corpus, and runtime oracle on `goal` (scoring tick) and the
  dedicated `goal_net` per-tick scope. Seeded and unit tests cover both ends,
  side swaps, own goals, end-of-period penalties, angled/full-power shots and
  goal highlight clips.
- Wiki: Match, Open play and Match phase constraints updated; Design Record
  `DR-20261219-05` added and indexed with the Design Changelog.
- Both PRs (#2095 and #2111) are merged; all issue tasks are finished. Ready for
  verification.
