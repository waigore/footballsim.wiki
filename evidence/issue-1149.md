# Evidence — issue #1149

- Issue: https://github.com/waigore/footballsim/issues/1149
- PRs: https://github.com/waigore/footballsim/pull/1174 (merged)
- Platform(s) exercised: Linux headless Godot 4.7.2; the same evaluator runs in PR CI (`ai-bench-report`) and tier-2 (`movement-final`).

## Expected

One frozen in-repo hills evaluator (`.autolab/hills/match_movement/`) that runs
live seeded open-play windows, scores both sides against the frozen target bands
plus hard gates, and is wired as the CI gate: in-band + hard-gate-green passes,
out-of-band or hard-gate failure fails.

## Proof

### In-repo hill frozen and green
```text
$ hills check match_movement
  ok  manifest / layout / dependencies / evaluator contract / tests
match_movement: all checks passed
$ hills commit ...  -> tree hash 06cc64736ec50b402c21f14baf2cad15860c5bde
```

### Band-pass result (8 live windows)
```text
$ python3 tools/match_movement_eval.py
passed True  score 0.542851  in_band 7 / 7  failures []
```
The same run through `hills eval` produces a signed report
(`signature hmac-sha256:…`).

### The gate catches a breach
A planted aggregate (`coupling_ok 0.4`, `rest_defence_share 0.9`,
`width_oop_avg 55`) fails with the exact failures:
```text
hard coupling_ok: 0.4 < 0.7
hard rest_defence_share: 0.9 < 0.95
out of band width_oop_avg: 55.000 not in [28.0, 42.0]
```

### CI wiring
- `ai-bench-report` installs Godot and runs the band-pass gate on movement/AI
  paths; it ran on this PR and passed (1m15s).
- Tier-2 `movement-final` runs `--final`, whose report names the Poisson census
  landing gate (`census.yml`), and is a `needs` of the sticky issue.

## Notes

Frozen eval space: `eval.py`, `data/match_movement_bands.json`,
`tools/match_movement_eval.py`, `tools/movement_window.gd`. Editable submission
space: `MatchMovementParams` and the Match AI modules. Bands are revised only by
re-committing the hill, never by a climbing submission.
