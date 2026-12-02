# Evidence — issue #903

- Issue: https://github.com/waigore/footballsim/issues/903
- PRs: https://github.com/waigore/footballsim/pull/927 (merged)
- Platform(s) exercised: desktop Linux (xvfb live capture, 1600x900 window on the
  1280x720 desktop canvas), plus the live catalogue pose for the league table

## Expected

Both columns of a day's results grid show the home club, the score, and the away
club. No name is drawn past its row or past the window edge; a name too wide for
its band is shortened with an ellipsis instead. Layout:
[UX — League season](https://github.com/waigore/footballsim/wiki/ux/league-season).

## Proof

### The reported row is not clipped

The 14 July 2026 list at 1600x900, re-rendered from a generated season: the right
column's away name ends 12 units inside its own row, with the same inset as the
left column. `KÍ` is the whole club name the seed carries for Klaksvík — the
playtest read it as `Kí…` cut off by the edge. Measured: every result row's away
band ends at 1244 of a 1280-wide canvas, against a grid edge of 1256.

![results list at 1600x900](images/issue-903-results-1600.png)

### The real defect: a name fitted at the design size, painted at a bigger one

A row shortens a club name through `LeagueColumns.fit_name`, which measured the
text at the design size (`12`) even though the label it feeds paints at the
density-lifted size (`ChromeDensity.read_size(12)`). On any window where the
reading floor lifts the type — a 2x desktop, a phone — the name was fitted to a
band ~25-75% too small, so the label clipped it mid-word with no ellipsis.

Before, at density 2.625 (`read_size(12)` = 21): the home name paints 275 wide
into a 257 band and is cut at "Ballspiel-Cl", with no ellipsis.

![results row before the fix](images/issue-903-before-dense.png)

After the same render: the name is fitted at the size it paints and ends
`Hamburg-Eimsbütteler Ballspiel-…`.

![results row after the fix](images/issue-903-after-dense.png)

### Logs

The capture harness prints each result label's glyph width, its box and its row
end, and counts cut labels. Before the fix (design HEAD `419b05b`):

```text
=== density=2.625 read_size(12)=21
ROW Hamburg-Eimsbütteler Ballspiel-Club   Home  px=21 glyph=275.0 box=257.0 row_end=632.0 cut=true past_row=false ellipsis=false
TOTAL cut_labels=1
```

On the fix:

```text
=== density=2.625 read_size(12)=21
ROW Hamburg-Eimsbütteler Ballspiel-…      Home  px=21 glyph=257.0 box=257.0 row_end=632.0 cut=false past_row=false ellipsis=true
TOTAL cut_labels=0
```

A stock 1x window is unchanged: the fit measure and the painted size are both 12,
so no name that fit before is shortened now.

### Tests

`tests/test_league_sheets.gd` gains
`test_a_dense_window_shortens_by_the_size_it_paints_not_the_design_size`, which
fails on the old code and passes on the fix. Patch coverage on
`scripts/ui/league_columns.gd` is 4/4 (100%).

`tests/impact_map.toml` moves a `league_columns.gd` edit off the 42-suite league
catch-all onto a `column_fit` domain of eleven consumer suites, so tier 1 stays
inside its five-minute budget; `tests/test_impact_map.gd` pins it.

## Notes

Pure UX change: no sim rule, no registry entry, no formal verification. The
shared helper fix also covers the league table, cup tie cards, the Europe boards
and the pre-match picker, which all fit names through the same function. The
league-table catalogue pose was re-captured for the UX gate.
