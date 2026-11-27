# Evidence — issue #349

- Issue: https://github.com/waigore/footballsim/issues/349
- PRs: https://github.com/waigore/footballsim/pull/350 (merged)
- Platform(s) exercised: Linux desktop (local gd-tools + Godot 4.7.2)

## Expected

Scheduled tier-2 on `main` passes the full suite with overall line coverage ≥ 90%. Suite failures and coverage omissions that dropped eight scripts from the plan are cleared.

## Proof

### Logs

Failed run (coverage only): https://github.com/waigore/footballsim/actions/runs/45953062023

Local prove after the fix:

```text
Coverage: 90.4% lines, 89.1% branches
90.4% line coverage (threshold: 90%)
[OK] All 922 test(s) passed.
```

Full excerpt: [issue-349-proof.log](issue-349-proof.log)

### What broke

Comment strip left blank lines under `if` / `elif` / `else` headers. The coverage injector inserts a tracker on the next line after the header; a blank line has no indent, so Godot reloads with `Expected indented block after elif/else` and drops the whole file from the plan (8 files → 82.7% of the whole plan).

### Fix

Remove those blanks in the eight scripts; type one `:=` ternary in `match_engine_duels.gd`. No gameplay change.

## Notes

Census and UX VLM catalogue jobs on the sticky run were already green; only `tests-full` failed the 90% gate.
