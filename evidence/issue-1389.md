# Evidence — issue #1389 (collapse tools/ to essential families)

- Issue: https://github.com/waigore/footballsim/issues/1389
- PRs:
  - https://github.com/waigore/footballsim/pull/1399 — the five sub-issues, one CI-green commit each (#1390 → #1394)
  - https://github.com/waigore/footballsim/pull/1415 — skills-only path follow-up
  - https://github.com/waigore/footballsim/pull/1462 — post-cut shot driver folded into the catalogue
- Wiki: sim rules untouched (confirmed); this theme is dev tooling only
- Platform(s) exercised: macOS desktop (dev tree) and the Linux CI runners

## Expected

`tools/` holds only the accepted families — `lint`, `constraints`, `formal`,
`shots`, `market_sim`, `seed`, `sim`, `profile`, `e2e`, `ux_vlm`, `ui`, `ci` —
plus arch data and the dupes allowlist. Variant themes are params or catalogue
config, not scripts. No constraint shims, no per-theme shot drivers, no root
Alloy runners. Workflows and docs cite only the new paths, fail-closed, and the
PR-check budget stays ≤15.

## Proof

### Current surface

```text
$ find tools -maxdepth 1 -type f
tools/dup_allowlist.txt

$ find tools -maxdepth 1 -mindepth 1 -type d -not -name '__pycache__'
tools/arch  tools/ci  tools/constraints  tools/e2e  tools/formal  tools/lint
tools/market_sim  tools/profile  tools/seed  tools/shots  tools/sim  tools/ui
tools/ux_vlm
```

One CLI per variant family: `constraints/check.py`, `shots/run.gd`,
`ui/make.py`, `seed/seed.py`. Folder-homed member CLIs remain for `lint`, `sim`,
`profile`, `e2e`, `formal`, `ux_vlm`, `market_sim`, `ci`.

### Sub-issue evidence

| Sub-issue | Page |
|-----------|------|
| #1390 Constraints family: one CLI, drop shims, CI | [issue-1390](evidence/issue-1390) |
| #1391 Formal family: Alloy tools under tools/formal/ | [issue-1391](evidence/issue-1391) |
| #1392 Shots family: config catalogue for the shot themes | [issue-1392](evidence/issue-1392) |
| #1393 Family hygiene: fold root litter; market_sim CLI relocate | [issue-1393](evidence/issue-1393) |
| #1394 CI and docs path cut | [issue-1394](evidence/issue-1394) |

### Logs

```text
$ python3 tools/lint/lint_tools_hygiene.py --self-test
self-test: the forbidden-path list is non-empty and no kept path is banned

$ python3 tools/lint/lint_tools_hygiene.py
All 44 tools/**/*.gd filenames are clean and no caller cites a retired tool path.

$ python3 tools/lint/lint_pr_check_budget.py
PR check budget: 8 job(s) (max 15)
```

## Notes

The first landing (#1399) met the family surface, but a later UI PR (#1442)
added `tools/shots/player_interest_shots.gd` as a second shots entrypoint. #1462
folds that surface into `tools/shots/scenarios/league.gd` as the 89th catalogue
theme (88 former drivers + 1 later surface), deletes the script, and extends
`lint_tools_hygiene` so `*_shots.gd` / `*_sweep.gd` cannot reappear under
`tools/`.

The optional wiki Evidence command sweep is not needed for merge: PNG names and
image links survived the cut. The commands in older evidence pages are stale but
the images they reference still render.
