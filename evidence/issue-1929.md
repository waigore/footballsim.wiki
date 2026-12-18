# Evidence — issue #1929

- Issue: https://github.com/waigore/footballsim/issues/1929
- PR: https://github.com/waigore/footballsim/pull/2032
- Platform(s) exercised: Linux desktop (live 1600x900 captures) and phone/compact layout tests

## Expected

Watched competitive season matches carry the read-once Match Narrative Context from the briefing through Full-Time: stakes-aware briefings, a Controls-first ONES TO WATCH strip, a kick-off stakes subtitle, front-loaded live broadcast commentary, and one-line consequence takeaways on the Half-Time / Extra-Time / Full-Time cards, with bit-identical match simulation and zero added RNG draws.

## Proof

### Screenshots

![pre-match](images/ux-1927-pre-match-live.png)

![match-hud](images/ux-1927-match-hud-live.png)

![match-hud-hidden](images/ux-1927-match-hud-hidden-live.png)

![fixture-picker](images/ux-1927-fixture-picker-live.png)

![league-hub](images/ux-1927-league-hub-live.png)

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

- `tests/test_ui_pre_match.gd` covers the ONES TO WATCH strip placement, content, entity doors and flags, compact/phone squeeze ladder and empty/friendly hide.
- `tests/test_hud_chrome.gd` covers the opening team sheet safe band and suppression, the whistle-card consequence squeeze ladder, ticker measured-width fit and zero-query HUD reads.
- The 180-point canvas ceiling is unchanged (all new HUD lines use existing HudPaint helpers; Pre-Match strip is Controls-only).
