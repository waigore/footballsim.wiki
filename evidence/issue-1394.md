# Evidence — issue #1394 (CI and docs path cut for tools/ families)

- Issue: https://github.com/waigore/footballsim/issues/1394
- PRs:
  - https://github.com/waigore/footballsim/pull/1399 (commit `9ad674a9`) — fail-closed guard
  - https://github.com/waigore/footballsim/pull/1415 — skills path sweep
- Platform(s) exercised: macOS desktop + Linux CI

## Expected

Workflows, `AGENTS.md`, `docs/`, and authorized skill refs cite the new family
paths only. Retired paths fail closed. The PR-check job count stays ≤15. No shims
or compatibility wrappers for the old tree.

## Proof

### Logs

```text
$ python3 tools/lint/lint_tools_hygiene.py --self-test
self-test: the forbidden-path list is non-empty and no kept path is banned

$ python3 tools/lint/lint_tools_hygiene.py
All 44 tools/**/*.gd filenames are clean and no caller cites a retired tool path.

$ python3 tools/lint/lint_pr_check_budget.py
PR check budget: 8 job(s) (max 15)
  automerge.yml: automerge
  ci.yml: static-lints
  ci.yml: constraints-lint
  ci.yml: tests
  ci.yml: build
  ci.yml: ai-bench-report
  ci.yml: e2e-smoke
  ci.yml: ux-vlm

$ grep -rn "tools/constraints/check.py\|tools/formal/alloy_check.py\|tools/shots/run.gd\|tools/market_sim/market_sim" \
    AGENTS.md docs .agents/skills .github/workflows | wc -l
97
```

The retired-path list lives at `tools/arch/forbidden_old_tool_paths.txt` and is
read by `lint_tools_hygiene.py`; it covers the generated constraint shims, the
root Alloy/profile/CI scripts, `market_sim.gd`/`.sh`, and `tools/smoke/`. The
guard scans workflows, docs, `AGENTS.md`, `README.md`, and skills. It fails on
any one-off caller that points at a path the cut retired.

`AGENTS.md` names the accepted families, and `docs/*` command examples use the
family CLIs. The skills cited in the theme (`profile-game`, `ux-playtest-agent`)
were updated in the skills-only PR #1415 so code ∩ skills isolation stayed
satisfied.

## Notes

Job count is 8 of 15. The 20-domain Alloy matrix lives in tier 2, so the family
CLIs changed step commands only; the PR gate did not grow a job. No closing
keywords were used in the theme PRs.
