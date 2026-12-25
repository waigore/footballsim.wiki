# Evidence — issue #2525

- Issue: https://github.com/waigore/footballsim/issues/2525
- PRs: https://github.com/waigore/footballsim/pull/2545
- Platform(s) exercised: headless Godot desktop capture (1600×900) and wizard layout tests on desktop, phone portrait (`411×914`) and phone landscape (`913×411`)

## Expected

The custom club and custom competition editor form sheet sits 12 design units clear of the step rail, preview strip/pane and footer doors on wide and narrow screens, stays inside the outer margins, aligns with the preview pane on desktop, and keeps its form inset inside the sheet. The UX VLM spacing rubric names the panel band-clearance floor, and deterministic CI geometry checks catch a flush sheet.

## Proof

### Screenshots

Before (pre-fix `main @ 6c8baa36`): the dark form sheet touches the step rail and footer doors, and its top and bottom do not align with the preview pane.

![custom club editor before](images/issue-2525-before-custom-club-editor.png)

After: 12-unit backdrop clearance above and below, sheet aligned with the preview pane, form inset inside the sheet.

![custom club editor after](images/issue-2525-after-custom-club-editor.png)

Before (custom competition editor):

![custom competition editor before](images/issue-2525-before-custom-competition-editor.png)

After (custom competition editor):

![custom competition editor after](images/issue-2525-after-custom-competition-editor.png)

### Deterministic geometry audit

New `UiRobotAudit.check_wizard_band_clearance` run against the pre-fix layout fails at 1x and 2x retina for both editors:

```text
GEOMETRY_AUDIT FAIL count=16 screens=2
  [1x] custom-club-editor (band_clearance) sheet_rail: form sheet sits 0.0 below the step rail, floor 8.0
  [1x] custom-club-editor (band_clearance) sheet_footer: form sheet ends 0.0 above the footer doors, floor 8.0
  [1x] custom-club-editor (band_clearance) pane_top: form sheet top 108.0 does not align with preview pane top 120.0
  [1x] custom-club-editor (band_clearance) pane_bottom: form sheet bottom 664.0 does not align with preview pane bottom 652.0
  [2x_retina] custom-club-editor (band_clearance) sheet_rail: form sheet sits 0.0 below the step rail, floor 8.0
  [1x] custom-competition-editor (band_clearance) sheet_rail: form sheet sits 0.0 below the step rail, floor 8.0
```

After the fix:

```text
GEOMETRY_AUDIT OK screens=2 findings=0
```

### Tests

- `gd-tools test tests/test_ui_custom_club_wizard.gd` — 12 passed, including wide (1600×900, 960×900) and narrow (phones and 800×900) spacing/alignment/inset checks and a negative audit check for a flush sheet.
- `gd-tools test tests/test_ui_custom_competition_wizard.gd` — 14 passed, including wide and narrow band-clearance checks on every step.
- `python3 tools/ux_vlm/test_catalogue.py` — OK; the new panel band-clearance wording is pinned.
- `CHEAPER_INFERENCE_MODEL=gpt-4o-mini python3 tools/ux_vlm/check_screens.py --mode items ...` — both editors pass the updated spacing rubric after the fix.

## Notes

- Wiki pages updated: [UX — Visual rubrics](ux-visual-rubrics), [UX](ux), [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), Design Records (`DR-20261225-02`) and Design Changelog.
- The tightened spacing rubric asks the vision grader to fail flush panel/sheet borders; the local vision model still returned a pass on the pre-fix 1600×900 capture, so the closed regression gate is the deterministic geometry audit above plus the pinned rubric wording.
- Formal verification: N/A (pure UI layout and rubric wording).
