# Evidence — issue #1879

- Issue: https://github.com/waigore/footballsim/issues/1879
- Parent: [#1878](https://github.com/waigore/footballsim/issues/1878)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261220-02
- Platform(s) exercised: wiki rules pages and in-repo docs only; desktop and mobile read the same pages

## Expected

Turkey's domestic rules are written down beside the shipped seed: the Süper Lig
(`TSL`) and 1. Lig (`TL1`) pyramid, the 1. Lig 3rd–7th play-off ladder, TFF
Art. 9 head-to-head, the 54-club Türkiye Kupası, the January four-team Süper
Kupa, TFF foreign and matchday rules with the Season 1 cup exemption, and
rank-10 UEFA access. In-repo docs name Turkey as a shipped nation.

## Proof

### Wiki (this change)

Design record:

https://github.com/waigore/footballsim/wiki/dr-20261220-02

Rules pages:

- [Season](https://github.com/waigore/footballsim/wiki/season) — Turkish place
  bands, the 1. Lig ladder, TFF head-to-head, Europe and registration.
- [Domestic cups and supercups](https://github.com/waigore/footballsim/wiki/domestic-cups)
  — Türkiye Kupası entrants, draw, venues, settling and rollover; the Süper Kupa
  four-team January draw and season-one priors.
- [UEFA club competitions](https://github.com/waigore/footballsim/wiki/uefa) —
  Turkey as a live association and the rank-10 access paragraph.
- [Registration and associations](https://github.com/waigore/footballsim/wiki/registration)
  — TFF windows, foreign/senior-foreign caps, Turkish floors, 1. Lig matchday
  cap and the Season 1 cup exemption.
- [Season geometry constraints](https://github.com/waigore/footballsim/wiki/Season-geometry-constraints)
  — the `C-GEOM-13` ladder and the cup/swap readings.
- Indexes: [Simulation rules](https://github.com/waigore/footballsim/wiki/simulation-rules),
  [Home](https://github.com/waigore/footballsim/wiki/Home),
  [Design Records](https://github.com/waigore/footballsim/wiki/design-records),
  [Design Changelog](https://github.com/waigore/footballsim/wiki/design-changelog).

### Merged behaviour the pages document

The rules match the merged Turkish stack on `main` (container #1878):

| Theme | PRs |
|-------|-----|
| Seed TSL/TL1, Türkiye Kupası, Süper Kupa, rank-10 TUR slots | #1891 |
| Tier templates and name pools | #1938, #1939 |
| Cup activation, refill pools, Süper Kupa pairings | #1942 |
| TFF windows | #1941 |
| TFF Art. 9 head-to-head | #2001 |
| 1. Lig play-off ladder, neutral Atatürk final, `C-GEOM-13` | #2073 |
| TFF A-list quotas and repair, `C-ELIG-17` | #2100, #2101 |
| Season 1 TK exemption and Season 2 tier A-list in TK | #2103 |
| Live UEFA TUR access through TSL and TK | #2106 |
| TL1 six-foreigner matchday cap and relaxation | #2107 |

### In-repo docs

`docs/data.md` lists thirty-one leagues across thirteen nations including
Turkey's `TSL`/`TL1` (stamped from #1891), `docs/deferred.md` names TUR under
the live pyramids and thirteen shipped nations, and `docs/requirements.md` reads
the thirteen shipped pyramids. No in-repo doc change is needed for the wiki
issue.

### Checks

No code changed, so no test suite ran. The page edits were reviewed against the
seed rows and the Turkish rules code (`TurkeyPlayoff`, `TurkeyCupRows`,
`TffHeadToHead`, `MarketTurkey`, `LineupSheetCap`, `LineupEligibility`,
`LeagueEuropePicks`/`LeagueEuropeEntries`, and the `TSL`/`TL1`/`TK`/`TSK`
`competition.rules`).

## Notes

All issue tasks finished. This is a wiki-only issue: the rules pages and the
Design Record are pushed; the container's remaining work stays on #1878 (sim
substitution guard/formal predicate and UX #1882).

A second review pass corrected three wordings so the pages match the agreed
Turkey rules:

- The 1. Lig list limit is now written as at most six foreigners on the pitch
  at once, checked on the starting eleven and at every live substitution.
- The Süper Kupa cascade now says a duplicate or empty slot cascades to the
  next unused Süper Lig club (one not already in another slot).
- Window-close repair now says the club sheds excess foreigners under both the
  total and senior foreign caps.

The edits are on Registration and associations, Season, Domestic cups and
supercups, the Design Record DR-20261220-02 and the Design Changelog.
