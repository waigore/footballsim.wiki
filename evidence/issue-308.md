# Evidence — issue #308

- Issue: https://github.com/waigore/footballsim/issues/308
- PRs: https://github.com/waigore/footballsim/pull/324 (merged)
- Merged: 2026-11-27 (squash, PR #324)
- Platform(s) exercised: Linux x86-64 (Xvfb, Mesa llvmpipe), Godot 4.7.2, the real
  `scenes/main.tscn` at 1600x900 and 3024x1648; headless suite
  (`test_league_table_chrome.gd`)

## Expected

In the FULL reading the place number clears the zone band at every window size,
and its contrast against the panel is unchanged.

## Proof

### Before

The digit starts at the row's own left edge, the same x the band is painted at,
so ranks 1–6 read as band-coloured marks rather than numbers (cropped 2x):

![before, 1600x900](images/issue-308-table-place-band-before-crop-1600.png)

### After

Both readings now share the compact strip's indents — the band at the row edge,
the place at `POS_INDENT`, the club after it — so the digits sit on the panel
beside the band. Full sheet at 1600x900:

![after, 1600x900](images/issue-308-table-place-band-1600.png)

The same left edge at 3024x1648:

![after, 3024x1648](images/issue-308-table-place-band-3024.png)

The digit and its band, cropped 2x at 1600x900:

![after crop, 1600x900](images/issue-308-table-place-band-crop-1600.png)

### Read back from the live game

`tools/issue308_shots.gd` builds a generated season, plays eight rounds, opens
the `TABLE` sheet on its full reading and measures the frame's own pixels for
rank 1 (gold UCL band). It runs the same screenshot twice, before and after the
change, on the same build:

    before  1600x900   band_px=[30,34]  place_ink_px=[31,31]   clear=false
    before  3024x1648  band_px=[70,81]  place_ink_px=[72,76]   clear=false
    after   1600x900   band_px=[30,34]  place_ink_px=[43,44]   clear=true
    after   3024x1648  band_px=[70,81]  place_ink_px=[101,106] clear=true

Design space at every size: `band=[24,28]`, `place_x=34`, `club_x=56` — the
band, six units of air, the digits, then the club column. The ink is still
`C_DIM` on the panel, so the measured contrast against the panel is the same
7.73:1 it always was; nothing about the band or the panel moved.

### Suite

`gd-tools test tests/test_league_table_chrome.gd tests/test_league_table_order.gd
tests/test_league_sheets.gd tests/test_league_ui.gd
tests/test_league_touch_targets.gd` — 98 passed. The new case,
`test_the_place_number_clears_the_zone_band_in_the_full_reading`, measures the
`20` glyphs at their painted size and asserts the place ink starts at or right
of the band's edge and still ends before the club column, at five window sizes
(1600x900, 3024x1648, 913x411, 873x393, 360x780), plus that the `#` header cell
ends before the `CLUB` cell.

Full impacted set with coverage: 393 passed, patch coverage 2/2 (100%).

## Notes

The band is unchanged; only the number moved, which is what the issue asked for
("The place number sits beside the band, at full contrast, the way the COMPACT
reading already places it"). Wiki rules are silent on this (it is visual), so
the table's reading page gains one bullet naming where the number sits.
