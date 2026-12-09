# Evidence — issue #1393 (family hygiene: fold root litter; market_sim relocate)

- Issue: https://github.com/waigore/footballsim/issues/1393
- PR: https://github.com/waigore/footballsim/pull/1399 (commit `f6884182`)
- Platform(s) exercised: macOS desktop + Linux CI

## Expected

No stray tool scripts at the `tools/` root. Every entrypoint sits in an accepted
family. `market_sim` (CLI + verb modules) lives under `tools/market_sim/`, root
probes fold into `sim` / `profile` / `ci`, `tools/smoke/` is gone, and `ui` and
`seed` each present one CLI with subcommands. `tools/arch/` remains the arch-lint
config home.

## Proof

### Logs

```text
$ find tools -maxdepth 1 -type f
tools/dup_allowlist.txt

$ find tools -maxdepth 1 -mindepth 1 -type d -not -name '__pycache__'
tools/arch  tools/ci  tools/constraints  tools/e2e  tools/formal  tools/lint
tools/market_sim  tools/profile  tools/seed  tools/shots  tools/sim  tools/ui
tools/ux_vlm

$ ls tools/market_sim/run.sh tools/market_sim/cli.gd
tools/market_sim/cli.gd
tools/market_sim/run.sh

$ ls tools/ci/*.py | xargs -n1 basename
check_ai_bench_report.py
merge_coverage_shards.py
select_impacted_tests.py

$ ls tools/ui/make.py tools/seed/seed.py
tools/seed/seed.py
tools/ui/make.py

$ ls -d tools/smoke
ls: tools/smoke: No such file or directory
```

`tools/market_sim/` keeps its verb modules (`deal`, `register`, `ffp`, `move`,
`loan`, `war`, …) as isolation-scoped scenario files; only the CLI moved.
`profile_desktop.sh` / `profile_android.sh` became `tools/profile/desktop.sh` /
`tools/profile/android.sh`, and the root probes (`league_busy_time.gd`,
`clip_cost_time.gd`, `goal_clip_loop.gd`, `patience_clubs.gd`) live under
`tools/profile/` and `tools/sim/`.

## Notes

`tools/dup_allowlist.txt` is data for the dupes gate, not an entrypoint. Skills
that cited the moved paths were repaired in the skills-only follow-up #1415.
