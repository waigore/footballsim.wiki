# Evidence — issue #1892

- Issue: https://github.com/waigore/footballsim/issues/1892
- Sub-issues: #1893 wiki, #1894 data, #1895 simulation, #1896 screens
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-04
- Merged PRs: #2090 (FAČR windows), #2091 (Czech rules templates and projection), #2092 (season order reads the tier graph)
- Seed and tier graph pull request: https://github.com/waigore/footballsim/pull/2110 (open)
- Platform(s): desktop and mobile — not exercised yet

## Expected

From #1892, a player can include Czechia in New League and play Chance Liga
(`CZ1`), Chance Národní Liga (`CZ2`) and the MOL Cup (`CZC`) on desktop and
mobile. Matchday 30 locks a three-band split (places 1–6 play on, 7–10 stay
locked, 11–16 play on), the final table stays in that band order, and two-leg
barrages pair Chance Liga 14th with Chance Národní Liga 3rd and 15th with 2nd.
Slavia Prague B and Baník Ostrava B follow the reserve rules. The MOL Cup is a
48-club single-leg knockout with a neutral final at Fortuna Arena, Prague, and
Czechia has no Super Cup. The five Czech UEFA stubs, including the last
permanent Champions League league-phase place, become real Chance Liga clubs
under frozen rank 9, then later seasons refill from live results. The FAČR
5-non-EU on-pitch cap and the LFA head-to-head order are live. The written
rules are part of that.

## Proof

### Wiki (this change)

Design record:

https://github.com/waigore/footballsim/wiki/dr-20261217-04

Rules pages: Season, Domestic cups and supercups, UEFA club competitions,
Registration and associations, Season geometry constraints, Simulation rules
and Home.

### Rules wiring (merged)

- https://github.com/waigore/footballsim/pull/2090 opens Czechia's FAČR transfer windows.
- https://github.com/waigore/footballsim/pull/2091 adds the Czech rules templates and domestic projection entries.
- https://github.com/waigore/footballsim/pull/2092 makes the season competition order read the tier graph, so a tier lands in one place.

### Seed and tier graph (open)

https://github.com/waigore/footballsim/pull/2110 seeds Chance Liga (`CZ1`),
Chance Národní Liga (`CZ2`), the 48-club MOL Cup (`CZC`), the Czech market rows
and youth names, and moves the five Czech UEFA stubs onto real clubs under the
rank-9 list. It also adds Czechia to the Europe region and tier graph.

### Still open

- #1895 simulation: split, two-leg barrages, B-teams, LFA head-to-head, FAČR
  5-non-EU on-pitch cap, MOL Cup pools / UEFA access, and the formal checks.
  This work still sits on the `feat/czechia-*-wait` side branches and needs
  re-landing on main in small PRs.
- #1896 New League, tables, barrages, the cup, Europe and the lineup screens.

No match screenshots yet. Desktop and mobile both still need a played season.

## Notes

Status: in progress. Design record [[dr-20261217-04]] is accepted. Seed is
#1985. Mark draft stack PRs ready and merge hop-by-hop only after seed lands on
main (do not merge into the seed-only branch — suite cap). Issues stay open.
