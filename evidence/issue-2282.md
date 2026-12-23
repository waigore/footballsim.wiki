# Evidence — issue #2282

- Issue: https://github.com/waigore/footballsim/issues/2282 (container https://github.com/waigore/footballsim/issues/2279)
- PRs: https://github.com/waigore/footballsim/pull/2326 (J1/J2 rules templates, Japan name-pool key) · https://github.com/waigore/footballsim/pull/2324 (seed, cups, market rules, tier chain, region, `docs/data.md`) · https://github.com/waigore/footballsim/pull/2363 (revision 2: cup fields and rounds, merged)
- Status: ready for review (merged #2363)
- Rules: [DR-20261222-07](dr-20261222-07) (wiki step #2281)
- Platform(s) exercised: desktop (Linux headless Godot 4.7 + Python seed tools); the seed is shared by every platform

## Revision 2 — cups match the revised wiki (#2363)

The first seed followed a rejected draft of #2281. [Domestic cups](domestic-cups) (DR-20261222-07) now says the Emperor's Cup has 64 clubs, all entering round 1, with a final in early December. It also says the Levain Cup quarter-finals and semi-finals are single matches. #2363 changes only the seed data. The Sim step already reads the Emperor's Cup entry round from the cup's rules (#2348).

| Wiki rule | Seed after #2363 |
|-----------|------------------|
| Emperor's Cup: 64 clubs (20 J1 + 20 J2 + 20 J3 stubs + 4 prefectural stubs), all in round 1 | `EMPC` `entrants {"R1": 64}`; members R1 = 64 (24 `JPN-*` stubs + 40 J clubs); 24 surplus stubs removed |
| Six single-match rounds: R1 19 Aug, R2 26 Aug, R16 7 Oct, QF 21 Oct, SF 18 Nov, final 9 Dec 2026 at MUFG Stadium | Rounds R1 (32 ties), R2 (16), R16 (8), QF (4), SF (2), F (1) on those dates; `season_end` 2026-12-09, before the winter break |
| Levain Cup: single-leg QF and SF; R3 28 Oct, QF 11 Nov, SF 24 Mar, final 8 May | `LEVC` QF and SF `legs: 1` with no second leg; R3 2026-10-28 |
| Season-one Levain byes: Kashima Antlers, Vissel Kobe, FC Machida Zelvia, Kashiwa Reysol | `LEVC` R2 members are those four J1 clubs |

```text
$ python3 tools/seed/seed.py pl-snapshot cups --bump-version
EMPC: 64 entrants {'R1': 64}
LEVC: 60 entrants {'R1': 56, 'R2': 4}
$ python3 tools/seed/seed.py pl-snapshot build && python3 tools/seed/seed.py pl-snapshot verify
seed: 99 competitions, 2250 clubs, 44419 players, db_version 75
verify: OK
```

- Snapshot diff against main: only the `EMPC`/`LEVC` rules and members changed, plus the 24 dropped stubs; league clubs are unchanged (1034).
- Tests: `test_japan_cups`, `test_japan_seed`, `test_japan_geometry`, `test_japan_pyramid`, `test_japan_market`: 22/22 passed locally; CI tier 1 green on #2363.

The sections below record the first seed (#2324) and are kept for history.

## Expected

Seed J1 League and J2 League (20 clubs each, August–June with a winter break), the Emperor's Cup (88) and Levain Cup (60, four J1 byes) over J3/JFL/regional stubs, Japanese youth names and market rules (prize pools, JFA windows, J1 5 / J2 4 matchday foreign caps with the eight Partner Nations exempt), Japan in Asia-Oceania, and one `db_version` bump.

## Proof

### Snapshot verify (seed as merged in e9aa13bd)

```text
seed data/pl_seed.sqlite: 96 competitions, 2212 clubs, 43639 players, db_version 73
verify: OK
```

### Seed facts (SQLite on main)

```text
J1L clubs 20 (ESPN jpn.1, 26 players each)   J2L clubs 20 (curated, 18 each)
J1L fixtures 380, 2026-08-07..2027-06-06, 199 played (MD ~20)
J2L fixtures 380, 2026-08-08..2027-05-23, none in 2026-12-14..2027-02-19
EMPC R1 48 stubs / R2 40 J clubs      LEVC R1 56 / R2 4 (Kashima, Kashiwa, Kyoto, Hiroshima)
prize.pool J1L 20000000 · J2L 4000000 · prize.cup EMPC 2000000 · LEVC 1500000
registration.matchday_non_eu_cap J1L 5 · J2L 4; nationalities exempt JPN = [JPN, jleague_partner]
jleague_partner = THA, VIE, MYA, CAM, SIN, IDN, MAS, QAT
```

### Tests

```text
tests/test_japan_seed.gd (5 tests): leagues + rules + cycle, winter break, EMPC 88, LEVC byes, market rows
japan_seed, pl_seed, market_windows, ui_league_drawer, multi_league: [OK] 130 passed
english_pyramid, league_sheets, competition_projection, league_rules, japan_seed: [OK] 227 passed
CI tier 1 green on #2326 (19 suites) and #2324 (23 suites)
```

### Formal verification

```text
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.
```

- Seed-side `verify` adds J1/J2 size, winter-break and EMPC/LEVC pool checks.
- `C-SETUP-01` (every country in one region) caught Japan before it joined `asia_oceania`, then passed.
- J2→J1 balance: `promotion_places` 2 + 1 play-off winner = J1 `relegation_places` 3.

## Notes for Sim (#2283)

- `japan_playoff` has no runner yet: `LeaguePyramid` makes no J1/J2 movement until Sim ships it. The data is in `rules.playoff`.
- `LadderTiebreak` has no `h2h_gf` key, so that step is a no-op. The lots seed follows the DR.
- `winter_break` is honoured by the seed only. The runtime calendar generator does not read it yet.
- EMPC/LEVC are not yet in `league_cup.gd`, `CountryCupPools` or `GeometryCupScopes`. The LEVC `byes` block and two-leg QF/SF are data only.
- The matchday foreign cap runs through the non-EU door, so its UI label still reads NON-EU. Narrow chip labels for J1L/J2L/EMPC/LEVC are left to the UX step.
