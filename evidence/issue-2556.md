# Evidence — issue #2556

- Issue: https://github.com/waigore/footballsim/issues/2556
- Parent container: https://github.com/waigore/footballsim/issues/2555
- PRs: none (wiki-only workstream)
- Platform(s) exercised: wiki only; rules apply to desktop and mobile

## Expected

The wiki becomes the authoritative specification for Switzerland's two-tier
pyramid (`SSL` → `SCL`): the 12-club Swiss Super League with its 33+5
full-points split, the 10-club Swiss Challenge League (closed floor), the
two-legged `swiss_barrage` between `SSL` 11th and `SCL` 2nd, the 64-club Swiss
Cup (`SC`, no Super Cup, neutral Stadion Wankdorf final), the SFL tiebreak chain
and `h2h_away_games`, FC Vaduz's cross-border `LIE` rules (Swiss Cup exclusion,
`SUI` UEFA place pass-down, `LIE` `UECL Q2MP` `CUP_ONLY` slot, never Swiss
champion, 64-club pool invariant in both tier states), Swiss registration,
windows and market values, and the new `C-GEOM-28` predicate plus Swiss
extensions on `C-GEOM-01/03/04/05/06/08/12`, with a Design Record and Design
Changelog entry.

## Proof

### Wiki pages updated

- New Design Record: [DR-20261225-21](dr-20261225-21); [Design Records](design-records) index and [Design Changelog](design-changelog) prepended.
- [Season](season): Swiss two-tier chain, counts (SSL 12, SCL 10), rules rows, full Swiss place bands, the 33+5 full-points split under `ssl_split_lock`, the `swiss_barrage` two-leg tie law, SFL tiebreak chain including `h2h_away_games`, FC Vaduz's bands and pass-down, cup pools and out-of-scope, plus the shipped totals (62 leagues, 27 nations, 1,354 clubs, 44 cups).
- [Domestic cups and supercups](domestic-cups): Swiss Cup (`SC`) 64-club all-in-round-1 field, FC Vaduz exclusion, 64-club pool invariant in both Vaduz tier states, lower-tier hosting through the semi-finals, neutral Stadion Wankdorf final, no Super Cup, round-by-round settling and season-two refill.
- [UEFA club competitions](uefa): Liechtenstein's `CUP_ONLY` `UECL Q2MP` slot always selecting FC Vaduz (`LIECHTENSTEIN CUP WINNER`), `SUI` frozen rank-17 access shape, season-one real entrants, Vaduz skip and pass-down, never Swiss champion, no `playoff` slot, and season-two refill row.
- [Registration and associations](registration): SFV association added (27 associations), standard EU/EEA 25-man list with no non-EU cap or permit floor, `exempt["SUI"] = ["SUI", "eu_eea"]`, Swiss windows (`07-01..09-08`, `01-15..02-15`), Vaduz reading Swiss windows.
- [Finances](finances): `SSL`/`SCL`/`SC` prize pools (£20M / £3M / £2.5M), market knobs (`SSL` multiplier 2.1, £22 ticket; `SCL` 1.05, £10) and transfer windows.
- [Season geometry constraints](season-geometry-constraints): extended `C-GEOM-01`, `C-GEOM-03`, `C-GEOM-04`, `C-GEOM-05`, `C-GEOM-06`, `C-GEOM-08`, `C-GEOM-12`; added `C-GEOM-28` (Swiss cross-border invariants) and the Swiss prose section.
- [Simulation rules](simulation-rules), [Home](Home): Switzerland listed with the record link.

### Checks

```text
DR-20261225-21 present in design-records.md and design-changelog.md
All pages above contain Switzerland / SSL / SCL / SC references and link DR-20261225-21
No wiki page still stops the shipped list at twenty-six nations or leaves Switzerland silent
C-GEOM-28 present in Season-geometry-constraints.md with Swiss coverage on C-GEOM-01/03/04/05/06/08/12
```

## Notes

- Wiki-only workstream: the registry/mirror (`data/season_geometry_constraints.*`),
  oracle, fuzz and Alloy proofs for `C-GEOM-28` and the Swiss extensions land
  with the Sim sub-issue #2558, which mirrors this prose.
- Data (#2557) and UX (#2559) sub-issues implement from the same specification.
- Shipped totals corrected to the current baseline after Italy landed: 62
  leagues / 27 nations / 1,354 league clubs / 44 cups and supercups (the
  container's earlier 58/1,110 baseline predates Italy's +222 clubs).
- Evidence index: [Evidence](Evidence).
