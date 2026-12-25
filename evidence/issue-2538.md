# Evidence — issue #2538

- Issue: https://github.com/waigore/footballsim/issues/2538
- PRs: https://github.com/waigore/footballsim/pull/2554 (merged), https://github.com/waigore/footballsim/pull/2620 (merged; phone wrapped-note height fix)
- Platform(s) exercised: desktop 1600×900 and phone layouts 411×914 and 913×411 (headless Godot 4.7.2, UI wizard suite plus rendered captures). The Manager step is Step 7 after the Squad step move; it was Step 6 when the issue was written.

## Expected

The custom club editor's Manager step shows an always-visible plain-English explanation under every control, a 10-line lever guide with `✓` active and `·` dimmed marks, low/high labels under each slider track, active preset highlighting with a steady status note, no clipping or horizontal scroll on desktop and phone widths, and matching wiki rules.

## Proof

### Screenshots

Desktop 1600×900 — active preset highlighted, status note, preset and mentality explanations, levers and guide:

![Desktop Manager step top](images/issue-2538-manager-desk-top.png)

Desktop 1600×900 — lever guide tail, sliders with end labels, live Patience note and Trait copy:

![Desktop Manager step sliders](images/issue-2538-manager-desk-sliders.png)

Phone 411×914 (refreshed on current `main` after the #2620 note-height fix) — active preset highlight and preset status note:

![Phone 411×914 Manager step top](images/issue-2538-manager-phone-411-top.png)

Phone 411×914 (refreshed on current `main` after the #2620 note-height fix) — lever guide and slider end labels with wrapped notes spaced clear of the next row, no clipping:

![Phone 411×914 Manager step sliders](images/issue-2538-manager-phone-411-sliders.png)

Phone 913×411 (refreshed on current `main` after the #2620 note-height fix) — Manager step header and top controls:

![Phone 913×411 Manager step top](images/issue-2538-manager-phone-913-top.png)

Phone 913×411 (refreshed on current `main` after the #2620 note-height fix) — slider end labels and wrapped notes:

![Phone 913×411 Manager step sliders](images/issue-2538-manager-phone-913-sliders.png)

UX VLM live captures (CI artifact) for the `custom-club-editor` and `custom-competition-editor` catalogue screens:

![Custom club editor live capture](images/issue-2538-custom-club-editor-1600.png)

![Custom competition editor live capture](images/issue-2538-custom-competition-editor-1600.png)

### Logs

```text
gd-tools test tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd
51 passed, 0 failed (49.58s)

phone layout audit (refreshed captures, 411×914 and 913×411)
worst stacked-row gap 8.0 units, clipped wrapped notes 0
python3 tools/lint/lint_arch.py -> arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)
python3 tools/lint/lint_no_comments.py -> All 1367 in-scope .gd files are comment-free.
python3 tools/lint/lint_ui.py -> ui-lint OK
python3 tools/lint/lint_scroll_pad.py -> clean
python3 tools/ux_vlm/test_catalogue.py -> test_catalogue: OK
```

## Notes

- Phone note spacing was fixed in #2620 (`CustomClubFormParts.note_height` now measures with the default `UiTheme.body()` font) and the 411×914 / 913×411 Manager screenshots were refreshed on current `main`; `test_narrow_wrapped_notes_fit_the_default_body_font` plus the Manager layout test cover the rendered note heights and 8-unit row gap.
- Unit tests cover every lever and personality control copy entry, Patience figures and live wait parity with `MatchCadence.tactics_gap`, preset highlighting (unordered levers, 0.005 float tolerance, clearing edits, High Press kickoff note, Custom mix fallback), and wrapped-note / slider-end layout on 1600×900, 913×411 and 411×914.
- Wiki follow-ups landed: [Custom clubs](https://github.com/waigore/footballsim/wiki/custom-clubs), [Match AI](https://github.com/waigore/footballsim/wiki/match-ai), [DR-20261225-06](https://github.com/waigore/footballsim/wiki/dr-20261225-06).
- No simulation rule or save-format change; formal verification is N/A.
