# Profiling

Find which functions burn CPU and cause hitches. The tools run on desktop and
Android and write the same compact report, so a fix can be measured before and
after without guessing.

Every backend writes four files into the output folder:

| File | Use |
|------|-----|
| `run.json` | raw capture in the shared contract |
| `summary.json` | normalised numbers for agents |
| `summary.md` | the same report for humans |
| `diff.json` | before/after deltas when `--compare` is used |

The native trace (`trace.pftrace` or `trace.tracy`) stays next to them for the
Perfetto and Tracy user interfaces.

## Scenarios

A scenario is a repeatable workload, not normal play. It uses a throwaway save
and cache folder (`user://profile_<pid>_*`), so player saves are never touched.

| Scenario | Workload |
|----------|----------|
| `all-leagues-create` | full all-competitions season creation (build and install) |
| `busy-continue` | walk to a busy multi-league day, then chunked Continue |
| `market-window` | transfer window with AI market ticks and deal churn |
| `match-watch` | live watched match with pitch, HUD and highlights |
| `goal-clip` | cold and warm auto-report goal clip build |
| `live` | normal interactive boot |

List them with `--list-scenarios` on either wrapper.

## Desktop, stock Godot (tier 0)

Needs only Godot 4.7.x (`GODOT_BIN` or `godot` on `PATH`). No custom build.

```bash
tools/profile_desktop.sh busy-continue
tools/profile_desktop.sh busy-continue --windowed      # adds the perf HUD
tools/profile_desktop.sh busy-continue --out /tmp/base
```

The wrapper starts the game with `--remote-debug`, and a small Python collector
drives the engine's built-in script and server profiler. It listens first, so a
fast scenario cannot finish before the debugger connects, and it continues the
first script error instead of stopping there.

Headless runs are not frame-capped, so frame times are throughput numbers.
Use `--windowed` when the question is whether a frame hitches.

## Desktop, Tracy (tier 2, optional)

Tracy shows native and script zones on one timeline, which is the deepest view
for a desktop-only stall. It needs a locally built Godot with Tracy inside:

1. Build Godot 4.7 with `profiler=tracy` following the engine's Tracy page, and
   keep the binary with debug symbols.
2. Install the Tracy tools (`tracy-capture`, `tracy-csvexport`) from the same
   Tracy release.
3. Point the wrapper at them:

```bash
export GODOT_TRACY_BIN=/path/to/tracy-godot
tools/profile_desktop.sh busy-continue --backend tracy
```

The wrapper captures `trace.tracy`, runs `tracy-csvexport` twice (inclusive and
self time), and builds the same report. Tracy has no per-frame list, so frame
health comes from the game's own `PERF` line.

## Android, official Perfetto templates (tier 1)

Needs Godot 4.7.2 to export and `adb` with USB debugging enabled. The wrapper:

1. Downloads `Godot_v4.7.2-stable_android_debug.perfetto.apk` from the Godot
   release into `~/.cache/footballsim-profile` (once).
2. Writes a temporary `export_presets.cfg` that points the `Android Debug`
   preset at that template and bakes the scenario flags into
   `command_line/extra_args`. The committed preset and the CI pipeline are never
   changed, and the original file is restored afterwards.
3. Installs the APK, starts it, records with `record_android_trace`, then
   summarises the trace with `trace_processor`.

```bash
tools/profile_android.sh busy-continue
tools/profile_android.sh busy-continue --mode scripting   # GDScript zones
tools/profile_android.sh busy-continue --device 1A2B3C
```

If the template download fails, download the file by hand from the matching
GitHub release and save it as
`~/.cache/footballsim-profile/Godot_v<version>-stable_android_debug.perfetto.apk`.
`trace_processor` is fetched from `https://get.perfetto.dev/trace_processor`
into the same cache; set `TRACE_PROCESSOR_BIN` to use your own copy.

### Trace modes

| Mode | Category | Overhead | Use |
|------|----------|----------|-----|
| `godot` | `godot` | low | real wall-time numbers |
| `scripting` | `godot` + `godot_scripting` | heavy | short attribution windows |

Always confirm a `scripting` speedup again with `godot` mode. The scripting
window is 6 seconds; the default window is 12 seconds.

### Looking at the trace by hand

Drag the `.pftrace` into <https://ui.perfetto.dev>. Expand the app row and look
for the `Frame time` counter track and the GDScript zones.

The report uses a few SQL queries; these are handy on their own (install
`trace_processor` from <https://get.perfetto.dev>):

```sql
-- frames over 50 ms, worst first
SELECT ts, value * unit_multiplier AS frame_ms
FROM counter JOIN counter_track ON counter.track_id = counter_track.id
WHERE counter_track.name = 'Frame time'
ORDER BY value DESC LIMIT 10;

-- busiest GDScript zones by self time
SELECT s.name, COUNT(*) AS calls, SUM(s.dur) / 1000000.0 AS total_ms
FROM slice s WHERE s.name IS NOT NULL
GROUP BY s.name ORDER BY total_ms DESC LIMIT 20;
```

### Emulator vs phone

An emulator is fine for finding which function is hot and for checking that the
tooling works. It is not a fair wall-time test: the emulator runs on the host
CPU with a different thermal budget. Record final numbers on a physical phone
that is not charging, and use the same device for the before and after runs.

Android 9 and 10 may need `adb shell setprop persist.traced.enable 1` on
non-Pixel devices. Android 11 and newer enable the tracing services by default.

## Android, remote debugger fallback (tier 0)

When Perfetto is unavailable, the stock debugger works over `adb reverse`:

```bash
tools/profile_android.sh busy-continue --backend remote
```

It exports with the installed debug template (no custom template), reverses the
debug port, and starts the app with `--remote-debug`. GDScript functions and
frames come straight from the engine. Use this when you need names quickly and
do not have the Perfetto template yet.

## Reading the report

| Section | What it tells you |
|---------|-------------------|
| Run | platform, backend, mode, seed, device, renderer, wall time |
| Frame health | p50, p95, p99 and worst frame, plus counts over 16.6 ms and 50 ms |
| Scenario phases | the game's own phase walls (build, continue, market days) |
| Top functions by self time | where the CPU actually went |
| Top functions by inclusive time | the outer calls that contain that work |
| Worst frames | the ranked functions inside each hitch frame |
| Hints | plain-English pointers: steady cost vs chunking stall, scripting overhead |

## The four-step loop

1. **Baseline.** `tools/profile_desktop.sh <scenario> --out base/`. Keep
   `base/summary.json`.
2. **Attribute.** Read `summary.md`: top self time, worst frames, hints.
3. **Verify cause.** Change the smallest thing that moves a named function.
4. **Prove it.** Re-run with `--out after/ --compare base/summary.json`.

A wall-time win with no matching function change is noise; re-run before you
believe it.

## Pitfalls

- The first frame in a trace has no previous sample, so it is not reported.
- `godot_scripting` slows the game down by design; never quote its wall time.
- Android frame times include the compositor wait; a slow frame there is not
  always GDScript.
- A fresh profile run discards its scratch save afterwards, so two runs only
  compare cleanly when they use the same seed (`--seed`).

## Related

- Data-access limits: [DR-20261209-03](dr-20261209-03) — UI data doors and the
  cold-open query ceilings that cap how many SQLite queries a surface may run.
- Short in-repo reference: `docs/profiling.md`.
- Code: `tools/profile_desktop.sh`, `tools/profile_android.sh`,
  `tools/profile/` (collectors, converters, `summarize.py`).
- Agent skill: `profile-game`.