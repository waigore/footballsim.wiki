# Evidence — issue #2281

- Issue: https://github.com/waigore/footballsim/issues/2281 (container https://github.com/waigore/footballsim/issues/2279)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Write Japan's 2026/27 rules on the wiki before the Data, Sim and UX sub-issues
of #2279 land:

- A new Design Record and Design Changelog entry with sources.
- Season, Domestic cups and supercups, Registration and associations, and
  Finances pages updated with every figure: 20-club J1 and J2 (38 matchdays
  each), the August–May schedule and the mid-December to February winter
  break, 3 down from J1, 2 up plus the J2 3rd–6th play-offs where the higher
  seed goes through on a draw after 90 minutes (no extra time), 3 down from J2
  against the J3 stub floor, the J1 table order (points, goal difference, goals
  scored, head-to-head, disciplinary points, lots), display-only Asian bands,
  the Emperor's Cup, the 60-club Levain Cup with Asian byes, unlimited foreign
  registration with matchday caps of 5 (J1) and 4 (J2), the eight Partner
  Nation exemptions, transfer windows, prize pools and the query-ceiling
  allowance.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [DR-20261222-07](../dr-20261222-07) | New Design Record with real 2026/27 J.League and JFA sources |
| [Design Records](../design-records) | Index row |
| [Design Changelog](../design-changelog) | Entry |
| [Season](../season) | §Japan on the August–May cycle (Season Start, winter break dates, late finish) and §Japanese place bands (clubs, up/down, table order, disciplinary points, J1 Promotion Play-offs, Asian bands) |
| [Domestic cups and supercups](../domestic-cups) | Emperor's Cup and Levain Cup rows, entry pools, round dates, byes, calendar note and the display-only ACL Two place |
| [Registration and associations](../registration) | Japan (JFA) in the associations list, windows row, §Japanese foreign-player rules with the 5 / 4 matchday caps and the Partner Nations |
| [Finances](../finances) | §Japanese prize pools, windows and query ceilings (+30 at most, ratchet to measured + 2) |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| 20-club J1 and J2, 38 matchdays | Season §Japanese place bands |
| August–May schedule, mid-December to February break | Season §Japan on the August–May cycle |
| J1 bottom 3 down; J2 top 2 up; J2 3rd–6th single-leg play-offs, higher seed hosts and goes through on a draw, no extra time | Season §Japanese place bands |
| J2 bottom 3 against the J3 stub floor | Season §Japanese place bands |
| Tiebreakers: points, goal difference, goals scored, head-to-head, disciplinary points, lots | Season §Japanese place bands |
| Display-only Asian bands | Season §Japanese place bands; Domestic cups §Cup winners and Europe |
| Emperor's Cup (J1, J2, J3/prefectural stubs, winter final) | Domestic cups §What a save runs and §Entrants |
| 60-club Levain Cup with Asian byes | Domestic cups §Entrants |
| Unlimited registration; matchday caps 5 (J1) and 4 (J2) | Registration §Japanese foreign-player rules |
| Partner Nations `THA`, `VIE`, `MYA`, `CAM`, `SIN`, `IDN`, `MAS`, `QAT` | Registration §Japanese foreign-player rules |
| Windows 29 June – 16 September and 1 February – 3 March | Registration §Windows; Finances |
| Prize pools | Finances §Japanese prize pools |
| Query-ceiling allowance | Finances §Japanese prize pools, windows and query ceilings |

## Notes

All acceptance boxes on #2281 are covered and pushed to the wiki. Formal
verification is not needed on this docs-only issue; the predicates land on the
Sim sub-issue of #2279. The record notes two places where the accepted design
deliberately differs from the real 2026/27 regulations (disciplinary points in
the table order, and Qatar as a Partner Nation).
