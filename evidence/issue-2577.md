# Evidence — issue #2577

- Issue: https://github.com/waigore/footballsim/issues/2577
- PR: https://github.com/waigore/footballsim/pull/2597
- Platform(s) exercised: headless Godot 4.7.2 test runner; desktop and touch layouts; simulated 24-unit bottom safe-area inset via `DisplayCaps.simulate_safe_margins()`

## Expected

Every screen reserves a full-width 56-design-unit bottom band above the device bottom safe-area inset in all builds. Fixed bottom content on the match HUD, league table/podium/drawer, main menu, wiki, custom club and competition editors/lists, pre-match, settings and transient popups stays above `usable_bottom` at 1280×720, 1920×1080, 844×390 and 1097×507 with a simulated 24-unit bottom inset. Full-bleed scroll bodies can scroll their last row above the band. The debug capture banner sits bottom-centre inside the band, ignores the mouse except Cancel, hides while dragging and returns after rejection or Redraw. A registry lint and deterministic geometry test fail closed.

#### Live UX captures (CI captures for PR #2597)

| screen | file |
|--------|------|
| [main-menu](images/ux-pr2597-main-menu.png) | `fb3827463653…` |
| [settings](images/ux-pr2597-settings.png) | `69d4a7bf503f…` |
| [custom-clubs](images/ux-pr2597-custom-clubs.png) | `29ba60363444…` |
| [custom-competitions](images/ux-pr2597-custom-competitions.png) | `2343cbdab386…` |
| [custom-club-editor](images/ux-pr2597-custom-club-editor.png) | `ddbb5b5d19ba…` |
| [custom-competition-editor](images/ux-pr2597-custom-competition-editor.png) | `961769ce8c0e…` |
| [fixture-picker](images/ux-pr2597-fixture-picker.png) | `2bcbf7e61127…` |
| [pre-match](images/ux-pr2597-pre-match.png) | `0a49550f3290…` |
| [match-hud](images/ux-pr2597-match-hud.png) | `8f1122f82c72…` |
| [match-hud-hidden](images/ux-pr2597-match-hud-hidden.png) | `326b1507eee6…` |
| [league-hub](images/ux-pr2597-league-hub.png) | `7961430cc302…` |
| [new-league](images/ux-pr2597-new-league.png) | `5b96729cd327…` |
| [league-placement](images/ux-pr2597-league-placement.png) | `578782427d88…` |
| [league-setup](images/ux-pr2597-league-setup.png) | `f03fd23241e1…` |
| [load-league](images/ux-pr2597-load-league.png) | `13993a2320e3…` |
| [match-report](images/ux-pr2597-match-report.png) | `449f441b41a0…` |
| [league-podium](images/ux-pr2597-league-podium.png) | `a8cae12aca5c…` |
| [league-system](images/ux-pr2597-league-system.png) | `5a771bfdf09b…` |
| [league-stats](images/ux-pr2597-league-stats.png) | `199ca19312a0…` |
| [league-interest](images/ux-pr2597-league-interest.png) | `44ffd2da713a…` |
| [league-interest-news](images/ux-pr2597-league-interest-news.png) | `cbdcee2c456d…` |
| [league-player-interest](images/ux-pr2597-league-player-interest.png) | `bd94d97834a4…` |
| [league-europe](images/ux-pr2597-league-europe.png) | `634b2c95ffeb…` |
| [league-conmebol](images/ux-pr2597-league-conmebol.png) | `0b908b44edad…` |
| [league-afc](images/ux-pr2597-league-afc.png) | `74c19d40b681…` |
| [league-afc-stage](images/ux-pr2597-league-afc-stage.png) | `7b847b69cf1b…` |
| [league-cups](images/ux-pr2597-league-cups.png) | `56e37c22b056…` |
| [league-transfers](images/ux-pr2597-league-transfers.png) | `3cd81f96010c…` |
| [league-jobs](images/ux-pr2597-league-jobs.png) | `4c3e70248530…` |
| [league-jobs-pick](images/ux-pr2597-league-jobs-pick.png) | `d592a1cf9432…` |
| [league-pulse](images/ux-pr2597-league-pulse.png) | `3c8f9f670a03…` |
| [league-news](images/ux-pr2597-league-news.png) | `1b05b9cadf13…` |
| [league-rules](images/ux-pr2597-league-rules.png) | `574466fe9e06…` |
| [league-table](images/ux-pr2597-league-table.png) | `b5ebbaa5d574…` |
| [league-calendar](images/ux-pr2597-league-calendar.png) | `0ea373a62294…` |
| [encyclopedia](images/ux-pr2597-encyclopedia.png) | `dd0b14aea29a…` |
| [quit-confirm](images/ux-pr2597-quit-confirm.png) | `c4d16fb242a2…` |

