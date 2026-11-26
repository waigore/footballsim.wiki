# Evidence — issue #241

- Issue: https://github.com/waigore/footballsim/issues/241
- PR: https://github.com/waigore/footballsim/pull/253 (merged)
- Platform(s) exercised: headless Godot 4.7.2 season suites; desktop + phone metrics

## Expected

The wizard offers one linked German control, a save groups its fixtures in a
published order, and a finished German pair shows the Relegation on the podium.

## Proof

### The wizard's one control

```text
$ gd-tools test tests/test_league_sheets.gd
40 passed, 0 failed
```

- the `LEAGUES` row is exactly `wleague:PL`, `wleague:LL`, `wleague:DE` — the
  German pair is one `GERMAN FOOTBALL` control;
- toggling `DE` with only `PL` on leaves `PL, BL, BL2`; toggling it again leaves
  `PL`; a save holding only `BL, BL2` cannot turn both off.

### The published order

A season created with `["BL2", "LL", "BL", "PL"]` comes back as
`["PL", "LL", "BL", "BL2"]`, so the hub, the calendar and the podium group by the
same list on every save.

### The Relegation on the podium

`test_german_relegation.gd` (9 cases) and `test_multi_ui.gd` prove the promoting
tier paints a promotion block with the playoff third marked, and the
`RELEGATION` line's aggregate and shootout have room under both blocks.

### The rest of the suite

```text
$ gd-tools test <impacted selection>
354 passed, 0 failed

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK
```

Patch coverage for the change is 100% against the 80% floor.

## Notes

- The tie itself is settled by the sim when both German calendars finish, as
  [DR-20261126-14](dr-20261126-14) decided; a watched two-legged playoff would
  need its own fixture path and is not in this slice.
- Wiki: [Season](season), [UX — League season](ux/league-season),
  [DR-20261126-15](dr-20261126-15).
