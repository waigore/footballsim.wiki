# Evidence — issue #2271

- Issue: https://github.com/waigore/footballsim/issues/2271 (container https://github.com/waigore/footballsim/issues/2267)
- PRs: https://github.com/waigore/footballsim/pull/2310 (merged — placement validator, save rewrite, finance settle, load checks, C-SETUP-08..10), https://github.com/waigore/footballsim/pull/2302 (merged — New League placement step, Load League block banner, Hub drift notice), https://github.com/waigore/footballsim/pull/2312 (merged — tier-2 custom clubs E2E)
- Platform(s) exercised: desktop 1600×900, phone landscape 913×411, phone portrait 411×914 (macOS headless Godot 4.7 + CI ux-vlm captures)

## Expected

When custom clubs exist, CREATE SEASON opens a placement step where each custom club can replace one club in the active leagues (one-tap swap/undo, search, league chips, wide split / phone tabs, SKIP). The save keeps the slot's id, league, fixtures and history; identity, squad, manager, finances and academy become the custom club's. Load League blocks a save whose custom club file is missing or invalid, names the club, and never touches the save; an edited file opens with a Hub drift notice. C-SETUP-08..10 are registered with Tier A + B proofs, and a tier-2 E2E drives the whole loop.

## Proof

### Tests (main @ d15f0060)

```text
tests/test_custom_club_placement.gd
test_the_rewrite_keeps_the_slot_and_swaps_the_identity
test_the_slot_carries_the_custom_manager_money_and_academy
test_c_setup_09_no_replaced_people_survive
test_c_setup_08_rejects_bad_placements
test_seeded_placement_fuzz_keeps_c_setup_08
test_the_rewrite_refuses_unsafe_placements
test_eligible_and_prune_follow_the_active_leagues
test_loading_checks_the_custom_club_files
test_seeded_load_state_fuzz_keeps_c_setup_10
test_load_check_helpers_cover_edge_cases
tests/test_league_place.gd
test_create_opens_placement_when_custom_clubs_exist
test_no_custom_clubs_goes_straight_to_create
test_one_tap_swap_and_undo
test_tabs_leagues_search_and_typing
test_dropped_leagues_prune_with_a_notice
test_layouts_split_wide_and_tab_on_phones
test_placed_save_blocks_and_drifts_on_load
[OK] All 17 test(s) passed.
(+ tests/test_league_rules.gd: registry count 10 and plant replay — 64/64 with the two above)
```

### Formal verification (main @ d15f0060)

```text
$ python3 tools/constraints/domain_league_setup.py --check --print-summary
10 predicates, 10 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/constraints/domain_league_setup.py --prove --print-summary
proved 30 plants over 22 chains and 3 region(s)
```

- **C-SETUP-08** placement: each custom club and slot once, non-stub slot in an active league. Tier A `scan("custom_club", {"placement_cases": ...})`; Tier B seeded fuzz of 64 placement sets.
- **C-SETUP-09** excision: no replaced player, stat row, manager seat or contract survives on the slot (Tier A `excision`; Tier B on a real created save).
- **C-SETUP-10** load checks: missing / unreadable / invalid / mismatched id / newer version block the load; drift opens. Tier A `load_cases`; Tier B fuzz of 24 file states.

### Tier-2 E2E (`tools/e2e/custom_clubs_e2e.gd`, main @ d15f0060 + #2312)

```text
CUSTOM_CLUBS_E2E created custom-clubs-e2e wall=2.4s
CUSTOM_CLUBS_E2E simulated 43 steps to 2026-09-08: league=4 cups=1 wall=7.6s
CUSTOM_CLUBS_E2E blocked: Cannot open "Custom Clubs E2E": custom club "Redwood Athletic" is missing (user://custom_clubs_e2e_clubs_…/5d0c7a2e-….json) wall=7.9s
CUSTOM_CLUBS_E2E OK wall=7.9s
```

Creates through the real `LeagueScreen` doors, swaps `ENG-ARS1`, checks the rewrite (no "Arsenal", senior squad = authored players, table/fixtures/search), simulates ≥3 PL and ≥1 cup result, reloads clean, shows and dismisses drift, then blocks after the file is deleted.

### UI robot (`tools/e2e/ui_playtest.gd`, main @ d15f0060)

```text
UI_ROBOT viewport=desktop seed=1400 visited=29 findings=38 wall=7.4s
UI_ROBOT viewport=phone_landscape seed=1401 visited=29 findings=170 wall=14.9s
UI_ROBOT viewport=phone_portrait seed=1402 visited=29 findings=284 wall=21.4s
UI_ROBOT OK visited=29/33 findings=0 wall=21.4s
```

The robot seeds a scratch custom club and walks `league-placement` (pick, swap, audit, CREATE) on every viewport.

### Stills

| Surface | Still |
|---|---|
| Placement, desktop (CI capture) | ![](images/pr-2302-league-placement.png) |
| Placement, desktop | ![](images/issue-2271-place-desktop-local.png) |
| Placement, phone, custom clubs tab | ![](images/issue-2271-place-phone-customs.png) |
| Placement, phone, league tab | ![](images/issue-2271-place-phone-league.png) |
| Load League blocked | ![](images/issue-2271-load-blocked.png) |
| Hub drift notice | ![](images/issue-2271-hub-drift.png) |

## Wiki

[Custom clubs](custom-clubs) §Placing clubs in a new league / §Loading a save that uses custom clubs, [League setup constraints](League-setup-constraints) C-SETUP-08..10, [UX league season](ux/league-season) §Place custom clubs, [DR-20261222-04](dr-20261222-04).
