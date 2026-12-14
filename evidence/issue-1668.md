# Evidence — issue #1668

- Issue: https://github.com/waigore/footballsim/issues/1668
- PRs: https://github.com/waigore/footballsim/pull/1679 (merged, commit d35c3be8)
- Platform(s) exercised: macOS desktop 1600x900; headless phone viewport 913x411

## Expected

Each New League region heading has one `ALL` tri-state tick. A press fills the
region (deepest floors, cups on, continental on) unless every nation is on; then
a press clears that region only. Create Season still blocks an empty save.

## Proof

### Screenshot

![New League region selects](images/ux-issue1668-r2-new-league.png)

Europe's header shows the partial dash because only England has a floor. South
America's header shows the empty box. Both controls sit on the header row's right
edge, clear of the region name.

### Logs

```text
$ gd-tools test --parallel 4 --timeout 240 tests/test_league_cup_ui.gd \
  tests/test_league_rules.gd tests/test_league_sheets.gd \
  tests/test_league_surface.gd tests/test_multi_ui.gd \
  tests/test_ui_floor_controls.gd tests/test_ui_start_board.gd

314 passed, 0 failed

$ python tools/constraints/domain_league_setup.py --prove
proved 6 plants over 11 chains and 2 region(s)

$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

The wizard suites prove the fill, clear and mixed fill → tweak → clear → fill
sequences: the payload stays the close-up of the floors, cups run only for
nations with a floor, and each region's continental control is live while that
region has a floor.

## Notes

The wiki pages `ux/league-season`, `ux/cups`, `ux/europe` and `ux/conmebol` now
describe the region select-all control. The tri-state glyph and press rule are
covered on desktop and phone layouts. Create Season keeps its existing empty-save
error. Formal verification reuses the existing `league_setup` predicates
C-SETUP-02, C-SETUP-03 and C-SETUP-05 with no new registry rows.
