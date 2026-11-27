# Evidence — issue #334

- Issue: https://github.com/waigore/footballsim/issues/334
- PRs: none required (coverage already ≥90% on trunk after #335)
- Companion gate: https://github.com/waigore/footballsim/pull/335 (merged)
- Platform(s) exercised: local full suite + CI tier-2 dispatch
- Tier-2 dispatch: https://github.com/waigore/footballsim/actions/runs/45942769864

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

### Prior CI trunk

Run 45873192705 reported 90.3% under the old `--min 80` gate.

### Notes

No new padding tests — measured coverage already clears 90% with meaningful existing cases. Fresh tier-2 dispatch confirms the live `--min 90` gate on main.
