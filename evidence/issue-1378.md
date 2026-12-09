# Evidence — issue #1378

- Issue: https://github.com/waigore/footballsim/issues/1378
- Parent: https://github.com/waigore/footballsim/issues/1377
- Wiki commits: `5241260` (rules and Design Record), `ba8e76c` (the two UX pages)
- Platform(s) exercised: docs only

## Expected

The wiki names every Players of Interest rule and UI surface the code ships,
including the two UX pages the reopening called out: `ux/league-season` and
`ux/player-dashboard`.

## Proof

- `Season § Players of Interest` documents `player_interest`, eligibility,
  transfer/loan/release survival, retirement auto-drop, no Watch coupling,
  `player_form` and its exact update lifecycle, and the named constraints.
- `Transfer hub § Starred players pin every band` documents pre-cap pinning and
  paging across all bands and the Continue digest.
- `Player development § Player form` and the new `Player interest constraints`
  page mirror `C-PINT-01..07`; `Constraints registry` links it.
- `DR-20261209-01` and `Design Changelog` record the accepted design.
- `UX — League season` (`ba8e76c`) adds the `PLAYERS OF INTEREST` panel row and
  paged sheet, two-line rows, search/`REMOVE`, empty state, post-retirement
  `SEASON UPDATE` brief, hold/gold action and states.
- `UX — Player dashboard` (`ba8e76c`) adds the header star (custom PNG, compact
  44×44), the `FORM` block and its `—`/gold states, and amends the old
  "no per-match rating" line to point at `player_form`.

## Status

Resolved. The UX pages and the evidence index are pushed on wiki `master`.
