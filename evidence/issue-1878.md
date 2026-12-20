# Evidence — issue #1878

- Issue: https://github.com/waigore/footballsim/issues/1878
- Sub-issues: [#1879](https://github.com/waigore/footballsim/issues/1879), [#1880](https://github.com/waigore/footballsim/issues/1880), [#1881](https://github.com/waigore/footballsim/issues/1881), [#1882](https://github.com/waigore/footballsim/issues/1882)
- PRs: [#1891](https://github.com/waigore/footballsim/pull/1891), [#1937](https://github.com/waigore/footballsim/pull/1937), [#1938](https://github.com/waigore/footballsim/pull/1938), [#1939](https://github.com/waigore/footballsim/pull/1939), [#1941](https://github.com/waigore/footballsim/pull/1941), [#1942](https://github.com/waigore/footballsim/pull/1942), [#2001](https://github.com/waigore/footballsim/pull/2001), [#2006](https://github.com/waigore/footballsim/pull/2006), [#2073](https://github.com/waigore/footballsim/pull/2073), [#2100](https://github.com/waigore/footballsim/pull/2100), [#2101](https://github.com/waigore/footballsim/pull/2101), [#2103](https://github.com/waigore/footballsim/pull/2103), [#2106](https://github.com/waigore/footballsim/pull/2106), [#2107](https://github.com/waigore/footballsim/pull/2107), [#2124](https://github.com/waigore/footballsim/pull/2124), [#2127](https://github.com/waigore/footballsim/pull/2127), [#2128](https://github.com/waigore/footballsim/pull/2128), [#2130](https://github.com/waigore/footballsim/pull/2130), [#2133](https://github.com/waigore/footballsim/pull/2133), [#2136](https://github.com/waigore/footballsim/pull/2136) (all merged)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS), CI tier 1 (Linux)

## Expected

Turkey ships as a twelfth licensed nation: Süper Lig (`TSL`) and 1. Lig (`TL1`)
with promotion, a closed floor and the 3rd–7th play-off ladder; the 54-club
Türkiye Kupası (`TK`) and January four-team Süper Kupa (`TSK`); TFF Art. 9
head-to-head table order; TFF foreign registration and matchday rules with
the Season 1 `TK` exemption; and live UEFA rank-10 access after season one.

## Proof

### 1. Lig play-off ladder (merged #2073)

```text
$ gd-tools test tests/test_turkey_pyramid.gd
10 passed, 0 failed
```

The suite covers the 3rd–7th ladder shape (one-leg quarters for 4th v 7th and
5th v 6th at the higher club, two-leg semi-final with the lower regular-season
place hosting first, neutral one-leg final at the Atatürk Olympic Stadium with
extra time then penalties), the venue on the final tie and bracket plus the
home-edge cancellation, the three-up / three-down swap with a clean geometry
scan, the TSL-only skip, and the rules-drift guard.

### TFF A-list foreign quotas and repair (merged #2100)

`TSL` holds at most 28 slot-counted players, 14 foreigners and 10 senior
foreigners with at least 14 Turkish players; `TL1` holds at most 28, 8
foreigners and 6 senior foreigners with at least 18 Turkish players. Any
non-Turkish nationality is foreign (no EU exemption), under-21 players take no
slot but stay in the foreign totals, and the senior cutoff rolls with the
season. Signing past a cap lands a registration outcome (`foreign_cap` /
`senior_foreign_cap`) rather than a refused transfer; repair sheds only the
excess senior foreigners and protects the Turkish and two-keeper floors.

### Season 1 TK exemption, matchday cap and live UEFA access

- **#2103** — In Season 1 (`season_index == 0`) `TK` lets contracted seniors who
  are domestic-unlisted or over the domestic foreign/senior-foreign cap play
  while pending, other ineligible rows and cup-tied players stay barred; from
  Season 2 each club reads its own tier A-list in `TK`.
- **#2106** — live UEFA picks and entries map `TUR` to `TSL` and `TK`; the cup
  winner takes the UEL play-off place, the next free league place takes UEL Q2,
  and a qualified cup winner cascades down the TSL table.
- **#2107** — `TL1` matchday sheets keep at most six foreigners; the cap relaxes
  only when enforcement would leave fewer than seven selectable players, and
  only by the smallest amount needed. `TSL` has no cap. Season 1 `TK` applies
  the six-foreigner cap to `TL1` clubs only; Season 2+ `TK` has no cap.

```text
$ gd-tools test tests/test_turkey_registration.gd
12 passed, 0 failed
```

```text
$ gd-tools test tests/test_turkey_europe.gd
4 passed, 0 failed
```

The matchday-cap impacted set (16 suites, 462 tests) passed locally and in CI
tier 1 (tests job 6m 44s). The Europe impacted set (11 suites, 112 tests)
passed locally and in CI tier 1.

### Formal verification (season geometry and market)

`C-GEOM-13` is in the season-geometry registry, prose mirror, ownership map and
plant corpus, and the pyramid oracle checks the 1. Lig ladder shape:

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps
```

`C-ELIG-17` is in the market registry, prose mirror and ownership map (merged
#2101); the listing oracle checks TSL/TL1 clubs and treats `foreign_cap`,
`senior_foreign_cap` and `domestic_min` as review-only registration outcomes:

```text
$ python3 tools/constraints/check.py --domain market --check --plants --print-summary
78 predicates, 78 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps
```

```text
$ gd-tools test tests/test_season_geometry_constraints.gd tests/test_turkey_pyramid.gd
41 passed, 0 failed
```

```text
$ gd-tools test tests/test_conditions_constraints.gd tests/test_market_constraints.gd \
    tests/test_squad_list.gd tests/test_turkey_registration.gd
78 passed, 0 failed
```

### Live substitution guard and lineup predicate C-LINEUP-12 (#2124, #2127)

- **Live substitution guard:** `MatchBenchRules` carries the Turkish matchday
  cap and foreign-player map per club for 1. Lig league fixtures and Season 1
  Türkiye Kupası fixtures of 1. Lig clubs; the engine checks the on-pitch
  foreign count at every live substitution, counting the leaving player out, so
  a foreign-for-foreign swap stays legal while a seventh foreigner cannot come
  on. The cap relaxes only when enforcing it would leave fewer than seven
  eligible fit players, and only by the smallest amount needed. Süper Lig
  fixtures carry no on-pitch cap and Season 2 cup fixtures none.
- **Predicate:** `C-LINEUP-12` is in the lineup registry, prose mirror and
  ownership map (citing `C-ELIG-01`, `C-ELIG-17`, `C-AVAIL-02`); the lineup
  oracle checks the picked XI against the cap and relaxation and recomputes the
  Season 1 cup exemption and Season 2 tier A-list boundary through
  `TurkeyLineupLaw`.

```text
$ gd-tools test tests/test_turkey_registration.gd
14 passed, 0 failed
```

```text
$ python3 tools/constraints/check.py --domain lineup --check --plants \
    --oracle scripts/sim/league/lineup_constraints.gd \
    --alloy tools/formal/lineup/model.als --print-summary
12 predicates, 12 with tiers, 0 deferred, 12 plants, 1 controls, 10 alloy maps
```

```text
$ python3 tools/constraints/check.py --all --check
35 registries, 374 facts, 0 pending
```

The impacted set (20 suites, 997 tests) passed locally with coverage: patch
coverage 170/188 lines (90%).

### Merged PR themes so far

| Theme | PRs |
|-------|-----|
| Seed, tier graph, market rows, TFF windows, rank-10 UEFA stub supersession | #1891 |
| Turkish tier templates, name pools and competition order | #1938, #1939 |
| Turkish cups, refill pools and Super Kupa pairings | #1942 |
| TFF Art. 9 head-to-head order | #2001 |
| Turkish competition chrome labels | #2006 |
| 1. Lig play-off ladder, neutral final and C-GEOM-13 | #2073 |
| TFF A-list foreign quotas, domestic floor and repair | #2100 |
| Market quota predicate C-ELIG-17 | #2101 |
| Season 1 TK exemption and Season 2 tier A-list in TK | #2103 |
| Live UEFA TUR access through TSL and TK | #2106 |
| TL1 six-on-pitch matchday sheet cap and relaxation | #2107 |
| TL1 live bench guard and lineup predicate C-LINEUP-12 | #2124 |
| Align the TL1 substitution guard to the on-pitch rule | #2127 |
| Turkey's TFF rules captions and registration foreign-list cues | #2128 |
| Super Kupa neutral venues on the bracket and cup page | #2130 |
| Turkey cup pool rebuild and Super Kupa FIELD line | #2133 |
| Super Kupa second semi-final venue at match time | #2136 |
| e2e all-leagues leg budget with the twelfth nation | #1937 |

## Notes

Status: ready for review. All sub-issues are done: wiki #1879 (closed),
sim #1881 (evidence/issue-1881), data #1880 seeded in #1891, and UX #1882
(evidence/issue-1882) merged in #2128, #2130, #2133 and #2136. Keep the
container open for the review agent.
