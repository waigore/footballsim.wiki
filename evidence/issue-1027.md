# Evidence — #1027 Compact New League wizard by region (container)

Parent: [#1027](https://github.com/waigore/footballsim/issues/1027). Sub-issues:
[#1028](https://github.com/waigore/footballsim/issues/1028) data/schema,
[#1029](https://github.com/waigore/footballsim/issues/1029) reusable controls,
[#1030](https://github.com/waigore/footballsim/issues/1030) wizard UX,
[#1031](https://github.com/waigore/footballsim/issues/1031) wiki.

## Expected outcome

The New League form lists Europe and its nations in authored order, one row per
nation with a floor select and a cups tick. A floor buys that league and every
league above it; `NOT IN THIS SAVE` leaves the nation out and leaves its cups row
disabled in place with `CUPS NEED A LEAGUE`, remembering the choice. UEFA sits at
the foot of Europe and is live only while a European nation has a floor. Wide
windows place several nation rows side by side; a phone stays one column. An open
list is an overlay: no row moves, nothing clips, and it never paints under the
pinned `CREATE SEASON` bar. Every nation off dims `CREATE SEASON` with
`Pick at least one nation to include.`

Decision: [DR-20261203-10](dr-20261203-10).

## Proof

| Check | Result |
|-------|--------|
| `test_league_setup.gd` | 14 passed — authored region/country order, one region per seeded country, floor → close-up for every chain, option copy, `floors_from` round-trip, chained-less competition, grouping and the `UNGROUPED` tail, cups eligibility, zero nations |
| `test_ui_floor_controls.gd` | 12 passed — select prints its option, list caps at five rows and scrolls, flips up at the fold, row-exact presses, keyboard mark/Home/End, disabled tick keeps label + tick + reason at the same height, no Window/Popup/OptionButton |
| `test_league_sheets.gd` | 92 passed — region blocks and authored order, floor buys the tiers above, cups disabled in place and remembered, UEFA gating, wide/narrow columns, list overlay never moves a row and never paints under the bar, zero nations dims CREATE |
| `test_ui_start_board.gd` | 19 passed — every floor select and cups tick lands on its layout rect and prints its own string |
| `test_league_cup_ui.gd` | 12 passed — floor picks drive cups through the real doors; all-off creates a save with no cups |
| Tier-1 impacted suites (`--parallel 4`) | 678 passed, 0 failed |
| `coverage diff --patch` | PASS — 86% vs 80% required |
| `check_league_setup_constraints.py --check --plants --prove` | 3 predicates, 6 plants, 1 control; all three predicates proved against the shipped seed and every plant |
| `check_constraints_all.py --check` | 18 registries, 195 facts, 0 pending |
| arch / ui / docs / no-comments lints | OK |

## Geometry

Captured on macOS arm64 with `tools/new_league_region_shots.gd` at 1600×900
(1600×900 design space) and a phone pose (730×411 design space). Doors printed by
the harness:

- Desktop, two nation columns: `wfloor:England=278x40@111,228`,
  `wcups:England=189x40@389,228`, `wfloor:Spain=278x40@677,228`,
  `wuefa=1120x40@24,316`, `create=240x46@24,542`.
- Phone, one column, finger height: `wfloor:England=331x44@98,200`,
  `wcups:England=115x44@429,200`, `wuefa=520x44@24,392`.
- Open list on the phone flips up above its row and stays below the header:
  `wpick:England:PL=352x44@91,63` … `wpick:England:NL=352x44@91,247`, clear of
  `create` at y=359.

## Screenshots

![New League desktop, two nation columns](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1027-new-league-desktop.png)

![New League with the England floor list open](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1027-new-league-list.png)

![New League on a phone, one column](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1027-new-league-phone.png)

![New League phone with the floor list open](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1027-new-league-phone-list.png)

## Platforms exercised

- macOS arm64 desktop (1600×900) and the phone design space (411 units tall,
  touch input) driven in-engine.
- No Android hardware pass in this run.
