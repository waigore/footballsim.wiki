# Evidence — issue #2279 (container)

- Issue: https://github.com/waigore/footballsim/issues/2279 — Japan: J1 and J2 League, higher-seed J2 play-offs, the Emperor's Cup, the Levain Cup, display-only Asian places, Partner Nation foreign caps and Japanese transfer windows.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2281 | Wiki rules: J1/J2, play-offs, both cups, foreign caps, windows | wiki (DR-20261222-07) | [evidence/issue-2281](evidence/issue-2281) |
| #2282 | Data: J1/J2 seed, J3 and prefectural cup stubs, youth names, market rules | #2324, #2326, #2363 | [evidence/issue-2282](evidence/issue-2282) |
| #2283 | Sim: winter-break calendar, tiebreakers, J2 play-off, cup pools, Asian places, foreign caps | #2337, #2340, #2342, #2343, #2346, #2348 | [evidence/issue-2283](evidence/issue-2283) |
| #2284 | UX: wizard, tables, Rules, play-off lines, cups, foreign-cap badge, Transfer Hub | #2377, #2378, #2379, #2386, #2387 | [evidence/issue-2284](evidence/issue-2284) |

- Platform(s) exercised: desktop 1600×900 and phone layouts, Godot 4.7; sim modules shared by desktop and mobile.

## Expected

A player can pick Japan in the Asia-Oceania region of the New League wizard and
play a 2026/27 August-to-May J1 and J2 League with no fixtures in the
mid-December to mid-February winter break. Three J1 clubs go down; J2 sends two
up automatically plus the winner of a one-leg 3v6 / 4v5 play-off, where the
higher seed hosts and goes through on a draw. The J2 bottom three read
`RELEGATED` on a closed floor. The 64-club Emperor's Cup and the 60-club Levain
Cup (four byes) run to winners. J1 shows display-only Asian places. Foreign caps
of 5 (J1) and 4 (J2) exempt Partner Nations, and the Japanese transfer windows
show on the Transfer Hub.

## Proof

All four sub-issues carry their own proof pages above. #2284 has the ux-vlm
screen catalogue and the Japan stills, including the review-fix stills.

### Formal verification

```text
$ python3 tools/constraints/run_constraints_lint.py
constraints-lint finished in 1.06s
All 37 domains and the cross-domain pass passed.
```

Japan predicates in the registry with prose mirrors: `C-GEOM-19` and `C-GEOM-20`
(season geometry: winter break, J1/J2 movement, the J2 play-off and the cup pools)
and `C-ELIG-21` (market: J1/J2 matchday foreign caps with Partner Nations exempt).
Each has Tier A runtime oracle, Tier B seeded fuzz and Tier C Alloy checks.

### Japan suites on main (after #2387)

```text
$ gd-tools test tests/test_japan_calendar.gd tests/test_japan_cups.gd \
    tests/test_japan_geometry.gd tests/test_japan_market.gd \
    tests/test_japan_pyramid.gd tests/test_japan_seed.gd \
    tests/test_japan_table_ux.gd tests/test_japan_tables.gd \
    tests/test_japan_ux.gd tests/test_league_surface.gd
Total 112 · Passed 112 · Failed 0 · Skipped 0 · 31.39s
[OK] All 112 test(s) passed.
```

## Notes

- Container acceptance items are covered: the Wiki (#2281, DR-20261222-07),
  Data (#2282) and Sim (#2283) sub-issues are verified and closed. UX (#2284)
  has its review fixes merged and is ready for review.
- The Design Record [DR-20261222-07](../dr-20261222-07) is on the Design
  Records index and the [Design Changelog](../design-changelog).
- Wiki follow-up pages were updated on #2281: Season, Domestic cups and
  supercups, Registration and associations, Finances, Season geometry
  constraints and Constraints registry.
