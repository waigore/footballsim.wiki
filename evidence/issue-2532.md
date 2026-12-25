# Evidence — issue #2532

- Issue: https://github.com/waigore/footballsim/issues/2532
- PRs: https://github.com/waigore/footballsim/pull/2608 (merged), https://github.com/waigore/footballsim/pull/2621 (colour-picker card and resize fix)
- Platform(s) exercised: desktop 1600×900 and phone portrait 411×914 (live capture scenario, headless Godot UI suites, live preview checks, seeded kit-clash fuzz and CI live captures)

## Expected

Both custom-club and custom-competition colour rows open a reusable Controls-only inline colour picker (2D SV square, 44-unit hue grab zone, 16 quick swatches, hex input with soft keyboard, scroll-safe dragging, live preview), with all picker controls contained inside the expanded card and swatches reflowing between 8×2 wide and 4×4 narrow layouts. Custom clubs store and edit 0–3 optional away kits, previews show configured away kits on desktop and mobile, league saves persist `club.away_kits`, matches use away kits in priority order with a non-clashing fallback, and `C-SETUP-06` plus proof cover the schema and kit-clash fuzz.

## Proof

### Screenshots

Custom club editor Step 2 Colours — open Primary picker inside its card, and configured Away 1 kit in the editor and preview pane:

![Custom club Step 2 with the open Primary colour picker on desktop](images/issue-2532-colours-picker-desktop.png)

![Custom club Step 2 Away Kits section and preview on desktop](images/issue-2532-away-kits-desktop.png)

Phone portrait 411×914 — the Primary picker reflows to 4×4 swatches inside its card, and the away-kit preview strip and section show the configured kit:

![Custom club Step 2 Primary colour picker on phone portrait](images/issue-2532-colours-picker-phone.png)

![Custom club Step 2 Primary colour picker scrolled to its bottom on phone portrait](images/issue-2532-colours-picker-phone-scrolled.png)

![Custom club Step 2 Away Kits section and phone preview strip](images/issue-2532-away-kits-phone.png)

Custom competition editor Step 1 Basics — the Accent row uses the same shared picker:

![Custom competition Step 1 Accent picker on desktop](images/issue-2532-accent-picker-desktop.png)

![Custom competition Step 1 Accent picker on phone portrait](images/issue-2532-accent-picker-phone.png)

![Custom competition Step 1 Accent picker scrolled to its bottom on phone portrait](images/issue-2532-accent-picker-phone-scrolled.png)

### Tests and logs

```text
$ gd-tools test tests/test_ui_custom_club_wizard.gd
Total 34 | Passed 34 | Failed 0 | Skipped 0

$ gd-tools test tests/test_ui_custom_competition_wizard.gd --test test_accent_uses_the_shared_inline_colour_picker
Total 1 | Passed 1 | Failed 0 | Skipped 0

$ gd-tools test tests/test_custom_club_kits.gd
Total 5 | Passed 5 | Failed 0 | Skipped 0

$ python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
14 predicates, 14 with tiers, 0 deferred, 79 plants, 19 controls, 0 alloy maps
```

- The shared picker (`scripts/ui/colour_picker_panel.gd`) is Controls-only (0 canvas points), expands inline for Primary, Shorts, Keeper, optional Dark/Light/Text and custom competition Accent; SV/hue dragging locks the form, updates markers and live preview without rebuilds, and commits on release; hex applies valid `#rrggbb` lowercase live while incomplete input leaves the previous colour intact; `Esc` closes the picker.
- `ColourPickerPanel.settle` starts its children at `PAD` inside the card and recomputes the 8×2 / 4×4 swatch layout when the form resizes; tests assert SV, hex, live swatch and DONE remain enclosed by the card and that a wide-to-411×914 resize reflows to four columns.
- Away kits: 0–3 optional `colours.away_kits` entries validate with field-named errors; Step 2 adds smart non-clashing defaults, expands one kit at a time for shirt/shorts/pattern edits, warns on home-shirt clashes, reorders with `MOVE UP` and removes/shifts slots; Review reports `N configured`; legacy files without the key keep unchanged fingerprints.
- Preview: wide panes show crest, Home/GK and configured Away kits with at least 12-unit band gaps; portrait strips grow from 88 to 104 units for configured away kits while landscape strips stay 88 units; phone controls stay at least 44 units tall.
- Persistence and match: league saves migrate `club.away_kits` to default `'[]'`; the custom club rewrite writes kits and `PLRepository` reads typed colours/patterns; `Kits.assign` tries Away 1 → Away 2 → Away 3 → Home then the automatic ladder, with seeded 96-round fuzz proving priority and no shirt clashes.
- Formal proof: `C-SETUP-06` registry/prose mirror and Python proof cover optional away kits with defect plants (non-list, >3, non-object, bad shirt/shorts hex, bad pattern) and 0/1/2/3 valid controls; the GDScript oracle and fuzz cover the same rule.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), [Match](match), [League setup constraints](League-setup-constraints), [UX](ux), Design Records (`DR-20261225-13`) and Design Changelog.
- Formal verification: `league_setup` domain (`C-SETUP-06`) and Tier B seeded kit-clash fuzz.
- Evidence index: [Evidence](Evidence) lists #2532.
