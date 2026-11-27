# Evidence — issue #371

- Issue: https://github.com/waigore/footballsim/issues/371
- Platform(s) exercised: the phone design space at 913×411 and 411×914
  (1 design unit = 1 dp), shot from the real game scene by
  `tools/nav_door_shots.gd`; the desktop reading is unchanged and covered by the
  unit suites.

## Expected

The league's drawer door never covers row text or a row's press area, its
painted square and its hit box are the same rect, and calendar day cells under
the door stay pressable. On a phone the hub's fixture rows keep their kick-off
time and the whole club name, and the table's rows and the calendar's cells keep
theirs.

## Proof

### Screenshots

Phone in landscape (913×411): the `NAV` door sits in the header beside `BACK`,
and the fixture rows, the table and the calendar run under it untouched.

![Hub, phone landscape](images/issue-371-hub-phone-914.png)

![Table, phone landscape](images/issue-371-table-phone-914.png)

![Calendar, phone landscape](images/issue-371-calendar-phone-914.png)

Phone in portrait (411×914): the same band, with the title and `CONTINUE` still
sharing it.

![Hub, phone portrait](images/issue-371-hub-phone-411.png)

### Logs

```
$ HOME=/tmp/gdhome godot --path . --rendering-driver opengl3 --script res://tools/nav_door_shots.gd -- --design=913x411 --scale=2 --touch=1
POSE hub vp=(913.0, 411.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
POSE table vp=(913.0, 411.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
POSE calendar vp=(913.0, 411.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
EXIT ok

$ HOME=/tmp/gdhome godot --path . --rendering-driver opengl3 --script res://tools/nav_door_shots.gd -- --design=411x914 --scale=2 --touch=1
POSE hub vp=(411.0, 824.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
POSE table vp=(411.0, 824.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
POSE calendar vp=(411.0, 824.0) door=[P: (128.0, 6.0), S: (44.0, 44.0)] press=panel rows_under=0 title=Today's Fixtures
```

`rows_under=0` on every pose: no laid control — fixture row, club row, day
cell — intersects the door. `press=panel` on every pose: the door is what
answers a press on the door.

## Notes

- `test_the_panel_drawer_door_is_a_finger_sized_header_door` pins the door's
  band, its clearance from `BACK` and `CONTINUE`, and that a press on it and a
  press beside it answer as expected; `test_a_window_too_narrow_for_the_header_door_keeps_the_edge_plate`
  pins the fallback below 300 units of width.
- `test_the_drawer_door_sits_in_the_header_band_over_no_row` walks the real
  screen through the hub, the table and the calendar on a touch sheet and
  asserts every laid row clears the door while the door's own centre still
  answers `panel`.
- `test_a_phone_header_hangs_the_drawer_door_beside_back` and
  `test_a_header_that_cannot_hold_its_title_shortens_or_drops_it` pin the
  header's share-out: the door, the page name (whole, shortened or dropped) and
  the primary door never collide, and the desktop title lane does not move.
- The desktop sliver at `x −2…22` is untouched, so a desktop sheet reads exactly
  as before ([DR-20261126-05](dr-20261126-05), [DR-20261128-07](dr-20261128-07)).
