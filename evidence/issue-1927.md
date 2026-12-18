# Evidence — issue #1927

- Issue: https://github.com/waigore/footballsim/issues/1927
- PRs: https://github.com/waigore/footballsim/pull/2029, https://github.com/waigore/footballsim/pull/2031, https://github.com/waigore/footballsim/pull/2032
- Platform(s) exercised: Linux desktop (live 1600x900 captures and headless unit/layout runs), phone/tablet layout metrics (913x411, 844x390, 640x340, 1024x600, 390x780)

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

- Pre-Match layout coverage: desktop two-row strip, compact one-row, touch 44-unit tap floor, OUT-row squeeze 3 → 2 before hiding, entity doors (tap player/club page, hold star card / Teams of Interest), de-duplication against News/OUT/stand-in.
- Intro/break coverage: safe-band clamp, real-time hold and fade, hidden-HUD survival, replay/rewind/break suppression, strict consequence squeeze ladder and the squeezed action-hint fix.
- Simulation coverage: same-seed structural events, goal sheet, stats, score and final `rng.state` identical with and without the narrative wrapper; zero SQLite queries during live narration and HUD reads.
- Friendly captures show the ONES TO WATCH strip and stakes correctly hidden on a single-match briefing; layout tests cover populated strips.

## Notes

The `pre-match` capture is a friendly single match, so the ONES TO WATCH strip and kick-off stakes line are correctly absent; the populated strip, door wiring and squeeze behaviour are covered by the pre-match UI layout tests. The `match-hud` capture shows the opening team sheet and commentary ticker; the hidden-HUD capture keeps the pitch events visible.
