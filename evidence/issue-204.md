# Evidence — issue #204

- Issue: https://github.com/waigore/footballsim/issues/204
- Playtest finding: F6 on [ux-playtest-20261126](ux-playtest-20261126)
- Change: [DR-20261126-05](dr-20261126-05) — a touch sheet lays the table's rows
  and header band at 48 design units and gives the drawer a labelled `NAV` door
- Platform(s) exercised: the design-space layout read headless at the playtest's
  landscape handset (913×411), the desktop table (1600×900), a portrait phone
  where the full table pans (360×780), plus real frames shot through the shipped
  game scene at 2× pixels ([tools/league_touch_shots.gd]).

## Expected

- On a phone every table row and every sortable column header has at least 48
  design units of height, and no two rows share a pixel.
- The drawer door is at least 48 units on each side and starts inboard of the
  system gesture strip, so the OS does not swallow the press.
- The desktop table keeps its dense pitch and its one-line caption band.

## Proof

Measured by `test_league_touch_targets.gd`, then confirmed on a real frame.

| Reading | Before (phone) | After (phone) |
|---------|----------------|---------------|
| Table club row height | 21 (22 pitch) | **48** (49 pitch = 48 + divider) |
| Sortable header height | 12 | **48** |
| Drawer door | 24×104 at x −2, unlabelled | **48×48 at x 16, labelled `NAV`** |
| Desktop row pitch | 22 | 22 (unchanged) |
| Desktop header band | 12 | 12 (unchanged) |

The shot harness prints what the pose actually laid:

```
SHOT compact vp=(999.5, 450.0) touch=true rows=20 row_h=48.0 head_h=48.0 door=[P: (16.0, 201.0), S: (48.0, 48.0)]
```

### Frames

Shot at the phone's design space (913×411) with two device pixels per design
unit, through `scenes/main.tscn` and a generated season with six rounds played.
`shots/` is gitignored, so reproduce with:

```
godot --path . --resolution 1826x822 --script res://tools/league_touch_shots.gd
```

| Frame | Shows |
|-------|-------|
| `league_touch_table.png` | compact table: 48-unit rows and headers, `NAV` door clear of the rows' text |
| `league_touch_table_full.png` | full reading: `OVERALL` / `HOME` / `AWAY` captions still sit above their headers in the taller band |
| `league_touch_table_sorted.png` | a header press: the sorted rule hangs under the glyphs inside the 48-unit band |
| `league_touch_drawer.png` | the closed `NAV` door inboard of the gesture strip |
| `league_touch_panel.png` | the panel that door opens |

### Desktop is untouched

`LeagueTableView.row_height({})` returns 22 and `LeagueTableHead.height(false)`
returns 12, so a pose with no touch reading lays the same rectangle it always
did; `test_a_desktop_table_keeps_its_dense_pitch` pins both against the numbers,
not against the constants.