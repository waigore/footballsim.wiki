# Evidence — issue #286

- Issue: https://github.com/waigore/footballsim/issues/286
- PR: [#290](https://github.com/waigore/footballsim/pull/290) (squash merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS arm64 (local) and
  `ubuntu-latest` (CI `e2e-smoke`, run
  [45853645950](https://github.com/waigore/footballsim/actions/runs/45853645950/job/140026591872))
- Docs: `docs/testing.md` → E2E smoke (tier 1)

## Expected

A second headless e2e smoke scenario on the `e2e-smoke` gate that creates a
season with every seed competition selected, auto-sims until the season clock is
at least 21 calendar days on, and fails if any match due in that window is
unplayed in any selected league. Wall ≤120 s (or parallelised so the check stays
inside 4 min). `docs/testing.md` documents it.

## Proof

### The second leg

`tools/smoke/all_leagues.gd`, run from the existing `e2e-smoke` job as a second
step (same job, so the required check keeps its name). CI log, Linux runner:

```text
SMOKE2 competitions=PL,CH,L1,L2,NL,LL,BL,BL2
SMOKE2 season created date=2026-08-08 target=2026-08-29 fixtures=3580 create=0.5s
SMOKE2 continue 1 date=2026-08-15 played=57 wall=1.0s
SMOKE2 continue 2 date=2026-08-22 played=77 wall=1.5s
SMOKE2 continue 3 date=2026-08-29 played=77 wall=1.9s
SMOKE2 continue 4 date=2026-09-01 played=77 wall=2.5s
SMOKE2 OK leagues=8 start=2026-08-08 end=2026-09-01 days=24 steps=4 played=288
       due=PL=30,CH=48,L1=48,L2=48,NL=48,LL=30,BL=9,BL2=27 wall=2.6s
```

Local macOS arm64: identical census, `wall=1.7s` (whole process 2.25 s). The
derby leg in the same CI job: `SMOKE OK MUN 1-3 MCI seed=1000 wall=60.9s`. Both
legs plus the shared import sit well inside the job's 4 minutes; the leg's own
120 s wall guard fails it with a readable message rather than at the job
timeout.

One detail the numbers show: the shared clock opens on the earliest first
fixture (2026-08-08), and the Bundesliga's opener is 2026-08-29 — exactly day 21.
A bare 21-day window would leave `BL` with nothing due, so the leg keeps
Continuing until every selected league has played too; the census then has a
real `BL=9` and the advance counted 24 days, still ≥21.

### The asserts bite

Two throwaway copies of the leg, each with one deliberate fault (deleted after
the run):

```text
# one Championship fixture left on Watch → the Continue must not skip it
SMOKE2 FAIL 1 fixture(s) waited for a watch; every fixture must stay on Auto
exit=1

# one result wiped from the ledger → the census must catch it
SMOKE2 unplayed CH 2026-08-08 CH-MIL v CH-CAR
SMOKE2 FAIL 1 due match(es) went unplayed across 8 leagues
exit=1
```

### Gates

- `python tools/lint_docs_words.py` → all 12 docs ≤ 500 words.
- `python tools/lint_arch.py` → OK (RUB-P3-01…05, RUB-P1-01/05/08).
- PR checks on #290: `tests`, `build`, `e2e-smoke`, `docs-lint`, `arch-lint`,
  `skills-isolation`, `ai-bench-report`, `ux-vlm` — all pass.

## Notes

- Acceptance: every seed competition selected (`PLCompetitions.active_ids()` →
  8 leagues, one save, one clock); clock advanced 24 calendar days with Auto
  only (the leg fails if any Continue reports a pending watched fixture);
  per-league unplayed due match fails the run (negative run above); wall 2.6 s
  on CI against a 120 s budget; `docs/testing.md` describes the leg and budget.
- Nothing is watched and no pitch, HUD or team select is loaded — this is the
  sim-only surface the issue asked for.
