# Evidence — issue #2431

- Issue: https://github.com/waigore/footballsim/issues/2431 — CONMEBOL competitions never advance past the first round in live play.
- PR (merged): [#2454](https://github.com/waigore/footballsim/pull/2454) — CONMEBOL live-play hand-off, group-stage table path, knockout draws and the live oracle.
- Rules: [CONMEBOL club competitions](conmebol) · [CONMEBOL access constraints](conmebol-access-constraints).
- Platform(s) exercised: Linux, Godot 4.7.2 headless (simulation logic shared by desktop and mobile).

## Expected

Every first-round CONMEBOL tie records a winner, the second stage is drawn, and the
Libertadores, Sudamericana and Recopa run through the group stage and knockouts to a
champion.

## Proof

### Live-play log (full season, headless probe)

A day-advance probe played every CONMEBOL fixture for the 2026 season, from the
first qualifying legs to the three finals:

```text
SIMULATED 314  GUARD 10
TIE LIB F1 3/3  F2 8/8  F3 4/4  R16 8/8  QF 4/4  SF 2/2  F 1/1
TIE SUD F1 16/16  KOPO 8/8  R16 8/8  QF 4/4  SF 2/2  F 1/1
TIE REC F 1/1
FIX LIB F1 6/6  F2 16/16  F3 8/8  GS 96/96  R16 16/16  QF 8/8  SF 4/4  F 1/1
FIX SUD F1 16/16  GS 96/96  KOPO 16/16  R16 16/16  QF 8/8  SF 4/4  F 1/1
FIX REC F 2/2
CHAMP LIB BRA-PAL1  SUD COL-JUN1  REC BRA-FLA1
```

Every drawn round has every tie decided (`3/3`, `8/8`, ...), the following round is
drawn each time, and all three competitions end with a champion.

### Tests

| Check | Result |
|-------|--------|
| `gd-tools test tests/test_sa_conmebol.gd` | 23/23 passed: group fixture in day advance and watch, watched return leg recording its winner and drawing F2, full live season through LIB/SUD/REC champions, `C-CONM-10` green on seed and after the season, and a skipped round caught |
| 15 impacted suites | 143 passed; the two suites that hit the local 300s worker timeout under machine load (`test_sa_conmebol`, `test_league_cups`) passed 56/56 on rerun with a 900s timeout |
| `python3 tools/constraints/check.py --domain conmebol-access --check --plants --oracle scripts/sim/league/conmebol_access_constraints.gd` | 10 predicates, 10 with tiers, 0 deferred, 9 plants |
| `python3 tools/constraints/check.py --all --check` | 38 registries, 416 facts, 0 pending |
| `python3 tools/lint/lint_arch.py --require-rules-tests` | green |
| `gd-tools coverage diff --patch --base origin/main --patch-fail-under 80` | 83% patch coverage (gate 80%) |
| CI on PR #2454 | green at merge: static-lints, constraints-lint, tests-plan, build, ai-bench-report, ux-vlm, tests shard 1/2, tests shard 2/2, e2e-smoke, tests |

## Notes

- The `conmebol-access` oracle gained `C-CONM-10` (tier A) for live advance; the
  wiki constraint page and the in-repo registry mirror both list it.
- Group tables now break ties by away goals for before the CONMEBOL club ranking,
  matching [CONMEBOL club competitions](conmebol).
- The day-advance path simulates group fixtures and both group and knockout ties;
  the watch path records the watched return leg and group fixtures through the same
  CONMEBOL handlers.
- The suite's single-fixture helper uses `LeagueSeasonWatch.settle_as_auto`, keeping
  `LeagueSeasonSim` at 15 direct test consumers (the tier-1 per-file cap).
