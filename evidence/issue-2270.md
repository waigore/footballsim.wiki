# Evidence — issue #2270

- Issue: https://github.com/waigore/footballsim/issues/2270 (container https://github.com/waigore/footballsim/issues/2267)
- PRs: https://github.com/waigore/footballsim/pull/2296 (merged — main menu door + list screen), https://github.com/waigore/footballsim/pull/2306 (merged — 9-step creator/editor wizard)
- Platform(s) exercised: desktop 1600×900, phone landscape 913×411, phone portrait 411×914 (macOS headless Godot 4.7 + CI ux-vlm captures)

## Expected

`CUSTOM CLUBS` door between `LOAD LEAGUE` and `SETTINGS`; a list screen with crest cards, `EDIT` / `DUPLICATE` / `DELETE`, a broken-file block and a delete confirm naming saves that use the club; a 9-step wizard (Identity → Review) with live crest/kit preview, complete defaults, inline validation, `SAVE CLUB`, a discard prompt, and ≥44 px doors on phones.

## Proof

### Tests (main @ d41892c9)

```text
tests/test_ui_custom_club_wizard.gd
test_edit_opens_the_club_and_the_rail_reaches_every_step
test_typing_edits_fields_and_errors_block_save
test_colours_stadium_and_academy_controls_write_the_draft
test_stature_preview_overrides_and_regenerate
test_style_and_manager_presets_sliders_and_levers
test_squad_step_generates_adds_edits_and_removes_players
test_review_saves_and_leaving_dirty_asks_to_discard
test_every_step_keeps_doors_tappable_on_phones
test_draft_helpers_guard_bad_paths_and_squad_bounds
test_kit_preview_shapes_and_trim
tests/test_ui_custom_clubs.gd
test_the_menu_carries_a_custom_clubs_door_between_load_and_settings
test_an_empty_list_invites_the_first_club_and_new_opens_a_valid_draft
test_a_card_shows_stature_ovr_and_squad_count
test_duplicate_adds_a_copy_and_delete_asks_first
test_delete_names_the_saves_that_use_the_club
test_the_delete_body_caps_named_saves
test_unreadable_files_show_beside_valid_clubs_and_can_be_deleted
test_every_door_is_tappable_and_inside_phone_screens
test_a_long_list_scrolls_by_wheel_drag_and_keys
test_the_crest_bands_follow_the_pattern
[OK] All 20 test(s) passed.
```

### UI robot (`tools/e2e/ui_playtest.gd`, main @ d41892c9)

The robot opens `custom-clubs` and `custom-club-editor` on every viewport.

```text
UI_ROBOT viewport=desktop seed=1400 visited=28 findings=38 wall=9.0s
UI_ROBOT viewport=phone_landscape seed=1401 visited=28 findings=170 wall=17.9s
UI_ROBOT viewport=phone_portrait seed=1402 visited=28 findings=284 wall=26.0s
UI_ROBOT OK visited=28/32 findings=0 wall=26.0s
```

### Stills

| Surface | Still |
|---|---|
| Main menu door (CI capture) | ![](images/pr-2306-main-menu.png) |
| Custom clubs list (CI capture) | ![](images/pr-2306-custom-clubs.png) |
| Editor, desktop, Colours step (CI capture) | ![](images/pr-2306-custom-club-editor.png) |
| Editor, desktop | ![](images/issue-2270-editor-desktop-local.png) |
| List, phone portrait | ![](images/issue-2270-phone-list.png) |
| Editor, phone portrait (Colours) | ![](images/issue-2270-phone-colours.png) |
| Editor, phone portrait (Squad) | ![](images/issue-2270-phone-squad.png) |

### Formal verification

N/A for this UI slice; the wizard writes through `CustomClubStore` / `CustomClubSchema`, whose C-SETUP-06/07 proofs are on [evidence/issue-2268](evidence/issue-2268) and [evidence/issue-2269](evidence/issue-2269).

## Wiki

[Custom clubs](custom-clubs), [UX main menu](ux/main-menu), [DR-20261222-04](dr-20261222-04).
