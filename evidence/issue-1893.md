# Evidence — issue #1893

- Issue: https://github.com/waigore/footballsim/issues/1893
- Parent: [#1892](issue-1892)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-04 (linked from the #1892 evidence page and from Season, Registration and Simulation rules)
- Merged PRs: #2199 (initial in-repo docs), #2212 (docs gaps and on-pitch cap alignment)
- Platform(s): documentation only

## Expected

The wiki and in-repo docs describe Czechia as the fourteenth shipped nation:
pyramid, split, two-leg barrages, B-teams, the MOL Cup with no Super Cup, the
FAČR 5-non-EU matchday cap and windows, LFA head-to-head tiebreaks, and UEFA
rank-9 access.

## Proof

| Topic | Wiki page |
|-------|-----------|
| Pyramid, MD 30 split, place bands, barrages, B-teams, LFA head-to-head | [Season](../season) — "Czech place bands (2026/27)" |
| MOL Cup 48-club stagger, neutral Fortuna Arena final, no Super Cup | [Domestic cups and supercups](../domestic-cups) |
| Rank-9 season-one shape and live refill | [UEFA club competitions](../uefa) |
| FAČR exemptions, 25-man list, 5-non-EU on-pitch cap, windows | [Registration and associations](../registration) |
| `C-GEOM-12` 6/4/6 split, `C-GEOM-04` barrages, `C-GEOM-05` MOL Cup (marked proved) | [Season geometry constraints](../Season-geometry-constraints) |
| `C-LINEUP-13` names Czechia's five non-EU on-pitch cap | [Lineup constraints](../Lineup-constraints) |
| Design Record | [DR-20261217-04](../dr-20261217-04) |

In-repo docs (PR #2212): `docs/data.md` counts 35 leagues, 15 nations, 768
clubs and 30 cups, listing `CZC` and `NMC`; `docs/deferred.md` names Czechia
in the live pyramids and notes no Czech Super Cup; `docs/requirements.md`
counts fifteen shipped pyramids.

The final wiki pass (this issue) leaves the Czech named bench uncapped and
caps the starting eleven and every live substitution at five non-EU players on
the pitch, matching the agreed design, while keeping the Greek matchday sheet
cap separate. PR #2212 aligns the engine, the `C-LINEUP-13` registry and tests
with the same rule.
