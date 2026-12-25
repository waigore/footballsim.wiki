# Evidence — issue #2357

- Issue: https://github.com/waigore/footballsim/issues/2357 (container https://github.com/waigore/footballsim/issues/2356)
- PRs: wiki only (no code PR)
- Design Record: [DR-20261223-01](../dr-20261223-01)
- Platform(s) exercised: wiki pages (no runtime)

## Expected

Write the accepted Denmark design onto the Simulation rules pages: 3F Superliga and
Betinia Liga 6/6 splits, total-away-goals tiebreaks, the dynamic European play-off,
the 58-club DBU Pokalen, UEFA rank-16 access, registration and market rows, plus a
Design Record and Design Changelog entry.

## Proof

| Acceptance item | Proof |
|-----------------|-------|
| Design Record and changelog | [DR-20261223-01](../dr-20261223-01) is listed on [Design Records](../design-records) and [Design Changelog](../design-changelog) |
| Season / pyramid | [Season](../season) Danish place bands, 6/6 splits, `away_gf` tiebreaks, play-off pairing table, table bands |
| Domestic cups | [Domestic cups](../domestic-cups) DBU Pokalen 58-club stagger, holder swap, Round 2 separation, two-legged QF/SF, Parken final, no Super Cup |
| UEFA | [UEFA](../uefa) Denmark rank 16, stub replacement, `playoff` slot |
| Registration and finances | [Registration](../registration) EU/EEA list and Danish windows; [Finances](../finances) `DSL` / `DSL2` / `DBP` market rows |
| Geometry wording | [Season geometry constraints](../Season-geometry-constraints) Denmark notes for `C-GEOM-08`, `C-GEOM-12` and `C-GEOM-27` |

Issue #2357 was reviewed and closed. Container roll-up: [evidence/issue-2356](issue-2356).
