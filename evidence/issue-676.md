# Evidence — issue #676

- Issue: https://github.com/waigore/footballsim/issues/676
- PR: https://github.com/waigore/footballsim/pull/696 (merged) + https://github.com/waigore/footballsim/pull/736 (merged)
- Platform(s) exercised: checker and suites on Linux; CI tier 1 (ubuntu).

## Expected

- `data/constraint_ownership.json` lists every fact with one owner and its citing domains; ids match `^C-[A-Z]+-\d{2}$` and are unique
- `check_constraints_all.py --check` exits 0, and exits 1 naming the id on each of the five failures
- `--self-test` proves each failure
- A citation to a not-yet-landed owner is `pending`; `--strict` fails it
- `ConstraintOracles.after` is the only hook in the settle and rollover commits
- One trace shape; one namespaced breach record capped per domain
- `--bench` under budget; impact map complete

## Revision pass (returned to todo)

The three defects from the review comment are fixed:

1. **One breach record.** Availability, season-geometry and match-report wrote
   their own `save_meta` keys (`availability_constraint_breaches`,
   `season_geometry_constraint_breaches`, `match_report_constraint_breaches`).
   All three now record through `ConstraintBreaches` under
   `save_meta['constraint_breaches']`, keyed `"<domain>:<C-ID>"`, capped 64 per
   domain. Lineup and market dropped their unused `META_KEY` constants; `CAP`
   now reads `ConstraintBreaches.CAP`. Three regression tests assert the shared
   key and that the legacy key is never written.
2. **Injury substitution spends a window.** Wiki `injuries.md` §Consequence said
   an injury change "does not wait for the substitution window"; the engine
   (`match_manager_subs.gd` → `_bring_on` → `_use_sub_window`) spends one change
   **and** one window, matching `C-SUB-04`. The page now says so and cites
   `C-SUB-04`.
3. **One rollover order.** Wiki `multi-season.md` listed a second ten-step order
   that did not match the registry's `steps`. It now points at
   `data/rollover_constraints.json` as the only order and the
   `save_meta['rollover_trace']` proof (`C-ROLL-02`). Repo `docs/rollover-constraints.md`
   and `data/rollover_constraints.md` dropped their stale `SeasonRollover.STEPS`
   reference (no such symbol exists).

## Proof

```text
$ python tools/check_constraints_all.py --self-test
self-test: the five cross-domain failures were caught and pending citations pass unless --strict

$ python tools/check_constraints_all.py --check --strict
8 registries, 74 facts, 0 pending

$ python tools/check_constraints_all.py --bench
cross-domain pass: 15.0 ms over 8 registries, 74 facts, 0 pending
dispatch lookup: 0.0257 ms

$ python tools/select_impacted_tests.py --check-complete
impact map complete (542 paths)
```

`gd-tools test` over the affected suites all pass:

```text
test_availability_constraints / test_season_geometry_constraints /
test_match_report_constraints .................. 62 passed
test_lineup / test_market / test_rollover /
test_substitutions / test_fixtures ............. 73 passed
test_season_rollover (real rollover trace) ..... 29 passed
```

Every per-domain checker passes `--check`: availability, season_geometry,
match_report, lineup, market, rollover, substitutions, fixtures — all exit 0.

## Notes

The theme is at zero pending; every availability citation has landed. The breach
record is `scripts/sim/shared/constraint_breaches.gd`; every domain writes that
one namespaced log and none keeps a private key. `ConstraintOracles.after` is the
only hook in `SeasonSettle.apply` and `SeasonRollover.apply`, and the lint fails a
commit file that names a domain oracle directly.
