# Evidence — issue #1886

- Issue: https://github.com/waigore/footballsim/issues/1886
- Sub-issues: #1887 wiki, #1888 data, #1889 simulation, #1890 screens
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-03
- Platform(s) exercised: headless seed + gd-tools + constraints (macOS); desktop 1600×900 UI shots

## Expected

Greece ships as the thirteenth nation. A player can add it in New League and
play Super League 1, Super League 2, the Greek Football Cup and the Greek Super
Cup on desktop and mobile. The three-way split, reserve B teams, the 50-club
cup, the August Super Cup, the non-EU caps, head-to-head tiebreaks and UEFA
rank-12 places all settle correctly. The written rules are part of that.
Formal geometry / market / lineup checks stay green. Seed data carries a real
26-round Super League 1 calendar, ESPN identities and Big-4 ratings.

## Proof

### Sub-issue evidence

| Slice | Page | Status |
|-------|------|--------|
| Wiki | [evidence/issue-1887](issue-1887) | ready for review |
| Data | [evidence/issue-1888](issue-1888) | ready for review |
| Simulation + formal | [evidence/issue-1889](issue-1889) | ready for review |
| Screens | [evidence/issue-1890](issue-1890) | ready for review |

Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-03

### Gap-fix PRs (merged)

| Slice | PR | Content |
|-------|----|---------|
| Data / calendar / H2H / formal | [#2097](https://github.com/waigore/footballsim/pull/2097) | ESPN GSL rosters + Big-4 rating mapping, real 26-round March calendar, seed checks, band-locked H2H, generalized C-GEOM-12 and Greek C-GEOM-04/05/10, Greek screenshot scenario |
| Simulation / UEFA | [#2098](https://github.com/waigore/footballsim/pull/2098) | GSL/GSL2 direct swap, B-team skip/drop/refill, Greek cup pool reserve filter, UEFA slot pass-down |
| Cups / screen reachability / RULES | [#2105](https://github.com/waigore/footballsim/pull/2105) | Greek `COUNTRY_LEAGUES`/`LEAGUE_TIER`, `LeagueCupActive.ids` on cup pools and league screens, two-leg cup bracket legs, RULES H2H caption |
| Non-EU registration + matchday bench | [#2099](https://github.com/waigore/footballsim/pull/2099) | cap-aware repair (U21 exempt, outfield before GK), birth-date admission, bench/live-sub five-non-EU cap |

### Seed

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 65 competitions, 1768 clubs, 34664 players, starters 19448,
metadata {..., 'db_version': '66', ...,
'competition_ids': '...GSL,GSL2,GFC,GSC', ...}
verify: OK
```

### Checks

```text
$ gd-tools test tests/test_greece_calendar.gd tests/test_greece_ux_labels.gd \
    tests/test_league_season.gd tests/test_season_geometry_constraints.gd
62 passed, 0 failed

$ gd-tools test tests/test_greece_pyramid.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_league_cups.gd tests/test_scotland_pyramid.gd
61 passed, 0 failed

$ gd-tools test tests/test_market_clearance.gd tests/test_lineup_constraints.gd \
    tests/test_greece_non_eu.gd
66 passed, 0 failed

$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.
```

### Screens (new Greek captures)

![New League wizard](images/issue-1890-wizard-1600.png)

![League hub](images/issue-1890-league-hub-1600.png)

![Three-band table](images/issue-1890-league-table-1600.png)

![RULES tiebreaks](images/issue-1890-rules-1600.png)

![Cups tab](images/issue-1890-cups-1600.png)

![Greek Cup](images/issue-1890-cup-1600.png)

![Greek Cup bracket](images/issue-1890-cup-bracket-1600.png)

![Greek Super Cup](images/issue-1890-super-cup-1600.png)

![Registration cues](images/issue-1890-registration-1600.png)

### Merged fix PRs (earlier stack)

Wiki / docs: [#1944](https://github.com/waigore/footballsim/pull/1944)

Data: [#1945](https://github.com/waigore/footballsim/pull/1945)

Sim: [#1950](https://github.com/waigore/footballsim/pull/1950),
[#2002](https://github.com/waigore/footballsim/pull/2002),
[#2004](https://github.com/waigore/footballsim/pull/2004),
[#2007](https://github.com/waigore/footballsim/pull/2007),
[#2013](https://github.com/waigore/footballsim/pull/2013),
[#2011](https://github.com/waigore/footballsim/pull/2011),
[#2024](https://github.com/waigore/footballsim/pull/2024),
[#2010](https://github.com/waigore/footballsim/pull/2010),
[#2027](https://github.com/waigore/footballsim/pull/2027),
[#2003](https://github.com/waigore/footballsim/pull/2003)

UX: [#2014](https://github.com/waigore/footballsim/pull/2014),
[#2023](https://github.com/waigore/footballsim/pull/2023),
[#2022](https://github.com/waigore/footballsim/pull/2022)

Further gap fixes (merged): [#2108](https://github.com/waigore/footballsim/pull/2108), [#2109](https://github.com/waigore/footballsim/pull/2109), [#2112](https://github.com/waigore/footballsim/pull/2112), [#2113](https://github.com/waigore/footballsim/pull/2113), [#2187](https://github.com/waigore/footballsim/pull/2187).

## Re-verified on main (21 Dec 2026)

All gap-fix PRs are merged. Checks re-run on current `main` (after the
LeagueSeason layer refactors), macOS headless:

```text
$ gd-tools test tests/test_greece_calendar.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_pyramid.gd \
    tests/test_greece_registration_ui.gd tests/test_greece_ux_labels.gd \
    tests/test_season_geometry_constraints.gd tests/test_league_cups.gd
[OK] All 82 test(s) passed.

$ gd-tools test tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_lineup_constraints.gd tests/test_turkey_registration.gd   # with #2187
[OK] All 71 test(s) passed.

$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.

$ python3 tools/seed/pl_snapshot.py verify
seed: 68 competitions, 1813 clubs, 35474 players ... GSL,GSL2,GFC,GSC ...
verify: OK
```

### Seed spot checks (`data/pl_seed.sqlite`)

```text
GSL matchday 1   2026-08-22    GSL matchday 26  2027-03-20  (7 fixtures each)
GSL clubs 14, GSL2 clubs 16
GSL2 reserves: PAOK B -> GRE-PAOK1, Olympiacos B -> GRE-OLY2,
               Asteras Tripolis B -> GRE-AST1
fc_sheet-matched players: AEK 21, PAOK 20, Olympiacos 18, Panathinaikos 17
non-Greek players present at every Super League 1 club (8-21 per club)
GRE-AA1 / GRE-OLY1 / GRE-OFI1 / GRE-PAO1 / GRE-PAN1 UEFA stubs: none left
```

## Notes

All four sub-issues' review gaps are closed on `main` and every gap-fix PR is
merged. #1887, #1888, #1889 and #1890 are verified and closed. The final
simulation gaps landed via [#2228](https://github.com/waigore/footballsim/pull/2228)
and [#2234](https://github.com/waigore/footballsim/pull/2234). Ready for review.
