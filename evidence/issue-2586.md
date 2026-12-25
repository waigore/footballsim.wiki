# Evidence — issue #2586

- Issue: https://github.com/waigore/footballsim/issues/2586
- Parent container: https://github.com/waigore/footballsim/issues/2585
- PRs: none (wiki-only workstream)
- Platform(s) exercised: wiki only; rules apply to desktop and mobile

## Expected

The wiki becomes the authoritative specification for Italy's four-tier pyramid
(`SA` → `SB` → `SC3` → `SD`): Serie C (3×20, 38 matchdays) and Serie D (9×18,
34 matchdays, closed floor), the 12-club `serie_c_twelve` promotion play-off,
the six per-group Serie C play-outs, the Serie A U23 filial law and `SD` reserve
stub rule, regional group rebalancing, the live 44-club Coppa Italia preliminary
pool, `SC3`/`SD` market and registration values, and the Italian cascade
predicate, with a Design Record and Design Changelog entry.

## Proof

### Wiki pages updated

- New Design Record: [DR-20261225-19](dr-20261225-19); [Design Records](design-records) index and [Design Changelog](design-changelog) prepended.
- [Season](season): four-tier Italy chain, counts, rules rows, full Italian place bands, `serie_c_twelve` play-off row and tie law, Serie C play-outs, U23 filial law, Girone groups and regional rebalancing, equal-size swaps and closed floors, per-group podium, out-of-scope updated.
- [Domestic cups and supercups](domestic-cups): Coppa Italia 44-club field and live `SC3` preliminary qualifiers, season-one Catania / Potenza / Ravenna / Union Brescia, U23 exclusion, 44-club stay rule, fallback when `SC3` is inactive, draw pairing, season-two refill.
- [Finances](finances): `SC3`/`SD` market knobs (multiplier 1.0, ticket price 14, prize pool £4M), FFP default, prize pools, windows and funding envelope.
- [Registration and associations](registration): Italy association covers `SC3`/`SD` with the same FIGC limits, windows and country maps; Italy homegrown row extended.
- [Season geometry constraints](season-geometry-constraints): extended `C-GEOM-01`, `C-GEOM-03`, `C-GEOM-04`, `C-GEOM-05`, `C-GEOM-10`, `C-GEOM-11`; added the Italian four-tier cascade as `C-GEOM-29` (parallel to Spain's `C-GEOM-09`, with `C-GEOM-28` claimed by #2555) and its prose section.
- [Simulation rules](simulation-rules) and [Home](Home): Italy pyramid and live Coppa Italia pool listed with the record link.

### Checks

```text
DR-20261225-19 present in design-records.md and design-changelog.md
All pages above contain SC3/SD references and link DR-20261225-19
No wiki page still says Serie C is out of scope or describes Coppa Italia Serie C as stubs
```

## Notes

- Wiki-only workstream: the registry/mirror (`data/season_geometry_constraints.*`), oracle, fuzz and Alloy proofs for the Italian cascade land with the Sim sub-issue #2588, which mirrors this prose.
- Data (#2587) and UX (#2589) sub-issues implement from the same specification.
- Evidence index: [Evidence](Evidence).
