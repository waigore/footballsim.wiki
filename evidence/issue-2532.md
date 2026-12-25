# Evidence — issue #2532

- Issue: https://github.com/waigore/footballsim/issues/2532
- PR: https://github.com/waigore/footballsim/pull/2608
- Platform(s) exercised: desktop 1600×900 and phone layouts 411×914 / 913×411 (headless Godot UI suites, live preview checks, seeded kit-clash fuzz and CI live captures)

## Expected

Both custom-club and custom-competition colour rows open a reusable Controls-only inline colour picker (2D SV square, 44-unit hue grab zone, 16 quick swatches, hex input with soft keyboard, scroll-safe dragging, live preview), custom clubs store and edit 0–3 optional away kits, previews show configured away kits on desktop and mobile, league saves persist `club.away_kits`, matches use away kits in priority order with a non-clashing fallback, and `C-SETUP-06` plus proof cover the schema and kit-clash fuzz.

## Proof

### Screenshots

CI live captures for the custom club editor (Step 2 Colours with the new colour rows and Away Kits section) and custom competition editor (Step 1 Accent using the same picker):

![custom club editor](images/ux-pr2608-custom-club-editor.png)

![custom competition editor](images/ux-pr2608-custom-competition-editor.png)

### Tests and logs

```text
gd-tools test tests/test_custom_club_kits.gd        # 5 passed
gd-tools test tests/test_custom_club_store.gd       # 16 passed
gd-tools test tests/test_ui_custom_club_wizard.gd   # 26 passed
gd-tools test tests/test_ui_custom_competition_wizard.gd # 16 passed
gd-tools test tests/test_custom_club_placement.gd tests/test_team_data.gd tests/test_custom_competition_schema.gd # 57 passed
gd-tools test tests/test_league_save.gd             # 33 passed
gd-tools test tests/test_ui_custom_clubs.gd tests/test_custom_club_stature.gd tests/test_league_rules.gd # 82 passed
python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
# 14 predicates, 14 with tiers, 0 deferred, 79 plants, 19 controls, 0 alloy maps; proved 79 plants
python3 tools/ux_vlm/test_catalogue.py              # OK
python3 tools/seed/pl_snapshot.py verify            # verify: OK
```

- The shared picker (`scripts/ui/colour_picker_panel.gd`) is Controls-only (0 canvas points), expands inline for Primary, Shorts, Keeper, optional Dark/Light/Text and custom competition Accent; SV/hue dragging locks the form, updates markers and live preview without rebuilds, and commits on release; hex applies valid `#rrggbb` lowercase live while incomplete input leaves the previous colour intact; `Esc` closes the picker.
- Away kits: 0–3 optional `colours.away_kits` entries validate with field-named errors; Step 2 adds smart non-clashing defaults, expands one kit at a time for shirt/shorts/pattern edits, warns on home-shirt clashes, reorders with `MOVE UP` and removes/shifts slots; Review reports `N configured`; legacy files without the key keep unchanged fingerprints.
- Preview: wide panes show crest, Home/GK and configured Away kits with at least 12-unit band gaps; portrait strips grow from 88 to 104 units for configured away kits while landscape strips stay 88 units; phone controls stay at least 44 units tall.
- Persistence and match: league saves migrate `club.away_kits` to default `'[]'`; the custom club rewrite writes kits and `PLRepository` reads typed colours/patterns; `Kits.assign` tries Away 1 → Away 2 → Away 3 → Home then the automatic ladder, with seeded 96-round fuzz proving priority and no shirt clashes.
- Formal proof: `C-SETUP-06` registry/prose mirror and Python proof cover optional away kits with defect plants (non-list, >3, non-object, bad shirt/shorts hex, bad pattern) and 0/1/2/3 valid controls; the GDScript oracle and fuzz cover the same rule.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), [Match](match), [League setup constraints](League-setup-constraints), [UX](ux), Design Records (`DR-20261225-13`) and Design Changelog.
- Formal verification: `league_setup` domain (`C-SETUP-06`) and Tier B seeded kit-clash fuzz.
