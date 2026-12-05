# Evidence — #1192 Engine: live Player carries subs; Attrs use locked blends

Landed in [#1200](https://github.com/waigore/footballsim/pull/1200) (merged).

## What changed

- `PLRepository.team()` carries `subs`; `Player.subs`, the snapshot and
  `sides_dict` round-trip the 34-field sheet.
- `Attrs` derives live face bars from the locked blend (`LiveAttrs.face_blend`),
  with a stored-bar fallback when a player has no sheet.
- AI shots split at 16 m between the finishing and long-shot blends.
- `expected_goals` applies a team-centred specialist multiplier (0.88–1.12) for
  the shooter; `shot_sigma_deg` drives the miss spray.
- `YouthIntake` synthesizes a full sheet instead of `{}`.

## Proof

```
gd-tools test tests/test_attributes.gd tests/test_finishing.gd \
  tests/test_match_ai_choices.gd          # 79 passed
gd-tools test tests/test_live_attrs.gd     # 9 passed
gd-tools test tests/test_youth_intake.gd   # 9 passed
tools/e2e_smoke.gd                         # 0-0, 127.9 s (budget 130 s)
```

CI on #1200: tests 1m50s, e2e-smoke, build, static-lints, constraints-lint,
ux-vlm, ai-bench-report all green.
