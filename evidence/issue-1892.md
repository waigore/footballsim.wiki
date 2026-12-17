# Evidence — issue #1892

- Issue: https://github.com/waigore/footballsim/issues/1892
- Sub-issues: #1893 wiki, #1894 data, #1895 simulation, #1896 screens
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-04
- Seed pull request: https://github.com/waigore/footballsim/pull/1951 (open; data #1894)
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

### Seed (open)

https://github.com/waigore/footballsim/pull/1951 seeds Chance Liga, Chance
Národní Liga, the MOL Cup, the market rows and the rank-9 move off the five
stubs. It is not merged. Simulation and screens follow on their own pull
requests.

### Still open

- #1895 simulation, including the formal checks
- #1896 New League, tables, barrages, the cup, Europe and the lineup screens

No match screenshots yet. Desktop and mobile both still need a played season.

## Notes

Status: in progress. The wiki write-up is in this change. The seed is #1951.
Simulation and screens follow. The container stays open until those land.
