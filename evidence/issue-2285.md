# Evidence — issue #2285 (container)

- Issue: https://github.com/waigore/footballsim/issues/2285 — South Korea: K League 1/2, the Korea Cup, calendar-year cycle, GF-first tiebreakers, play-offs and foreign rules.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2286 | Wiki rules: K League 1/2 split, GF-first tiebreaker, play-offs, Korea Cup, foreign rules | wiki (DR-20261222-08) | [evidence/issue-2286](evidence/issue-2286) |
| #2287 | Data: K League 1/2 seed, K3/K4 cup stubs, youth names, market rules | #2335, #2341 | [evidence/issue-2287](evidence/issue-2287) |
| #2288 | Sim: calendar-year cycle, Final A/B split, GF-first standings, pro/rel play-offs, Korea Cup, foreign caps | #2352, #2355, #2372, #2373, #2375, #2380 | [evidence/issue-2288](evidence/issue-2288) |
| #2289 | UX: wizard, split table, play-offs, Korea Cup, foreign caps, transfer hub | #2382, #2384, #2385 | [evidence/issue-2289](evidence/issue-2289) |

- Platform(s) exercised: desktop 1600×900 and phone layouts (`411×914`), Godot 4.7; sim modules shared by desktop and mobile.

## Expected

A player can pick South Korea in the New League wizard, play a February–November
calendar-year K League 1 (12 clubs, 33 matchdays plus a locked Final A / Final B
split) and K League 2 (14 clubs, 39 matchdays, closed floor), see goals scored
rank before goal difference, watch 12th swap with K League 2 1st and both
cross-tier play-offs resolve without away goals, follow the 62-club March–November
Korea Cup to a winner, and read the 5 / 4 matchday foreign caps with foreign
goalkeepers permitted across wizard, tables, Rules, play-offs, cups, squad,
encyclopedia and Transfer Hub surfaces.

## Proof

All four sub-issues carry their own proof pages above, including the ux-vlm
screen catalogue and 22 Korea stills on #2289.

### Seed facts (SQLite)

```text
seed data/pl_seed.sqlite: 99 competitions, 2274 clubs, 44851 players, db_version 74
verify: OK
KL1 clubs 12, fixtures 198 (33 pre-split rounds), 2026-02-28..2026-11-22
KL2 clubs 14, fixtures 273 (39 rounds), 2026-02-28..2026-11-22
KORC 62-club pool (36 R1 stubs + 14 KL2 + 8 KL1 + 4 R16 seeds)
registration.matchday_non_eu_cap KL1 5 · KL2 4; windows KOR 01-01..03-26, 06-20..07-20
```

### Formal verification

```text
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.
```

Predicates in the registry with prose mirrors: `C-GEOM-12`, `C-GEOM-22`,
`C-GEOM-23` (season geometry), `C-ROLL-01` (rollover), `C-ELIG-22` (market).
Alloy models `season_geometry` and `market` clean and satisfiable with their
broken variants caught; runtime oracles and seeded fuzz cover the split lock,
goals-scored-first ladder, cross-tier play-offs, Korea Cup pool and foreign caps.

### Narrow Korea suites on main

```text
$ gd-tools test tests/test_korea_seed.gd tests/test_korea_market.gd \
    tests/test_korea_geometry.gd tests/test_korea_cup.gd \
    tests/test_korea_pyramid.gd tests/test_korea_season.gd \
    tests/test_korea_ux.gd tests/test_korea_podium_ux.gd \
    tests/test_korea_caps_ux.gd
Total 35 · Passed 35 · Failed 0 · Skipped 0 · 167.84s
[OK] All 35 test(s) passed.
```

## Notes

- Container acceptance items are covered: Wiki (#2286, DR-20261222-08), Data
  (#2287), Sim (#2288) and UX (#2289) sub-issues are resolved and closed;
  code/tests live on those sub-issues; the formal verification registry and
  checks are in place.
- Wiki follow-up pages updated on #2286: Season, Domestic cups and supercups,
  Registration and associations, Finances, Design Records, Design Changelog.
