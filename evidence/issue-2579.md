# Evidence — issue #2579

- Issue: https://github.com/waigore/footballsim/issues/2579
- PR: https://github.com/waigore/footballsim/pull/2597 (merged 2026-12-25)
- Platform(s) exercised: headless Godot 4.7 test runner; desktop and touch layouts; simulated 24-unit bottom safe-area inset via `DisplayCaps.simulate_safe_margins()`

## Expected

The debug capture-mode banner sits bottom centre inside the reserved 56-unit bottom band above the safe-area inset, sizes to its content, uses a compact copy when the full text would clip, ignores pointer presses except the Cancel button, hides on pointer press and through drag/annotate/key, returns after a too-small rejection or Redraw, and never appears in the saved frame. Dominant platform(s): desktop and mobile.

## Proof

### Logs

#### Debug capture suite on main (`9e3d3d07`)

```text
$ gd-tools test tests/test_debug_capture.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    17 │     17 │      0 │       0 │    0.66s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 17 test(s) passed.
```

#### Band lint and docs check on main

```text
$ python3 tools/lint/lint_bottom_band.py
bottom-band: 26 surfaces, 11 exemptions clean

$ python3 tools/lint/lint_docs_words.py
docs/testing.md                       495  ok
All 41 docs ≤ 500 words.
```

#### Tests covering the acceptance

- `test_the_banner_sits_bottom_centre_in_the_band_and_clears_the_badge` — at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset, the banner rect is inside `bottom_band_rect` and `DisplayCaps.safe_rect`, horizontally centred within 1 unit, and clear of `DebugBadge`.
- `test_the_banner_text_fits_or_uses_the_compact_form` — the compact copy is chosen at 844×390 and narrower, the full copy elsewhere, and the text never clips.
- `test_f1_and_the_pill_open_capture_with_the_banner_visible` — capture opens in stage `select` with the banner visible from F1 and the pill.
- `test_the_banner_hides_on_press_and_returns_after_rejection_or_redraw` — hidden on `begin`, during drag, in `annotate` and in `key`; visible again after a too-small rejection and after `Redraw`.
- `test_a_press_on_the_banner_passes_through_except_cancel` — a press on the banner starts a selection; a press on Cancel emits `cancelled` and starts none.
- `test_the_frame_is_grabbed_before_the_overlay_is_mounted` — the frame is grabbed before the overlay exists, so `full.png` and `crop.png` contain no banner pixels.
- `test_escape_cancels_and_the_mouse_drags`, `test_the_pill_taps_and_drags`, `test_f1_and_the_pill_open_capture_with_the_banner_visible` — Esc, F1, pill and Back behave as before.
- `test_a_narrow_viewport_hides_the_badge_while_capture_is_open` — `DebugBadge` hides while capture is open where the two would overlap.

### Screenshots

Live UI captures for the container's screens (with the band and moved chrome) are on [evidence/issue-2577](evidence/issue-2577).

## Acceptance checklist

- [x] Placement: bottom centre inside the band and safe rect, centred, clear of `DebugBadge`.
- [x] Fits: no clipped text at 844×390; compact copy asserted per viewport.
- [x] Initial state: capture opens in `select` with the banner visible.
- [x] Hides on press: `begin` hides the banner before any motion.
- [x] Stays hidden through drag, `annotate` and `key`.
- [x] Returns after a too-small rejection and after Redraw.
- [x] Pass-through: banner ignores the mouse except Cancel.
- [x] Never captured: frame grabbed before the overlay is mounted.
- [x] Esc, F1 and Back behave as today.
- [x] `tests/test_debug_capture.gd` covers the above (17 tests).
- [x] `docs/debug-mode.md` Capture section mentions the banner position and hide-while-dragging (within ≤500 words).

## Notes

- Code and tests merged in PR #2597; PR checks passed (`static-lints`, `tests`, `e2e-smoke`, `ux-vlm`).
- Wiki follow-up: the container's band rule lives in [DR-20261225-15](dr-20261225-15), and the capture banner placement and visibility rules are recorded in [DR-20261221-03](dr-20261221-03).
- Related evidence: [evidence/issue-2577](evidence/issue-2577) (container), [evidence/issue-2581](evidence/issue-2581) (geometry/lint check).
