# Evidence — issue #265

- Issue: https://github.com/waigore/footballsim/issues/265
- Platform(s) exercised: macOS arm64 at the 411-unit phone design space
  (1600x900 window, overlay scaled as a handset) and desktop 1600x900

## Expected

The speed door names the sim state or the multiplier — `SIM`, or `24x` — the way
the state line does, and never glues the multiplier's `x` onto a word.

## Proof

### Screenshots

A replay view simming — the door reads `SIM`, the state line reads
`HIGHLIGHTS · SIMMING 24x`:

![Simming door on a phone](images/issue-265-simming-door-phone.png)

The same bar in a full match — the door and the state line carry the same rate:

![Full match door on a phone](images/issue-265-full-match-door-phone.png)

Desktop, for the same pose:

![Match HUD desktop](images/issue-265-match-hud-desktop.png)

### Logs

```
$ HOME=/tmp/gdhome gd-tools test tests/test_match_mode.gd
DOOR highlights simming: door=SIM hint='' status=HIGHLIGHTS  ·  SIMMING 24x
DOOR full match 4x:      door=4x  hint='1-4' status=FULL MATCH  ·  4x
```

`test_the_speed_door_never_reads_simx` reads the bar's own spec list and fails
if a simming replay view ever shows a label ending in `x`, or if the door and
the state line name different states. `test_the_state_line_names_the_view` pins
the full-match line at `FULL MATCH · 2x` and the paused line at `PAUSED`.

## Notes

- The bar now owns the whole caption (`2x`, `4x`) and the state line reads that
  caption, so the suffix can only ever be appended to a number.
- The key hint `1-4` is dropped while a replay view sims: the clock is running
  at the director's rate there, so the keys would promise a control the bar
  does not have.
