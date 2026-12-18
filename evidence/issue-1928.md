# Evidence — issue #1928

- Issue: https://github.com/waigore/footballsim/issues/1928
- PRs: https://github.com/waigore/footballsim/pull/2029, https://github.com/waigore/footballsim/pull/2031
- Platform(s) exercised: headless GDScript tests across desktop and phone seeds

## Expected

A read-once Match Narrative Context built in batched reads once at match load, a season-aware narrator wrapper that never draws from the match RNG, and the C-NARR formal verification checks.

## Proof

### Logs

```text
gd-tools test tests/test_pre_match.gd tests/test_ui_pre_match.gd tests/test_hud_chrome.gd
Total 206, Passed 206, Failed 0

python3 tools/constraints/run_constraints_lint.py
35 domains and the cross-domain pass passed (match-narrative registered)

python3 tools/lint/lint_arch.py --base-ref origin/main --require-rules-tests
arch-lint OK (RUB-P3-01..05, RUB-P1-01/05/08)

python3 tools/lint/lint_ui.py --base origin/main
canvas points: 180 (outside allowlist: 0; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views)
```

- `tests/test_pre_match.gd` covers the batched snapshot (table, aggregate, streaks, manager pressure, scoring race, hot form, reunion, yellow cutoffs, subplots), live-table projection, ban-cutoff law, stake priority total order, friendly/abandon boundaries and same-seed structural equality.
- `CommentaryConstraints.scan("rng" | "truth" | "priority" | "boundary", ctx)` is the runtime oracle.
- Registry: `data/match_narrative_constraints.json`; prose mirror: `data/match_narrative_constraints.md`; ownership map updated.

## Notes

No schema changes; the match engine stays unaware of SQLite and season tables.