## Proof

### Screenshots

Live desktop UX captures at 1600×900 from the `ux-vlm-shots` artifact of CI run 51756346168 (branch `fix/2577-reserved-bottom-band`, commit `d346f118`):

| Screen | Capture |
|--------|---------|
| `custom-club-editor` | ![custom-club-editor](images/ux-2577-custom-club-editor.png) |
| `custom-clubs` | ![custom-clubs](images/ux-2577-custom-clubs.png) |
| `custom-competition-editor` | ![custom-competition-editor](images/ux-2577-custom-competition-editor.png) |
| `custom-competitions` | ![custom-competitions](images/ux-2577-custom-competitions.png) |
| `encyclopedia` | ![encyclopedia](images/ux-2577-encyclopedia.png) |
| `fixture-picker` | ![fixture-picker](images/ux-2577-fixture-picker.png) |
| `league-afc` | ![league-afc](images/ux-2577-league-afc.png) |
| `league-afc-stage` | ![league-afc-stage](images/ux-2577-league-afc-stage.png) |
| `league-calendar` | ![league-calendar](images/ux-2577-league-calendar.png) |
| `league-conmebol` | ![league-conmebol](images/ux-2577-league-conmebol.png) |
| `league-cups` | ![league-cups](images/ux-2577-league-cups.png) |
| `league-europe` | ![league-europe](images/ux-2577-league-europe.png) |
| `league-hub` | ![league-hub](images/ux-2577-league-hub.png) |
| `league-interest` | ![league-interest](images/ux-2577-league-interest.png) |
| `league-interest-news` | ![league-interest-news](images/ux-2577-league-interest-news.png) |
| `league-jobs` | ![league-jobs](images/ux-2577-league-jobs.png) |
| `league-jobs-pick` | ![league-jobs-pick](images/ux-2577-league-jobs-pick.png) |
| `league-news` | ![league-news](images/ux-2577-league-news.png) |
| `league-placement` | ![league-placement](images/ux-2577-league-placement.png) |
| `league-player-interest` | ![league-player-interest](images/ux-2577-league-player-interest.png) |
| `league-podium` | ![league-podium](images/ux-2577-league-podium.png) |
| `league-pulse` | ![league-pulse](images/ux-2577-league-pulse.png) |
| `league-rules` | ![league-rules](images/ux-2577-league-rules.png) |
| `league-setup` | ![league-setup](images/ux-2577-league-setup.png) |
| `league-stats` | ![league-stats](images/ux-2577-league-stats.png) |
| `league-system` | ![league-system](images/ux-2577-league-system.png) |
| `league-table` | ![league-table](images/ux-2577-league-table.png) |
| `league-transfers` | ![league-transfers](images/ux-2577-league-transfers.png) |
| `load-league` | ![load-league](images/ux-2577-load-league.png) |
| `main-menu` | ![main-menu](images/ux-2577-main-menu.png) |
| `match-hud` | ![match-hud](images/ux-2577-match-hud.png) |
| `match-hud-hidden` | ![match-hud-hidden](images/ux-2577-match-hud-hidden.png) |
| `match-report` | ![match-report](images/ux-2577-match-report.png) |
| `new-league` | ![new-league](images/ux-2577-new-league.png) |
| `pre-match` | ![pre-match](images/ux-2577-pre-match.png) |
| `quit-confirm` | ![quit-confirm](images/ux-2577-quit-confirm.png) |
| `settings` | ![settings](images/ux-2577-settings.png) |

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
