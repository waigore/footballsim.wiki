# Evidence — issue #989

- Issue: https://github.com/waigore/footballsim/issues/989
- PRs: (code PR linked from the issue comment once opened)
- Platform(s) exercised: headless sim + HUD unit tests (desktop and compact toast geometry already covered by `test_hud_chrome` / `test_hud_dugout`)

## Expected

The dugout poll reads only clock, score margin and average outfield stamina;
yellow cards never move tactics; early reds bypass the 15' lockout; score-state
responses stay coherent; all eight preferred levers amplify matching triggers;
decisions store `reason`; the toast heading shows a plain cue; `C-DUG-01`…`06`
are registered and proven.

## Proof

### Logs

```text
gd-tools test tests/test_dugout_constraints.gd
[OK] All 11 test(s) passed.

python tools/constraints/check.py --domain dugout --check --plants --oracle …
6 predicates, 6 with tiers, 0 deferred, 13 plants, 1 controls, 0 alloy maps
```

Full capture: [logs/issue-989-dugout.txt](logs/issue-989-dugout.txt)

### Wiki follow-up

- Design Record: [DR-20261214-01](../dr-20261214-01)
- Pages: [Match](../match), [Match AI](../match-ai), [UX — Match screen](../ux/match-screen), [Dugout constraints](../dugout-constraints)

## Notes

Unit coverage includes no-op purity, trailing `goal_for` refusal, yellow-card
isolation, early red bypass, lever amplification, snapshot `reason`, momentum
isolation, and toast cue labels. Calibration band (`test_managers`) still
passes after removing `phase` and yellow-card tactics triggers.
