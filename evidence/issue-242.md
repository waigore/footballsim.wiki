# Evidence — issue #242

- Issue: https://github.com/waigore/footballsim/issues/242
- PR: https://github.com/waigore/footballsim/pull/251 (merged)
- Platform(s) exercised: headless Godot 4.7.2 picker and parity suites

## Expected

The START SIM picker lists the German tiers, filters to them, and can start a
match between them and across leagues.

## Proof

```text
$ gd-tools test tests/test_multi_ui.gd tests/test_touch_flow.gd
27 passed, 0 failed
```

- `set_league("BL")` and `set_league("BL2")` each return 18 clubs, every id
  carrying its own prefix (`BL-`, `BL2-`);
- `ALL` returns the full 76-club pool;
- a chip keeps its full name at 150 units and falls back to `BL` / `2.BL` /
  `PL` / `LL` below 100, so five chips fit one row on a handset;
- briefings name both sides' competitions: `FRIENDLY · BUNDESLIGA v PREMIER
  LEAGUE` and `FRIENDLY · BUNDESLIGA v 2. BUNDESLIGA`, while a same-league
  friendly stays `FRIENDLY`.

## Notes

- The pool itself already read every competition in the seed (#190); this change
  is the chip density and the proof. Patch coverage 100%.
