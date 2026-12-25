# Evidence — issue #2529

- Issue: https://github.com/waigore/footballsim/issues/2529
- PRs: https://github.com/waigore/footballsim/pull/2547 (merged), https://github.com/waigore/footballsim/pull/2620 (wrapped-note height fix)
- Platform(s) exercised: desktop 1600×900 and phone portrait 411×914, plus the headless wizard suite at 913×411 landscape

## Expected

The custom club wizard puts `5 Squad` directly after `4 Stature`, moves `REGENERATE SQUAD` to the Squad step, removes the free Strength slider, regenerates untouched squads at the stature target strength while keeping customised squads with clear notices, compacts Seed + Shuffle and Regenerate + Add Player into 44-unit rows, pins the Squad header above a scrollable list with a visible scrollbar, and extends `C-SETUP-07` with squad-strength monotonicity. Wrapped notes are measured with the default body font so phone rows do not overlap.

## Proof

### Screenshots

Desktop 1600×900 — Step 4 keeps a customised squad after changing stature, and Step 5 shows the compact controls, pinned header, custom-edits notice and scrollbar:

![Step 4 stature with kept-squad notice on desktop](images/issue-2529-stature-desktop.png)

![Step 5 squad compact controls and custom-edits notice on desktop](images/issue-2529-squad-desktop.png)

![Step 5 squad scrolled under the pinned header on desktop](images/issue-2529-squad-scrolled-desktop.png)

Phone 411×914 — the Step 4 note and kept-squad notice fit their rows, and Step 5 shows compact controls, the custom-edits notice and the pinned header over a scrolling player list without overlap:

![Step 4 stature on phone](images/issue-2529-stature-phone.png)

![Step 4 stature kept-squad notice scrolled into view on phone](images/issue-2529-stature-phone-scrolled.png)

![Step 5 squad compact controls and custom-edits notice on phone](images/issue-2529-squad-phone.png)

![Step 5 squad scrolled under the pinned header on phone](images/issue-2529-squad-scrolled-phone.png)

### Tests and logs

```text
$ gd-tools test tests/test_custom_club_stature.gd
Total 16 | Passed 16 | Failed 0 | Skipped 0

$ gd-tools test tests/test_ui_custom_club_wizard.gd
Total 34 | Passed 34 | Failed 0 | Skipped 0

$ python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
14 predicates, 14 with tiers, 0 deferred, 79 plants, 19 controls, 0 alloy maps

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
```

- Step rail order and Step 9 Review checklist follow `Identity · Colours · Stadium · Stature · Squad · Style · Manager · Academy · Review`.
- Untouched squads auto-regenerate on stature change at `minnow 62 / modest 68 / established 74 / contender 80 / giant 85`; customised squads keep their players and raise the Step 4 kept-squad notice and the Step 5 custom-edits notice.
- Step 5 uses a single 44-unit `Seed + SHUFFLE` row and a 44-unit `REGENERATE SQUAD + ADD PLAYER` row, pins the summary/seed/actions/notice header at form height ≥360, scrolls with wheel / trackpad pan / drag / keys, paints a scrollbar thumb, and keeps the 24-unit trailing gap.
- `CustomClubFormParts.note_height` now measures with `UiTheme.body()`, matching the default label font; `test_narrow_wrapped_notes_fit_the_default_body_font` checks Step 4/5 note row heights and the Step 5 notice-to-player-row gap on a 411×914 phone.
- `C-SETUP-07` now also requires stature target squad strength within 45–92 and non-decreasing across the stature ladder; the Python proof, runtime oracle, plants and seeded GDScript checks cover it.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [League setup constraints](League-setup-constraints), Design Records (`DR-20261225-03`) and Design Changelog.
- Formal verification: `league_setup` domain extended (`C-SETUP-07`) and proved in CI.
- Evidence index: [Evidence](Evidence).
