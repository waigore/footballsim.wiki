# Evidence — issue #1301

- Issue: https://github.com/waigore/footballsim/issues/1301
- PRs:
  - https://github.com/waigore/footballsim/pull/1332 (merged as 50fcc7c6) —
    desktop tier-0, capture aids, `docs/profiling.md`
  - https://github.com/waigore/footballsim/pull/1351 (merged as 5f8c4934) —
    Android Perfetto, desktop Tracy, wiki `Profiling` page
  - https://github.com/waigore/footballsim/pull/1352 (merged as b5b7fb10) —
    `profile-game` skill
- Wiki: [Profiling](profiling) · [docs/profiling.md](https://github.com/waigore/footballsim/blob/main/docs/profiling.md)
- Platform(s) exercised: macOS desktop (PR 1), Linux desktop (PR 2), both stock
  Godot 4.7.2. Android Perfetto and desktop Tracy verified through their SQL and
  converters against synthetic traces; no `adb` on this machine, so the
  on-device recording is left for the review pass.

## Expected

`tools/profile_desktop.sh <scenario>` on stock Godot 4.7 produces a normalised
`summary.json` + stdout table naming GDScript functions, hitch frames and a
`--compare` before/after diff. `--profile-scenario=` covers the named workloads
in isolated scratch dirs and prints real `DEVICE` / `PERF` lines. The stale
`DAY_MIN` in `tools/league_busy_time.gd` is fixed so the regression probe passes.

`tools/profile_android.sh <scenario>` downloads the official 4.7.x Perfetto
templates, exports without touching the CI `Android Debug` preset, records
`godot` / `godot_scripting` traces and emits the same summary. The optional Tracy
tier does the same for a local desktop build, and a `profile-game` skill lands in
its own skills-only PR.

## Proof

### PR 1 — one command, one report (stock Godot, no build)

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

### PR 1 — busy Continue carries its own phase walls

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

### PR 1 — before/after diff

```
$ tools/profile_desktop.sh live --backend remote --out /tmp/ev_after --compare /tmp/ev_base/summary.json
### Before / after
- wall +0.000 ms (+0.00%)
- p95 -0.101 ms
- frames over 50 ms: 0 -> 0
| function | base ms | cur ms | delta ms | delta % |
| res://scripts/match_scene.gd::10::MatchScene.build | 46.532 | 47.168 | +0.636 | +1.4% |
```

### PR 1 — DAY_MIN regression probe now passes

```
$ godot --headless --path . --script res://tools/league_busy_time.gd
BUSY_TIME day date=2026-01-31 due=52
BUSY_TIME parity day=true next=true count=true rows=true
BUSY_TIME ratio stepped/sync=1.010 base17.3=0.079 limit=1.10
BUSY_TIME OK
```

The all-competition schedule peaks at 52 due fixtures on a Saturday, so the old
`DAY_MIN=100` never matched; `40` does.

### PR 2 — desktop, stock Godot (Linux real run)

`tools/profile_desktop.sh busy-continue` in a fresh worktree after
`godot --headless --import` built the class cache.

```text
## Profile — busy-continue
platform=desktop backend=remote mode=godot wall=59.276s

### Frame health
| frames | p50 ms  | p95 ms   | p99 ms   | max ms   | >16.6 | >50 |
| 9      | 874.981 | 27249.19 | 41051.47 | 44502.04 | 7     | 7   |

### Scenario phases
| phase    | wall ms |
| create   | 42939   |
| continue | 16337   |

### Top functions by self time
| function                                                                 | self ms  | calls |
| res://scripts/data/pl_db.gd::132::PLDatabase.rows                        | 21811.47 | 36907 |
| res://scripts/data/pl_db.gd::153::PLDatabase.execute                     | 13905.64 | 36875 |
| res://scripts/sim/league/fixture_schedule_index.gd::9::...build          | 3221.73  | 24    |
| res://scripts/sim/league/league_season_sim.gd::6::LeagueSeasonSim.fixture| 950.23   | 52    |
| res://scripts/data/pl_repository.gd::176::PLRepository._player_row       | 723.30   | 31620 |

### Worst frames
- frame #1 44502.0 ms (script 34081.2 ms): PLDatabase.rows (17547.17),
  PLDatabase.execute (8837.10), FixtureScheduleIndex.build (2989.65),
  PLRepository._json_field (1566.89)

### Hints
- Continue is sliced through LeagueBusyJob; a spread frame means steady cost
- GDScript dominates (69% of wall); start from the self-time table
- one frame is 50.9x the p50: a chunking stall, not steady throughput
```

Named GDScript functions by self and inclusive time, hitch frames with the
functions inside them, scenario phases and hints are all present. Headless
frames are not frame-capped, which is why the numbers are large; `--windowed` is
the hitch measurement.

### PR 2 — Android remote start path (real process, local substitute)

`collect_remote.py --start-cmd` is the Android remote fallback. Run locally with
a Godot process launched by the command string:

```text
python3 tools/profile/collect_remote.py --scenario live --platform android \
  --port 6099 --start-cmd "godot --headless --path . --remote-debug tcp://127.0.0.1:{port} -- --profile-scenario=live"
=> PROFILE backend=remote frames=34 wall=... functions=0
=> meta {'platform': 'android', 'scenario': 'live', 'seed': 1200,
         'device': 'GenericDevice', 'cpu': '4 cpus'}
```

The server bound first, the command got the substituted port, and the DEVICE
meta came from the game's own line.

### PR 2 — Android Perfetto (converter + SQL, synthetic trace)

`tools/profile/perfetto.py` runs its query against an in-memory SQLite database
with the trace tables (`slice`, `args`, `counter`, `counter_track`), then the
same `summarize.py`:

```text
$ python3 tools/profile/perfetto.py --self-test
perfetto self-test OK
$ python3 tools/profile/summarize.py --run out/run.json --out out
## Profile — busy-continue
platform=android backend=perfetto mode=godot wall=2.500s
| frames | p50  | p95   | p99  | max  | >16.6 | >50 |
| 300    | 7.40 | 18.00 | 18.0 | 91.0 | 12    | 0   |
Top self: res://busy.gd:7:res://busy.gd 85.000 ms (1 call)
Worst frames: frame #1 90.0 ms: res://busy.gd:7:res://busy.gd (85.00)
```

Frame health came from the game's `PERF ... frames=300 p50_ms=7.40 ...` line,
and the top functions and hitch frame came from the trace query.

### PR 2 — desktop Tracy (converter, synthetic csvexport)

```text
$ python3 tools/profile/tracy.py --self-test
tracy self-test OK
$ python3 tools/profile/tracy.py --self-csv self.csv --total-csv total.csv \
    --log game.log --scenario busy-continue --out out
PROFILE backend=tracy functions=2
platform=desktop backend=tracy wall=2.300s
| scripts/league_season_sim.gd:412:LeagueSeasonSim.fixture | 70.000 ms self | 91.000 ms incl | 120 calls |
```

Tracy has no per-frame list, so frame health comes from the game's PERF line and
the run is marked with `backend=tracy`.

### PR 2 — preset safety

`android_export.py --dry-run` patched against the real `export_presets.cfg`
differs in exactly four places; the committed `Android Debug` preset and the
workflow are untouched:

```diff
-advanced_options=false
+advanced_options=true
-custom_template/debug=""
+custom_template/debug="/tmp/Godot_v4.7.2-stable_android_debug.perfetto.apk"
-custom_template/release=""
+custom_template/release="/tmp/Godot_v4.7.2-stable_android_debug.perfetto.apk"
-command_line/extra_args=""
+command_line/extra_args="--profile-scenario=busy-continue --profile-seed=1200"
```

The export path also moves to the run folder. `export()` restores the original
in a `finally` block and then asserts the file matches the original text.

### Self-tests

```text
game_log self-test OK
collect_remote self-test OK
summarize self-test OK
perfetto self-test OK
tracy self-test OK
android_export self-test OK
```

Lints: `lint_docs_words.py` (34 docs ≤ 500), `lint_no_comments.py`,
`lint_tools_hygiene.py`, `lint_dupes.py --base origin/main` all pass.

## Notes

- PR 1 shipped the desktop tier-0 path, the capture aids and the docs.
- PR 2 adds Android Perfetto, the desktop Tracy tier and the wiki `Profiling`
  page (template download, Tracy build, `trace_processor` SQL, emulator vs
  phone).
- PR 3 adds the `profile-game` agent skill and its Cursor/OpenCode/Grok
  facades, skills-only so `skills-isolation` stays green.
- Not run here: a real phone/emulator Perfetto recording and a Tracy build. Both
  need hardware or a long local Godot build; the converters and the shared
  summary are verified above and the acceptance run belongs to the review pass.