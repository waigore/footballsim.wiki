# Evidence — issue #282

- Issue: https://github.com/waigore/footballsim/issues/282
- PRs: https://github.com/waigore/footballsim/pull/296 (merged); the hub's CONTINUE paint
  defect the scan surfaced is issue #284, fixed by its own PR
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900; `python3 tools/ux_vlm/check_screens.py --mode catalogue`

## Expected

Every catalogue baseline passes the wiki [UX — Visual rubrics](https://github.com/waigore/footballsim/wiki/ux-visual-rubrics),
and a full-catalogue run exits 0.

## What was wrong

Both failing baselines were stale shots, not failing screens:

1. **`match-hud` was a 1572x96 crop** of the top band. The ARS panel was cut at
   the crop's right edge and no watch door was in frame, so `overflow` and `cta`
   failed on the crop itself.
2. **`league-hub` was an old layout** — side table, no season plan across the
   sheet — so the grader was reading a screen the game no longer draws.

Re-shooting the hub honestly also surfaced a real defect: its gold **CONTINUE**
door was never painted (the body's row clip cut the pinned header door away).
That is issue #284, fixed by #294; the refreshed baseline below is shot
after that fix, so the door is part of the honest frame.

## Proof

### match-hud baseline (refreshed)

A whole desktop broadcast frame: top band, scoreboard, match stats, the control
bar with RESUME (the watch door) and the pitch.

![match hud](images/ux-20261126-l-hud-1600.jpg)

### league-hub baseline (refreshed)

The current hub at 1600x900, its CONTINUE painted in the header's right corner
and the day's plan across the sheet.

![league hub](images/ux-20261126-l-hub-1600.jpg)

### Full catalogue

`check_screens.py --mode catalogue` grades every baseline. Run log on the fix:

```
All screens passed.
```

with `match-hud` and `league-hub` both `PASS` on `overflow`, `cta`, `contrast`,
`clipping` and `spacing` (`league-hub`'s cta reads the CONTINUE label on the
right, as its catalogue entry requires).

Baselines in `tools/ux_vlm/screens.yaml` point at the two refreshed images above,
and the hub's own sheets (the load list, the stats sheet) are part of the
`league-hub` entry so a change to them is graded by the same screen.
