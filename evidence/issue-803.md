# Evidence — issue #803

- Issue: https://github.com/waigore/footballsim/issues/803
- PRs: open — this page is updated with the merge once the fix lands
- Platform(s) exercised: Linux (Xvfb + Godot 4.7.2, GL compatibility). The phone
  and retina panels are simulated poses (window size, content scale and density
  passed to `ChromeDensity.sync`), not physical devices.

## Expected

From the issue, against `DR-20261124-03` principles 1 and 2:

1. **Comfort.** No non-match caption, hint or secondary line may paint under the
   `ChromeDensity.MIN_READ` floor of 10 density points — on a 411 dp phone or a
   retina panel.
2. **Viewport scale.** Two desktop windows whose point heights differ may not
   share one scale, and a bigger window enlarges the chrome.

## Proof

### The scale now answers the window

`non_match_scale()` measured from the shipped code, window height in density
points:

| Window points | Before | After |
|---------------|--------|-------|
| 360 | 1.250 | 1.000 |
| 450 | 1.250 | 1.000 |
| 640 | 1.250 | 1.000 |
| 720 | 1.250 | 1.000 |
| 824 | 1.250 | 1.144 |
| 900 | 1.250 | 1.250 |
| 1080 | 1.500 | 1.500 |
| 1440 | 1.600 | 1.600 |
| 2160 | 1.600 | 1.600 |

The old `maxf(points, 900)` floor turned every window shorter than the reference
into "900", so a 800x450-point and a 1512x824-point window both read 1.250. They
now read 1.000 and 1.144, and the reference window is unchanged at 1.250.

### The reading floor is now ten density points

A league-table caption (`MIN_READ` = 10 design units) measured through the real
`LeagueScreen` table pose:

| Pose | Window px | Content scale | Panel density | Layer scale | px per unit | Caption units | Painted px | Density points |
|------|-----------|---------------|---------------|-------------|-------------|---------------|------------|----------------|
| Desktop | 1600x900 | 1.000 | 1.0 | 1.250 | 1.250 | 10 | 12.5 | 12.5 |
| Desktop | 2560x1440 | 1.600 | 1.0 | 1.600 | 2.560 | 10 | 25.6 | 25.6 |
| Retina, before | 1600x900 | 1.000 | 2.0 | 1.250 | 1.250 | 10 | 12.5 | 6.2 |
| Retina, after | 1600x900 | 1.000 | 2.0 | 1.250 | 1.250 | 16 | 20.0 | 10.0 |
| Phone, before | 1080x2400 | 0.675 | 2.625 | 2.190 | 1.478 | 10 | 14.8 | 5.6 |
| Phone, after | 1080x2400 | 0.675 | 2.625 | 2.190 | 1.478 | 18 | 26.6 | 10.1 |

The 5.6-6.2 point rows are the hairlines the issue measured (it read a 12-unit
hint at 19 px on the phone, about 7 points). The floor lifts the design size
just enough to paint at 10 points and never touches text that already clears it.

### Screenshots

The same 1600x900 window on a 2x panel, table pose, before and after the floor:

![table on a retina panel before the floor](images/issue-803-before-floor.png)
![table on a retina panel after the floor](images/issue-803-after-floor.png)

The surfaces this one scale drives, at the stock 1600x900 desktop pose (where
the layer scale and the floor are unchanged from `main`, verified pixel-equal
for the table pose):

![settings](images/issue-803-screen-settings.png)
![league hub](images/issue-803-screen-league-hub.png)
![league calendar](images/issue-803-screen-league-calendar.png)
![league table](images/issue-803-screen-league-table.png)
![encyclopedia](images/issue-803-screen-encyclopedia.png)

## Notes

- `ChromeDensity.scale_for` no longer raises a short window to the 900-point
  reference before the clamp; the lower bound is a `FLOOR` of 1.0 (never shrink
  the design space under the reference layout).
- `ChromeDensity.sync` is fed the live chrome layer scale, the content stretch
  and the panel density once per overlay sync; `read_size` lifts a caption to
  the design size that paints at `MIN_READ` density points. `MIN_READ` stays 10
  design units, so a 1x desktop floors exactly as before.
- Match HUD sizing is untouched (`HudLayout`, `DR-20261124-03` clause 3).
