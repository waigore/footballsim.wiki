# Evidence — issue #2581

- Issue: https://github.com/waigore/footballsim/issues/2581
- PR: https://github.com/waigore/footballsim/pull/2597 (merged 2026-12-25)
- Platform(s) exercised: static Python lint + `static-lints` CI job; headless Godot 4.7 test runner; desktop and touch layouts; simulated 24-unit bottom safe-area inset via `DisplayCaps.simulate_safe_margins()`

## Expected

A deterministic CI check fails when any UI page puts fixed content in the reserved 56-unit bottom band or skips the shared band helper. It pairs a static registry lint (`tools/lint/lint_bottom_band.py`, registry `data/bottom_band_surfaces.json`) with a headless geometry test (`tests/test_bottom_band.gd`) covering every registered surface at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset, and the check runs in `static-lints` and within the tier-1 budget.

## Proof

### Logs

#### Band registry lint and self-test

```text
$ python3 tools/lint/lint_bottom_band.py --self-test
self-test: registered=clean unregistered=caught no-helper=caught local-const=caught hard-offset=caught exempt=clean reasonless=caught

$ python3 tools/lint/lint_bottom_band.py
bottom-band: 26 surfaces, 11 exemptions clean
```

#### Geometry and capture tests (current main)

```text
$ gd-tools test tests/test_bottom_band.gd tests/test_debug_capture.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    23 │     23 │      0 │       0 │   18.47s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 23 test(s) passed.

$ gd-tools test tests/test_bottom_band.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│     6 │      6 │      0 │       0 │   17.45s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 6 test(s) passed.
```

- `tests/test_bottom_band.gd` (6 tests): band helper geometry; every registered surface has a geometry factory; every one of the 26 registered surfaces stays out of the band at all four reference viewports with both touch and non-touch poses; deterministic rect collection across two identical runs; full-bleed scroll bodies land the last row 24 units above the band; a moved control fails with surface, viewport and element names.
- `tests/test_debug_capture.gd` (17 tests): banner placement, compact fallback, hide/return, pass-through, pre-mount frame grab, F1 and pill initial state, badge coexistence.

#### CI wiring (`static-lints`)

`.github/workflows/ci.yml` runs both steps in `static-lints`:

```yaml
- name: Prove the bottom-band rules catch their samples
  run: python tools/lint/lint_bottom_band.py --self-test

- name: Lint UI surfaces for the reserved bottom band
  run: python tools/lint/lint_bottom_band.py
```

PR #2597 checks: `static-lints` **pass** (1m45s); `tests shard 1/6` … `6/6` **pass** (longest 7m32s, within the ≤8 min budget); `ux-vlm` **pass** (3m5s). Added CI time noted in the PR: lint under 1 s, geometry suite about 2.3 s in CI.

#### Deliberate band-violation check

Temporarily moved `HudControlsPage.rect` 100 design units down into the band in PR #2597; `gd-tools test tests/test_bottom_band.gd` failed with (excerpt):

```text
match_hud_controls at (1280.0, 720.0) (touch=false): controls rect [P: (130.0, 674.0), S: (1020.0, 46.0)] intersects band [P: (0.0, 640.0), S: (1280.0, 56.0)]
match_hud_controls at (844.0, 390.0) (touch=true): controls rect [P: (24.0, 358.0), S: (796.0, 46.0)] intersects band [P: (0.0, 310.0), S: (844.0, 56.0)]
```

The temporary change was reverted and the suite passed again.

#### Docs

```text
$ python3 tools/lint/lint_docs_words.py
...
docs/testing.md                       495  ok
All 41 docs ≤ 500 words.
```

`docs/testing.md` lists the check: `Bottom band: tools/lint/lint_bottom_band.py (--self-test + run) in static-lints; geometry in tests/test_bottom_band.gd.`

### Acceptance checklist

- [x] `--self-test` catches an unregistered surface, a surface that skips the helper, a local band constant, a hard-coded bottom offset, and a reasonless exemption; a clean registered surface and a justified exemption pass.
- [x] Lint runs in CI `static-lints` and passes on main (local run clean; PR #2597 `static-lints` pass).
- [x] Geometry test covers every registered surface (26) at every reference viewport (1280×720, 1920×1080, 844×390, 1097×507) with a simulated 24-unit inset, touch and non-touch, and passes on main.
- [x] Deliberately moving one control into the band makes the geometry test fail naming the surface, viewport and element (shown in the PR #2597 description).
- [x] Running the test twice gives identical results (determinism test passes).
- [x] Runs within the tier-1 budget; added time is noted in the PR.
- [x] `docs/testing.md` lists the check (495 words ≤ 500).

## Notes

- New in-repo files from PR #2597: `data/bottom_band_surfaces.json` (26 surfaces, 11 justified exemptions), `tools/lint/lint_bottom_band.py`, `tests/test_bottom_band.gd`, `tests/support/bottom_band_fixtures.gd`.
- Wiki follow-up for the parent container's band rule and capture-banner placement is in [DR-20261225-15](https://github.com/waigore/footballsim/wiki/dr-20261225-15), [ux-visual-rubrics](https://github.com/waigore/footballsim/wiki/ux-visual-rubrics), [ux](https://github.com/waigore/footballsim/wiki/ux), [DR-20261221-03](https://github.com/waigore/footballsim/wiki/dr-20261221-03), the [Design Records](https://github.com/waigore/footballsim/wiki/design-records) index and [Design Changelog](https://github.com/waigore/footballsim/wiki/design-changelog).
- Related container evidence: [evidence/issue-2577](https://github.com/waigore/footballsim/wiki/evidence/issue-2577).
