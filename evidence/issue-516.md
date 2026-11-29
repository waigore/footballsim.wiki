# Evidence — issue #516

- Issue: https://github.com/waigore/footballsim/issues/516
- PRs: #536 (merged, first pass), [#582](https://github.com/waigore/footballsim/pull/582) (new-file enforcement, open)
- Platform(s) exercised: CI tooling only (`tools/lint_ui.py`, `arch-lint` job)

## Expected (from the issue)

- The `arch-lint` job enforces RUB-P3-06 for every pull request:
  - a new painted script or manual hit-rect registry outside the HUD/pitch
    allowlist fails;
  - a palette or font fork in UI code fails;
  - a manual hit-rect / layout-item registry outside the allowlist fails;
  - a UI view that holds a live season without `state_changed`/`UiBus` fails.
- The fixed canvas/Controls budget (180) is recorded, and the metric is
  documented; changing it is a deliberate Design Record change, not a ratchet.
- Only the HUD, the pitch and the pre-match pitch are on the paint allowlist.
- Existing sim purity / size / reach-in gates still pass.

## Proof

First pass, merged in #536: `tools/lint_ui.py` and the fixed ceiling in
`tools/arch_ui_budget.txt`. The four deterministic rules ran on modified files.
That left a hole: a file **added** in a change only had its canvas points
checked, so a brand-new screen carrying a palette fork, a font load or a fresh
hit-rect registry passed untouched.

#582 closes the hole — added files are now scanned in full — and adds
`--self-test`, run in `arch-lint` beside the lint.

### Logs

```text
$ python tools/lint_ui.py --self-test
self-test: 5 bad samples caught, 3 good samples allowed

$ python tools/lint_ui.py
canvas points: 294 (outside allowlist: 127; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

# probe before #582: new untracked scripts/ui/*.gd with a palette fork + hit-rect
# registry
ui-lint OK ...              (exit 0 — the fork slipped through)

# probe after #582 (same file)
scripts/ui/probe_real_widget.gd:4: RUB-P3-06 palette fork — colours live in the
Theme (ui/themes/footballsim.tres); read them through UiTheme
                            (exit 1 — caught)
```

Also proved after #582: a new `_draw` file still fails, a new font load fails, a
new `var buttons: Array` fails, and a rename of an allowlisted file into
non-allowlisted space fails.

## Status

- **Merged:** #536 — lint, fixed 180 ceiling recorded, metric documented, HUD +
  pitch allowlist. Existing sim purity / size / reach-in gates unchanged.
- **This run:** #582 — the deterministic rules now apply to added files too,
  with a CI self-test.
- **Still open on #516:** flip the recorded 180 ceiling from printed to
  enforced. That waits on [#514](https://github.com/waigore/footballsim/issues/514):
  127 canvas points still live outside the allowlist (`MenuScreen`,
  `WikiBodyPaint`, `LeaguePanel`, … are still paint sheets and `ui/` holds only
  `themes`), so enforcing on 180 today would fail every PR. No ratchet, no
  warning mode — the number is already in the file and the Design Record.

## Notes

- Design: [DR-20261128-37](dr-20261128-37) — the canvas metric and budget are
  stated there (0 outside the allowlist; ≤ 180 total) and match the file.
- The ceiling flip stays on #516 until #514's Controls sweep removes the last
  painted chrome outside the allowlist.
