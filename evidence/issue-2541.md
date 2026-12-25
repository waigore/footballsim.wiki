# Evidence — issue #2541

- Issue: https://github.com/waigore/footballsim/issues/2541
- PRs: https://github.com/waigore/footballsim/pull/2550
- Platform(s) exercised: headless Godot UI tests across desktop/wide (1600×900, 1280×720) and compact (400×820, 559×820, 560 boundary) design units, plus the League screen flow with a real custom-club store

## Expected

When at least one valid saved custom club exists, New League immediately shows `NEXT: PLACE CLUBS` (`NEXT` under 560 design units wide) as its top-right primary door and a `CUSTOM CLUBS` cue row below `SAVE NAME` and above `COMPETITIONS`. Both open Place custom clubs and reflect saved and placed counts on return. With zero competitions selected both doors stay disabled with the existing reason line. With zero valid custom clubs, including only broken files, New League is unchanged (`CREATE SEASON`, no cue). The custom-club folder is read when New League opens and when it returns from placement, never per frame.

## Proof

### Screenshots (UX capture at 1600×900)

![New League screen](images/ux-pr2550-new-league.png)

![Place custom clubs screen](images/ux-pr2550-league-placement.png)

![League hub screen](images/ux-pr2550-league-hub.png)

![Load league screen](images/ux-pr2550-load-league.png)

### Screens and layout tests

The new and updated tests in the chosen PR cover the accepted desktop and compact layouts, zero versus one or more valid custom clubs, zero versus one or more placements, the empty-competition disabled state, return-count refresh, broken-file exclusion, and the themed StartBoard controls:

- `tests/test_league_custom_cue.gd` — `test_new_league_surfaces_custom_clubs_above_competitions`, `test_only_valid_custom_clubs_show_the_cue`, `test_the_cue_action_opens_placement_and_reflects_swaps`
- `tests/test_league_sheets.gd` — `test_zero_custom_clubs_leave_new_league_unchanged`, `test_saved_custom_clubs_relabel_and_raise_the_cue_row`, `test_compact_new_league_stacks_the_cue_and_says_next`, `test_an_empty_custom_wizard_keeps_both_custom_doors_disabled`
- `tests/test_ui_start_board.gd` — `test_the_custom_clubs_cue_renders_as_controls`

```text
$ gd-tools test --timeout 240 --parallel 4 $(python3 tools/ci/select_impacted_tests.py --base origin/main)
Total 540 | Passed 540 | Failed 0 | Skipped 0 | Duration 135.26s
[OK] All 540 test(s) passed.
```

```text
$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 10 files (max 64), 426 churn (max 2880), 17 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

```text
$ python3 tools/lint/lint_arch.py && python3 tools/lint/lint_no_comments.py && python3 tools/lint/lint_ui.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
All 1366 in-scope .gd files are comment-free.
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

### Behavior notes from the tests

- Opening New League with two valid saved custom clubs caches `custom_club_count = 2`; deleting one file and refreshing the layout still shows the cached count until Place custom clubs is left, then the count refreshes to `1`.
- A broken JSON file under the same store leaves the count at `0`, keeps `CREATE SEASON`, and draws no `CUSTOM CLUBS` cue row.
- Clicking the cue button opens Place custom clubs; after one swap and `BACK`, the cue reads `CUSTOM CLUBS · 2 SAVED · 1 PLACED` with `EDIT SWAPS`, and `placement_count` is `1`.
- At 400 and 559 design units wide the primary door reads `NEXT` and the cue stacks `CUSTOM CLUBS` over `3 SAVED · 2 PLACED` with an `EDIT SWAPS` action at least 44 units tall; at 560 units the full `NEXT: PLACE CLUBS` label returns.
- With zero competitions both `NEXT: PLACE CLUBS` and the cue action are disabled and the existing `Pick at least one nation to include.` line remains.

## Notes

- Wiki updated: [UX — League season](ux/league-season), [Custom clubs](custom-clubs), Design Records (`DR-20261225-05`), Design Changelog.
- Formal verification: N/A — UI discoverability and chrome only; `C-SETUP-08` placement rules are unchanged.
- No save format or simulation rule changed; Place custom clubs keeps its own `CREATE SEASON` / `CREATE` header door.
