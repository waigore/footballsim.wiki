# Evidence — issue #74

- Issue: https://github.com/waigore/footballsim/issues/74 (part of
  [#72](https://github.com/waigore/footballsim/issues/72))
- PR: [#95](https://github.com/waigore/footballsim/pull/95) (merged 2026-11-24, squash `a25b2ec`)
- Platform(s) exercised: macOS arm64 with a real renderer at 1600×900; the league
  layer scaled to 873×491 (phone landscape) and 450×800 (phone portrait);
  headless suites for the layout, the sort and the save round trip

Screenshots and the geometry manifest are on the container page:
[evidence/issue-72](issue-72).

## Expected

`COMPACT` and `FULL` readings with the agreed columns, a mode switch, a sort on
any visible column (second tap reverses, `#` stays the official place), Full
aiming to fit a phone in landscape with a sideways pan when it does not, and the
mode/sort remembered per save with phone-Compact / desktop-Full defaults.

## Proof

### Desktop

- Full reading at 1600×900: 22 header cells, everything inside the sheet
  (`images/issue72-full-desktop.png`).
- Sort by GF: rows in goals order, `#` unchanged (2, 1, 3, 4, 7, 5), bands on the
  place (`images/issue72-full-sorted-gf.png`).
- Compact after the door: five headers, and `COMPACT` is the gold door
  (`images/issue72-compact-desktop.png`).

### Phone landscape (873×491 design space)

```
mode=full row_right=849 window=873 hscroll=0 of 0 heads=22
```

Every column of the full reading is on screen; the right margin survives.

### Phone portrait (450×800 design space)

```
mode=full row_right=796 window=450 hscroll=0 of 370
after one sideways drag:  hscroll 280 of 370
```

`images/issue73-phone-portrait-left.png` → `images/issue73-phone-portrait-panned.png`:
the drag reaches HOME and AWAY, the headers travel with their numbers, and the
pinned bar does not move.

### Headless checks (`tests/test_league_sheets.gd`, `tests/test_league_ui.gd`)

- The full header has 22 cells and the row ends at `vp.x − 24` at 873 and 913 wide.
- The full-header captions are OVERALL, HOME, AWAY.
- A save with no preference resolves Compact below 620 design height and Full
  above it; the compact header has five cells.
- Sorting by points puts the high side first and, reversed, the low side first,
  while position 1 keeps the UCL band and position 20 the relegation band.
- A full-table sort on a hidden column leaves the compact strip in the official
  order, and comes back when the reading returns to Full.
- The mode doors take a reading and ignore the one already on screen; the club
  header starts A–Z and reverses on the second tap.
- In the real scene: the desktop table opens Full, `tbl:mode:compact` writes
  `table_mode=compact` to the save, and reopening the season brings Compact back;
  sorting by club writes `table_sort=club` / `table_dir=desc` and comes back the
  same way.
- A phone table opens Compact, `tbl:mode:full` overflows (`max_hscroll() > 0`),
  a sideways drag pans it, and Compact fits again with no sideways travel.

### Wiki

[UX — League season](ux/league-season) — the table row, a "Table readings"
section, the new actions and the platform notes.

## Suites and gates

```
tests/test_league_sheets.gd    21 passed
tests/test_league_ui.gd        27 passed
patch coverage on the changed UI paths   98% (league_table_view), 100% (league_body),
                                         81% (league_screen), 100% (league_host)
python tools/lint_arch.py      arch-lint OK
```
