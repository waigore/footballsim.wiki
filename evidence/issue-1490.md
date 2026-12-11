# Evidence — issue #1490

- Issue: https://github.com/waigore/footballsim/issues/1490
- Sub-issues: #1491 (sim), #1492 (UI)
- PRs: #1508 (sim projection, merged), #1509 (rules reading, merged), #1519 (formal predicates, merged), #1520 (the reading on the sheet registry, merged), #1562 (continental `QUALIFICATION` chips, merged). #1510 merged the chips into `feat/1490-projection` only; that branch was reset before `main` took them.
- Design Record: [DR-20261210-01](dr-20261210-01)
- Platform(s) exercised: Linux desktop (1600×900) in the ux-vlm job; the 360 px and 411 px phone poses are asserted in `test_league_rules_ui.gd`

## Expected

A player can inspect every competition's rules, see where every club would land "as it
stands", and run a what-if finish in 2–3 taps on desktop and phone — reachable from the
league table, Europe (including `RANKINGS` association rows) and CONMEBOL — reading the
same rollover the season runs and never writing to the save.

## Proof

### Screenshots

![Rules & qualification, desktop](images/ux-20261210-league-rules-1600.png)

![What-if active: focus and cup state](images/ux-20261210-rules-what-if-1600.png)

The same reading is one tap from the Europe hub and the CONMEBOL hub (the
`QUALIFICATION` chip), and from every Europe `RANKINGS` association row:

![Europe hub: QUALIFICATION chip](images/ux-20261211-league-europe-qualification.png)

![CONMEBOL hub: QUALIFICATION chip](images/ux-20261211-league-conmebol-qualification.png)

The chips were dropped from `main` when `feat/1490-projection` was reset after #1510;
#1562 re-applies them and the Europe and CONMEBOL UI suites now pin the
`rules:qualification` / `rules:competition:<id>` doors in the layout.

### Logs

```text
gd-tools test tests/test_competition_projection.gd tests/test_competition_projection_rollover.gd \
  tests/test_league_rules_ui.gd tests/test_league_sheets.gd tests/test_uefa_live_access.gd \
  tests/test_sa_conmebol.gd tests/test_season_geometry_constraints.gd tests/test_impact_map.gd
All test(s) passed.

projection read: describe <N> us, project <N> us   (both asserted under 5 ms)
```

```text
gd-tools test tests/test_league_europe_ui.gd tests/test_sa_conmebol.gd \
  tests/test_ui_europe_hub.gd tests/test_ui_plan_rows.gd
93 test(s) passed — the Europe and CONMEBOL layouts now assert their QUALIFICATION doors.
```

```text
python tools/constraints/check.py --domain uefa_access --check --plants --oracle ...
11 predicates, 11 with tiers, 0 deferred | 12 plants, 1 control
python tools/constraints/check.py --domain conmebol_access ...
8 predicates | 7 plants
python tools/constraints/check.py --domain season_geometry ...
11 predicates | 10 plants
```

## Notes

- `C-UEFA-10` compares the projection with `LeagueEuropeEntries.regenerate` on a finished
  season; `C-CONM-08` does the same for the CONMEBOL field; `C-GEOM-11` checks the
  relegated and promoted clubs against the clubs the pyramid actually moved; `C-UEFA-11`
  fingerprints the save before and after `describe` / `project`.
- The what-if keeps only what the rollover recomputes (a finish, a cup state, the Dutch
  ECL play-off); what-if on a filial, a grouped tier, and a cup cascade each have their
  own test. A post-season tie projects its bracket entry, never a winner.
- Wiki: [Design Record DR-20261210-01](dr-20261210-01), [Design Records index](design-records),
  [design changelog](design-changelog),
  [Simulation rules — UEFA](uefa) / [CONMEBOL](conmebol) / [Season](season),
  [UX — League season](ux/league-season) / [Europe](ux/europe) / [CONMEBOL](ux/conmebol).
- The reading declares itself once: `LeagueView.MODES` names a `rules` family and
  `LeagueSheets` owns the sheet, so `#1520` landed on the one registry main introduced
  without a second field table.
