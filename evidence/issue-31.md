# Evidence — issue #31

- Issue: https://github.com/waigore/footballsim/issues/31
- PRs: https://github.com/waigore/footballsim/pull/53
- Platform(s) exercised: macOS arm64 (Godot 4.7.2 headless), CI tier-2 workflow

## Expected

Container: physics↔Poisson goal variance within 10% on the anchors, enforced by a tier-2
census with a per-match wall-clock budget; sub-issues cover census (#32), engine retune
(#33), wiki (#34).

## Proof

- Sub-issue #32: census suites + tier-2 wiring — see [evidence/issue-32](evidence/issue-32).
- Sub-issue #33: calibration analysis (variance decomposition + probe) — see [evidence/issue-33](evidence/issue-33).
- Sub-issue #34: wiki pages — see [evidence/issue-34](evidence/issue-34).

## Notes

Status per sub-issue; the container flips when #32–#34 are all resolved.
