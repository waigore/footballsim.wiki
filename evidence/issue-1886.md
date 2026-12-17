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
Formal geometry / market / lineup checks stay green.

## Proof

### Sub-issue evidence

| Slice | Page | Status |
|-------|------|--------|
| Wiki | [evidence/issue-1887](issue-1887) | ready for review |
| Data | [evidence/issue-1888](issue-1888) | ready for review |
| Simulation + formal | [evidence/issue-1889](issue-1889) | ready for review |
| Screens | [evidence/issue-1890](issue-1890) | ready for review |

Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-03

### Seed

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 65 competitions, 1768 clubs, 34552 players, starters 19448,
metadata {..., 'db_version': '63', ...,
'competition_ids': '...GSL,GSL2,GFC,GSC', ...}
verify: OK
```

### Simulation suites

```text
$ gd-tools test tests/test_greece_pyramid.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_greece_ux_labels.gd
20 passed, 0 failed

$ gd-tools test tests/test_league_cups.gd
23 passed, 0 failed

$ gd-tools test tests/test_season_geometry_constraints.gd
31 passed, 0 failed
```

### Formal verification

```text
$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
12 predicates, 12 with tiers, 0 deferred, 11 plants, 1 controls, 6 alloy maps
```

C-GEOM-12 prose names the Greek 4/4/6 bands, 54 post-split fixtures and
half-points (rounded up) for places 5–8. Market registry text names Greece
Super League `8 (5 senior)` and second division `5` non-EU places.

### Screens

![League hub](images/issue-1890-league-hub-1600.png)

![Three-band table](images/issue-1890-league-table-1600.png)

![Encyclopedia](images/issue-1890-encyclopedia-1600.png)

### Merged fix PRs (container theme)

Wiki / docs: [#1944](https://github.com/waigore/footballsim/pull/1944)

Data: [#1945](https://github.com/waigore/footballsim/pull/1945)

Sim stack: [#1950](https://github.com/waigore/footballsim/pull/1950),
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

## Notes

Status: ready for review. All sub-issue tasks and merged fix PRs are in.
Leave the container open for the review agent.
