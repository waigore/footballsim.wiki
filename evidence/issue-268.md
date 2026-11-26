# Evidence — issue #268

- Issue: https://github.com/waigore/footballsim/issues/268
- PRs: https://github.com/waigore/footballsim/pull/272 (merged)
- Platform(s) exercised: CI (Ubuntu Actions); desktop wiki baseline images; local VLM smoke on macOS

## Expected

Acceptance for #268 under container [#267](https://github.com/waigore/footballsim/issues/267): UX visual VLM gate (rubrics, checker, PR check, tier-2 sticky).

## Proof

### Wiki SoT
- [UX — Visual rubrics](https://github.com/waigore/footballsim/wiki/ux-visual-rubrics) published and linked from [UX](https://github.com/waigore/footballsim/wiki/ux)
- `AGENTS.md` Always-refer row points at the wiki page
- In-repo YAML: `tools/ux_vlm/rubrics.yaml`, `tools/ux_vlm/screens.yaml`

### Logs
```text
python tools/ux_vlm/test_catalogue.py → OK
Live VLM (qwen3.5-flash) main-menu baseline → all rubrics PASS (~12s)
PR #272 checks: docs-lint, arch-lint, tests, build, e2e-smoke, skills-isolation, ai-bench-report, ux-vlm all SUCCESS (ux-vlm no-op on non-UI diff)
Protect main ruleset requires ux-vlm
```

### Screenshots
Baselines used by the catalogue (desktop Evidence images), e.g. main menu:

![main-menu baseline](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261126-desk-l-menu-1600.jpg)

## Notes
Merged PR ships checker, PR gate, tier-2 catalogue job, sticky culprits, and docs. Ready for verification.
