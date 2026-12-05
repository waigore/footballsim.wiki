# Evidence — issue #1158

- Issue: https://github.com/waigore/footballsim/issues/1158
- PRs: https://github.com/waigore/footballsim/pull/1165 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, shared by desktop and mobile.

## Expected

Raising `line` moves the defending block higher as a coherent unit and keeping
midfielders ahead of the back line; lowering `line` drops the block deeper toward its
own goal. Matches [Live tactics](https://github.com/waigore/footballsim/wiki/tactics)
and [Match AI — Defending shape](https://github.com/waigore/footballsim/wiki/match-ai#defending-shape).

## Actual (pre-fix)

`MatchAIShapes._rest_target` built the non-defender depth as
`... - (line - 0.5) * 0.10`, subtracting instead of adding the `line` term:

- `line = 1.0`, ball at halfway: back four held `42.0 m`, holders targeted `34.2 m`
  (nearly 8 m **behind** the centre-backs).
- `line = 0.0`: back four held `8.0 m`, holders pushed *up* to `44.7 m` — a 36.7 m cavern.

## Proof

After flipping the sign (`+ (line - 0.5) * 0.10`), both teams respond monotonically and
holders always stay ahead of the back line:

```text
team=0 line=0.00 back=6.7  hold=34.2 ahead=true
team=0 line=0.25 back=15.2 hold=36.8 ahead=true
team=0 line=0.50 back=23.7 hold=39.4 ahead=true
team=0 line=0.75 back=32.2 hold=42.0 ahead=true
team=0 line=1.00 back=40.7 hold=44.7 ahead=true
team=1 line=0.00 back=6.7  hold=34.2 ahead=true
team=1 line=0.25 back=15.2 hold=36.8 ahead=true
team=1 line=0.50 back=23.7 hold=39.4 ahead=true
team=1 line=0.75 back=32.2 hold=42.0 ahead=true
team=1 line=1.00 back=40.7 hold=44.7 ahead=true
```

### Tests

`tests/test_match_shape_constraints.gd`:

- `test_a_higher_line_pushes_midfield_higher_not_deeper` — fails on the old
  code, passes on the fix, both teams.
- `test_holding_midfielders_stay_ahead_of_the_back_line` — asserts holders are never
  behind the back line across `line` 0.0–1.0, both teams.

`C-SHAPE-01..05` remain green.

## Notes

Full container evidence: [evidence/issue-1156](issue-1156).
