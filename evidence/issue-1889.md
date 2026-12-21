# Evidence — issue #1889

- Issue: https://github.com/waigore/footballsim/issues/1889
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#1950](https://github.com/waigore/footballsim/pull/1950), [#2002](https://github.com/waigore/footballsim/pull/2002), [#2004](https://github.com/waigore/footballsim/pull/2004), [#2007](https://github.com/waigore/footballsim/pull/2007), [#2013](https://github.com/waigore/footballsim/pull/2013), [#2011](https://github.com/waigore/footballsim/pull/2011), [#2024](https://github.com/waigore/footballsim/pull/2024), [#2010](https://github.com/waigore/footballsim/pull/2010), [#2027](https://github.com/waigore/footballsim/pull/2027), [#2003](https://github.com/waigore/footballsim/pull/2003) (all merged); gap-fix PRs [#2098](https://github.com/waigore/footballsim/pull/2098), [#2099](https://github.com/waigore/footballsim/pull/2099), [#2105](https://github.com/waigore/footballsim/pull/2105) (merged); review-fix PRs [#2228](https://github.com/waigore/footballsim/pull/2228) and [#2234](https://github.com/waigore/footballsim/pull/2234) (both merged)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS)

## Expected

A Greece save settles the pyramid, the matchday-26 three-way split
(`1–4` / `5–8` halved points / `9–14`), band-locked standings, Super League 2
B-teams, the 50-club Greek Football Cup (two-leg semi-finals and Olympic
Stadium final), the August Super Cup, EPO non-EU lists and the five-player
matchday sheet cap, head-to-head table order, and live UEFA rank-12 fills after
season one. Formal geometry, market and lineup checks stay green.

## Proof

### Gap fixes landed on the open PRs

