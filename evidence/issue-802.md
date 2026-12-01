# Evidence — issue #802

- Issue: https://github.com/waigore/footballsim/issues/802
- PRs: https://github.com/waigore/footballsim/pull/820
- Platform(s) exercised: headless test harness (clip maths); before state from the Android 16 emulator run

## Expected
Pitch player markers — the circular number badge and the surname — must not show through the match control bar. At full time the `SKIP` door must read just `SKIP`, never `5 SKIP / STONES` (John Stones, Man City #5).

## Proof

### Before
![Full-time SKIP door reading 5 SKIP / STONES](images/ux-20261130-and-f3-a.png)

From [ux-playtest-20261130](ux-playtest-20261130), finding F5: the Man City #5 marker sat under the bar and bled through the dead button's translucent fill, so `STONES` read as the door's own caption.

### After
Full time, desktop 1600x900. Casemiro (#18) is parked squarely on the `SKIP` door; the door now reads just `SKIP` with no number badge or surname bleeding through its fill.

![Full-time SKIP door with the marker clipped](images/issue-802-match-hud.png)

HUD hidden, same match. The block clears with the chrome, so the marker draws on the pitch again.

![HUD hidden, marker draws on the pitch](images/issue-802-match-hud-hidden.png)

World labels are clipped per glyph against the visible control bar band. A marker is drawn only where its number badge and surname clear the bar; the block follows the HUD slide and clears when the chrome is hidden. The bar's size, the HUD overlay type size, and `RUB-P1-07` / DR-20261124-03 are unchanged.

```text
gd-tools test tests/test_hud_chrome.gd tests/test_hud_layout.gd tests/test_hud_toggle.gd
Total 64  Passed 64  Failed 0  Skipped 0  Duration 1.75s
```

Impacted suites (serial): 151 passed, 0 failed.

## Notes
- A marker whose number badge clears the bar still draws; only a glyph whose bounds intersect the bar is suppressed.
- Lint gates pass: `lint_no_comments`, `lint_arch --require-rules-tests`, `lint_ui --self-test`, `lint_ui`, and impact-map completeness.
