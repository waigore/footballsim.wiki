# Evidence — issue #72 (with #73, #74)

- Issue: https://github.com/waigore/footballsim/issues/72
  (sub-issues [#73](https://github.com/waigore/footballsim/issues/73),
  [#74](https://github.com/waigore/footballsim/issues/74))
- PR: [#95](https://github.com/waigore/footballsim/pull/95) (merged 2026-11-24, squash `a25b2ec`)
- Platform(s) exercised: macOS arm64 with a real Metal renderer at 1600×900;
  the league layer scaled to a phone design space 873×491 (landscape) and
  450×800 (portrait); headless suites for the geometry, sorting and data

## Expected

The league table has a **Compact** reading (`#`, club, P, GD, PTS) and a
**Full** reading (`#`, club, overall `P W D L GF GA GD PTS`, `HOME` and `AWAY`
`P W D L GF GA`). Both work on desktop and phone, every column header sorts
(second tap reverses), `#` and the zone bands stay the official league place, a
save without a choice opens Compact on a phone and Full on a desktop, and the
reading/sort are remembered **in that save**.

## Proof

### Full table — desktop 1600×900

![full table on desktop](images/issue72-full-desktop.png)

Every column is on one row: `#`, club, then the OVERALL, HOME and AWAY groups.
Chelsea lead on 24 points with 8 wins; Arsenal's row reads overall 8-7-1-0,
29–10, +19, 22 points, home 7/1/0, away 0/0/0 — the split is the fixture ledger,
not a second points table.

### Sort by goals scored — official places unchanged

![sorted by goals scored](images/issue72-full-sorted-gf.png)

```
mode=full sort=gf dir=-1
  #2 ARS GF29  #1 CHE GF28  #3 LIV GF27  #4 MCI GF21
  #7 MUN GF19  #5 AVL GF18
```

The list is the player's (highest goals first, a second tap would reverse it);
the `#` column, and the coloured bands beside it, still read 2, 1, 3, 4, 7, 5 —
the league's places.

### Compact reading — desktop, same sheet

![compact table](images/issue72-compact-desktop.png)

`COMPACT` is the gold door while it is on screen; the header drops to five
columns and the club names get the width back.

### Full table — phone landscape (873×491 design space)

![full table on a phone in landscape](images/issue73-phone-landscape-full.png)

```
mode=full row_right=849 window=873 hscroll=0 of 0 heads=22
```

All 20 number columns and both text columns sit inside the row with the 24-unit
right margin intact: nothing is cut off, so nothing has to be swiped.

### Full table — phone portrait (450×800), before and after one drag

![phone portrait, left edge](images/issue73-phone-portrait-left.png)

```
mode=full row_right=796 window=450 hscroll=0 of 370
```

The full table is wider than the window. One sideways drag reaches the far
columns:

![phone portrait, panned to the away columns](images/issue73-phone-portrait-panned.png)

```
hscroll 280 of 370   (the drag travelled 280 design units)
```

HOME and AWAY are readable, the header travelled with its numbers (so a header
is still above its column), and the bottom bar, `BACK` and the two reading doors
stayed put.

## How it works

- `league_table` gained `home_*` and `away_*` for P, W, D, L, GF, GA. A result
  moves the home club's home record and the away club's away record in the same
  statement that moves the overall row, so the full table can never disagree
  with the official one.
- Opening a save adds the columns to an older file (`ALTER TABLE`) and rebuilds
  every row from the played fixtures, home and away included.
- `LeagueTableView` owns the columns, the sort and the paint; the compact rails
  still come from `LeagueColumns` (the measured layout from #71) and the full
  sheet walks from the club's right edge.
- `save_meta` keeps `table_mode`, `table_sort` and `table_dir` per save.
- `LeagueBody` gained a horizontal offset, so a sheet wider than the window pans
  with a drag or a trackpad pan. It also replaces its rows on every refresh
  (before, each same-pose refresh stacked another copy of the sheet).

## Suites and gates

```
gd-tools test (8 impacted suites)       100 passed, 0 failed
gd-tools coverage diff --patch --base origin/main
  scripts/data/league_record.gd         34/34 (100%)
  scripts/data/league_save.gd             8/9 (89%)
  scripts/sim/league_season.gd            1/1 (100%)
  scripts/ui/league_body.gd             18/18 (100%)
  scripts/ui/league_book.gd               1/1 (100%)
  scripts/ui/league_host.gd               2/2 (100%)
  scripts/ui/league_screen.gd          17/21 (81%)
  scripts/ui/league_table_view.gd    149/152 (98%)
  TOTAL                               230/238 (97%)  → gate 80% PASS
python tools/lint_arch.py                arch-lint OK (RUB-P3-01…05)
python tools/lint_docs_words.py          All 12 docs ≤ 500 words
```

Geometry, sorting and the defaults are additionally pinned headlessly
(`tests/test_league_sheets.gd`, 21 cases): the full header has 22 cells, the row ends at
`vp.x − 24` at 873 and 913 wide, a 360-wide window offers a sideways pan that
reaches the last column, sorting keeps each row's `position`, and a save with no
preference resolves Compact below 620 design height and Full above it.

## Notes

- The screenshots come from `tools/league_table_shots.gd`, which drives the real
  scene and prints the geometry it shot; the season lives in `user://saves`.
- Acceptance "Full mode aims to show every column on mobile landscape; swipe
  allowed when needed": the aim holds at the 873-wide design space a 1080p
  handset produces; portrait falls back to the sideways pan.
- Rows below the fold still scroll vertically (#69); the header scrolls with
  them, so a sort after a long scroll means scrolling back up.
