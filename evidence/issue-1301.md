# Evidence — issue #1301

- Issue: https://github.com/waigore/footballsim/issues/1301
- PRs: https://github.com/waigore/footballsim/pull/1332 (merged as 50fcc7c6)
- Platform(s) exercised: macOS desktop, stock Godot 4.7.2 (`GODOT_BIN`,
  no custom build) through the tier-0 remote profiler.

## Expected

`tools/profile_desktop.sh <scenario>` on stock Godot 4.7 produces a normalised
`summary.json` + stdout table naming GDScript functions, hitch frames and a
`--compare` before/after diff. `--profile-scenario=` covers the named workloads
in isolated scratch dirs and prints real `DEVICE` / `PERF` lines. The stale
`DAY_MIN` in `tools/league_busy_time.gd` is fixed so the regression probe passes.

## Proof

### One command, one report (stock Godot, no build)

```
$ tools/profile_desktop.sh live --backend remote --out /tmp/ev_base
## Profile — live
platform=desktop backend=remote mode=godot wall=0.206s
### Frame health
| frames | p50 ms | p95 ms | p99 ms | max ms | >16.6 | >50 |
| 34 | 0.418 | 1.192 | 17.964 | 25.956 | 1 | 0 |
### Scenario phases
| phase | wall ms |
| live | 206.000 |
### Top functions by self time
| function | self ms | share | calls |
| res://scripts/view/actor_layer.gd::69::_draw_player | ... | ... | ... |
```

The functions are named `file:line:func`, so an agent reads hotspots straight
from the terminal. Hitches show their top functions per worst frame, and hints
say whether GDScript dominates or the time is outside it.

### Busy Continue carries its own phase walls

```
$ tools/profile_desktop.sh busy-continue --backend remote --out /tmp/pl_busy
[game] DEVICE model=Mac17,2 os=27.2.1 renderer= cpus=10 scenario=busy-continue seed=1200
[game] PERF scenario=busy-continue phase=create edge=end wall_ms=4555 worst_slice_ms=1176 steps=52
[game] PERF scenario=busy-continue phase=continue edge=end wall_ms=1600 date=2026-01-31 slices=40 worst_slice_ms=790 failed=false
### Scenario phases
| phase | wall ms |
| create | 4555.000 |
| continue | 1600.000 |
```

The game prints real `DEVICE` / `PERF` lines, so `tools/android_playtest.sh`
greps match actual output and traces have clean phase markers.

### Before/after diff

```
$ tools/profile_desktop.sh live --backend remote --out /tmp/ev_after --compare /tmp/ev_base/summary.json
### Before / after
- wall +0.000 ms (+0.00%)
- p95 -0.101 ms
- frames over 50 ms: 0 -> 0
| function | base ms | cur ms | delta ms | delta % |
| res://scripts/match_scene.gd::10::MatchScene.build | 46.532 | 47.168 | +0.636 | +1.4% |
```

### DAY_MIN regression probe now passes

```
$ godot --headless --path . --script res://tools/league_busy_time.gd
BUSY_TIME day date=2026-01-31 due=52
BUSY_TIME parity day=true next=true count=true rows=true
BUSY_TIME ratio stepped/sync=1.010 base17.3=0.079 limit=1.10
BUSY_TIME OK
```

The all-competition schedule peaks at 52 due fixtures on a Saturday, so the old
`DAY_MIN=100` never matched; `40` does.

## Notes

PR 1 of the issue's composable plan (desktop tier-0 + capture aids + docs).
Android Perfetto, the desktop Tracy tier and the `profile-game` agent skill are
follow-up PRs 2 and 3.
