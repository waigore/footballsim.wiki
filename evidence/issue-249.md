# Evidence — issue #249

- Issue: https://github.com/waigore/footballsim/issues/249
- PR: https://github.com/waigore/footballsim/pull/254 (merged)
- Platform(s) exercised: headless Godot 4.7.2 picker, briefing and parity suites

## Expected

The fixture picker offers Allow draw (default) or Extra time & pens, and a match
level after 90 plays extra time and a shootout when the second is chosen.

## Proof

```text
$ gd-tools test tests/test_pre_match.gd tests/test_multi_ui.gd
44 passed, 0 failed
```

- a fresh picker reads `winner_mode == "draw"`;
- the control offers exactly `draw` and `extra`, drawn below the club cards and
  above the fixed doors at 1280×720, 411×780 and 914×411;
- `click("win:extra")` then `click("win:draw")` switches the choice and back;
- `FixtureSheet.start` hands `requires_winner = true` to the engine with
  `extra` and leaves it false with `draw`, so a friendly still ends level by
  default;
- the existing winner-required path (#238) covers extra time, an early-clinched
  shootout, sudden death and a deterministic outcome from the seed.

## Notes

- `SKIP` fast-forwards the same engine, so it honours the choice; every
  competition fixture leaves the flag false.
- Patch coverage 89% against the 80% floor.
