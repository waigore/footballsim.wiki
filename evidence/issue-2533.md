# Evidence — issue #2533

- Issue: https://github.com/waigore/footballsim/issues/2533
- PRs: opened from `fix/2533-save-return-banner` (link added when the PR is created)
- Platform(s) exercised: Linux headless tests at desktop 1600x900 and phone 411x914 / 913x411 / 400x820 design viewports; live captures at 1600x900

## Expected

Saving a custom club or competition from the header or Review footer writes the file atomically, closes the editor and returns to its list with the saved card refreshed and a non-modal green `✓ Saved "<Name>"` banner below the top bar (`×` dismiss at least 44 units tall; clears on dismiss or any navigation/action). On the final Review step the footer button becomes `SAVE CLUB` / `SAVE COMPETITION`, enabled when valid and dimmed/disabled with errors, with no duplicate save row in the form. Write failures keep the editor open with edits intact and show `Could not save: <reason>` in red at the top of the form, scrolled to top and mirrored in the preview status when visible; editing or switching step clears the stale error. Dirty `BACK`/`Esc` still asks `DISCARD CHANGES?` once; untouched drafts return immediately.

## Proof

### Screenshots

![custom-clubs](images/issue-2533-custom-clubs.png)

![custom-club-editor](images/issue-2533-custom-club-editor.png)

![custom-competitions](images/issue-2533-custom-competitions.png)

![custom-competition-editor](images/issue-2533-custom-competition-editor.png)

### Logs

```text
gd-tools test tests/test_ui_custom_club_wizard.gd
37 passed, 0 failed

gd-tools test tests/test_ui_custom_competition_wizard.gd tests/test_ui_custom_clubs.gd tests/test_ui_custom_competitions.gd
44 passed, 0 failed

gd-tools test tests/test_menu_nav.gd tests/test_ui_menu_screen.gd tests/test_ui_state.gd tests/test_match_input.gd
140 passed, 0 failed

python tools/lint/lint_arch.py -> arch-lint OK
python tools/lint/lint_no_comments.py -> 0
python tools/lint/lint_arch_doors.py -> self-test OK (door branch budget)
python tools/lint/lint_ui.py -> ui-lint OK (canvas points 180)
python tools/lint/lint_pr_size.py --base origin/main --estimate
12 files (max 64), 532 churn (max 2880), 12 suites (max 80) — under cap

xvfb-run ... godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=custom-club-editor,custom-competition-editor,custom-clubs,custom-competitions --audit-geometry
GEOMETRY_AUDIT OK screens=4 findings=0
```

New coverage in `test_ui_custom_club_wizard.gd` and `test_ui_custom_competition_wizard.gd`:

```text
test_save_returns_to_list_with_confirmation_banner_that_dismisses
test_header_save_returns_to_list_and_actions_clear_the_banner
test_save_write_failure_keeps_editor_and_shows_error_until_edit_or_step_change
test_review_footer_is_the_primary_save_and_disables_on_errors
```

## Notes

Design record [DR-20261225-18](dr-20261225-18), [Custom clubs](custom-clubs), [Custom Competitions](Custom-Competitions), Design Records and Design Changelog updated. Desktop and phone layouts were exercised in the wizard tests; the four live captures pass the geometry audit. No formal verification was required (UI save feedback and navigation only, no simulation rule or invariant).
