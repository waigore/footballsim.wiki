# Evidence — issue #102

- Issue: https://github.com/waigore/footballsim/issues/102
- PR: [#114](https://github.com/waigore/footballsim/pull/114) (squash merged, `e2e9555`)
- Rules: [UX — League season](ux/league-season) — Table readings
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900 — compact
  reading in the desktop design space (1280×720 at chrome scale 1.25) and in the
  handset design space (873×491 at overlay scale 1.83). **No physical handset
  run** in this pass; the portrait pan arm is covered by the headless tests.

## Expected

Compact on the TABLE sheet and on the hub's side table shows `#`, club,
P W D L GF GA GD PTS; Full still shows the overall record plus Home and Away;
columns stay readable with no dead gap and no overlap; the new columns sort.

## Proof

`tools/league_compact_shots.gd` (a real windowed run, not headless) built a
generated season, played six matchdays and shot each pose. It also printed the
geometry the sheet laid out:

```text
SHOT issue102_hub_wide (1600, 900)
HUB columns=["P", "W", "D", "L", "GF", "GA", "GD", "PTS"] club_x=778.6 club_w=65.4
HUB table rows=20
SHOT issue102_compact_desktop (1600, 900)
desktop compact: mode=compact heads=10 row_right=1256 window=1280 hscroll=0 of 0
DESIGN VP (873.0, 491.0625) window (1600.0, 900.0) scale 1.83
SHOT issue102_compact_phone_landscape (1600, 900)
phone landscape compact: mode=compact heads=10 row_right=849 window=873 hscroll=0 of 0
DESIGN VP (1280.0, 720.0) window (1600.0, 900.0) scale 1.25
SHOT issue102_compact_sorted_by_gf (1600, 900)
SORTED heads=10 sort=gf
```

`heads=10` is `#`, `CLUB` and the eight number columns. `hscroll=0 of 0` at both
design spaces: the whole record fits without a sideways pan, and the row reaches
1256 of 1280 and 849 of 873 — the numbers share the row instead of crowding one
end.

### The TABLE sheet, compact

![Compact on a desktop sheet: #, club, P W D L GF GA GD PTS](images/issue-102-compact-desktop.png)

![Compact in the handset design space: all ten columns inside the row](images/issue-102-compact-phone-landscape.png)

### Sorting by a new compact column

Goals scored is now a visible compact field, so its header sorts the strip — the
official places and zone bands stay put.

![Compact sorted by goals scored](images/issue-102-compact-sorted-by-gf.png)

### The hub side table

The hub's side table paints the same record on one rail, so its headers sit over
their numbers and the old fixed offsets (which left a dead gap between `GD` and
`PTS`) are gone.

![Hub with the compact record in its side table](images/issue-102-hub-wide.png)

### Headless suites

```text
gd-tools test tests/test_league_sheets.gd   → 26 passed
gd-tools test tests/test_league_ui.gd       → 31 passed
python tools/lint_arch.py --require-rules-tests → arch-lint OK
```

New cases: the compact set fits a phone and desktop row; the rail tightens to its
floor on a portrait sheet and pans only below it; the hub side table carries the
same eight numbers without overlap at 760, 1280 and 1600 wide; every compact
column is offered as a sort and sorts the strip.

## Notes

- Full is untouched: 22 headers, overall plus `HOME` and `AWAY`.
- Wiki follow-up from the issue done: [UX — League season](ux/league-season) now
  lists the compact record, the row spread, the tightening floor and the hub side
  table.
- Remaining check: a phone install (the design space is exercised, not a device).
