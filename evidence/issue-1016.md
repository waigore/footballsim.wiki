# Evidence — #1016 Live UEFA coefficients and access-list roll (container)

Parent: [#1016](https://github.com/waigore/footballsim/issues/1016). Sub-issues:
[#1017](https://github.com/waigore/footballsim/issues/1017) wiki,
[#1018](https://github.com/waigore/footballsim/issues/1018) sim,
[#1020](https://github.com/waigore/footballsim/issues/1020) UX,
[#1022](https://github.com/waigore/footballsim/issues/1022) data.

Merged: [#1040](https://github.com/waigore/footballsim/pull/1040) (core engine,
squash `50659af`) and [#1051](https://github.com/waigore/footballsim/pull/1051)
(seeded qualifying draws, live pots, club-coefficient readings; squash
`6c7c18c`). Rules: [DR-20261203-09](dr-20261203-09).

## Expected outcome

Association places, entry rounds, pots and the league-phase tiebreak follow
live Annex D coefficients instead of a frozen 2026/27 list; the base shape lags
two seasons and EPS/title holders lag one; every league phase holds exactly 36
clubs by composition (no slice); Liechtenstein stays cup-only and Russia out;
seeded priors reproduce the shipped shape; the `uefa-access` domain proves it.

## Proof

| Check | Result |
|-------|--------|
| Prior ranking reproduces shipped order | the seeded priors through the rank table give ENG, ITA, ESP, GER, FRA, NED … identical to the shipped FIFA order for all 54 associations |
| Shipped shape reproduced (season 1) | access binding counts equal the shipped `competition_member` counts for every round (Q1 28, Q2CH 10, Q2LP 4, Q3LP 6, POCH 4, LP 29 …) |
| Every league phase closes to 36 | after a played season all three competitions draw exactly 36 (`test_uefa_live_access`); the composition — direct + feeder winners + drop-ins — sums to 36 with no slice |
| Two rollovers then play season 3 | season 3 binds 237 slots and plays to UCL/UEL/UECL league phases of 36 each |
| Determinism | a reload reproduces the ledger row-for-row (`test_uefa_coefficients`) |
| Association coefficient divisor | points ÷ distinct clubs entered, truncated to three decimals |
| Seeding value | `max(club five-year, 0.20 × association)`, monotonic pot order |
| `test_uefa_live_access.gd` | 5 passed — seed tables, prior order, shipped counts, 36 closure, reserve coverage |
| `test_uefa_coefficients.gd` | 6 passed — ledger, divisor, window, floor, pots, reload |
| `test_uefa_access_constraints.gd` | 10 passed — registry, scopes, clean/green and breach/red readings, plant corpus |
| `check_uefa_access_constraints.py --check --plants` | 9 predicates, 9 with tiers, 0 deferred, 10 plants, 1 control |
| `check_alloy.py --model tools/formal/uefa_access/model.als` | clean and satisfiable; 9 broken variants caught |
| `check_constraints_all.py --check` | 20 registries, 213 facts, 0 pending |
| Full Europe + rollover + seed suites | green; whole repository impacted selection green |
| CI `tests` / `build` / `ux-vlm` / `docs-lint` / `arch-lint` / `e2e-smoke` | pass |

## Screenshots

![UEFA live ranking: the Europe stage](images/ux-pr1016-league-europe.png)

The Europe hub at the shipped seed; the RANKINGS tab beside the competitions
reads the live five-season order, the single-season EPS race and both the
active (N+1) and provisional (N+2) place counts.


## Follow-up (#1051)

| Check | Result |
|-------|--------|
| Seeded qualifying draws | 14 UCL Q1 ties: 0 same-association, 14 with the higher-coefficient club on the second leg |
| Live pots | pot ceremony and draw read `max(club five-year, 0.20 × association)`; `LeagueUefaBands` retired |
| Club coefficient reading | a continental club's page carries `UEFA COEFFICIENT` — five-season, seeding value, association total, and the floor when it lifts the club |
| Tiebreak caption | the league-phase table caption names PTS · GD · GF · AWAY GF · WINS · AWAY WINS · OPPONENTS · DISCIPLINE · COEFFICIENT |
| Patch coverage / impacted suites | 92% patch coverage; impacted selection 137 tests green |

## Notes

- Wiki pushed: UEFA club competitions rewritten off the frozen list; Multi-season
  drops "No live coefficients"; new `uefa-access-constraints` page; DR-20261203-09
  and its changelog entry; `docs/deferred.md` lifts the coefficient-roll out-of-scope.
- Superseded: the frozen-access ruling in DR-20261128-15; `LeagueUefaBands`, the
  four-association `rules.access`, `rules.shape` and `rules.pot_bands`.
- The 36-club closure fixes a real defect: the old `field()` collected every alive
  club plus every cup-tie winner and sliced to 36, so the seeded UCL resolved to 37
  with one silently dropped.
