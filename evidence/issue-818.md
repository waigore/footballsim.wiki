# Evidence — issue #818 (first-open goal-clip cost on one Android device)

- Issue: https://github.com/waigore/footballsim/issues/818
- Parent: [#779](https://github.com/waigore/footballsim/issues/779),
  follow-up to [#782](https://github.com/waigore/footballsim/issues/782)
- PRs: https://github.com/waigore/footballsim/pull/870 (merged — syncs
  `android-debug` to `main`)
- Platform(s) exercised: none yet. No Android device, `adb`, SDK or `/dev/kvm`
  on the runner that does the automated passes.

## Expected

The tap-to-clip-viewer time for the first open of an uncached goal is recorded
for cold and warm cases on one Android device. If the cold figure exceeds
~120 ms, `LeagueWatch._step_build`'s 60-tick chunk is tightened and the figure
re-measured.

## Proof so far

### The APK that a device should measure

The published APK before this run predated the directed clip path: the
`android-debug` branch still carried the retired `goal_vignette*` scripts, so a
figure taken from it would describe old code. PR #870 synced that branch to
current `main` (tree identical to `main` at `3f5160d`) and the workflow
published:

- Release: https://github.com/waigore/footballsim/releases/tag/android-debug/2026-12-01/874285da301410b3db774940996837c9042f7a24
- Asset: `footballsim-874285da3014-debug.apk` (45,559,664 bytes,
  sha256 `5574642722af255238573fe1169054b81a6c62801352870cfb88cfd6a7a64d6a`)

The downloaded APK was opened and checked: it ships
`assets/scripts/sim/goal/goal_clip_{director,cast,drive}.gdc` and
`assets/scripts/ui/league_watch.gdc`, and no `goal_vignette` script.

### What is still missing

The timing itself. Steps for the run that has a phone or an accelerated
emulator:

```text
adb install -r --no-incremental footballsim-874285da3014-debug.apk
# open a settled AUTO report, then:
adb shell screenrecord /sdcard/cold.mp4     # tap ▶ on an uncached goal
adb pull /sdcard/cold.mp4
adb shell screenrecord /sdcard/warm.mp4     # tap ▶ on the now-cached row
adb pull /sdcard/warm.mp4
```

Read the tap frame and the clip-viewer frame from each video (at 60 fps that is
±17 ms, enough to decide a ~120 ms budget when the desktop figure is already
266 ms mean over eight rows). Record both numbers here and on
[evidence/issue-782](issue-782).
