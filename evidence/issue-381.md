# Evidence — issue #381

- Issue: https://github.com/waigore/footballsim/issues/381
- PRs: (this pass)
- Platform(s) exercised: macOS arm64 desktop at 1600x900 (windowed run, viewport
  read-back, driven through the scene's own `_skip()`); headless for the suites
  and the sim-only smoke.
- Build: `fix(match): SKIP runs the match on to the next whistle` on
  `orc/implement-feature-agent-1/20261127T195153798777Z`.

## Expected

- One `SKIP` press gets the match a meaningful distance on, not two seconds.
- The door says what it is doing while it does it.
- The run can be stopped, and it never freezes the broadcast.
- A finished match still refuses the door.

## Proof

### The press

A run armed at `3:27` (clock 206.9 s) with one real press of the bar's door.
A handful of frames later the status line reads `SKIPPING · TO HALF TIME`, the
door reads `STOP`, and the clock has already run from `3:27` on to `3:38`: the
press advanced the match instead of nudging it.

![The bar with STOP lit and the status line reading SKIPPING · TO HALF TIME](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-381-skip-running-1600.png)

### The arrival

The same run, unstopped, arrived at the half-time whistle:

```
PRESS    clock=206.9  armed=true   status=SKIPPING  ·  TO HALF TIME  door=STOP
MID      clock=277.0  armed=true   status=SKIPPING  ·  TO HALF TIME
ARRIVED  clock=2701.0 phase=half_time armed=false frames=1848 wall=78.7s
AFTER    status=HIGHLIGHTS  ·  SIMMING 24x  door=SKIP
SECOND PRESS armed=false status=HIGHLIGHTS  ·  SIMMING 24x door=SKIP clock=2701.0
```

2,501 s of match (42 minutes) in 78.7 s of wall clock, the clock racing at about
30 fps throughout, and the door and status line back to `SKIP` /
`HIGHLIGHTS · SIMMING 24x` on arrival. The second press at the half-time break
did nothing, which is the break refusing the door rather than arming a skip.

![The same HUD after arriving at half time, the door back to SKIP](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-381-skip-arrived-1600.png)

### The suites

`tests/test_match_mode.gd` pins the run to the next whistle, the per-frame
budget (one skip frame never runs a whole match minute), the second press
stopping it, `PAUSE` stopping it, a finished match and a break refusing it, and
the state line and door words. The tier-1 impacted set (14 suites, 250 tests)
passes with 91% patch coverage; the sim-only smoke still reaches full time
(`SMOKE OK MUN 0-3 MCI seed=1000 ticks=339414 wall=63.8s`).
