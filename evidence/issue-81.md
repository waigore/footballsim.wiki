# Evidence — issue #81

- Issue: https://github.com/waigore/footballsim/issues/81
- PRs: [#86](https://github.com/waigore/footballsim/pull/86) (code, merged `c62b7c2`),
  [#87](https://github.com/waigore/footballsim/pull/87) (playtest skill, merged `8fed724`),
  [#88](https://github.com/waigore/footballsim/pull/88) (docs, merged `31ee91a`)
- Design record: [DR-20261124-03](dr-20261124-03)
- Platform(s) exercised: macOS 14-inch Retina desktop — windowed 1600x900 px and
  fullscreen 3024x1648 px

## Expected

Non-match chrome (menu, settings, league hub, table, fixtures/calendar,
encyclopedia, full-time summary, confirms) stays comfortable to read; growing the
window enlarges type and chrome; the match overlay sizing is unchanged.

## Proof

### What changed

One shared reading scale now drives every non-match layer
(`scripts/ui/chrome_density.gd`). It gives one design unit 1.25 density points at
the 900-point reference — a 10-unit caption reads 12.5 instead of 10 — and grows
with the window up to 1.6. The menu shell, league, encyclopedia and fixture-picker
layers take it; the broadcast HUD keeps `HudLayout` and `hud_scale`.

Measured on the Retina desktop (device pixel ratio 2):

| Window | Points | Before: units/point | After: units/point | Design space | 10-unit caption |
|--------|--------|---------------------|--------------------|--------------|-----------------|
| 1600x900 px (windowed) | 800x450 | 1.00 | 1.25 | 1280x720 | 6.3 pt → was 5.0 pt |
| 3024x1648 px (fullscreen) | 1512x824 | 1.00 | 1.25 (floor) | 1321x720 | 11.4 pt → was 9.2 pt |
| 1920x1080 points (1080p 1x desk) | 1920x1080 | 1.00 | 1.50 | 1280x720 | 15.0 pt |
| 1600x1000 points | 1600x1000 | 1.00 | 1.39 | 1152x720 | 13.9 pt |

The floor covers laptop screens (fewer points than the reference must not shrink
the type); above the reference the scale keeps growing to the 1.6 cap, which the
new suite asserts as a monotonic curve.

### Screenshots

Menu, default window — before (10-unit captions at 1.00):

![Menu before, 1600x900](images/issue-81-before-menu-1600x900.png)

Menu, default window — after (1.25):

![Menu after, 1600x900](images/issue-81-after-menu-1600x900.png)

Same crop, one design unit apart — before on top, after below:

![Menu crop before/after](images/issue-81-before-after-menu-crop.png)

Menu, fullscreen-sized window (3024x1648):

![Menu fullscreen](images/issue-81-after-menu-fullscreen.png)

League table (columns still pack, nothing clipped):

![League table](images/issue-81-after-league-table.png)

Settings sheet:

![Settings](images/issue-81-after-settings.png)

Encyclopedia team page:

![Encyclopedia](images/issue-81-after-encyclopedia.png)

### Logs

```text
# real window, after the change
PROBE win_px=(1600, 900)  density=2.0 points=(800.0, 450.0)  chrome_scale=1.25 hud_scale=1.0 shell_design_vp=(1280.0, 720.0)
PROBE win_px=(3024, 1648) density=2.0 points=(1512.0, 824.0) chrome_scale=1.25 hud_scale=1.0 shell_design_vp=(1320.8, 720.0)

# go test / lint on the code PR
gd-tools test --parallel 4:  367 passed, 0 failed (11 new in tests/test_chrome_density.gd)
python tools/lint_arch.py:   arch-lint OK (RUB-P3-01…05) — main.gd stays at its 582-line ratchet
python tools/lint_docs_words.py:  All 12 docs ≤ 500 words
```

## Notes

- `hud_scale` stays 1.0 on desktop and the HUD layer keeps its own transform, so
  the match overlay renders exactly as before (`RUB-P1-07` scope).
- Captures were taken with the game's own frame capture at both window sizes; the
  crops above are from the same 1600x900 pair at identical scale.
- Sub-issue proof: [evidence/issue-82](evidence/issue-82),
  [evidence/issue-83](evidence/issue-83), [evidence/issue-84](evidence/issue-84).
