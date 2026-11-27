# Evidence — issue #334

- Issue: https://github.com/waigore/footballsim/issues/334
- PRs: none required (coverage already ≥90% on trunk after #335)
- Companion gate: https://github.com/waigore/footballsim/pull/335 (merged)
- Platform(s) exercised: local full suite + CI tier-2 on main
- Tier-2 prove: https://github.com/waigore/footballsim/actions/runs/45942769864 (success)

## Expected

- Overall coverage on the tier-2 scope is at least 90%
- Existing coverage excludes unchanged
- Suite stays within documented tier budgets

## Proof

### Local full suite (main @ 54ee57b, after #335)

```text
Coverage Summary
Lines    16020 found / 14479 hit / 90.4%
90.4% line coverage (threshold: 90%)
Test Results: 909 passed, 0 failed, duration 276.70s
gd-tools coverage show --min 90 → exit 0
```

Excludes unchanged (`pitch_view.gd`, `league_marks.gd`, `team_select_paint.gd` still skipped; `tools/` still out of scope via `gd-tools.toml`).

### CI tier-2 on main

Workflow dispatch run 45942769864: `tests-full` success under `gd-tools coverage show --min 90`; census and ux-vlm-catalogue success; sticky job skipped.

### Notes

No new padding tests — measured coverage already clears 90% with meaningful existing cases.
