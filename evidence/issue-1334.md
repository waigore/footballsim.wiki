# Evidence — issue #1334

- Issue: https://github.com/waigore/footballsim/issues/1334
- PRs: https://github.com/waigore/footballsim/pull/1397
- Platform(s) exercised: macOS Retina desktop (3024×1964 panel at screen scale
  2.0), window 1600×900, `canvas_items` stretch, design space 1600×900. The
  in-engine capture is the real `main.tscn` scene read back from its viewport,
  not an OS screenshot.

## Expected

On a Retina desktop the FULL table's `OVERALL` / `HOME` / `AWAY` captions sit on
their own line above `P W D L GF GA GD PTS`, every label is readable, and the
caption and head glyph boxes keep at least 8 design units clear
(`DR-20261202-02`) at every density. COMPACT and FORM stay caption-less, and a
stock desktop keeps its dense 12-unit head band and 22-unit row pitch.

## Proof

### Before — the caption lands on the head row

`shots/issue72_full_desktop.png` on `main` before the fix, same window and
display: `OVERALL` sits on the `P`/`W` line and reads as a smear; `HOME` and
`AWAY` are overprinted too. The bands were fixed at 12 units while the reading
floor painted 20-unit type.

![FULL table before the fix](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1334-before-retina-table.png)

### After — caption, heads and the 8-unit clear

The same pose after the fix. Each caption is on its own line, the columns read
`P W D L GF GA GD PTS` under `OVERALL` and `P W D L GF GA` under `HOME` and
`AWAY`, and the caption box ends 8 units above the head box.

![FULL table after the fix](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1334-after-retina-table.png)

### The numbers the bands take

Printed from the running project with `ChromeDensity.sync(scale, null, 2.0)`:

```text
scale=1.0  min_units=20  caption_line=24.0  head_band=24.0  groups_band=32.0  clear=8.0
scale=1.25 min_units=16  caption_line=20.0  head_band=20.0  groups_band=28.0  clear=8.0
scale=1.6  min_units=13  caption_line=16.0  head_band=16.0  groups_band=24.0  clear=8.0
desktop    min_units=10  head=12.0  groups=20.0
```

Before the fix both bands were the constant 12 at every one of those densities.

## Notes

`tests/test_league_table_chrome.gd::test_a_retina_desktop_lifts_the_header_bands_to_its_type`
settles a real `TableBoard` at density 2 and asserts, from the painted
positions, that the head band is at least its type's line height, the caption
band at least its own plus 8, the caption sits above the header row, the header
row above the first club row, and that no head label climbs out of its band.
`test_a_desktop_table_keeps_its_dense_pitch` still pins the 12-unit band and
22-unit pitch at stock density. The wiki follow-up is
[UX — League season](ux/league-season) (Table) with [DR-20261208-03](dr-20261208-03).
