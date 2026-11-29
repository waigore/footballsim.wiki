# Evidence — issue #604

- Issue: https://github.com/waigore/footballsim/issues/604
- PRs: https://github.com/waigore/footballsim/pull/612
- Platform(s) exercised: headless Linux (desktop logic); shared with mobile.

## Expected

A match that reaches extra time shows separate added time for each extra period, and the stoppage tally does not carry the ninety's count into extra time. Added time owns the bands; Match cites it.

## Proof

### Logs

```text
test_extra_time_resets_the_stoppage_tally  PASS
```

`_begin_extra_time()` and `_begin_extra_time_second()` both clear `stoppage_events` and write their own `added[2]` / `added[3]` boards.

## Notes

- Wiki: [Added time](added-time), [Match](match); record [DR-20261129-03](dr-20261129-03).
