# Evidence — issue #782 (wire LeagueClips; remove vignette; loading wait)

- Issue: https://github.com/waigore/footballsim/issues/782
- Parent: [#779](https://github.com/waigore/footballsim/issues/779)
- PRs: https://github.com/waigore/footballsim/pull/794 (merged),
  https://github.com/waigore/footballsim/pull/807 (merged)
- Platform(s): Linux desktop (headless + Xvfb). The Android device capture is
  split out to [#818](https://github.com/waigore/footballsim/issues/818).

## Expected

Auto report clips come only from the engine director. The vignette sources and
their dedicated tests are gone. The first open of an uncached clip draws in
bounded chunks behind a loading wait, then plays; a cached row is instant. Back
during the wait cancels and writes no pack. The draw path fields the report's
XI, not `TeamData.starters`.

## Proof

- `LeagueClips._prepare` picks both sides with `StrongestXI.pick` and passes
  them to `GoalHighlight.build` / `begin_director`. The draw path no longer
  relies on `TeamData.starters`.
- `LeagueClips.begin_director` / `finish_director` split the run; `_draw` still
  routes through the same director for the synchronous fallback.
- `LeagueWatch.on_goal_highlight` shows `◌ LOADING` in the tap frame and yields;
  `_step_build` advances 60 engine ticks per painted frame; `abort_build` fires
  when the report is left, so no bytes are cached.
- The report door reads `◌ LOADING` while building and `▶ PLAY` otherwise
  (`league_report_sheet.gd`).
- `tests/test_goal_highlights.gd::test_the_vignette_module_is_gone` scans the
  tree for any `goal_vignette` file.
- `git grep goal_vignette` finds only the registry predicate text and tests that
  assert its absence; no `scripts/sim/goal/goal_vignette*.gd` exists.

## First-open cost (desktop)

`GoalClipDirector.play`, headless Linux desktop, eight report rows:

```text
SUMMARY mean_ms=265.96 worst_ms=293.50 n=8   (600 ticks → 121 frames)
```

Split 60 ticks per painted frame, the loading indicator keeps painting while
the sim finishes.

## Android device measurement — moved to #818

#782 now records the desktop figure only. The "one Android device" half is
[#818](https://github.com/waigore/footballsim/issues/818), because the
environment used to close this workstream has no `adb`, emulator image or
attached device. If that capture exceeds ~120 ms, #818 says to tighten
`LeagueWatch._step_build`'s 60-tick chunk and re-measure.

A debug APK built from current `main` (directed clip path, no vignette scripts)
is published and ready for that capture — tag
`android-debug/2026-12-01/874285da3014`, asset
`footballsim-874285da3014-debug.apk`. The steps and the APK check are on
[evidence/issue-818](issue-818). No number has been recorded yet.

## Suites

```text
gd-tools test tests/test_goal_highlights.gd \
              tests/test_match_report_constraints.gd \
              tests/test_match_report_fuzz.gd
 Total  Passed  Failed  Skipped  Duration
    95      95       0        0   30.80s
```
