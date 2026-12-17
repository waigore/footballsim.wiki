# Evidence — issue #1892

- Issue: https://github.com/waigore/footballsim/issues/1892
- Sub-issues: #1893 wiki, #1894 data, #1895 simulation, #1896 screens
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-04
- Seed pull request: https://github.com/waigore/footballsim/pull/1985 (open data-only; supersedes #1951)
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

https://github.com/waigore/footballsim/pull/1985 seeds Chance Liga, Chance
Národní Liga, the MOL Cup, the market rows and the rank-9 move off the five
stubs (data-only; supersedes closed #1951). Simulation and screens are drafted
as a stack that must not squash into the seed branch before #1985 is on main.

### Sim / UX stack (draft — after #1985)

| Hop | PR |
|-----|----|
| Split / barrages / H2H | https://github.com/waigore/footballsim/pull/1986 |
| FAČR 5 non-EU on-pitch | https://github.com/waigore/footballsim/pull/1987 |
| MOL Cup + UEFA + templates | https://github.com/waigore/footballsim/pull/1988 |
| Table bands / labels / cue | https://github.com/waigore/footballsim/pull/1989 |
| C-GEOM-12 multi-band | https://github.com/waigore/footballsim/pull/1990 |

Branches: `feat/czechia-*-wait` on `feat/czechia-seed-only-1894`.

### Still open

- #1895 simulation, including the formal checks
- #1896 New League, tables, barrages, the cup, Europe and the lineup screens

No match screenshots yet. Desktop and mobile both still need a played season.

## Notes

Status: in progress. Design record [[dr-20261217-04]] is accepted. Seed is
#1985. Mark draft stack PRs ready and merge hop-by-hop only after seed lands on
main (do not merge into the seed-only branch — suite cap). Issues stay open.
