# Evidence — issue #1411

- Issue: https://github.com/waigore/footballsim/issues/1411
- Design: [DR-20261209-02](../dr-20261209-02)
- PR: https://github.com/waigore/footballsim/pull/1469
- Platform(s) exercised: macOS headless (Godot 4.7.2), GitHub Actions (Linux)

## Expected

Every scrollable columnar table keeps its column-label band readable while the
rows move, on phone and desktop. Season TABLES keeps its competition/group tabs,
FULL group captions, Compact/Form heads and the Form `LAST 5 · OLDEST FIRST`
caption on screen; a clipped table says `MORE BELOW`. Europe league-phase and
CONMEBOL group tables use wiki-style sticky — the head scrolls to the clip top,
then sticks until that table ends. A required CI lint fails closed on a new
column-head kind.

## Proof

`LeagueBody` auto-pins items that carry `"sticky": true` or use the closed
`head` / `eu_head` kinds, and a broken counter turns on the shared cue whenever
a sticky head can scroll. `TableBoard` draws the heads, captions and tabs in a
fixed layer over an opaque band; `StickyBand` drives the Europe and CONMEBOL
heads, and the CONMEBOL group board now paints through `EuropeStageBoard`.

Runtime asserts:

- a phone season table keeps every head at its screen row through the full
  scroll and a press on the pinned `PTS` head still sorts;
- `MORE BELOW` shows while the table is clipped and goes at the last row;
- a market-menu tap in the head band does not read a sticky door;
- the Europe head sticks at `LeagueChrome.HEADER` after a 400-unit scroll and
  leaves at its `table_end`;
- the CONMEBOL group board lays a sticky head before every group's rows (8
  heads, 32 rows).

CI guard: `tools/lint/lint_sticky_heads.py --self-test` and
`tools/lint/lint_sticky_heads.py`, backed by `data/sticky_heads.json`, run in
`static-lints`. Local tier-1: 9-suite `sticky_heads` domain, 309 passed,
patch coverage 94%.

Live captures from the PR: [league table](images/ux-pr1469-league-table.png) ·
[league hub](images/ux-pr1469-league-hub.png) ·
[Europe](images/ux-pr1469-league-europe.png) ·
[CONMEBOL](images/ux-pr1469-league-conmebol.png).

## Status

Merged in #1469. Tier-1 checks on the squash merge: `static-lints`,
`constraints-lint`, `build`, `tests`, `e2e-smoke` and `ux-vlm` all pass.
