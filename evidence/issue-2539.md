# Evidence — issue #2539

- Issue: https://github.com/waigore/footballsim/issues/2539
- PRs: https://github.com/waigore/footballsim/pull/2583 (merged), https://github.com/waigore/footballsim/pull/2625 (merged; scrollbar and add-player reveal tests), https://github.com/waigore/footballsim/pull/2628 (merged; live-play pan path through `MatchInput`)
- Platform(s) exercised: desktop 1600×900 and phone portrait 411×914, plus headless Godot UI suites on desktop, phone portrait (`411×914`) and phone landscape (`913×411`)

## Expected

Two-finger trackpad pan gestures scroll overflowing custom club and custom competition wizard forms and shelf lists; overflowing form views show a visible scrollbar sized and positioned proportionally, hidden when content fits; clicking **+ ADD PLAYER** reveals the new player row and opens its editor at the top, including on phone; and wizard forms scroll with wheel, pan, drag and keys with the standard scroll feel.

## Proof

### Screenshots

Desktop 1600×900 — overflowing Squad roster with the compact toolbar (`+ ADD PLAYER`), roster table and visible scrollbar thumb:

![Squad overflow and scrollbar on desktop](images/issue-2539-squad-overflow-desktop.png)

Desktop 1600×900 — after clicking `+ ADD PLAYER`, row `#25 New Player` is revealed in the roster and the Player Inspector opens with its Name, Shirt, Role, Age, Nation, Height and Target OVR fields visible:

![Added player revealed in the desktop roster and Player Inspector](images/issue-2539-add-player-desktop.png)

Phone 411×914 — overflowing Squad roster with `+ ADD PLAYER`, filter/sort controls, scrollable rows and scrollbar:

![Squad overflow and scrollbar on phone portrait](images/issue-2539-squad-overflow-phone.png)

Phone 411×914 — after tapping `+ ADD PLAYER`, the new-player inspector sub-view opens at the top with `‹ BACK TO SQUAD`, `#25 New Player` and the Name field visible:

![Added player inspector revealed at the top on phone portrait](images/issue-2539-add-player-phone.png)

### Tests and logs

```text
$ gd-tools test tests/test_ui_custom_club_wizard.gd
Total 48 | Passed 48 | Failed 0 | Skipped 0

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
```

- `CustomClubFormParts.update_thumb` hides the thumb when `max_scroll() <= 0`; new coverage verifies a fitting form has no thumb, and on the overflowing Squad roster verifies proportional thumb height and the thumb position tracking `scroll / max_scroll()`.
- `test_squad_add_clears_hiding_filter_reveals_player_and_hides_at_cap` now checks the newly added player's first editor field is inside the inspector scroll clip; the new phone test checks adding a player opens the new-player inspector at the top with its Name field visible and `act:close` returns to the roster.
- `MatchInput.handle` passes `event.position` for `InputEventPanGesture` to the menu host; the new `test_trackpad_pan_over_the_wizard_through_match_input_scrolls_the_form` drives the full `MatchInput` -> menu host -> wizard flow and verifies the Squad form scrolls.
- `MenuHostInput.handle()` forwards `InputEventPanGesture` to `AppShell`, `CustomClubsFlow` scrolls shelf lists on pan (120 units per gesture), and the wizard form routes pan/wheel/drag/keys to the active roster or inspector form.
- `MatchInput.handle()` passes the pointer position for `InputEventPanGesture` through `MenuHostInput` to the wizard so two-finger trackpad panning works during live play instead of resolving no form under `Vector2.ZERO`; `test_trackpad_pan_over_the_wizard_through_match_input_scrolls_the_form` covers the full `MatchInput` → menu host → wizard path and asserts the Squad roster scrolls.

## Notes

- Formal verification: N/A (pure UI input handling, scroll affordance and player reveal; no simulation rule or invariant).
- Wiki rules page change was not required; the issue's wiki alignment was silent.
- Evidence index: [Evidence](Evidence).
