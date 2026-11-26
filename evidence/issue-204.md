# Evidence — issue #204

- Issue: https://github.com/waigore/footballsim/issues/204
- Playtest finding: F6 on [ux-playtest-20261126](ux-playtest-20261126)
- Change: [DR-20261126-05](dr-20261126-05) — a touch sheet lays the table's rows
  and header band at 48 design units and gives the drawer a labelled `NAV` door
- PRs: #219 (merged — the rows, the band and the `NAV` door), #235 (merged — the
  capture harness now shoots the pose its arguments name)
- Platform(s) exercised: the design-space layout read headless at the playtest's
  landscape handset (913x411), the desktop table (1600x900), a portrait phone
  where the full table pans (360x780), plus real frames shot through the shipped
  game scene at 2x device pixels ([tools/league_touch_shots.gd]).

## Expected

- On a phone every table row and every sortable column header has at least 48
  design units of height, and no two rows share a pixel.
- The drawer door is at least 48 units on each side and starts inboard of the
  system gesture strip, so the OS does not swallow the press.
- The desktop table keeps its dense pitch and its one-line caption band.

## Proof

Measured by `test_league_touch_targets.gd`, then confirmed on a real frame.

| Reading | Before (phone) | After (phone) | After (desktop) |
|---------|----------------|---------------|-----------------|
| Table club row height | 21 (22 pitch) | **48** (49 pitch = 48 + divider) | 21 (22 pitch, unchanged) |
| Sortable header height | 12 | **48** | 12 (unchanged) |
| Drawer door | 24x104 at x -2, unlabelled | **48x48 at x 16, labelled `NAV`** | 24x104 at x -2 (unchanged) |
| Clubs under one 48-unit fingertip | two | one | two |

The capture harness prints what the pose actually laid, so the frames and the
numbers come from the same run:

```
# handset, touch pose, 2 device pixels per design unit
SHOT table vp=(913.0, 411.0) touch=true rows=20 row_h=48.0 head_h=48.0 door=[P: (16.0, 181.5), S: (48.0, 48.0)]
# desktop reading, its own run
SHOT table vp=(1600.0, 900.0) touch=false rows=20 row_h=21.0 head_h=12.0 door=[P: (-2.0, 398.0), S: (24.0, 104.0)]
```

Reproduce (a display is needed; a headless run has no frame to read back):

```
xvfb-run -a godot --path . --script res://tools/league_touch_shots.gd -- \
  --design=913x411 --scale=2 --touch=1
xvfb-run -a godot --path . --script res://tools/league_touch_shots.gd -- \
  --design=1600x900 --scale=1 --touch=0
```

### Frames

Handset, 913x411 design units at 2 device pixels per unit, generated season with
six rounds played:

![phone league table: 48-unit rows, tall header band, NAV door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-table.png)

![phone league table, full reading](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-table-full.png)

![a header press sorts inside the 48-unit band](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-table-sorted.png)

![the closed NAV door, inboard of the gesture strip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-drawer.png)

![the panel that door opens](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-panel.png)

Desktop, 1600x900, the same season and the same sheet:

![the desktop table keeps its dense pitch](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-204-desktop.png)

### Tests

```
gd-tools test tests/test_league_touch_targets.gd   # 6/6 passed
gd-tools test tests/test_league_panel_ui.gd        # 8/8 passed
python tools/lint_arch.py                          # ok
```

The six cases pin the acceptance directly: the touch table's rows and sortable
headers are at least 48 units and never share a pixel while the sheet still
scrolls (`test_a_touch_table_lays_finger_sized_rows_and_headers`), a header press
still sorts with the taller band above the rows, the desktop pitch and band stay
21 on a 22 pitch and 12 (`test_a_desktop_table_keeps_its_dense_pitch`), the door
is 48x48 at x 16 with the `NAV` label on touch and keeps its edge sliver on
desktop, and the full table still pans to its last column on a portrait phone.

## Notes

- **Acceptance 1** — every club row and every sortable header is 48 design units
  on a touch sheet; the door is 48x48 at x 16, i.e. clear of Android's ~16 dp
  gesture strip, and it is the only door to the season's other readings, as the
  `NAV` plate and the panel frame show.
- **Acceptance 2** — the desktop pose returns the same rectangles it always did
  (21-unit rows on a 22 pitch, a 12-unit caption band, the 24x104 edge sliver);
  the pitch values are asserted against the numbers, not against the constants.
- **Known reading** — the door is an overlay on the left edge, so one row's
  place number and the first glyph of its club name sit under it while that row
  passes behind. The rows scroll beneath the plate (the panel's own comment says
  so); pulling the columns right by 48 units on a phone would cost the club
  column the width the DR wanted to keep.
- The playtest measured the old table's pitch as 63 device px = 24 dp; the DR
  sizes the fix in design units (48) because that is the unit every sheet and
  hit test in this repo shares.
