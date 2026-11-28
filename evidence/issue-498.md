# Evidence — issue #498

- Issue: https://github.com/waigore/footballsim/issues/498
- Parent: #496 — shipped by [PR #507](https://github.com/waigore/footballsim/pull/507); the shared poses live in [evidence/issue-499](issue-499).
- Platform(s) exercised: macOS desktop (headless suites, windowed shots); the rules code is shared with mobile.

## Expected

Selecting La Liga 2 cascades La Liga and the season can finish with stamped
movers; the Spanish bracket matches the wiki (two-leg final, no penalties after
extra time); B sides never promote or enter the bracket; the English and German
(and Italian) end-of-season paths still pass.

## Proof

```text
$ gd-tools test tests/test_spanish_pyramid.gd
16 tests, 16 passed (1.3 s)

$ gd-tools test --parallel 4 <the 48 tier-1 suites>
851 tests, 851 passed (76 s)

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/sim/league_segunda.gd 102 changed, 97 covered (95%)
TOTAL 152 changed, 145 covered (95%) — PASS (80% required)
```

`tests/test_spanish_pyramid.gd` pins:

- the chain `["LL", "LL2"]`, the cascade on and off, and the pair as one link;
- the `LL2` rules row (22 clubs, 42 matchdays, 2 / 4 / 4, no Europe) and the
  bands `UP` 1–2, `PLO` 3–6, `REL` 19–22;
- both calendars (380 + 462 = 842 fixtures) and the 22-row table;
- the bracket's seeds 3v6 and 4v5, the first leg at the lower place, the
  two-leg final hosted by the lower-placed finalist first, and `decided_by`
  never `penalties` across 40 seeds of one tie;
- one seed settling one bracket, and a lone La Liga (and an unfinished season)
  playing none;
- three up and three down with La Liga still 20 clubs and La Liga 2 still 22;
- the filial block: the leader marked `reserve_of` loses the automatic place and
  the bracket place to the next eligible clubs, keeps its table row and its
  relegation band, and paints no promotion band;
- the podium's two Spanish sections, the 2 / 4 promotion ladder and the bracket
  winner called out.

German and English paths: `tests/test_german_relegation.gd`,
`tests/test_german_season.gd`, `tests/test_english_pyramid.gd` and
`tests/test_italian_pyramid.gd` all pass in the 851-test run above.
