# Evidence — issue #851

- Issue: https://github.com/waigore/footballsim/issues/851
- PRs: https://github.com/waigore/footballsim/pull/857 (merged)
- Platform(s) exercised: headless Godot 4.7.2 (Linux), sim only

## Expected

`C-ELIG-08` and `C-ELIG-09` gain Tier A checks in the market oracle:
`ConstraintCupTied.check` reports a forced signing that leaves a cup-tied
player selectable or a deal refused for `cup_tied`, and reports a cup-tie
that still bars from an appearance dated before the current season. Both rows
leave the deferred table and `ConstraintCupTied.ids()` names them again.

## Proof

### Logs

The registry, prose mirror, oracle and Alloy model:

```text
python tools/check_market_constraints.py --check --print-summary
  70 predicates, 70 with tiers, 0 deferred, 64 plants, 1 controls, 38 alloy maps
python tools/check_market_constraints.py --oracle scripts/sim/market/market_constraints.gd
  (no output, exit 0: the oracle defers nothing)
python tools/check_market_constraints.py --alloy tools/formal/market/model.als
  (no output, exit 0: every tier-C id is declared and every assert names one)
python tools/check_constraints_all.py --check
  11 registries, 142 facts, 0 pending
python tools/lint_arch.py
  arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

The impacted suites (tier 1):

```text
gd-tools test --timeout 300 --parallel 2 tests/test_cup_tied.gd \
  tests/test_market_constraints.gd
  51 tests, 0 failed

gd-tools test --timeout 600 tests/test_market_fuzz.gd
  4 tests, 0 failed

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
  constraint_cup_tied.gd  53 changed, 43 covered
  Patch coverage gate: PASS (81% vs 80% required)
```

New tests in `tests/test_cup_tied.gd`:

```text
test_the_oracle_reports_a_tie_that_survived_an_earlier_season   passed
  (appearances dated 2025-09-10 report C-ELIG-09; the same rows at the
   current season date are clean and C-ELIG-07 stays quiet)
test_the_oracle_keeps_a_forced_tie_and_flags_a_refusal           passed
  (a force deal for a cup-tied player reports nothing and the strongest
   XI still skips him; a deal failed with reason cup_tied reports C-ELIG-08)
```

## Notes

- Tier A for `C-ELIG-08` is `_forced_ties()`: a signed `god = force` deal
  whose player is barred for a cup the buyer plays must leave him out of
  `MarketRegistration.ineligible_ids`-driven selection, and no deal or event
  may carry a refusing state with reason `cup_tied` — the reason is
  informational only.
- Tier A for `C-ELIG-09` is `_stale_season()`: an appearance whose fixture is
  dated before the earliest `season_start` in the save cannot still bar, so a
  tie that survived a rollover is reported instead of silently carried.
- The registry row reads `A, C` in `data/market_constraints.json` and
  `data/market_constraints.md`, with no deferred block; `docs/deferred.md`
  drops the model-ahead line. The wiki Market constraints page already read
  `A, C`, so no prose change was needed there.
- Tier B (`tests/test_market_fuzz.gd`) and Tier C
  (`tools/formal/market/model.als` plus the two `broken/elig_*.als` variants)
  are unchanged and still green.
