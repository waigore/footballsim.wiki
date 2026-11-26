# Evidence — issue #284

- Issue: https://github.com/waigore/footballsim/issues/284
- PRs: (this fix's PR)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 and at a 411 dp handset design space (730.7x411 units), plus the
  headless suite (`test_league_panel_ui.gd`, `test_league_sheets.gd`) and the
  e2e smoke.

## Expected

- CONTINUE is visible and pressable on Today's Fixtures, and on the other sheets
  that pin the same door in the header (RESULTS).
- BACK stays in the top-left with no ghost copy over body rows (#230 stays
  fixed).
- Watch / Auto / Continue behaviour is unchanged: a pending watch opens on
  CONTINUE, AUTO rows settle the day.

## Why it broke

Godot's `clip_contents` clips a Control's **own** `_draw` as well as its
children's. #223 moved the pinned-door paint into `LeagueBody`, which clips the
scrolling band, and #230 then made those doors paint in screen space — where the
clip reaches them. Every pinned door is laid out **outside** the band:

| Pose | Body band (screen) | Door | Door rect | Inside the clip? |
|------|--------------------|------|-----------|------------------|
| hub | y 58…720 | BACK | y 12…44 | no |
| hub | y 58…720 | CONTINUE | y 12…44 | no |
| table | y 58…668 | COMPACT | y 674…712 | no |
| table | y 58…668 | FULL | y 674…712 | no |

BACK only survived because `LeagueExtra.header` paints a second one on the
sheet itself. CONTINUE had no chrome twin, so the hub lost the only door that
advances the day. The table lost both of its reading doors in the same way.

## Proof

### Screenshots — before and after

Desktop 1600x900, Today's Fixtures. Before: empty gold-door slot in the
top-right, BACK still painted in the header lane. After: CONTINUE sits in the
header's right corner, BACK is a single crisp door top-left, no ghost over the
fixture rows.

![hub before](images/issue-284-hub-before.png)

![hub after](images/issue-284-hub-after.png)

Desktop 1600x900, LEAGUE TABLE. Before: no reading doors — the bottom bar holds
only the legend and the sort sentence. After: COMPACT and FULL are back on the
bar, FULL carrying the gold "you are here" fill.

![table before](images/issue-284-table-before.png)

![table after](images/issue-284-table-after.png)

Desktop 1600x900, RESULTS (a settled day). CONTINUE is back in the hub's corner
beside BACK.

![results before](images/issue-284-roundup-before.png)

![results after](images/issue-284-roundup-after.png)

Phone design space (730.7x411). The same two doors on a handset: CONTINUE
top-right, BACK a single clean door top-left.

![hub phone before](images/issue-284-hub-phone-before.png)

![hub phone after](images/issue-284-hub-phone-after.png)

![table phone after](images/issue-284-table-phone-after.png)

### Logs

The shot harness prints each pose's band against the doors it pins:

```text
CHROME issue284_hub mode=hub vp=(1280.0, 720.0) band=[P: (0.0, 58.0), S: (1280.0, 662.0)] back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (1116.0, 12.0), S: (140.0, 32.0)]
CLIP issue284_hub back:OUTSIDE the clip continue:OUTSIDE the clip
CHROME issue284_table mode=table vp=(1280.0, 720.0) band=[P: (0.0, 58.0), S: (1280.0, 610.0)] back=[P: (24.0, 12.0), S: (96.0, 32.0)] tbl:mode:compact=[P: (24.0, 674.0), S: (104.0, 38.0)] tbl:mode:full=[P: (134.0, 674.0), S: (78.0, 38.0)]
CLIP issue284_table back:OUTSIDE the clip tbl:mode:compact:OUTSIDE the clip tbl:mode:full:OUTSIDE the clip
```

Every pinned door is outside the band the body may paint in — which is exactly
why the paint could not live there.

A minimal probe proves the clip reaches a Control's own draw (a red bar above a
`clip_contents` control's rect against a green bar inside it):

```text
PROBE red_pixels=0 green_pixels=1072
PROBE verdict=OWN DRAW IS CLIPPED
```

Headless suites and smoke:

```text
[OK] All 383 test(s) passed.        # impacted league suites, 92.97 s
SMOKE OK MUN 0-2 MCI seed=1000 ticks=339773
```

## Notes

- The body still owns the door rects, the press (`hit()`) and its freeze; a new
  unclipped sibling layer, `LeaguePinned`, paints them above the rows with the
  sheet's own grammar (`LeagueChrome.pinned_door`).
- `test_league_panel_ui.test_the_pinned_doors_paint_on_a_layer_above_the_clipped_body`
  pins the contract: the layer is unclipped, above the body, sheet-sized, and
  every pinned door lies outside the band.
- Watch / AUTO / CONTINUE behaviour untouched: the doors kept their ids and
  rects, so `LeagueDoors` press handling is unchanged (covered by the existing
  Continue/watch/AUTO suites).
- Wiki rules need no change: Continue / watch / auto behaviour already matched
  the rules; only the paint was missing.
