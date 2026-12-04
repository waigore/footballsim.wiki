# Evidence — issue #1034

- Issue: https://github.com/waigore/footballsim/issues/1034
- Design: [DR-20261203-11](dr-20261203-11) (clarified on #1036)
- PRs: https://github.com/waigore/footballsim/pull/1043
- Platform(s) exercised: Linux capture from the `ux-vlm` CI job (Godot 4.7.2 `opengl3`,
  1600 × 900), plus headless layout suites at 1600 × 900, 913 × 411 and 730 × 411.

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

Today's Fixtures, 1600 × 900. Pending rows read on fixed bands: the kick-off time occupies one
gutter set by the widest time in the list, home names down one edge, `v` on each row's midline, away
names right-aligned to the far band clear of the `AUTO` chip lane. Two equal columns, and the
conference-league head spans the grid and restarts it.

![Today's Fixtures pending rows on the shared bands](images/issue-1034-league-hub.png)

Europe Tonight, 1600 × 900 — the `TONIGHT` list now fills the same two equal columns left to right
instead of one full-width column.

![Europe Tonight on the Results grid](images/issue-1034-league-europe.png)

The Calendar day list, 1600 × 900: the pending cards under the month grid keep the same two name
edges.

![Calendar day list on the shared bands](images/issue-1034-league-calendar.png)

The match report keeps its two event columns on the same bands.

![Match report on the shared bands](images/issue-1034-match-report.png)

### Logs

```text
gd-tools test --coverage --parallel 4 (impacted selection for this diff)
456 passed, 0 failed · patch coverage 92% (80% required) · 3m08s

python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python tools/select_impacted_tests.py --base origin/main --check-complete
impact map complete (749 paths)

CI on PR #1043 (8009140): tests, e2e-smoke, build, static-lints, constraints-lint,
ai-bench-report and ux-vlm — all pass.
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
| Europe draw rows | unchanged (`_row_at` already used a fixed inset / mid / 0.52) |

The cup draw body has no live pose in this catalogue season (the seed runs no domestic cup), so its
columns are pinned by `test_the_cup_draw_pair_columns_ignore_the_pot_label` rather than a screenshot.

## Notes

The bands live in one helper (`LeagueReportCompact.bands(rect, lead, trail)`), which
`LeagueBlock.columns` now reads, so the hub row, the match report block and the calendar card cannot
drift apart again. The per-list reservations are `LeaguePlanRows.gutter` (kick-off gutter from the
widest token) and `LeaguePlanRows.chip_trail` (the chip lane). A played row keeps both reservations,
which is what stops either name moving at the whistle.

The tier-1 suite set is 23 suites: the new `fixture_bands` impact-map domain names the surfaces
that draw both names on one line, so a row-geometry edit no longer pulls the whole league and
market group into the five-minute job; tier 2 still runs the full tree. The ux-vlm gate grades the
whole catalogue for a shared `ui/**` edit; its spacing rubric now skips decorative edge handles
(the drawer tab's hamburger and a scrollbar thumb) so a flush handle is not read as a clipped door.
