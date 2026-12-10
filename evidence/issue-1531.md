# Evidence — issue #1531

- Issue: https://github.com/waigore/footballsim/issues/1531
- PR: [#1543](https://github.com/waigore/footballsim/pull/1543) — merged.
- Platform(s) exercised: macOS desktop, headless Godot 4.7.2; no intentional UX change.

## Expected

- Zero `sim → ui` / `data → ui` edges remain.
- `league_save_boot.gd` no longer owns market, jobs, youth or development orchestration.
- Every removed `data → sim` bridge leaves the shrink-only debt list.
- Save, market, Europe and stats tests stay green.

## Proof

```text
$ python tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python tools/ci/select_impacted_tests.py --check-complete
impact map complete

Tier-1 suites: 288 passed
Patch coverage gate: PASS (89% vs 80% required)
```

Cut: `LeagueEuropeTies → LeagueInterestMark` (now `InterestSet` in
`scripts/sim/shared/`) and the nine `league_save_boot.gd` market/jobs/youth/
development edges (now `SeasonBootstrap` in sim composition). Debt moved from
33 to 24 `data → sim` entries; `sim → ui` is empty.

## Notes

`pl_stats → LeagueSeason` remains on the debt list because its call site is
UI/view code; moving it is a UI-scoped PR with visual evidence.
