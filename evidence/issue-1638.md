# Evidence — issue #1638

- Issue: https://github.com/waigore/footballsim/issues/1638
- PRs: #1646 (merged)
- Platform(s): headless sim + busy-door tests

## Expected

`save_meta.auto_advance` persists; effective Auto advance skips non-interest
days to the strict stop priority; cooperative `STOP` lands on a clean day;
viewed events never re-stop; rollover preserves the preference.

## Proof

```text
gd-tools test tests/test_league_auto_advance.gd
8 passed: defaults/migration, masks, skip-to-fixture, news stop, STOP clean
day, Podium, live STOP door.
```
