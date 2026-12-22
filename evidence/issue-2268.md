# Evidence — issue #2268

- Issue: https://github.com/waigore/footballsim/issues/2268 (container https://github.com/waigore/footballsim/issues/2267)
- PR: https://github.com/waigore/footballsim/pull/2277 (merged)
- Platform(s) exercised: desktop (macOS headless Godot 4.7); the store and schema are platform-agnostic (`user://custom_clubs/`)

## Expected

A versioned custom club JSON format with strict validation, one atomic file per club under `user://custom_clubs/<uuid>.json`, unknown keys preserved, a sorted-key SHA-256 edit fingerprint, broken files listed apart without hiding valid clubs, and C-SETUP-06 in the registry with Tier A + Tier B proofs.

## Proof

### Tests (`tests/test_custom_club_store.gd` on main @ fa3160df)

```text
test_the_shipped_example_is_valid
test_write_then_read_round_trips_and_keeps_unknown_keys
test_fingerprint_ignores_layout_but_tracks_content
test_duplicate_assigns_new_club_and_player_ids
test_a_corrupt_file_never_hides_valid_clubs
test_newer_version_and_wrong_format_are_refused
test_write_refuses_an_invalid_club
test_missing_subs_are_synthesised_from_role_and_ovr
test_sub_stats_drive_the_derived_card
test_each_section_names_its_bad_field
test_delete_removes_only_a_named_club_file
test_new_uuids_are_v4_and_distinct
test_oracle_flags_a_bad_file_and_a_shared_id
test_seeded_file_mutations_break_or_keep_c_setup_06
test_synthesize_for_lands_near_the_target
[OK] All 15 test(s) passed.
```

### Formal verification (main @ fa3160df)

```text
$ python3 tools/constraints/domain_league_setup.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/constraints/domain_league_setup.py --prove --print-summary
proved 18 plants over 22 chains and 3 region(s)
```

- **C-SETUP-06** (Tier A oracle `scan("custom_club", ...)`, Tier B seeded mutations of `data/custom_club_example.json`): every plant breaks it; the unknown-key control does not.

## Wiki

[Custom clubs](custom-clubs) §File format, [League setup constraints](League-setup-constraints), [DR-20261222-04](dr-20261222-04).
