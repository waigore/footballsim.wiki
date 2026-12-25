# Evidence — issue #2531

- Issue: https://github.com/waigore/footballsim/issues/2531
- PR: https://github.com/waigore/footballsim/pull/2598
- Platform(s) exercised: headless Godot desktop capture (1600×900) and wizard suites on desktop, phone portrait (`411×914`) and phone landscape (`913×411`)

## Expected

Step 7 Manager Date of birth becomes a 44-unit trigger row (`12 Apr 1975 · Age 51`, empty `Not set`, invalid raw text with danger border) that opens an inline Gregorian calendar picker beneath it in the scrollable form: year `1900`–`2008` with `−10`/`‹`/`›`/`+10` and direct 4-digit typing/clamping, month cycling within the year, a Sunday-first real-day grid with leap/century day clamping, live `YYYY-MM-DD` writes that keep the picker open, keyboard day stepping and Esc/Enter/DONE/outside-control closing, with pure integer weekday math.

## Proof

### UX live captures (PR #2598 CI)

![custom club editor live capture](images/issue-2531-custom-club-editor.png)

![custom competition editor live capture](images/issue-2531-custom-competition-editor.png)

### Tests

```text
gd-tools test tests/test_gregorian_date.gd tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd
python3 tools/lint/lint_arch.py --base-ref origin/main
python3 tools/ux_vlm/test_catalogue.py
```

- `tests/test_gregorian_date.gd`: leap/weekday checks (including pre-1970), month lengths, date parse rejection, day stepping and picker clamping.
- `tests/test_ui_custom_club_wizard.gd`: trigger readouts, invalid/empty/out-of-bounds seeding without mutation, day/month/year adjustment and clamping, year bounds/direct typing, keyboard Left/Right/Esc/Enter/Up/Down, picker closing rules, YYYY-MM-DD save, and desktop/phone layout with 44-unit controls and scrolling.
- `tests/test_ui_custom_competition_wizard.gd` stays green with the shared form and flow.

## Notes

- Design Record `DR-20261225-10`; wiki `Custom clubs` updated. Formal verification: N/A (UI input control; schema and constraints unchanged).
