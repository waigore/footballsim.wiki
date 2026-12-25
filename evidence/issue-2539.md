# Evidence — issue #2539

- Issue: https://github.com/waigore/footballsim/issues/2539
- PR: https://github.com/waigore/footballsim/pull/2583
- Platform(s) exercised: desktop macOS capture (1600×900) and headless Godot UI suites on desktop, phone portrait (`411×914`) and phone landscape (`913×411`)

## Expected

Two-finger trackpad pan gestures scroll overflowing custom club and custom competition wizard forms and shelf lists; overflowing form views show a visible scrollbar; adding a player scrolls the new player into view; and wizard forms scroll with wheel, pan, drag and keys with the standard scroll feel.

## Proof

### Tests and deterministic checks

```text
gd-tools test tests/test_ui_custom_clubs.gd tests/test_ui_custom_competitions.gd tests/test_ui_custom_club_wizard.gd
python3 tools/lint/lint_arch.py --base-ref origin/main
python3 tools/lint/lint_pr_size.py --base origin/main --estimate
```

- `MenuHostInput.handle()` now forwards `InputEventPanGesture` to `AppShell.handle_input` (the live menu-host path, not just direct `AppShell` tests).
- `CustomClubsFlow.handle()` (inherited by `CustomCompetitionsFlow`) scrolls the shelf list by `pan.delta.y * SheetPointer.PAN_STEP`.
- The custom club wizard already handled pan gestures, wheel, drag and keys, paints the `CustomClubForm` scrollbar thumb in proportion to content height, and reveals the new player (`reveal_door`) after `act:add`; `CustomClubWizardFlow` and `CustomCompetitionWizardFlow` share it.
- New test `test_trackpad_pan_scrolls_the_shelf_through_the_menu_host_input` drives `MenuHostInput` with a pan gesture and checks the shelf scrolls by 120 units per gesture; wizard scroll, thumb and pan checks remain green.

### UX live captures (PR #2583 CI)

![custom clubs live capture](images/ux-pr2583-custom-clubs.png)

![custom competitions live capture](images/ux-pr2583-custom-competitions.png)

![main menu live capture](images/ux-pr2583-main-menu.png)

## Notes

- Formal verification: N/A (pure UI input handling and scroll affordance, no simulation rule or invariant).
- No wiki rules page change was required; the issue's wiki alignment was silent.
