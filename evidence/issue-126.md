# Evidence — issue #126

- Issue: https://github.com/waigore/footballsim/issues/126
- PRs: [#135](https://github.com/waigore/footballsim/pull/135) (ten-unit caption
  floor, merged `7bc9fe5`) and
  [#152](https://github.com/waigore/footballsim/pull/152) (dark ink on the
  selected calendar day, merged `c7f7d26`)
- Platform(s) exercised: Linux desktop, real windowed run at 1600×900 (OpenGL 3
  compatibility renderer under Xvfb), `chrome_scale = 1.250` — the same window
  and scale the issue measured. The report came from macOS on Retina; that
  panel was not re-run here, and no handset run was made.
- Playtest finding: F4 on
  [ux-playtest-20261125](https://github.com/waigore/footballsim/wiki/ux-playtest-20261125).

## Expected

Per DR-20261124-03 clause 1: every non-match caption reads comfortably at a
normal desktop distance. No caption is authored below ten design units (or the
reading scale lifts it to that floor), and the calendar day-cell counter is
readable at the default window without zooming a screenshot.

## Proof

### The floor is named and enforced

`ChromeDensity.MIN_READ = 10` and `ChromeDensity.read_size()`; the paint
primitives (`UiChrome.text/text_c/text_r`, the encyclopedia's labels and body,
the fixture picker, the date strips) all paint and measure through it, so a
sheet cannot land below the floor by asking for a smaller size. The named
surfaces moved their sources to the floor:

| Surface | Caption | Was | Now |
|---------|---------|-----|-----|
| Calendar day cell | played/total counter | 7 | 10 |
| Hub fixture row | `TOP-6` hint | 8 | 10 |
| Hub fixture row | `AUTO` / `WATCH` chip | 9 | 10 |
| Hub side table | `CLUB` caption | 9 | 10 |
| System sheet | row hints | 9 | 10 |
| Calendar | weekday letters, quick rows | 9 | 10 |

Sizes still authored below ten (interest menu 9, table caption 7) are lifted by
the primitive, which is the issue's second acceptance route.

At 1600×900 the run reported:

```
SCALE chrome=1.25 screen=1.25 window=(1600, 900) screen_scale=1.0
CELL day=17 selected=true has=true design=[P: (1080.0, 176.0), S: (174.0, 32.0)] device=[P: (1350.0, 220.0), S: (217.5, 40.0)]
```

So a counter paints 10 × 1.250 = 12.5 device pixels, the reference size the
reading scale was tuned against, inside a 40-device-pixel cell.

### The selected day was still a hairline in contrast

#135 fixed the size, but the selected day painted the sheet's light inks on its
gold fill (gold ink on gold: 1.78:1). #152 gives the selected cell the dark ink
the gold doors and the `WATCH` chip already use, for the day number and the
counter, reaching 6.75:1; dark cells keep their light day number and their
green/gold counter. This is why the counter the issue asks to read without
zoom still failed after the first PR.

### Screenshots

Before (playtest F4, zoomed so the seven-unit counter is visible at all):

![Before: the 7-unit 10/10 counter on a gold cell, zoomed from the playtest capture](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261125-f4-calendar-cell-zoom.png)

After, at 1600×900 (`chrome_scale = 1.250`), no zoom except where noted:

![After: hub rows with the WATCH chip, AUTO chips and TOP-6 hints](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-hub-chips.png)

![After: the calendar's played/total counters, ten units in a 40-pixel cell](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-calendar-counters.png)

![After: the selected day 17 now paints dark 17 and 0/10 on gold, next to a dark 10/10 cell (2x crop)](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-calendar-selected.png)

![After: the System sheet's row hints at the floor](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-system-hints.png)

Full frames: [hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-hub_suggested.png),
[calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-calendar.png),
[System sheet](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-126-system.png).

## Notes

- Acceptance: no non-match caption below ten units, or lifted to the floor
  (table + `read_size()`); the calendar counter is readable at the default
  window (screenshots at the issue's own 1.250 scale); UX fix merged in
  `7bc9fe5` and `c7f7d26`.
- Regression cover: `tests/test_chrome_density.gd` (floor, scale) and
  `tests/test_league_sheets.gd`
  `test_the_shortest_captions_fit_after_the_floor` (the `AUTO`/`WATCH` labels
  and the `10/10` counter still fit their surface at 1600×900 and phone width).
  Both suites: 46/46 pass. The twelve impacted league suites: 186/186 pass.
  Patch coverage has no changed executable lines — the sheet's paint is
  `# gd-tools: no cover`.
- The capture probe was a temporary `extends SceneTree` script and is not
  committed; it booted `scenes/main.tscn`, built a generated season, advanced
  eight matchdays, pressed the hub's figure, `SUGGEST WATCHES`, one fixture
  toggle, `CALENDAR` and `SYSTEM`, and wrote PNGs from the root viewport.
- Not re-measured: the 3024×1648 fullscreen-sized window (the chrome scale
  clamps at 1.6 there, above the base, so the floor's type only grows) and the
  macOS Retina panel.
