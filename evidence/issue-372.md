# Evidence — issue #372

- Issue: https://github.com/waigore/footballsim/issues/372
- PRs: https://github.com/waigore/footballsim/pull/397 (merged, squash `70c2e7e`)
- Platform(s) exercised: the phone design space at 730×411 and 640×360 (1 design
  unit = 1 dp) plus a 1280×720 desktop sheet, shot from the real game scene by
  `tools/new_league_shots.gd` at `2098237` on `main`; the touch, drag and press
  behaviour is covered by the unit suites, not by a device.
- Wiki follow-ups for this issue: [DR-20261128-08](dr-20261128-08),
  [`ux/league-season`](ux/league-season) §New league,
  [`design-records`](design-records), [`design-changelog`](design-changelog) —
  pushed in `31b55a4`.

## Expected

From the issue acceptance:

- On a phone `NEW LEAGUE` opens with `CREATE SEASON` visible, or an unmistakable
  cue that the sheet continues.
- The league chips and the mode rows stay reachable by dragging.
- The desktop layout is unchanged.

## Proof

### Screenshots

Phone (730×411, 411 dp tall): `CREATE SEASON` is pinned in a bar at the foot of
the sheet and the league list is clipped above it. A `MORE BELOW` fade and gold
rule mark the rows that continue past the fold.

![Phone: CREATE SEASON pinned in its bar, MORE BELOW over the list](images/issue-372-phone.png)

Phone dragged to the last row: `FIXTURES`, `ADVANCE` and the door are all on
screen, the cue is gone, and the door has not moved.

![Phone, dragged to the last row: no cue, door unmoved](images/issue-372-phone-scrolled.png)

Short sheet (640×360, the second handset size the playtest used): the same bar,
the same cue, and a 286-unit scroll range.

![Short sheet: the same bar at 640x360](images/issue-372-short.png)

Desktop (1280×720): the whole form fits, so `CREATE SEASON` stays in the flow at
y = 574, no bar is reserved and no cue is drawn.

![Desktop: the door in the flow, no bar, no cue](images/issue-372-desktop.png)

### Logs

```
$ HOME=/tmp/gdhome godot --path . --resolution 1600x900 --script res://tools/new_league_shots.gd
NEWLEAGUE phone vp=(730.6667, 411.0) body=[P: (0.0, 58.0), S: (730.6667, 295.0)] scroll=0.0 max=235.0 cue=true pinned=2 … create=240x46@24,359 back=96x44@24,6
SHOT shots/n372_new_league_phone.png (1600, 900)
SHOT shots/n372_new_league_phone_scrolled.png (1600, 900)
NEWLEAGUE short vp=(640.0, 360.0) body=[P: (0.0, 58.0), S: (640.0, 244.0)] scroll=0.0 max=286.0 cue=true pinned=2 … create=240x46@24,308 back=96x44@24,6
SHOT shots/n372_new_league_short.png (1600, 900)
NEWLEAGUE desktop vp=(1280.0, 720.0) body=[P: (0.0, 58.0), S: (1280.0, 662.0)] scroll=0.0 max=0.0 cue=false pinned=1 … create=240x46@24,574 back=96x32@24,12
SHOT shots/n372_new_league_desktop.png (1600, 900)
```

`create` ends at 359 + 46 = 405 on the 411-unit sheet and at 308 + 46 = 354 on
the 360-unit sheet, both inside the sheet. `body` ends at 353 / 302, so the
scrolling list never runs under the door. `max=235` and `max=286` are the drag
ranges that reach the last row; `cue=true` while rows remain, `cue=false` on the
desktop sheet that has none.

```
$ HOME=/tmp/gdhome gd-tools test --parallel 2 --timeout 240 tests/test_league_sheets.gd tests/test_league_ui.gd
Total 105 · Passed 105 · Failed 0 · Skipped 0 · 2.73s
```

## Notes

- `test_a_short_new_league_pins_create_above_the_scroll` pins the door inside the
  bar and the list above the door at 913×411 and 640×360;
  `test_a_tall_new_league_leaves_create_in_the_flow` pins the desktop branch to a
  zero-height bar.
- `test_the_wizard_names_a_clipped_sheet_with_a_scroll_cue` pins the cue alive
  while the sheet overflows, gone at the last row, and never drawn on a sheet
  that fits.
- `test_a_phone_new_league_presses_create_on_its_pinned_bar` walks the real
  screen: the door is pinned, on screen, above the body, the cue is live, and a
  press on it starts the season.
- `test_a_phone_new_league_lays_its_toggles_for_a_finger` keeps every league,
  fixture and advance toggle at the 44-unit touch floor and clear of its
  neighbours, so the dragged rows stay pressable.
- The desktop rendering is unchanged: the same 240×46 door at the same y in the
  flow, no bottom bar, no cue ([DR-20261128-08](dr-20261128-08)).
