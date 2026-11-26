# Evidence — issue #274

- Issue: https://github.com/waigore/footballsim/issues/274
- Platform(s) exercised: macOS arm64 at the 411-unit phone design space
  (1600x900 window, overlay scaled as a handset) and desktop 1600x900

## Expected

On a touch build encyclopedia table rows are at least 48 dp apart, and a press
on a club's name opens that club.

## Proof

### Screenshots

The encyclopedia's league page on a phone: finger-sized rows, the club name
centred in its own strip:

![Encyclopedia rows on a phone](images/issue-274-wiki-rows-phone.png)

The same page on a desktop, where the dense reading is kept:

![Encyclopedia on desktop](images/issue-274-encyclopedia-desktop.png)

### Logs

```
$ HOME=/tmp/gdhome godot --path . --resolution 1600x900 --script res://tools/android_fix_shots.gd
WIKI vp=(682.6667, 227.0) rows=36 pitch=49.0 row_h=49.0 touch=true
WIKI first row answers=BL2

$ HOME=/tmp/gdhome godot --headless --path . --script res://tools/probe_android4.gd
WIKI touch=false rows=36 pitch=24.0
WIKI touch=true  rows=36 pitch=49.0
```

`test_touch_table_rows_are_finger_sized` asserts the touch layout keeps all 36
rows, gives each at least 48 units, and keeps the 49-unit pitch within a table
while the desktop reading stays at 24. `test_a_touch_row_answers_a_press_after_scrolling`
scrolls each row into view and checks a press in the middle of its strip opens
that row's own page.

## Notes

- `WikiBody.layout` now takes the pointer into account, the way the league
  table's layout already did for #204: `touch` asks for the 49-unit pitch, a
  mouse keeps the dense reading.
- A row's text baseline moves to the centre of a finger-sized strip, so the club
  name sits in the middle of the area that answers the press rather than at its
  top edge.
- The type size is unchanged: the issue was the pitch, not the lettering.
