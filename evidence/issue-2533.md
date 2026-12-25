# Evidence — issue #2533

- Issue: https://github.com/waigore/footballsim/issues/2533
- PRs: https://github.com/waigore/footballsim/pull/2622 (merged 2026-12-25), https://github.com/waigore/footballsim/pull/2636 (open)
- Platform(s) exercised: desktop 1600x900, phone portrait 411x914 and landscape 913x411; live Xvfb captures below

## Expected

Saving a custom club or competition from the header or Review footer writes the file atomically, closes the editor and returns to its list with the saved card refreshed and a non-modal green `✓ Saved "<Name>"` banner below the top bar (`×` dismiss at least 44 units tall; clears on dismiss or any navigation/action). On the final Review step the footer button becomes `SAVE CLUB` / `SAVE COMPETITION`, enabled when valid and dimmed/disabled with errors, with no duplicate save row in the form. Write failures keep the editor open with edits intact and show `Could not save: <reason>` in red at the top of the form, scrolled to top and mirrored in the preview status when visible; editing or switching step clears the stale error. On Step 5 Squad with a player open, the Player Inspector shows the same pinned red notice and scrolls to the top on narrow screens. Dirty `BACK`/`Esc` still asks `DISCARD CHANGES?` once; untouched drafts return immediately.

## Proof

### Screenshots — desktop 1600x900

| Saved list banner | Review footer `SAVE CLUB` | Review write error |
|---|---|---|
| ![club saved](images/issue-2533-club-saved-desktop.png) | ![club review footer](images/issue-2533-club-review-footer-desktop.png) | ![club error](images/issue-2533-club-save-error-desktop.png) |
| ![competition saved](images/issue-2533-competition-saved-desktop.png) | ![competition review footer](images/issue-2533-competition-review-footer-desktop.png) | ![competition error](images/issue-2533-competition-save-error-desktop.png) |

### Screenshots — phone 411x914

| Saved list banner | Review footer | Write error |
|---|---|---|
| ![club saved phone](images/issue-2533-club-saved-phone.png) | ![club review footer phone](images/issue-2533-club-review-footer-phone.png) | ![club error phone](images/issue-2533-club-save-error-phone.png) |
| ![competition saved phone](images/issue-2533-competition-saved-phone.png) | ![competition review footer phone](images/issue-2533-competition-review-footer-phone.png) | ![competition error phone](images/issue-2533-competition-save-error-phone.png) |

Step 5 Squad with the Player Inspector open after a failed write (phone 411x914) shows the pinned red notice directly below the inspector toolbar:

![club squad inspector error phone](images/issue-2533-club-squad-error-phone.png)

### Logs

```text
gd-tools test tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd tests/test_ui_custom_clubs.gd tests/test_ui_custom_competitions.gd
99 passed, 0 failed

python tools/lint/lint_arch.py -> arch-lint OK
python tools/lint/lint_no_comments.py -> 0
python tools/lint/lint_arch_doors.py -> self-test OK (door branch budget)
python tools/lint/lint_arch_fn_size.py -> self-test OK (function-size ratchet)
python tools/lint/lint_ui.py -> ui-lint OK (canvas points 180)
python tools/lint/lint_pr_size.py --base origin/main --estimate
3 files (max 64), 65 churn (max 2880), 12 suites (max 80) — under cap
```

New coverage in `test_ui_custom_club_wizard.gd`:

```text
test_write_failure_shows_red_error_on_the_squad_player_inspector
```

## Notes

Design record [DR-20261225-18](dr-20261225-18), [Custom clubs](custom-clubs), [Custom Competitions](Custom-Competitions), Design Records and Design Changelog updated by PR #2622. Follow-up PR #2636 closes the Step 5 player-inspector gap and refreshes the captures to show the changed UI (saved banner, Review footer save button, red write-error notice on desktop and phone). No formal verification was required (UI save feedback and navigation only, no simulation rule or invariant).
