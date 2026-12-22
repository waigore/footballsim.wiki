# Evidence — issue #2286

- Issue: https://github.com/waigore/footballsim/issues/2286 (container https://github.com/waigore/footballsim/issues/2285)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Write South Korea's rules on the wiki before the Data, Sim and UX sub-issues
of #2285 land:

- A new Design Record and Design Changelog entry with 2026 K League sources.
- Season, Domestic cups and supercups, Registration and associations, and
  Finances pages updated with every figure: the calendar-year cycle with a
  December rollover, the 12-club K League 1 33+5 Final A / Final B split, the
  14-club K League 2 39-match triple round-robin with a closed floor, the
  goals-scored-first table order, the 12th/1st swap and the two cross-tier
  play-offs, Gimcheon Sangmu as a normal club, display-only Asian bands, the
  March–November Korea Cup, unlimited foreign registration with foreign
  goalkeepers, matchday caps of 5 / 4 with the 4-foreign limit in cross-tier
  play-offs, transfer windows, prize pools and the query-ceiling allowance.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [DR-20261222-08](../dr-20261222-08) | New Design Record with 2026 K League and KFA sources |
| [Design Records](../design-records) | Index row |
| [Design Changelog](../design-changelog) | Entry |
| [Season](../season) | §Korean calendar-year cycle (dates, Season Start, December rollover) and §South Korean place bands (split, clubs, closed floor, goals-scored-first order, Gimcheon Sangmu, play-off ladder, two cross-tier play-offs, Asian bands) |
| [Domestic cups and supercups](../domestic-cups) | Korea Cup row, entry pool, round dates, calendar note and the display-only ACL Two place |
| [Registration and associations](../registration) | South Korea (KFA) in the associations list, windows row, §South Korean foreign-player rules (foreign goalkeepers, 5 / 4 caps, 4 in cross-tier play-offs) |
| [Finances](../finances) | §South Korean prize pools, windows and query ceilings (+30 at most, ratchet to measured + 2) |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| Calendar-year cycle, February/March to November, December rollover | Season §Korean calendar-year cycle |
| 12-club K League 1, 33 matchdays + 5-match Final A / Final B split | Season §South Korean place bands |
| 14-club K League 2, 39-match triple round-robin, closed floor | Season §South Korean place bands |
| Points, goals scored, goal difference, wins, head-to-head, lots | Season §South Korean place bands |
| 12th/1st swap; 11th v 2nd two legs; 10th v winner of 3rd–5th single-leg ladder (4v5, then 3rd v winner, higher seed through on a draw) | Season §South Korean place bands |
| Gimcheon Sangmu as a normal club | Season §South Korean place bands; DR |
| Display-only Asian bands | Season §South Korean place bands; Domestic cups §Cup winners and Europe |
| Korea Cup, March to November, K League 1 + K League 2 + K3/K4 stubs, Asian berth | Domestic cups §What a save runs, §Entrants, §The calendar |
| Unlimited registration, foreign goalkeepers, caps 5 / 4, 4 in cross-tier play-offs | Registration §South Korean foreign-player rules; Season (cross-tier play-offs) |
| Windows 1 January – 26 March and 20 June – 20 July | Registration §Windows; Finances |
| Prize pools | Finances §South Korean prize pools |
| Query-ceiling allowance | Finances §South Korean prize pools, windows and query ceilings |

## Notes

All acceptance boxes on #2286 are covered and pushed to the wiki. Formal
verification is not needed on this docs-only issue; the predicates land on the
Sim sub-issue of #2285. The record explains where the accepted design
deliberately simplifies the real 2026 rules (fixed league sizes, Gimcheon
Sangmu as an ordinary club, a calendar-year Korea Cup, and a four-place Asian
shape).
