# Evidence — issue #2577

- Issue: https://github.com/waigore/footballsim/issues/2577
- PR: https://github.com/waigore/footballsim/pull/2597
- Platform(s) exercised: headless Godot 4.7.2 test runner; desktop and touch layouts; simulated 24-unit bottom safe-area inset via `DisplayCaps.simulate_safe_margins()`

## Expected

Every screen reserves a full-width 56-design-unit bottom band above the device bottom safe-area inset in all builds. Fixed bottom content on the match HUD, league table/podium/drawer, main menu, wiki, custom club and competition editors/lists, pre-match, settings and transient popups stays above `usable_bottom` at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset. Full-bleed scroll bodies can scroll their last row above the band. The debug capture banner sits bottom-centre inside the band, ignores the mouse except Cancel, hides while dragging and returns after rejection or Redraw. A registry lint and deterministic geometry test fail closed.

## Proof

### Logs

#### Band registry lint and self-test

```text
$ python3 tools/lint/lint_bottom_band.py --self-test
self-test: registered=clean unregistered=caught no-helper=caught local-const=caught hard-offset=caught exempt=clean reasonless=caught

$ python3 tools/lint/lint_bottom_band.py
bottom-band: 26 surfaces, 11 exemptions clean
```

#### Geometry and capture tests

```text
$ gd-tools test tests/test_bottom_band.gd tests/test_debug_capture.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    23 │     23 │      0 │       0 │    3.05s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 23 test(s) passed.
```

- `tests/test_bottom_band.gd` (6 tests, ~2.3 s): band helper geometry, every registered surface has a factory, every registered surface stays out of the band at all four reference viewports with both touch and non-touch poses, scrolling bodies land 24 units above the band, determinism across two runs, and a moved control fails with surface + viewport + element + rect.
- `tests/test_debug_capture.gd` (17 tests): banner placement at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset; inside band and safe rect; centred; clear of `DebugBadge`; compact copy at 844 and narrower; fits without clipping; hides on press/drag/annotate/key; returns after too-small rejection and Redraw; pass-through container with only Cancel taking presses; frame grabbed before overlay mount; F1 and pill open in `select` with the banner visible; narrow-viewport badge hides during capture and returns after close.
- All 71 impacted suites were run locally in three batches: **515 + 761 + 510** tests passed after updating existing suites for the moved band.

#### Deliberate band-violation check (#2581)

Temporarily moved `HudControlsPage.rect` 100 design units down into the band, then ran `gd-tools test tests/test_bottom_band.gd`:

```text
match_hud_controls at (1280.0, 720.0) (touch=false): controls rect [P: (130.0, 674.0), S: (1020.0, 46.0)] intersects band [P: (0.0, 640.0), S: (1280.0, 56.0)]
match_hud_controls at (1280.0, 720.0) (touch=true): controls rect [P: (73.0, 688.0), S: (1134.0, 46.0)] intersects band [P: (0.0, 640.0), S: (1280.0, 56.0)]
match_hud_controls at (1920.0, 1080.0) (touch=false): controls rect [P: (450.0, 1034.0), S: (1020.0, 46.0)] intersects band [P: (0.0, 1000.0), S: (1920.0, 56.0)]
match_hud_controls at (1920.0, 1080.0) (touch=true): controls rect [P: (393.0, 1048.0), S: (1134.0, 46.0)] intersects band [P: (0.0, 1000.0), S: (1920.0, 56.0)]
match_hud_controls at (844.0, 390.0) (touch=false): controls rect [P: (24.0, 358.0), S: (796.0, 46.0)] intersects band [P: (0.0, 310.0), S: (844.0, 56.0)]
match_hud_controls at (844.0, 390.0) (touch=true): controls rect [P: (24.0, 358.0), S: (796.0, 46.0)] intersects band [P: (0.0, 310.0), S: (844.0, 56.0)]
match_hud_controls at (1097.0, 507.0) (touch=false): controls rect [P: (24.0, 475.0), S: (1049.0, 46.0)] intersects band [P: (0.0, 427.0), S: (1097.0, 56.0)]
match_hud_controls at (1097.0, 507.0) (touch=true): controls rect [P: (24.0, 475.0), S: (1049.0, 46.0)] intersects band [P: (0.0, 427.0), S: (1097.0, 56.0)]
```

The temporary change was reverted and `gd-tools test tests/test_bottom_band.gd` passed again.

### Acceptance checklist

- [x] Shared constant and helpers: `ChromeRhythm.BOTTOM_BAND_H = 56.0`, `bottom_band_rect(vp, safe_bottom = 0.0)`, `usable_bottom(vp, safe_bottom = 0.0)`, active in all builds.
- [x] Every bottom-anchored surface from the issue moves above `usable_bottom`; registry lint covers 26 surfaces and 11 justified exemptions.
- [x] Full-bleed scrolling bodies reserve the band plus the 24-unit `SCROLL_END_PAD`; fixed-bar bodies stop above the bar; scrollbar tracks and `MORE BELOW` cues stop above the band.
- [x] Capture banner (#2579): bottom centre in band, compact fallback, hide on press/drag/annotate/key, return after rejection/Redraw, pass-through except Cancel, badge coexistence, pre-mount frame grab, docs updated.
- [x] Deterministic CI check (#2581): registry lint with self-test in `static-lints`, geometry test across four reference viewports with simulated 24-unit inset, deterministic across runs, failure names surface/viewport/element/rect, docs index updated.
- [x] Wiki follow-ups updated: DR-20261225-15, DR-20261221-03 capture notes, UX visual rubrics, UX page, Design Records index and Design Changelog.
- [ ] Shots / UX VLM baselines refreshed where layouts moved (requires live render/CI capture; layout code and headless geometry are done).
- [ ] PR merged (waiting for review/checks; container issue stays `todo` until then).

## Notes

- New wiki pages: `dr-20261225-15`. Updated wiki pages: `ux-visual-rubrics`, `ux`, `dr-20261221-03`, `design-records`, `design-changelog`, `Evidence`.
- New in-repo checks: `data/bottom_band_surfaces.json`, `tools/lint/lint_bottom_band.py`, `tests/test_bottom_band.gd`, `tests/support/bottom_band_fixtures.gd`.
- CI impact selection: `python3 tools/ci/select_impacted_tests.py --check-complete` prints `graph impact complete (1091 .gd files, 4 hubs)`.
