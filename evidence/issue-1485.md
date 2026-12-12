# Evidence — issue #1485

- Issue: https://github.com/waigore/footballsim/issues/1485
- PRs: [#1552](https://github.com/waigore/footballsim/pull/1552), [#1553](https://github.com/waigore/footballsim/pull/1553), [#1554](https://github.com/waigore/footballsim/pull/1554) (seed, rules, order); then the sim/UI stack [#1590](https://github.com/waigore/footballsim/pull/1590), [#1594](https://github.com/waigore/footballsim/pull/1594), [#1598](https://github.com/waigore/footballsim/pull/1598), [#1599](https://github.com/waigore/footballsim/pull/1599), [#1601](https://github.com/waigore/footballsim/pull/1601), [#1604](https://github.com/waigore/footballsim/pull/1604), [#1606](https://github.com/waigore/footballsim/pull/1606), [#1607](https://github.com/waigore/footballsim/pull/1607), [#1602](https://github.com/waigore/footballsim/pull/1602); wiki mirror sync [#1613](https://github.com/waigore/footballsim/pull/1613)
- Platform(s) exercised: headless sim + seed (macOS); desktop and mobile UI
  share the same `LeagueTableView` / `TableBoard` path.

## Expected

Scotland ships `SPL` (12 clubs, 33+5 split, 38 matchdays) and `SCH` (10 clubs,
36-matchday quadruple round robin), the SPFL four-club play-off ladder, `SCUP`
(52-club stagger, Hampden Park SF/F, UEL `Q3MP`) and `SLC` (UEFA-bye knockout,
Hampden Park SF/F, no UEFA slot). All five old `SCO` UEFA stubs are superseded
by real `SPL` clubs; season two+ access reads live `SPL` and `SCUP` results at
rank 13/15 without Dutch play-off leakage; market rows and a dedicated Scottish
name pool ship; the split geometry is proved formally.

Sub-issues: #1486 (wiki), #1487 (data), #1488 (sim), #1489 (UX).

## Proof

### Seed

```text
$ python tools/seed/pl_snapshot.py verify
seed: 57 competitions, 1671 clubs, 32806 players, starters 18381,
metadata {'schema_version': '3', 'db_version': '51', ...}
verify: OK
```

### Sim and cups

```text
$ gd-tools test tests/test_scotland_pyramid.gd tests/test_scotland_cups.gd \
    tests/test_scotland_cup_map.gd
22 passed, 0 failed
```

The suites cover the 198-fixture triple round robin (66 pairs, 3 meetings,
2H/1A, 16/17 home), the 180-fixture quadruple round robin (36 matchdays, 4
meetings), the locked split (6+6, 30 fixtures, 5 matchdays, no cross-half
fixture), the locked 6/7 ordering when 7th has more points, the SPFL ladder and
the equal conditional swap, the cup pools and draws, and `C-GEOM-12`.

### Formal

```text
$ python tools/constraints/domain_season_geometry.py \
    --check --plants --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd
12 predicates, 12 with tiers, 0 deferred, 11 plants, 1 controls, 6 alloy maps
check 0 / plants 0 / alloy 0 / oracle 0
```

### Mirror sync

The verification pass found the wiki's C-GEOM-04/05 Scottish clauses missing
from the registry and its prose mirror, plus a stale docs predicate count.
[#1613](https://github.com/waigore/footballsim/pull/1613) adds the Scottish
four-club SPFL ladder and the Scottish Cup 40/12 / League Cup 22/5 pools to the
registry, puts every predicate row back in the mirror table, sets the docs count
to twelve, and lists the C-GEOM-12 split proof in the formal README.

```text
$ python tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
12 predicates, 12 with tiers, 0 deferred, 11 plants, 1 controls, 6 alloy maps
check 0 / plants 0 / alloy 0 / oracle 0

$ gd-tools test tests/test_season_geometry_constraints.gd
24 passed, 0 failed

$ python tools/lint/lint_docs_words.py
All 36 docs ≤ 500 words.
```

### Impacted tier 1

```text
split unit:       3 suites,  48 passed,   21s
boot wiring:      6 suites, 207 passed,   27s
sim/watch:       10 suites, 254 passed,  140s
rollover:         8 suites, 151 passed,  147s
split geometry:  15 suites, 246 passed,  111s
cup activation:  10 suites, 110 passed,   56s
cup pools:       11 suites, 165 passed,  152s
table divider:   11 suites, 394 passed,   63s
```

## Notes

- `SPL` real mode imports `sco.1` MD 1–33 from the seed and generates MD 34–38
  from the live MD 33 table; generated mode builds all 38 matchdays.
- `C-GEOM-11` is the existing competition-projection predicate from #1490, so
  the split geometry ships as `C-GEOM-12` with the same acceptance intent.
- The UI divider is tested structurally (`test_ui_table_board`): one divider
  between 6th and 7th, shifted rows, both captions, and hidden on a non-position
  sort.
- Wiki follow-ups (#1486) are on the Season, Domestic cups, UEFA, Season
  geometry, Design Record and Design Changelog pages.
- The nation add ships as a stack because the #1532/#1549 graph selector caps a
  PR at 38 impacted suites and the 8-minute test wall.

## Screenshots

Affected screens captured at 1600x900 from the UX catalogue:

- League table: ![league table](images/issue-1485-league-table.png)
- League hub: ![league hub](images/issue-1485-league-hub.png)
- Encyclopedia: ![encyclopedia](images/issue-1485-encyclopedia.png)
