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
rank before goal difference, head-to-head open only once every tied pair has met
equally home and away, and club name break an exact tie (no lots), watch 12th
swap with K League 2 1st and both cross-tier play-offs resolve without away
goals, follow the 32-club March–November Korea Cup from the round of 32 to a
winner, and read the 5 / 4 matchday foreign caps (each Korea Cup club keeping
its league's cap) with foreign goalkeepers permitted across wizard, tables,
Rules, play-offs, cups, squad, encyclopedia and Transfer Hub surfaces.

## Proof

All four sub-issues carry their own proof pages above, including the ux-vlm
screen catalogue and 22 Korea stills on #2289.

### Review revision — PRs #2421 and #2427

The first verification pass found three gaps between the issue, the wiki rules
and main. All three are fixed:

1. **Korea Cup foreign cap** — each club keeps its own league's cap in the cup
   (5 for a K League 1 club, 4 for a K League 2 club; stub clubs uncapped),
   enforced through `MarketKorea.cap_for` / `LineupSheetCap`, the per-club
   matchday bench cap and the pre-match and encyclopedia notices.
2. **Head-to-head activation** — `LadderTiebreak.both_legs` waits until every
   tied pair has met the same number of times at home and away (split games
   count).
3. **Club-name tiebreak and 32-club cup** — K League 1/2 end on alphabetical
   club name (no lots), and the Korea Cup is one 32-club round-of-32 draw over
   six K3/K4 stubs and the 14 K League 2 + 12 K League 1 clubs, five single-leg
   rounds.

- PRs (merged): https://github.com/waigore/footballsim/pull/2421 (cup cap) and https://github.com/waigore/footballsim/pull/2427 (head-to-head, club-name tiebreak, 32-club cup)
- Wiki rules updated: Season, Domestic cups and supercups, Registration and
  associations, Market constraints, Season geometry constraints, DR-20261222-08,
  Design Changelog.
- UX captures: [pre-match](images/issue-2285-pre-match.png),
  [encyclopedia](images/issue-2285-encyclopedia.png).

### Seed facts (SQLite)

```text
seed data/pl_seed.sqlite: 104 competitions, 2333 clubs, 46122 players, db_version 78
verify: OK
KL1 clubs 12, fixtures 198 (33 pre-split rounds), 2026-02-28..2026-11-22
KL2 clubs 14, fixtures 273 (39 rounds), 2026-02-28..2026-11-22
KORC 32-club pool (6 R32 stubs + 14 KL2 + 12 KL1)
registration.matchday_non_eu_cap KL1 5 · KL2 4; windows KOR 01-01..03-26, 06-20..07-20
```

### Formal verification

```text
$ python3 tools/constraints/run_constraints_lint.py
All 37 domains and the cross-domain pass passed.
```

Predicates in the registry with prose mirrors: `C-GEOM-12`, `C-GEOM-22`,
`C-GEOM-23` (season geometry), `C-ROLL-01` (rollover), `C-ELIG-22` (market).
Alloy models `season_geometry` and `market` clean and satisfiable with their
broken variants caught (including `elig_kleague_cup_cap` and the revised
`korea_cup_outsider` and `elig_kleague_cross_cap`); runtime oracles and seeded
fuzz cover the split lock, goals-scored-first ladder, head-to-head and club-name
tiebreaks, cross-tier play-offs, 32-club Korea Cup pool and the 5 / 4 cup caps.

### Narrow Korea suites

```text
$ gd-tools test --parallel 4 --timeout 300 tests/test_korea_seed.gd \
    tests/test_korea_market.gd tests/test_korea_geometry.gd \
    tests/test_korea_cup.gd tests/test_korea_season.gd tests/test_korea_ux.gd \
    tests/test_korea_podium_ux.gd tests/test_korea_caps_ux.gd \
    tests/test_korea_pyramid.gd
Total 38 · Passed 38 · Failed 0 · Skipped 0 · 169.89s
[OK] All 38 test(s) passed.
```

Impacted tier-1 suites ran clean before the change was split into the two PRs so each stays inside the 8-minute shard budget.

## Notes

- Container acceptance items are covered: Wiki (#2286, DR-20261222-08), Data
  (#2287), Sim (#2288) and UX (#2289) sub-issues are resolved and closed;
  code/tests live on those sub-issues; the formal verification registry and
  checks are in place.
- Wiki follow-up pages updated on #2286: Season, Domestic cups and supercups,
  Registration and associations, Finances, Design Records, Design Changelog.
- The #2285 review gaps are fixed in merged PRs #2421 and #2427 and the wiki
  rules now match the issue and main.
