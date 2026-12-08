# Evidence — issue #1303

- Issue: https://github.com/waigore/footballsim/issues/1303
- PRs: https://github.com/waigore/footballsim/pull/1320 (merged as 878296e2)
- Platform(s) exercised: ubuntu CI (headless-skip path) and a Linux dev shell.

## Expected

One shared evidence-capture harness owns scene boot, `_frames`, viewport
capture, resize and the SHOT/EXIT markers. Every driver keeps only its poses,
produces the same PNG names, and still skips safely with no renderer.

## Proof

### One harness, no redefinitions

```
$ grep -l 'extends "res://tools/shots/harness.gd"' tools/shots/*_shots.gd | wc -l
81
$ grep -nE '^func (_shot|_frames|boot|capture_image|save_image)\(' \
    $(ls tools/shots/*.gd | grep -v harness.gd) | wc -l
0
```

`tools/shots/harness.gd` is 110 lines. It writes `res://shots/<name>.png` and
prints `SHOT <name>`, exactly as the old per-driver copies did. `own_goal_shots.gd`
stays a plain `SceneTree` headless printout (no PNGs), so it needs no harness.
Driver bodies now total 7,543 lines for 82 shots drivers + 5 sweeps.

### Headless skip preserved

`_save()` prints `SHOT <name> skipped (no renderer)` when the viewport read-back
is null, so a CI run without a display still exits cleanly.

### PNG names unchanged

Diffing every driver's capture-name literals between `878296e2^` and `HEAD`
gives **0 lost names**; only later feature drivers add new names.

## Notes

No sim rules touched; wiki silent for dev tooling.
