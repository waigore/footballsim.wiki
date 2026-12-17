# Evidence — issue #1889

- Issue: https://github.com/waigore/footballsim/issues/1889
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#1950](https://github.com/waigore/footballsim/pull/1950), [#2002](https://github.com/waigore/footballsim/pull/2002), [#2004](https://github.com/waigore/footballsim/pull/2004), [#2007](https://github.com/waigore/footballsim/pull/2007), [#2013](https://github.com/waigore/footballsim/pull/2013), [#2011](https://github.com/waigore/footballsim/pull/2011), [#2024](https://github.com/waigore/footballsim/pull/2024), [#2010](https://github.com/waigore/footballsim/pull/2010), [#2027](https://github.com/waigore/footballsim/pull/2027), [#2003](https://github.com/waigore/footballsim/pull/2003) (all merged)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS)

## Expected

A Greece save settles the pyramid, the matchday-26 three-way split
(`1–4` / `5–8` halved points / `9–14`), band-locked standings, Super League 2
B-teams, the 50-club Greek Football Cup (two-leg semi-finals and Olympic
Stadium final), the August Super Cup, EPO non-EU lists and the five-player
matchday sheet cap, head-to-head table order, and live UEFA rank-12 fills after
season one. Formal geometry, market and lineup checks stay green.

## Proof

### Greece suites

```text
$ gd-tools test tests/test_greece_pyramid.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_greece_ux_labels.gd
20 passed, 0 failed
```

```text
$ gd-tools test tests/test_league_cups.gd
23 passed, 0 failed
```

These cover the locked three-band split and halved-points carry-over, reserve
B-team promotion bar and parent-drop leave, cup pools and Super Cup, UEFA
rank-12 live access, EPO registration caps and the five-player matchday sheet
cap.

### Formal verification (season geometry)

Registry prose for C-GEOM-12 names the Greek bands of four, four and six after
matchday 26, 54 post-split fixtures, and half-points (rounded up) for places
5–8. Alloy and runtime oracle stay green:

```text
$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
12 predicates, 12 with tiers, 0 deferred, 11 plants, 1 controls, 6 alloy maps
```

```text
$ gd-tools test tests/test_season_geometry_constraints.gd
31 passed, 0 failed
```

Market registry text names Greece Super League `8 (5 senior)` and second
division `5` non-EU places; market domain lint exits clean
(`77 predicates, 0 deferred`).

### Merged PR themes

| Theme | PRs |
|-------|-----|
| Three-band split lock + live season call | #1950, #2004 |
| Competition order + templates / windows / names | #2002, #2003, #2024 |
| UEFA rank-12 live access | #2007 |
| Formal C-GEOM-12 Greek bands | #2013 |
| Cup and Super Cup pools | #2011 |
| EPO non-EU registration + matchday sheet | #2010, #2027 |

## Notes

Status: ready for review. Screens and labels are on #1890.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
