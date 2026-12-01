# Evidence — issue #516

- Issue: https://github.com/waigore/footballsim/issues/516
- PRs: #536 (merged, first pass), #582 (merged, new-file enforcement),
  [#869](https://github.com/waigore/footballsim/pull/869) (ceiling enforcement)
- Platform(s) exercised: CI tooling only (`tools/lint_ui.py`, `arch-lint` job)

## Expected (from the issue)

- The `arch-lint` job enforces RUB-P3-06 for every pull request:
  - a new painted script or manual hit-rect registry outside the HUD/pitch
    allowlist fails;
  - a palette or font fork in UI code fails;
  - a manual hit-rect / layout-item registry outside the allowlist fails;
  - a UI view that holds a live season without `state_changed`/`UiBus` fails.
- The fixed canvas/Controls budget (180) is recorded and **enforced**; changing
  it is a deliberate Design Record change, not a ratchet.
- Only the HUD, the pitch and the pre-match pitch are on the paint allowlist.
- Existing sim purity / size / reach-in gates still pass.

## Proof

#536 laid down `tools/lint_ui.py` and the fixed ceiling in
`tools/arch_ui_budget.txt`, with the four deterministic rules running on
modified files. #582 closed the added-file hole (a brand-new screen could carry
a palette fork, a font load or a fresh hit-rect registry untouched) and added
`--self-test` to `arch-lint`.

#869 flips the ceiling from printed to enforced. #514's Controls sweep has
finished, so the score is now 171 canvas points with **0 outside the allowlist**
— the HUD, the pitch and the pre-match pitch are the only paint left. The lint
now fails when painted chrome exists outside the allowlist anywhere in the UI
tree, when the total passes the recorded 180, and when the budget file is
missing. `--self-test` proves all three budget outcomes as well as the four
content rules.

### Logs

```text
$ python tools/lint_ui.py --self-test
self-test: 5 bad samples caught, 3 good samples allowed, 6 budget samples checked

$ python tools/lint_ui.py
canvas points: 171 (outside allowlist: 0; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

# probe before #582: new untracked scripts/ui/*.gd with a palette fork + hit-rect
# registry
ui-lint OK ...              (exit 0 — the fork slipped through)

# probe after #582 (same file)
scripts/ui/probe_real_widget.gd:4: RUB-P3-06 palette fork — colours live in the
Theme (ui/themes/footballsim.tres); read them through UiTheme
                            (exit 1 — caught)

# probe after #869, ceiling temporarily lowered to 170
UI architecture lint failures:
  RUB-P3-06 canvas points 171 exceed the fixed ceiling 170
  (tools/arch_ui_budget.txt); raising it is a Design Record change   (exit 1)

# probe after #869, one painted _draw file added under scripts/ui/
UI architecture lint failures:
  RUB-P3-06 painted chrome outside the HUD/pitch allowlist — 2 canvas points
  must become a Control tree (allowlist: tools/arch_ui_budget.txt)    (exit 1)

# both probes removed
canvas points: 171 (outside allowlist: 0; fixed ceiling 180)          (exit 0)
```

Also proved after #582: a new `_draw` file still fails, a new font load fails, a
new `var buttons: Array` fails, and a rename of an allowlisted file into
non-allowlisted space fails.

## Status

- **Merged:** #536 — lint, fixed 180 ceiling recorded, metric documented, HUD +
  pitch allowlist. Existing sim purity / size / reach-in gates unchanged.
- **Merged:** #582 — the deterministic rules apply to added files too, with a CI
  self-test.
- **This run:** #869 — the ceiling fails closed at 180, painted chrome outside
  the allowlist fails repo-wide, and the budget rules are in the self-test.
  Nothing is left open on #516.

## Notes

- Design: [DR-20261128-37](dr-20261128-37) — the canvas metric and budget are
  stated there (0 outside the allowlist; ≤ 180 total) and match the file; the
  record now says both are enforced.
- The number stays fixed: raising it needs a new Design Record, never a silent
  ratchet.
