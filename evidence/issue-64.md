# Evidence — issue #64

- Issue: https://github.com/waigore/footballsim/issues/64
- PRs: https://github.com/waigore/footballsim/pull/65 (code), wiki commit for these pages
- Platform(s) exercised: docs only

## Expected

Wiki and short in-repo docs for the season sim, saves, rules, calendars, Poisson
vs watch, reports and end of season, with a design record for the save schema,
rules-in-SQLite, the European simplification and the scorer priors.

## Proof

- [Season](season) — the new mechanics page: save vs game data, clock, both
  calendars, standings and places, strongest XI, both outcome paths, synthetic
  priors, end of season, out of scope.
- [UX — League season](ux/league-season) — new screen map and flow.
- [UX](ux) and [UX — Main menu](ux/main-menu) — season screens and the two new doors.
- [Simulation rules](simulation-rules) — season domain in the index.
- [DR-20261124-01](dr-20261124-01) — save schema, `league_rules` fields, calendar
  modes, outcome paths, the position priors and the European simplification.
- [Design Records](design-records) and [Design Changelog](design-changelog) —
  indexes updated.
- In-repo `docs/` were left within the 500-word limit (`python tools/lint_docs_words.py`
  passes); the mechanics live here.

## Notes

Cups, transfers, other leagues and a second season in one save are explicit
non-goals on the season page.
