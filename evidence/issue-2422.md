# Evidence — issue #2422

- Issue: https://github.com/waigore/footballsim/issues/2422
- Parent container: covers #2423, #2424, #2425, #2426
- PRs: https://github.com/waigore/footballsim/pull/2433, https://github.com/waigore/footballsim/pull/2441, https://github.com/waigore/footballsim/pull/2645, https://github.com/waigore/footballsim/pull/2648, https://github.com/waigore/footballsim/pull/2650, https://github.com/waigore/footballsim/pull/2653, https://github.com/waigore/footballsim/pull/2654 (all merged)
- Platform(s) exercised: Linux headless Godot 4.7.2 simulation core and tests; UX at desktop 1280×760 / 1600×900 and phone 411×914; wiki and in-repo docs

## Expected

Scotland runs as a four-tier SPFL pyramid — Premiership (`SPL`, 12) → Championship (`SCH`, 10) → League One (`SL1`, 10) → League Two (`SL2`, 10) — with any contiguous top-down slice selectable, 36-matchday quadruple round-robin seasons for `SL1`/`SL2`, the four-club two-legged `scottish_lower_playoff` bracket with conditional swaps, the 52-club `SCUP` and 27-club `SLC` pools built from real lower-tier clubs (only the 10 Highland/Lowland tier-5 clubs left as cup stubs), full desktop and mobile surfaces, wiki and in-repo docs, and the season-geometry formal proofs.

## Proof

All four sub-issues are resolved with merged PRs:

| Sub-issue | Area | Merged PRs | Evidence |
|-----------|------|------------|----------|
| #2423 | Wiki, Design Record, Changelog, deferred list | #2645 | [issue-2423](issue-2423) |
| #2424 | Seed `SL1`/`SL2`, market rows, trimmed `SCUP` stubs, cup refill | #2433, #2441 | https://github.com/waigore/footballsim/issues/2424 |
| #2425 | Tiers, rules, calendars, `scottish_lower_playoff`, swaps, cup pools, formal verification | #2648, #2653 | [issue-2425](issue-2425) |
| #2426 | Setup cascade, switcher, table bands, rules notes, brackets, cups, encyclopedia | #2650, #2654 | [issue-2426](issue-2426) |

### Formal verification

- `C-GEOM-30` (the next free `C-GEOM` ID at time of writing; the issue text anticipated `C-GEOM-24`) added to the registry and prose mirror, and `C-GEOM-01`, `C-GEOM-03`, `C-GEOM-04`, `C-GEOM-05` extended for the four-tier cascade, closed `SL2` floor, and updated `SCUP`/`SLC` pools.
- Python registry/oracle/plant checks, seeded GDScript fuzz (30 seeds), and Alloy model (clean satisfiable; broken `scottish_lower_swap` variant caught) all green — full logs in [issue-2425](issue-2425).

### Sim behaviour (from #2425)

- `ScottishSchedule` handles `SPL`, `SCH`, `SL1`, `SL2`; `SL1`/`SL2` calendars hold 180 fixtures over 36 matchdays with each pair meeting four times (18 home games per club).
- `LeaguePyramid` builds three conditional links and keeps `12/10/10/10` sizes after settlement on full saves; partial saves (`SPL`-only, `SPL+SCH`, `SPL+SCH+SL1`) stay intact with no broken swaps.
- `ScottishLowerPlayoff` routes `scottish_lower_playoff` brackets (upper 9th #1 vs lower 2nd–4th #2–#4; two-leg semi-finals and final; aggregate, extra time, penalties, no away goals; only a lower-tier final win swaps one club each way).
- Cup fields stay at 52 (`SCUP`) and 27 (`SLC`) with no duplicates, on creation and after rollover.

### UX proof (from #2426)

`scotland_shots` captures prove the four-tier setup cascade, `SL1`/`SL2` switcher codes, tables, inactive-tier provisional labels, rules callouts on `SCH`/`SL1`/`SL2`, `SCUP`/`SLC` cup views, lower play-off podium brackets, and encyclopedia pages at desktop and phone widths.

![League One table](images/issue-2426-scotland-table-sl1.png)
![League Two rules sheet with the lower play-off callouts](images/issue-2426-scotland-rules-sl2.png)
![Phone League Two lower play-off bracket](images/issue-2426-scotland-phone-podium-sl2.png)

### Wiki and docs

- Design Record [DR-20261225-20](dr-20261225-20) and [Design Changelog](design-changelog); wiki pages updated ([Season](season), [Domestic cups and supercups](domestic-cups), [Season geometry constraints](season-geometry-constraints), [Simulation rules](simulation-rules), [Home](Home)).
- `docs/deferred.md` updated so only Scottish tier-5 (Highland/Lowland) remain cup stubs; docs lint stays within the 500-word cap.

## Notes

- Container acceptance: player-visible outcome on desktop and mobile (#2426), all four sub-issues resolved, full 4-tier and partial Scottish saves roll over cleanly (#2425, #2653), wiki and in-repo docs updated (#2423, #2645).
- Evidence index: [Evidence](Evidence).
