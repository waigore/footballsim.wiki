# Evidence — issue #2530

- Issue: https://github.com/waigore/footballsim/issues/2530
- PR: https://github.com/waigore/footballsim/pull/2582
- Platform(s) exercised: headless Godot desktop 1600×900 and phone layouts 411×914 / 913×411; store, placement, league-save, wizard and constraint tests

## Expected

Custom club files move to version 2 with no club-level `finance_overrides` while legacy version 1 files still read, strip overrides in memory and show the cleared notice. Step 4 shows league-neutral stature descriptors instead of Premier League pound figures. Optional finance overrides live on league placement entries and custom-competition `custom_club` / `inline_club` slots, validate their bounds, and are applied verbatim after the target league's computed defaults. `C-SETUP-06/07/08/11` registry, prose mirror, Python proof, plants and tests cover the rules.

## Proof

### Screenshots

CI live UX VLM captures for every affected catalogue screen:

![custom club editor](images/ux-pr2582-custom-club-editor.png)

![custom competition editor](images/ux-pr2582-custom-competition-editor.png)

![league placement](images/ux-pr2582-league-placement.png)

![league setup](images/ux-pr2582-league-setup.png)

![league hub](images/ux-pr2582-league-hub.png)

### Tests and logs

```text
gd-tools test tests/test_custom_club_placement.gd   # 12 passed
gd-tools test tests/test_league_rules.gd --test test_custom_competition_slot_finance_overrides_seed_the_slot  # 1 passed
python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
# 14 predicates, 14 with tiers, 0 deferred, 69 plants, 16 controls, 0 alloy maps; proved 69 plants
```

- Version 2 validation rejects `finance_overrides` on a club file; v1 files strip them in memory with unchanged raw fingerprint and the Step 4 notice.
- Step 4 shows only revenue scale, wage-budget share, opening-cash share, squad strength, academy defaults and the stadium-size scaling note.
- Placement entries and custom-competition custom/inline slots carry optional overrides; out-of-range values are refused; existing-club slots reject overrides; installing and placing custom clubs writes the override-seeded finances.
- League save schema version bumps to 28 with any new club column defaults; `C-SETUP-06/07/08/11` and the Python proof/plants cover the new contract.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), [Finances](finances), [League setup constraints](League-setup-constraints), Design Records (`DR-20261225-04`) and Design Changelog.
- Formal verification: `league_setup` domain extended and proved (`--check`, `--plants`, `--prove`, `--oracle`).
