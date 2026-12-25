# Evidence — issue #2531

- Issue: https://github.com/waigore/footballsim/issues/2531
- PR: https://github.com/waigore/footballsim/pull/2606
- Platform(s) exercised: desktop 1600×900 and phone layouts 411×914 / 913×411 (headless Godot date and UI wizard suites)

## Expected

The manager Date of birth row on Step 7 shows a readable date and age, opens an inline Gregorian calendar picker with year, month and day controls, clamps impossible or out-of-range dates, supports direct year typing, keyboard day stepping and scrolling, closes on `DONE`, `Esc`/`Enter`, another control or leaving the step, and saves `manager.date_of_birth` as ISO `YYYY-MM-DD` without mutating the draft on open.

## Proof

### Screenshots

CI live captures for the affected catalogue screens:

![custom club editor](images/ux-pr2606-custom-club-editor.png)

![custom competition editor](images/ux-pr2606-custom-competition-editor.png)

### Tests and logs

```text
gd-tools test tests/test_gregorian_date.gd tests/test_ui_custom_club_wizard.gd   # 28 passed
gd-tools test tests/test_ui_custom_competition_wizard.gd                         # 15 passed
python3 tools/lint/lint_arch.py --require-rules-tests                            # OK
python3 tools/ci/select_impacted_tests.py --base origin/main --check-complete    # complete
python3 tools/ux_vlm/test_catalogue.py                                          # OK
```

- `GregorianDate` uses pure integer arithmetic for leap years, month lengths and weekdays (including 1900 non-leap and 2000 leap).
- Collapsed trigger reads `12 Apr 1975  ·  Age 51`, `Not set`, or trimmed invalid text; opening never writes; every committed year/month/day step writes ISO and stays open.
- Year box accepts four digits, clamps to `1900..2008` and reverts on incomplete input or `Esc`; keyboard `Left`/`Right` step days within bounds while `Up`/`Down` scroll the form.
- Desktop and phone layouts keep every date door at least 44 units tall and inside the outer margins; `screens.yaml` registers `custom_club_date_picker.gd` for both editor screens.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), Design Records (`DR-20261225-10`) and Design Changelog.
- Formal verification: N/A (pure date helper and UI control).
