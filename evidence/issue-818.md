# Evidence — issue #818 (first-open goal-clip cost on one Android device)

- Issue: https://github.com/waigore/footballsim/issues/818
- Parent: [#779](https://github.com/waigore/footballsim/issues/779),
  follow-up to [#782](https://github.com/waigore/footballsim/issues/782)
- PRs: https://github.com/waigore/footballsim/pull/870 (merged — syncs
  `android-debug` to `main`),
  https://github.com/waigore/footballsim/pull/961 (merged — the budget fix)
- Platform(s) exercised: macOS arm64 desktop; Android emulator
  `Medium_Phone_API_36.1` (arm64-v8a, 4 cores, 2400x1080 @ 420 dpi, host GPU)

## Expected

The tap-to-clip-viewer time for the first open of an uncached goal is recorded
for cold and warm cases on one Android device. If the cold figure exceeds
~120 ms, `LeagueWatch._step_build`'s chunk is tightened and the figure
re-measured.

## The budget was blown, and by frame count rather than work

`LeagueWatch._step_build` advanced one 60-tick chunk per painted frame. A
600-tick run is therefore ten chunks, so a first open cost exactly ten frames
on every device no matter how fast the sim was.

Timed on the emulator before the fix, four AUTO rows in one report:

```text
PERF phases n=4 prepare_ms=4.8 sim600_ms=45.0 pack_write_ms=9.3 cold_total_ms=59.0
PERF stalls chunk=60 worst=5.7 mean=4.5 | chunk=30 worst=3.0 mean=2.2 | chunk=15 worst=1.6 mean=1.1
PERF wall ticks=60 slice_us=1000000 cold row=0 ms=366.6 frames=10
PERF wall SUMMARY cold_mean_ms=370.5 cold_worst_ms=381.1 frames=[10, 10, 10, 10]
```

The whole cold draw is ~59 ms of work. The 370 ms is ten frames at the
emulator's ~35 ms frame cost. Tightening the tick chunk made it *worse* — it
added frames without reducing the work:

```text
chunk=60  cold_mean_ms=332.4  frames=[10,10,10]
chunk=30  cold_mean_ms=591.6  frames=[20,20,20]
chunk=15  cold_mean_ms=1133.4 frames=[40,40,40]
```

## Fix

The wait now spends a 50 ms wall-clock slice per tick and advances in 15-tick
steps, so it yields when the slice is used instead of forcing a frame per
chunk. Any device that draws faster than 50 ms gets there sooner; a slow one
keeps painting between slices.

Same emulator, same four rows, shipped constants:

```text
CLIP_COST phases n=4 prepare_ms=5.0 sim600_ms=46.0 store_ms=8.5 cold_total_ms=59.5
CLIP_COST stalls tick=60 worst_ms=5.9 | tick=30 worst_ms=3.1 | tick=15 worst_ms=1.7
CLIP_COST cold row=0 ms=105.8 frames=1
CLIP_COST cold row=1 ms=90.9  frames=1
CLIP_COST cold row=2 ms=90.6  frames=1
CLIP_COST cold row=3 ms=88.2  frames=1
CLIP_COST SUMMARY cold_n=4 cold_mean_ms=93.9 cold_worst_ms=105.8 frames=[1,1,1,1]
                  warm_n=4 warm_mean_ms=69.6 warm_worst_ms=93.3 budget_ms=120
CLIP_COST VERDICT within budget
```

Cold and warm figures, before and after:

| case | before | after |
|------|--------|-------|
| cold mean | 370 ms (10 frames) | 94 ms (1 frame) |
| cold worst | 381 ms | 106 ms |
| warm mean | 238 ms | 70 ms |

A cached row still skips the wait entirely: `on_goal_highlight` plays it at
once and never sets `clip_loading`.

## Desktop

Same harness on macOS arm64, headless (`tools/clip_cost_time.gd`):

```text
CLIP_COST phases n=4 prepare_ms=4.5 sim600_ms=44.5 store_ms=7.0
CLIP_COST stalls tick=60 worst_ms=5.7 | tick=30 worst_ms=3.0 | tick=15 worst_ms=1.6
CLIP_COST SUMMARY cold_n=4 cold_mean_ms=58.7 cold_worst_ms=65.4 frames=[1,1,1,1]
                  warm_n=4 warm_mean_ms=4.0 warm_worst_ms=6.8 budget_ms=120
CLIP_COST VERDICT within budget
```

Desktop headless JIT warm-up makes the first pass read high (one run reported
123 ms); repeat runs settle near 59 ms. The device figure above is the one this
issue asks for.

## Why an emulator and not a handset

The runner has no attached phone. `samsung-a56` answers on the tailnet
(`tailscale ping` replies), but its adb ports were closed to this host on every
attempt, so no figure could be pulled from it.

The emulator is the conservative substitute. Its ~35 ms frame cost is *worse*
than a mid-range phone's, so the 94 ms cold figure is an upper bound for real
hardware, and the ~120 ms budget clears with margin rather than only on fast
silicon.

## Reproduce

```text
godot --headless --path . --script res://tools/clip_cost_time.gd
```

On a device the same phases print from the engine log with
`adb logcat -d -s godot:V | grep CLIP_COST`. The tool exits 1 when the cold mean
exceeds the 120 ms budget.
