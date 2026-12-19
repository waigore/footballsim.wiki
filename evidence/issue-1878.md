# Evidence — issue #1878

- Issue: https://github.com/waigore/footballsim/issues/1878
- Sub-issues: [#1879](https://github.com/waigore/footballsim/issues/1879), [#1880](https://github.com/waigore/footballsim/issues/1880), [#1881](https://github.com/waigore/footballsim/issues/1881), [#1882](https://github.com/waigore/footballsim/issues/1882)
- PRs: [#1891](https://github.com/waigore/footballsim/pull/1891), [#1937](https://github.com/waigore/footballsim/pull/1937), [#1938](https://github.com/waigore/footballsim/pull/1938), [#1939](https://github.com/waigore/footballsim/pull/1939), [#1941](https://github.com/waigore/footballsim/pull/1941), [#1942](https://github.com/waigore/footballsim/pull/1942), [#2001](https://github.com/waigore/footballsim/pull/2001), [#2006](https://github.com/waigore/footballsim/pull/2006), [#2073](https://github.com/waigore/footballsim/pull/2073) (merged or in flight)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS)

## Expected

Turkey ships as a twelfth licensed nation: Süper Lig (`TSL`) and 1. Lig (`TL1`)
with promotion, a closed floor and the 3rd–7th play-off ladder; the 54-club
Türkiye Kupası (`TK`) and January four-team Süper Kupa (`TSK`); TFF Art. 9
head-to-head table order; TFF foreign registration and matchday rules with
the Season 1 `TK` exemption; and live UEFA rank-10 access after season one.

## Proof

### 1. Lig play-off ladder (#2073)

```text
$ gd-tools test tests/test_turkey_pyramid.gd
11 passed, 0 failed
```

The suite covers the 3rd–7th ladder shape (one-leg quarters for 4th v 7th and
5th v 6th at the higher club, two-leg semi-final with the lower regular-season
place hosting first, neutral one-leg final at the Atatürk Olympic Stadium with
extra time then penalties), the neutral venue on the final tie fixture and
home-edge cancellation, the three-up / three-down swap with a clean geometry
scan, the TSL-only skip, and the rules-drift guard.

### Formal verification (season geometry)

`C-GEOM-13` is in the registry, prose mirror, ownership map and plant corpus,
and the pyramid oracle checks the 1. Lig ladder shape:

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps
```

```text
$ gd-tools test tests/test_season_geometry_constraints.gd tests/test_turkey_pyramid.gd
42 passed, 0 failed
```

### Impacted regression set

```text
$ gd-tools test --parallel 4 --timeout 240 <22 impacted suites>
424 passed, 0 failed (first set); 42 passed, 0 failed (season geometry + Turkey);
30 passed, 0 failed (Greece pyramid + live UEFA)
```

### Merged PR themes so far

| Theme | PRs |
|-------|-----|
| Seed, tier graph, market rows, TFF windows, rank-10 UEFA stub supersession | #1891 |
| Turkish tier templates, name pools and competition order | #1938, #1939 |
| Turkish cups, refill pools and Super Kupa pairings | #1942 |
| TFF Art. 9 head-to-head order | #2001 |
| Turkish competition chrome labels | #2006 |
| 1. Lig play-off ladder, neutral final and C-GEOM-13 | #2073 |
| e2e all-leagues leg budget with the twelfth nation | #1937 |

## Notes

Status: in progress. Still open on the container: the foreign A-list and
matchday rules, the Season 1 `TK` exemption and live UEFA `TUR` access on #1881,
the UX sub-issue #1882, and the wiki sub-issue #1879.
