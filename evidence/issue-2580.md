# Evidence — issue #2580

- Issue: https://github.com/waigore/footballsim/issues/2580
- PR: https://github.com/waigore/footballsim/pull/2597 (merged 2026-12-25)
- Platform(s) exercised: headless Godot 4.7 test runner; desktop and touch layouts; simulated 24-unit bottom safe-area inset via `DisplayCaps.simulate_safe_margins()`; Python static lint

## Expected

One shared constant and helpers define a full-width 56-design-unit reserved bottom band above the device bottom safe-area inset, active in all builds. Every UI page's fixed bottom content — match HUD controls, league table/podium/drawer bars, league panel footer, main menu doors and footer, wiki footer/date/scrollbar, custom club and competition editors/lists, pre-match strip, settings card, and transient popups — stays above `usable_bottom`. Backgrounds, scrims, the match pitch, and scrolling content may pass under the band, and every scrolling body can scroll its last row fully above it.

## Proof

### Logs

#### Band registry lint and self-test (main `a06ff457`)

```text
$ python3 tools/lint/lint_bottom_band.py --self-test
self-test: registered=clean unregistered=caught no-helper=caught local-const=caught hard-offset=caught exempt=clean reasonless=caught

$ python3 tools/lint/lint_bottom_band.py
bottom-band: 26 surfaces, 11 exemptions clean
```

#### Geometry and capture tests (main `a06ff457`)

```text
$ gd-tools test tests/test_bottom_band.gd tests/test_debug_capture.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    23 │     23 │      0 │       0 │   18.84s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 23 test(s) passed.
```

- `tests/test_bottom_band.gd` (6 tests) proves the shared helpers, and that all 26 registered surfaces stay out of `bottom_band_rect` at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset, both touch and non-touch. Full-bleed scroll bodies land their last row 24 units above the band. A deliberately moved control fails with the surface, viewport and element named (recorded on [evidence/issue-2581](evidence/issue-2581)).
- `tests/test_debug_capture.gd` (17 tests) covers the debug-only band occupants.

### Screenshots

Live UI captures for every surface whose chrome moved (36 screens, `ux-vlm` passed on PR #2597) are listed on [evidence/issue-2577](evidence/issue-2577).

## Acceptance checklist

- [x] One constant and one helper define the band; no page keeps its own bottom-band number (`ChromeRhythm.BOTTOM_BAND_H`, `bottom_band_rect`, `usable_bottom`; registry lint covers 26 surfaces and 11 justified exemptions).
- [x] At 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset, no fixed text, button, door or HUD control on any registered surface intersects the band rect.
- [x] Backgrounds, scrims, the match pitch, and scrolling content passing under the band are allowed by the registry and the geometry test.
- [x] Every scrolling page body can scroll its last row fully above the band.
- [x] Desktop and mobile both play normally; menus, league, wiki and match are all reachable with no lost controls (CI `tests`, `e2e-smoke` and `ux-vlm` passed on PR #2597).
- [x] Shots and UX VLM baselines refreshed where layouts moved: layouts are graded from live CI captures (`shots/ux_vlm/<id>.png`) with no frozen baselines to update, and the 36 refreshed captures passed `ux-vlm` on PR #2597.
- [x] Wiki follow-up: the reserved bottom band rule is recorded in [ux-visual-rubrics](ux-visual-rubrics) and [DR-20261225-15](dr-20261225-15).

## Notes

- Code and tests merged in PR #2597 (`27262ac5`); sibling sub-issues [#2579](https://github.com/waigore/footballsim/issues/2579) and [#2581](https://github.com/waigore/footballsim/issues/2581) are closed.
- Related evidence: [evidence/issue-2577](evidence/issue-2577) (container), [evidence/issue-2579](evidence/issue-2579), [evidence/issue-2581](evidence/issue-2581).
