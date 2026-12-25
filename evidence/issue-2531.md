# Evidence — issue #2531

- Issue: https://github.com/waigore/footballsim/issues/2531
- PRs: https://github.com/waigore/footballsim/pull/2606 (merged), https://github.com/waigore/footballsim/pull/2617 (fix review findings)
- Platform(s) exercised: desktop 1600×900, phone portrait 411×914 and phone landscape 913×411 (live capture scenario plus headless Gregorian date and UI wizard suites)

## Expected

The manager Date of birth row on Step 7 sits in the right-hand control column with its `Date of birth` label on desktop, stacks the label above a full-width control on phone portrait, and shows a readable date and age. It opens an inline Gregorian calendar picker with year, month and day controls, clamps impossible or out-of-range dates, supports direct year typing, keyboard day stepping and scrolling, closes on `DONE`, `Esc`/`Enter`, another control or leaving the step, and saves `manager.date_of_birth` as ISO `YYYY-MM-DD` without mutating the draft on open.

## Proof

### Screenshots

Desktop 1600×900 — Step 7 Manager with the Date of birth label and right-hand control column, collapsed and expanded (scrolled to show every day cell and DONE):

![Manager Date of birth collapsed on desktop](images/issue-2531-collapsed-desktop.png)

![Manager Date of birth expanded on desktop](images/issue-2531-expanded-desktop.png)

![Manager Date of birth expanded and scrolled to DONE on desktop](images/issue-2531-expanded-desktop-scrolled.png)

Phone 411×914 — the label stacks above the control, and the expanded inline calendar stays inside the form width with 44-unit day cells and scrolling:

![Manager Date of birth collapsed on phone portrait](images/issue-2531-collapsed-portrait.png)

![Manager Date of birth expanded on phone portrait](images/issue-2531-expanded-portrait-scrolled.png)

Phone landscape 913×411 — the label returns to the left column and the expanded picker scrolls inside the form:

![Manager Date of birth collapsed on phone landscape](images/issue-2531-collapsed-landscape.png)

![Manager Date of birth expanded and scrolled on phone landscape](images/issue-2531-expanded-landscape-scrolled.png)

### Tests and logs

```text
$ gd-tools test tests/test_gregorian_date.gd tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd
Total 53 | Passed 53 | Failed 0 | Skipped 0

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
```

- `CustomClubDatePicker` owns its sibling label and control-column layout: desktop uses the 34% label / 66% control split and keeps the expanded card in the control column; phone portrait stacks the label above the full-width control; phone landscape uses the side-by-side layout with form scrolling.
- The wizard test now exercises the 1600×900 desktop layout (label text, row height, 34%/66% column positions, card width, 44-unit day cells), plus label placement, bounds, 44-unit touch targets and open-picker scrolling on 913×411 and 411×914.
- `GregorianDate` keeps pure integer leap-year and weekday math; date writes remain ISO `YYYY-MM-DD`; opening the picker still never mutates the draft.
- `screens.yaml` registers `custom_club_date_picker.gd` for the custom club editor; DR-20261225-10 and the Design Changelog name the same module.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), Design Records (`DR-20261225-10`) and Design Changelog.
- Formal verification: N/A (pure date helper and UI control).
- Evidence index: [Evidence](Evidence).