- **Pyramid ([#2098](https://github.com/waigore/footballsim/pull/2098)):**
  GSL/GSL2 direct swap in `league_direct_swap.gd`; reserve B sides are skipped
  for promotion; `greece_b_teams.gd` drops a filial whose senior is relegated
  (`SENIOR ENTERED THE TIER`), sends the bottom four to the closed floor, and
  refills Super League 2 to 16 from senior Gamma Ethniki stubs. The summary
  stamps the filial reason.
- **Cups and Europe ([#2098](https://github.com/waigore/footballsim/pull/2098), [#2105](https://github.com/waigore/footballsim/pull/2105)):**
  Greece is in `LeagueCup.COUNTRY_LEAGUES` and `LEAGUE_TIER` (so rollover
  pools, calendar shifts, lower-tier hosting and two-leg semi-final seeding
  read GFC/GSC); cup pools and Cup/league screens use `LeagueCupActive.ids`;
  the Greek cup pool skips reserve sides. Third-place
  and lower-tier Greek Cup winners keep the Europa League play-off slot;
  1st/2nd-place winners pass it down from third, and a second-placed cup
  winner keeps the slot when only one Champions League place exists.
- **Head-to-head ([#2097](https://github.com/waigore/footballsim/pull/2097)):**
  locked split bands stay band-locked under H2H; Greek order is points,
  head-to-head points, head-to-head goal difference, regular-season finish
  (GSL post-split only), overall goal difference, goals for, club name;
  mid-season falls back to goal difference then goals for; the mini-table
  counts all season meetings.
- **Non-EU and bench ([#2099](https://github.com/waigore/footballsim/pull/2099)):**
  non-EU caps read as ceilings; registration repair sheds excess non-EU players
  (senior cap first, U21 exempt when the total cap needs it, outfield before
  goalkeepers, keeper floor protected); admission passes `date_of_birth` for
  the U23 cutoff; `match_engine_bench` caps the named bench and live
  substitutions to the five-non-EU matchday sheet rule; relist checks cap room.

### Greece suites

```text
$ gd-tools test tests/test_greece_pyramid.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_league_cups.gd tests/test_scotland_pyramid.gd
61 passed, 0 failed

$ gd-tools test tests/test_market_clearance.gd tests/test_lineup_constraints.gd \
    tests/test_greece_non_eu.gd
66 passed, 0 failed
```

### Formal verification

```text
$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.
```

### Review fixes (merged via [#2228](https://github.com/waigore/footballsim/pull/2228))

- `GreekEurope.cup_slot` now cascades the Greek Cup UEL play-off slot from
  third place when the champion or runner-up wins the cup, and lets a
  second-placed cup winner keep the slot when only one Champions League place
  exists instead of hard-coding a top-two exclusion.
- `ReserveFloor._to_cup_stub` no longer inserts a dropped reserve B side into
  the Greek Cup membership table on settle.
- `LeagueCupDraw` seeds the Greek Cup semi-final ties so the higher seed
  (tier, then finished-table order, with the live table fallback) hosts the
  second leg.

```text
$ gd-tools test tests/test_greece_europe.gd tests/test_league_cups.gd \
    tests/test_scotland_pyramid.gd
54 passed, 0 failed

$ gd-tools test tests/test_austria_reserves.gd tests/test_czech_barrage.gd \
    tests/test_greece_europe.gd tests/test_league_cups.gd \
    tests/test_portugal_cups.gd tests/test_portugal_pyramid.gd \
    tests/test_scotland_pyramid.gd
impacted suites green (5, 7, 10, 28, 12, 23 and Scotland all passed)

$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
14 predicates, 14 with tiers, 0 deferred, 13 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_sql_loops.py && python3 tools/lint/lint_query_ceilings.py
lint_sql_loops OK; Query ceiling guard OK.
```

PR #2228 required checks passed (tests with the 80% patch coverage gate,
static-lints, constraints-lint, build, e2e-smoke, ux-vlm, ai-bench-report) and
the squash commit merged into `main` on 21 Dec 2026.

### Final review fix (merged via [#2234](https://github.com/waigore/footballsim/pull/2234))

- Greek Cup semi-final seeding used each club's archived position inside its
  old division plus the club's *current* division tier. A club promoted from
  Super League 2 kept its top-two finish and out-seeded established Super
  League 1 sides, so it hosted the second leg. A relegated side could fall
  behind returning Super League 2 clubs.
- `_greek_seed_ranks` now walks the archived tables with one running cursor
  across the tier chain, the same way the live-table fallback already does,
  so top-tier finishes always rank ahead of second-tier finishes. The unused
  tier multiplier is gone.

```text
$ gd-tools test tests/test_league_cups.gd
[OK] All 29 test(s) passed.   # includes the new cross-tier semi-final case

$ gd-tools test tests/test_portugal_cups.gd tests/test_portugal_pyramid.gd
[OK] All 35 test(s) passed.

$ gd-tools test tests/test_greece_pyramid.gd tests/test_cup_season.gd
[OK] All 14 test(s) passed.
```

PR #2234 required checks passed (tests with the 80% patch coverage gate,
static-lints, constraints-lint, build, e2e-smoke, ux-vlm, ai-bench-report) and
the squash commit merged into `main` on 21 Dec 2026.

### Merged PR themes (earlier stack)

| Theme | PRs |
|-------|-----|
| Three-band split lock + live season call | #1950, #2004 |
| Competition order + templates / windows / names | #2002, #2003, #2024 |
| UEFA rank-12 live access | #2007 |
| Formal C-GEOM-12 Greek bands | #2013 |
| Cup and Super Cup pools | #2011 |
| EPO non-EU registration + matchday sheet | #2010, #2027 |

## Gap-fix PRs (all merged)

| PR | Content |
|----|---------|
| [#2097](https://github.com/waigore/footballsim/pull/2097) | seed calendar, ESPN identities and Big-4 ratings, band-locked H2H, Greek formal splits |
| [#2098](https://github.com/waigore/footballsim/pull/2098) | Super League 1/2 swap, B-team skip/drop/refill, Greek cup routing, Europa League play-off slot |
| [#2099](https://github.com/waigore/footballsim/pull/2099) | non-EU repair, U23 birth-date admission, bench and live-sub five-non-EU cap |
| [#2105](https://github.com/waigore/footballsim/pull/2105) | Greek cup and tier maps, cup screens on `LeagueCupActive.ids` |
| [#2109](https://github.com/waigore/footballsim/pull/2109) | H2H stays inside post-split bands, RULES tiebreak captions, geometry registry scopes |
| [#2112](https://github.com/waigore/footballsim/pull/2112) | non-EU list repair keeps keeper floors |
| [#2187](https://github.com/waigore/footballsim/pull/2187) | lineup predicate `C-LINEUP-13` for the five-non-EU matchday sheet |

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

## Notes

Every review gap is closed on `main`: Super League 1/2 swap, B-team promotion
skip, parent-relegation drop and closed-floor refill; Greece in
`COUNTRY_LEAGUES`/`LEAGUE_TIER`; third-place and lower-tier cup winners keep the
Europa League play-off slot; H2H stays inside post-split bands with the
regular-season finish step; non-EU repair, U23 birth-date admission, and the
bench / live-substitution five-non-EU cap. The review fixes add the Greek
Cup play-off cascade from third, keep dropped reserve B sides out of the Greek
Cup, and seed the Greek Cup semi-final second leg to the higher finish. The
final review fix ranks archived finishes with one cursor across Super League 1
and Super League 2, so a promoted club no longer out-seeds an established
top-tier club. All issue tasks are finished; ready for verification. Formal coverage: season geometry
(C-GEOM-04/05/10/12), market (C-PERMIT-03 Greek caps), UEFA access (C-UEFA-09/10
over every active association, Greece included) and the new lineup predicate
C-LINEUP-13 ([Lineup constraints](../Lineup-constraints)). Ready for review.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
