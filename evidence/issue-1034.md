# Evidence — issue #1034

- Issue: https://github.com/waigore/footballsim/issues/1034
- Design: [DR-20261203-11](dr-20261203-11) (clarified on #1036)
- PRs: pending
- Platform(s) exercised: macOS desktop 1600 × 900 capture (Godot 4.7.2 `opengl3`), plus headless layout suites at 1600 × 900, 913 × 411 and 730 × 411.

## Expected

- On Today's Fixtures, Europe Tonight and a Calendar day's pending list, home names share one
  vertical edge and away names share another across every row.
- The `v` on a pending row sits on the row's midline, where the score sits on a played row.
- Cup draw pair rows keep the same home and away column edges whatever the pot label says.
- On a wide window Europe Tonight fills left to right in equal-width cells; narrow stays one column.
- At the whistle a pending row becomes the scorecard on the same bands — neither name moves sideways.
- AUTO/WATCH stays inside each cell including on a phone; competition heads stay full width and
  restart the grid.

## Proof

### Screenshots

Today's Fixtures, 1600 × 900. The pending rows read on fixed bands: the kick-off time occupies one
gutter set by the widest time in the list, home names down one edge, `v` on each row's midline, away
names right-aligned to the far band clear of the `AUTO` chip lane. Two equal columns, and the
Confererence League head spans the sheet and restarts the grid.

![Today's Fixtures pending rows on the shared bands](images/issue-1034-league-hub-1600.png)

Europe Tonight, 1600 × 900. The `TONIGHT` list now fills the same two equal columns left to right
instead of one full-width column.

![Europe Tonight on the Results grid](images/issue-1034-league-europe-1600.png)

The Calendar day list, 1600 × 900: the pending cards under the month grid keep the same two name
edges.

![Calendar day list on the shared bands](images/issue-1034-league-calendar-1600.png)

The cup draw body (this catalogue season runs no domestic cup, so the empty state is what the
landing pose shows) and the match report, which keeps its two event columns on the same bands.

![Cup draw landing pose](images/issue-1034-league-cups-1600.png)

![Match report on the shared bands](images/issue-1034-match-report-1600.png)

### Logs

```text
gd-tools test --parallel 4 (impacted selection for this diff)
605 passed, 0 failed

gd-tools test tests/test_ui_plan_rows.gd
32 passed, 0 failed

python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python tools/select_impacted_tests.py --base origin/main --check-complete
impact map complete (694 paths)
```

The suites pin:

- one home edge and one away right edge across two pending hub rows, including one long home name;
- the `v` centred on the row's midline;
- the away band ending before the AUTO/WATCH chip, so no name runs under it;
- a pending hub row keeping both name bands when it settles, on the hub and on a Calendar day;
- Europe Tonight at 1600 × 900 taking two equal columns on one line and wrapping back to the left,
  and at 913 × 411 staying one column;
- a cup draw's home and away columns holding their x across three pairs whose pot labels differ in
  width.

### Coverage of the surfaces in the issue's audit

| Surface | Result |
|---------|--------|
| Today's Fixtures (pending) | fixed bands, `v` at the midline, chip lane reserved |
| Europe Tonight (pending) | fixed bands plus the Results two-column grid |
| Calendar day list (pending) | fixed bands on `ResultCard` |
| Cup draw pairs | one pot column from the widest label, fixed home/away bands |
| Results roundup | unchanged — it is the pattern |
| Europe draw rows | unchanged (`_row_at` already used fixed inset / mid / 0.52) |

## Notes

The bands live in one helper (`LeagueReportCompact.bands(rect, lead, trail)`), which
`LeagueBlock.columns` now reads, so the hub row, the match report block and the calendar card cannot
drift apart again. The per-list reservations are `LeaguePlanRows.gutter` (kick-off gutter from the
widest token) and `LeaguePlanRows.chip_trail` (the chip lane). A played row keeps both reservations,
which is what stops either name moving at the whistle.
