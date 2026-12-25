# Evidence — issue #2530

- Issue: https://github.com/waigore/footballsim/issues/2530
- PRs: https://github.com/waigore/footballsim/pull/2582 (merged), https://github.com/waigore/footballsim/pull/2616 (merged), https://github.com/waigore/footballsim/pull/2623 (finance panel labels and phone keyboard)
- Platform(s) exercised: desktop 1600×900 and phone portrait 411×914 (live capture scenario plus headless store, placement, league-save, wizard and constraint tests)

## Expected

Custom club files move to version 2 with no club-level `finance_overrides` while legacy version 1 files still read, strip overrides in memory and show the cleared notice. Step 4 shows league-neutral stature descriptors instead of Premier League pound figures. Optional finance overrides live on league placement entries and custom-competition `custom_club` / `inline_club` slots, validate their bounds, and are applied verbatim after the target league's computed defaults. Place Custom Clubs computes a custom-league slot's defaults with that custom competition's real participant count. `C-SETUP-06/07/08/11` registry, prose mirror, Python proof, plants and tests cover the rules.

## Proof

### Screenshots

Custom Club Wizard Step 4 — league-neutral descriptors with no pound figures or Premier League preview:

![Step 4 stature descriptors on desktop](images/issue-2530-stature-desktop.png)

![Step 4 stature descriptors on phone](images/issue-2530-stature-phone.png)

![Step 4 stature descriptors scrolled on phone](images/issue-2530-stature-phone-scrolled.png)

Place Custom Clubs — a six-club custom league slot expands the finance panel with the `BDL` code heading, shows `6 CLUBS`, keeps each field name and default visible after typing a value, and computes the six-club defaults for the placed custom club:

![Place Custom Clubs custom-league finance panel on desktop](images/issue-2530-placement-finances-desktop.png)

![Place Custom Clubs custom-league finance panel on phone](images/issue-2530-placement-finances-phone.png)

Custom Competition Builder Step 6 Clubs — the expanded `custom_club` slot shows the competition's six-club defaults beside the optional override fields:

![Custom competition Step 6 finance overrides on desktop](images/issue-2530-competition-finances-desktop.png)

![Custom competition Step 6 finance overrides on phone](images/issue-2530-competition-finances-phone.png)

### Tests and logs

```text
$ gd-tools test tests/test_league_place.gd
Total 10 | Passed 10 | Failed 0 | Skipped 0

$ gd-tools test tests/test_gregorian_date.gd tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd
Total 53 | Passed 53 | Failed 0 | Skipped 0

$ python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
14 predicates, 14 with tiers, 0 deferred, 79 plants, 19 controls, 0 alloy maps
```

- Version 2 validation rejects `finance_overrides` on a club file; v1 files strip them in memory with unchanged raw fingerprint and the Step 4 cleared-overrides notice.
- Step 4 shows only revenue scale, wage-budget share, opening-cash share, squad strength, academy defaults and the stadium-size scaling note.
- Placement entries and custom-competition custom/inline slots carry optional overrides; out-of-range values are refused; existing-club slots reject overrides; installing and placing custom clubs writes the override-seeded finances.
- Place Custom Clubs now passes the saved custom competition library into the club-count context; a six-participant custom league shows `FINANCES IN BDL (6 CLUBS)` using the competition code instead of `custom:<uuid>`, and matches `CustomClubStature.computed(stature, seats, ref, 6)` (Harbour Rovers default: cash £3.8M, revenue £3.4M, wage £1.9M, reputation 8).
- Override fields keep persistent labels with their defaults beside the input on desktop and above it on phone, so entering a value such as `5` leaves `Opening cash (£) · Default: £3.8M` visible. Tapping an override field on touch opens `SoftKeyboard` with the current value and a 13-digit limit; committing, closing, resetting or leaving hides it (covered by `test_phone_override_field_opens_and_closes_the_soft_keyboard`).
- No league-save schema version bump is needed: placement/slot overrides live in the wizard draft and custom competition files, and the additive save columns keep their defaults.
- `C-SETUP-06/07/08/11` and the Python proof/plants cover the schema, stature envelope and placement-override contract.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), [Finances](finances), [League setup constraints](League-setup-constraints), Design Records (`DR-20261225-04`) and Design Changelog.
- Formal verification: `league_setup` domain extended and proved (`--check`, `--plants`, `--prove`, `--oracle`).
- Evidence index: [Evidence](Evidence).
