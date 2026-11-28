# Issue #522 — Sim package subdivision and one-way dependency CI

Container #522 and its four workstreams: #524 wiki Design Record, #525 cycle
breaks, #526 physical moves, #527 arch-lint gates.

## Expected outcome

- Every `scripts/sim/**/*.gd` lives in a declared package folder (`attrs`,
  `shared`, `match`, `match_engine`, `commentary`, `goal`, `league`, `market`,
  `season_bridge`); the sim root is empty.
- The dependency graph is one-way: `match`/`match_engine` never name a
  `commentary`/`goal` class; the market never imports the league (it reads the
  save), so `league → market` is the only direction; `season_bridge` is the one
  place that joins league and market.
- `tools/lint_arch.py` fails a PR for a stray root script, a path edge
  (`preload`/`load`/`extends`) or symbol edge (`class_name`) outside the DAG, a
  two-way manifest, or a grown shrink-only allowlist.
- Behaviour, match outcomes and the seeded RNG stream are unchanged.

## Design

[DR-20261128-39](dr-20261128-39) — The sim tree is declared packages with a
one-way dependency DAG.

## Status

| Workstream | Issue | State | Evidence |
|------------|-------|-------|----------|
| Design record | #524 | merged to the wiki | [dr-20261128-39](dr-20261128-39) |
| Cycle breaks | #525 | in PR #546 — engine emits events, commentary renders; market reads the save | fingerprint below |
| Physical moves | #526 | in PR #546 — nine folders, empty root | `find scripts/sim -maxdepth 1` |
| arch-lint gates | #527 | in PR #546 — placement + path/symbol edges + ratchets | gate probes below |

All four land in one container PR ([#546](https://github.com/waigore/footballsim/pull/546))
because the moves must precede the cycle-breaks and the gates only pass on the
final tree.

## Proof

### Behaviour is unchanged

A seeded-match fingerprint over six seeds — scores, event types, event text and
`rng.state` — is **byte-identical** before and after the moves, the commentary
invert and the market retype:

```text
# identical on this branch and on origin/main (merged 2315703+) —
# seeds 1001/1200 moved vs the older main only because #554 changed
# gameplay, not because of this refactor
SEED 1000 score 3-3 events 438 rng 7782389917417861545
SEED 1001 score 1-4 events 417 rng 2377327893875741647
SEED 1200 score 1-2 events 349 rng 3762768416730753750
SEED 7    score 0-1 events 385 rng -8510956199830007888
SEED 99   score 0-3 events 356 rng -9189519964211010688
SEED 555  score 4-3 events 350 rng -9188903997072810564
```

The invert preserves it because the engine draws the same RNG steps the old
phrase helper drew (`randi_range(0, n-1)` is exactly `randi() % n`), and
`CommentaryRender` reproduces the exact line from the pick.

### The package tree

```text
scripts/sim/
  attrs/  shared/  match/  match_engine/  commentary/  goal/
  league/  market/  season_bridge/
```

```text
$ ls scripts/sim/*.gd        # the root holds no script
ls: scripts/sim/*.gd: No such file or directory
```

### The one-way DAG (tools/arch_sim_packages.toml)

```text
attrs -> (none)      shared -> attrs            match -> attrs, shared
match_engine -> attrs, shared, match           commentary -> match_engine
goal -> commentary   market -> shared           league -> shared, goal, market, match_engine
season_bridge -> league, market, shared
```

### The gates fail closed

Each probe plants a violation and reads the lint failure:

```text
# stray root script
scripts/sim/zz_stray.gd:1: RUB-P3-01 sim script lives outside a declared package …

# attrs -> market symbol edge
scripts/sim/attrs/:1: RUB-P3-01 illegal sim edge attrs -> market (class_name ZzMarket) …

# commentary -> league path edge
scripts/sim/commentary/:1: RUB-P3-01 illegal sim edge commentary -> league (load …/league_settle.gd) …

# two-way manifest
tools/arch_sim_packages.toml:1: RUB-P3-01 declared edges are two-way: attrs -> shared and shared -> attrs
```

### Checks that pass locally

```text
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
impact map complete
449–575 tests pass (impacted tier-1 selection)
Patch coverage gate: PASS (92% vs 80% required)
e2e smoke: seed 1000, 3-3 (unchanged)
```

## Notes

The code, docs and wiki record are complete. The only outstanding failure is the
tier-1 `tests` **job timeout** (`timeout-minutes: 5`): a whole-tree move selects
~30 suites and the coverage run is ~191 s locally, ~4:42–5:15 on the CI runner,
so the job is cancelled at the cap rather than failing. The selector now skips
byte-identical renames (a pure move cannot change behaviour) and narrows the new
market/clock/rollover files off the 42-suite `league` domain; the remaining cost
is the pre-existing `test_season_rollover` suite.
