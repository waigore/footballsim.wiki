# Evidence — issue #1881

- Issue: https://github.com/waigore/footballsim/issues/1881
- Parent: [#1878](https://github.com/waigore/footballsim/issues/1878)
- PRs (all merged): [#1891](https://github.com/waigore/footballsim/pull/1891), [#1938](https://github.com/waigore/footballsim/pull/1938), [#1939](https://github.com/waigore/footballsim/pull/1939), [#1942](https://github.com/waigore/footballsim/pull/1942), [#2001](https://github.com/waigore/footballsim/pull/2001), [#2073](https://github.com/waigore/footballsim/pull/2073), [#2100](https://github.com/waigore/footballsim/pull/2100), [#2101](https://github.com/waigore/footballsim/pull/2101), [#2103](https://github.com/waigore/footballsim/pull/2103), [#2106](https://github.com/waigore/footballsim/pull/2106), [#2107](https://github.com/waigore/footballsim/pull/2107), [#2124](https://github.com/waigore/footballsim/pull/2124), [#2139](https://github.com/waigore/footballsim/pull/2139)
- Platform(s) exercised: headless gd-tools + constraint checks (Linux); desktop and mobile share the same simulation code

## Expected

Turkey simulates as a twelfth licensed nation: Süper Lig (`TSL`) and 1. Lig
(`TL1`) with promotion, a closed floor and the 3rd–7th play-off ladder; the
54-club Türkiye Kupası (`TK`) and January four-team Süper Kupa (`TSK`); TFF
Art. 9 head-to-head table order; TFF foreign registration and matchday rules
with the Season 1 `TK` exemption; and live UEFA rank-10 access after season one.

## Proof

### Pyramid, play-offs, cups and head-to-head

- **#2001** — TFF Art. 9 head-to-head order for `TSL` and `TL1`: points, then
  head-to-head points, goal difference and goals for once every pair has played
  both legs; then overall goal difference and goals for; fewer forfeit losses;
  club name. Non-recursive for multi-team ties, one batch query when a tie
  exists and none when it does not.
- **#2073** — 1. Lig 3rd–7th play-off ladder: one-leg quarter-finals (4th v 7th,
  5th v 6th at the higher club), two-leg semi-final (lower regular-season place
  hosts first, aggregate, extra time then penalties), neutral one-leg final at
  the Atatürk Olympic Stadium; skipped on a TSL-only save.
- **#1942** — 54-club `TK` single-leg knockout, refill pools and the January
  four-team `TSK` Super Cup slot pairings.
- **#1938, #1939, #1891** — Turkish tier templates and name pools, season order,
  seed rows and TFF transfer windows.

### Foreign registration, matchday caps and live UEFA access

- **#2100** — TFF A-lists: `TSL` max 28 (max 14 foreign / 10 senior foreign,
  ≥14 Turkish); `TL1` max 28 (max 8 foreign / 6 senior foreign, ≥18 Turkish);
  under-21 players take no slot but stay in the foreign totals; excess
  foreigners sign `unregistered`; repair sheds only excess senior foreigners
  while keeping the Turkish and two-keeper floors.
- **#2103** — Season 1 `TK` exemption for contracted seniors who are
  domestic-unlisted or over the domestic cap, and Season 2+ `TK` reads each
  club's own tier A-list.
- **#2106** — Live UEFA `TUR` access through `TSL` and `TK`: cup winner takes
  the UEL play-off place, next free league place takes UEL Q2, qualified cup
  winner cascades down the table.
- **#2107** — `TL1` matchday sheets hold at most six foreigners with the
  seven-player relaxation; `TSL` is uncapped; Season 1 `TK` applies the cap to
  `TL1` clubs only.
- **#2124** — live substitution guard trims excess capped foreigners at every
  substitution, keeping the strongest and applying the relaxation only when
  needed; `C-LINEUP-12` joins the lineup registry, mirror, ownership map and
  oracle.
- **#2127** — follow-up aligning the guard with the on-pitch rule: the engine
  checks the on-pitch foreign count at the substitution pick (counting the
  leaving player out) with the seven-player relaxation, so foreign-for-foreign
  swaps stay legal; the `C-LINEUP-12` prose matches the on-pitch wording.

### Review gap fixes

- **#2139** — later Super Kupa draws read the live field's slot order ahead of
  the Season 1 pinned semi-finals, so the same four clubs qualifying in a new
  order pair Slot 1 v Slot 4 and Slot 3 v Slot 2 instead of replaying old
  match-ups. A Turkish signing is admitted while a club sits below its 14/18
  Turkish floor so the list can build back up, while foreign signings stay
  blocked below the floor.

### Checks run

```text
$ gd-tools test tests/test_turkey_pyramid.gd tests/test_turkey_registration.gd tests/test_turkey_europe.gd
28 passed, 0 failed
```

```text
$ gd-tools test --test test_the_super_kupa_draw_prefers_the_live_field_over_the_season_one_pins tests/test_league_cups.gd
1 passed, 0 failed

$ gd-tools test --test test_a_turkish_signing_is_admitted_below_the_domestic_floor tests/test_turkey_registration.gd
1 passed, 0 failed

$ gd-tools test tests/test_league_cups.gd
26 passed, 0 failed

$ gd-tools test tests/test_turkey_registration.gd
passed
```

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/check.py --domain market --check --plants --print-summary
78 predicates, 78 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps

$ python3 tools/constraints/check.py --domain lineup --check --plants \
    --oracle scripts/sim/league/lineup_constraints.gd \
    --alloy tools/formal/lineup/model.als --print-summary
12 predicates, 12 with tiers, 0 deferred, 12 plants, 1 controls, 10 alloy maps

$ python3 tools/constraints/check.py --all --check
35 registries, 374 facts, 0 pending
```

`test_league_season.gd` covers the TFF Art. 9 head-to-head ordering (merged
#2001, 25 passed at landing). CI tier 1 (Linux) passed on each merged PR;
#2139 ran 153 tests green with the patch coverage gate passing.

## Notes

All sim tasks on #1881 are merged and verified: pyramid, play-offs, `TK`/`TSK`,
head-to-head, foreign lists and repair, matchday and live-bench cap, Season 1
`TK` exemption, live UEFA access, and formal predicates `C-GEOM-13`,
`C-ELIG-17`, `C-LINEUP-12`. The review gaps are closed in #2133 (Turkey cup
pools at rollover) and #2139 (live Super Kupa slot order and Turkish signings
below the floor). The wiki sub-issue #1879 is done
([evidence/issue-1879](issue-1879)). The parent container #1878 stays open only
for the UX sub-issue #1882.
