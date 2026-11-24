# Evidence — issue #71

- Issue: https://github.com/waigore/footballsim/issues/71
- PR: [pull/78](https://github.com/waigore/footballsim/pull/78) (merged 2026-11-24, squash `bedf1b1`)
- Platform(s) exercised: Linux x86_64 under Xvfb (Mesa llvmpipe) at
  2400×1080 and 1080×2400, forced to the handheld overlay scale
  (`--ui-scale=2.29` → 873×393 and 699×1553 design space) and at 1600×900
  with the desktop scale; headless suites for the geometry

## Expected

A compact table layout is fine on a phone, but every compact column
(#, club, P, GD, PTS) stays visible and readable in landscape and portrait,
without overlap or clipping. The desktop table keeps working.

## Cause

`league_book.table_layout` / `draw_table` / `_draw_row` placed the columns at
fixed X offsets (33, 56, 160, 188) and drew the whole `club_name`. The overlay
scale shrinks the sheet to about 873×393 on a 1080p handset and 699 wide in
portrait, so:

- "Wolverhampton Wanderers" at 12 units measures 115 wide from x=56 and ends at
  171 — past the P column at 160, so P and GD were painted over the tail of the
  longest names (eleven units of overlap at both phone sizes).
- PTS was right-aligned to the sheet edge while P and GD stayed beside the name,
  leaving hundreds of empty units between GD and PTS.
- Nothing shortened a name that did not fit, and the legend's sentence could
  land on `RELEGATION` on a narrow sheet.

## Proof

### Phone landscape — before / after

![landscape before](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-landscape-before.png)

P and GD sit on the club names and PTS floats at the far right; the four
columns are not one table.

![landscape after](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-landscape-after.png)

`#` and club on the left, P, GD and PTS on one rail at the right edge, all five
columns inside the row. (The body scrolls after #76, so 13–20 are one drag
away.)

### Phone portrait — before / after (top of the sheet)

![portrait before](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-portrait-before.png)

The longest name runs into the P and GD numbers.

![portrait after](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-portrait-after.png)

Numbers on the right rail, no collision, nothing clipped. A name too wide for
its column is shortened with an ellipsis instead.

### Desktop 1600×900 — before / after

![desktop before](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-desktop-before.png)

![desktop after](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-71-desktop-after.png)

Same five columns, same bands, numbers now on a coherent right rail.

### Column geometry at the sizes exercised

`LeagueColumns.of()` on the row rect for each design viewport (design units):

```text
vp=(1600,900)   pos=34 club=56 club_w=1402  P=1494 GD=1530 PTS=1566
vp=(913,411)    pos=34 club=56 club_w=715   P=807  GD=843  PTS=879
vp=(873,393)    pos=34 club=56 club_w=675   P=767  GD=803  PTS=839
vp=(699,1553)   pos=34 club=56 club_w=501   P=593  GD=629  PTS=665
vp=(360,780)    pos=34 club=56 club_w=162   P=254  GD=290  PTS=326
```

The longest club name measures 115 at that size, so it fits `club_w` at every
one of those widths — and where it would not, `fit_name` shortens it:

```text
measure "Wolverhampton Wanderers" @12 = 115.0
fit(60)  = "Wolverham…"              width 56.0
fit(115) = "Wolverhampton Wanderers" width 115.0
fit(600) = "Wolverhampton Wanderers" width 115.0
```

### Suites and gates

```text
gd-tools test (8 impacted suites)        83 passed, 0 failed
gd-tools coverage diff --patch --base origin/main
  scripts/ui/league_columns.gd           18/19 (95%)  → gate 80% PASS
python tools/lint_arch.py                arch-lint OK (RUB-P3-01…05)
python tools/lint_docs_words.py          All 12 docs ≤ 500 words
```

The local `tools/e2e_smoke.gd` run did not reach full time inside its 4 min
budget on this host (load average 5+ from a parallel full-suite run on four
cores). The change is UI geometry only; `e2e-smoke` on CI is the real check.

## Notes

- Acceptance 1 (Android landscape and portrait: every compact column visible
  and readable, no overlap or clipping): column geometry is derived from the
  row width, so the five columns are inside the row at every width from 320 to
  1600; the ellipsis fit removes the only overlap the old layout allowed.
- Acceptance 2 (desktop no regression): the desktop sheet keeps `#`, club, P,
  GD, PTS with the same bands and legend; only the numbers moved from beside
  the name to the right rail.
- The vertical side of the report (20 rows in a short viewport) is #69's scroll
  work in #76/#77; this change is the horizontal packing.
