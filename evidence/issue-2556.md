# Evidence — issue #2556

- Issue: https://github.com/waigore/footballsim/issues/2556
- Parent container: https://github.com/waigore/footballsim/issues/2555
- PRs: none — wiki-only workstream (wiki commit `bcc4635`)
- Platform(s) exercised: wiki documentation (rules apply across desktop and mobile)

## Expected

Publish a Switzerland 2026/27 Design Record and update the rule pages for the `SSL` 33+5 full-points split, `SCL` closed floor, two-leg Barrage, SFL tiebreaks, 64-club `SC` pool, FC Vaduz's cross-border rules, Swiss registration/windows/market values, live UEFA rank-17 access and the `C-GEOM-28` prose.

## Proof

- Design Record: [DR-20261225-21](../dr-20261225-21), linked from [Design Records](../design-records) and [Design Changelog](../design-changelog).
- Updated rule pages: [Season](../season), [Domestic cups and supercups](../domestic-cups), [UEFA club competitions](../uefa), [Registration and associations](../registration), [Finances](../finances), [Season geometry constraints](../season-geometry-constraints), [Simulation rules](../simulation-rules), [Home](../Home).
- Prose mirror matches `data/season_geometry_constraints.md` and `.json` for `C-GEOM-28` and the Swiss clauses on `C-GEOM-01/03/04/05/06/08/12` (verified with the Sim registry and Alloy checks in [evidence/issue-2558](issue-2558)).

## Notes

- Wiki-only sub-issue; closed after wiki push `bcc4635`.
- Follow-up fix: `season.md` shipped totals corrected to 60 leagues / 27 nations / 1,132 league clubs, and DR-20261225-21's totals line aligned to 58/26/1,110/43 -> 60/27/1,132/44 (Italy's Serie C/D seed had not landed).
