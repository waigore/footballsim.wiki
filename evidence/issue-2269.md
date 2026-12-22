# Evidence — issue #2269

- Issue: https://github.com/waigore/footballsim/issues/2269 (container https://github.com/waigore/footballsim/issues/2267)
- PR: https://github.com/waigore/footballsim/pull/2278 (merged)
- Platform(s) exercised: desktop (macOS headless Godot 4.7); pure sim/data, shared by every platform

## Expected

Five stature levels that set league-scaled finances (seeded-club formulas, overrides applied last and verbatim), academy grades and squad strength; a deterministic 24-player generator (3 GK / 8 DEF / 8 MID / 5 ATT, ~70% home nation, realistic ages and OVR bands, well under 100 ms); manager presets; complete valid defaults; C-SETUP-07 with Tier A + Tier B proofs.

## Proof

### Tests (`tests/test_custom_club_stature.gd` on main @ fa3160df)

```text
test_the_stature_table_matches_the_design
test_computed_finances_follow_the_market_formulas
test_overrides_win_verbatim_and_leave_the_rest_computed
test_preview_uses_the_premier_league_benchmark
test_explicit_academy_grades_beat_the_stature_default
test_every_stature_default_sits_inside_the_seeded_envelope
test_oracle_catches_a_dropped_override_and_a_wrong_academy
test_seeded_stature_and_override_fuzz_keeps_c_setup_07
test_roles_cover_every_formation_and_the_squad_needs
test_the_generator_is_deterministic_fast_and_valid
test_ovr_bands_track_strength
test_seeded_generator_fuzz_always_passes_c_setup_06
test_presets_cover_the_design_and_stay_valid
test_defaults_build_a_complete_valid_club
test_regenerate_follows_strength_and_keeps_the_seed
[OK] All 15 test(s) passed.
```

### Formal verification (main @ fa3160df)

```text
$ python3 tools/constraints/domain_league_setup.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/constraints/domain_league_setup.py --prove --print-summary
proved 18 plants over 22 chains and 3 region(s)
```

- **C-SETUP-07** (Tier A `scan("custom_club", {"stature_cases": ...})` against `data/custom_club_statures.json` and the seeded capacity range; Tier B seeded stature / capacity / override fuzz).

## Wiki

[Custom clubs](custom-clubs) §Stature, §Squad generator, §Manager presets; [League setup constraints](League-setup-constraints); [DR-20261222-04](dr-20261222-04).
