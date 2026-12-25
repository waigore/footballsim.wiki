# Evidence — issue #2529

- Issue: https://github.com/waigore/footballsim/issues/2529
- PR: https://github.com/waigore/footballsim/pull/2547
- Platform(s) exercised: desktop 1600×900 and phone layouts 411×914 / 913×411 (headless Godot UI wizard suite plus CI live captures)

## Expected

The custom club wizard puts `5 Squad` directly after `4 Stature`, moves `REGENERATE SQUAD` to the Squad step, removes the free Strength slider, regenerates untouched squads at the stature target strength while keeping customised squads with clear notices, compacts Seed + Shuffle and Regenerate + Add Player into 44-unit rows, pins the Squad header above a scrollable list, and extends `C-SETUP-07` with squad-strength monotonicity.

## Proof

### Screenshots

Live UX VLM captures from CI for the custom club editor and custom competition editor:

![custom club editor live capture](images/ux-pr2547-custom-club-editor.png)

![custom competition editor live capture](images/ux-pr2547-custom-competition-editor.png)

### Tests and logs

```text
gd-tools test tests/test_ui_custom_club_wizard.gd tests/test_custom_club_stature.gd
python3 tools/constraints/domain_league_setup.py --prove --print-summary
python3 tools/ux_vlm/test_catalogue.py
```

- Step rail order and Step 9 Review checklist follow `Identity · Colours · Stadium · Stature · Squad · Style · Manager · Academy · Review`.
- Untouched squads auto-regenerate on stature change at `minnow 62 / modest 68 / established 74 / contender 80 / giant 85`; customised squads keep their players and raise the Step 4 and Step 5 notices.
- Step 5 uses a single 44-unit `Seed + SHUFFLE` row and `REGENERATE SQUAD + ADD PLAYER` row, pins the header at form height ≥360, scrolls with wheel / trackpad pan / drag / keys, paints a scrollbar thumb, and keeps the 24-unit trailing gap.
- `C-SETUP-07` now also requires stature target squad strength within 45–92 and non-decreasing across the stature ladder; Python proof, runtime oracle, plants and seeded GDScript checks cover it.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [League setup constraints](League-setup-constraints), Design Records (`DR-20261225-03`) and Design Changelog.
- Formal verification: `league_setup` domain extended (`C-SETUP-07`) and proved in CI.
