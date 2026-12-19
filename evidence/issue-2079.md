# Evidence — issue #2079

- Issue: https://github.com/waigore/footballsim/issues/2079
- PRs: https://github.com/waigore/footballsim/pull/2096 (merged 2026-12-19T12:34:09Z)
- Design Record: [DR-20261219-04](https://github.com/waigore/footballsim/wiki/dr-20261219-04)
- Platform(s) exercised: macOS headless simulation, tests, e2e smoke, and 64-match calibration census (shared sim code for desktop and mobile)

## Expected

- Untouched saved rebounds settle 3–12 m from the save spot on all three save paths (goal-line save, claim parry, and end-of-period penalty parry).
- Against the same shot, a high-handling keeper produces a shorter rebound than a low-handling keeper.
- Rebound direction and start point stay unchanged.
- Calibration census stays inside its bands (goals against expected goals, and Poisson dispersion), and the Poisson model home/draw/away mix passes.
- Saves and rebound chances still occur in full matches.
- Rule checker lists the new predicate (`C-CONTACT-06`) with matching prose mirror, planted faults covering the old fixed 7–13 m/s speed and an uncapped share, and passing tier A and tier B checks.
- Open play rebound rule updated and Design Record added to the Design Changelog.

## Proof

### Logs

Static, architecture, docs, and rule checks:

```text
python3 tools/constraints/check.py --domain match-contact --check --plants --print-summary
6 predicates, 6 with tiers, 0 deferred, 10 plants, 1 controls, 0 alloy maps

python3 tools/constraints/check.py --all --check
35 registries, 366 facts, 0 pending

python3 tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed. (1.47s)

python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python3 tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words. (docs/match-contact-constraints.md: 380)

python3 tools/lint/lint_no_comments.py
All 1011 in-scope .gd files are comment-free.

python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (849 .gd files, 5 hubs)

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 13 files (max 64), 348 churn (max 2880), 28 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Tests and coverage (28 impacted suites, including tier A oracle audits, planted-fault tests, tier B fuzz across all 3 save paths × 4 shot speeds × 4 handling values, handling monotonicity, and direction/start-point checks):

```text
gd-tools test --coverage --timeout 240 --parallel 4 <28 impacted suites>
Total: 1178 | Passed: 1178 | Failed: 0 | Skipped: 0 | Duration: 149.23s

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/sim/attrs/attr_keeper.gd                         7/7
scripts/sim/match_engine/match_contact_constraints.gd   15/17
scripts/sim/match_engine/match_engine_actions.gd         6/6
scripts/sim/match_engine/match_engine_period_penalty.gd  7/7
scripts/sim/match_engine/match_engine_rules.gd          15/15
TOTAL                                                   50/52
Patch coverage gate: PASS (96% vs 80% required)
```

End-to-end smoke checks:

```text
godot --headless --path . --script res://tools/e2e/e2e_smoke.gd
SMOKE OK ENG-MUN1 1-0 ENG-MCI1 seed=1000 ticks=339975 wall=79.7s

godot --headless --path . --script res://tools/e2e/all_leagues.gd
SMOKE2 OK leagues=31 in_window=4 start=2026-01-17 end=2026-02-07 days=21 steps=21 played=52 wall=42.4s
```

64-match calibration census (`CENSUS_SHARDS=4`, `mci_ips` n=32 and `mci_mci` n=32):

```text
CENSUS mci_ips n=32  goals 1.91-0.44 (λ 3.49-0.60)  var 2.35-0.32 (band 63%/77%, gap 33%/47%)  xG 1.93-0.40 (gap 1%/11%, band 34%/53%)  slowest 78853 ms
CENSUS mci_mci n=32  goals 1.31-0.84 (λ 1.54-1.32)  var 1.12-0.85 (band 67%/68%, gap 27%/36%)  xG 1.24-0.85 (gap 6%/1%, band 34%/41%)  slowest 78529 ms
CENSUS-POOLED n=128  goals 1.12  xG 1.10  gap 1.8% (band 24.2%)  high-xG blanks 10% of 20

mci_ips: n=32 H/D/A=21/9/2 (0.66/0.28/0.06) goals=2.34 xg=2.33 shots=34.78 ot=4.81 saves=1.41 zero_save_matches=7
mci_mci: n=32 H/D/A=17/8/7 (0.53/0.25/0.22) goals=2.16 xg=2.09 shots=39.41 ot=5.00 saves=1.72 zero_save_matches=3
```

(In the sandboxed macOS run, `gd-tools` also printed the unrelated `get_system_ca_certificates` stderr message on `test_census_aggregate.gd` and `mci_ips` shard 0; every census assertion passed.)

Poisson calibration check (`tools/sim/poisson_calibrate.gd`):

```text
PASS: 8 of 8 gates passed
goals per game 2.74 (2.68..3.28), home share 0.537 (0.502..0.573),
H/D/A vs pre-tune: 0.434 (0.421..0.461) / 0.207 (0.169..0.209) / 0.359 (0.351..0.391)
```

## Notes

- Headless sim and rule change only (no UI screens changed).
- Wiki pages updated: `open-play`, `match-contact-constraints`, `design-records`, `design-changelog`, `dr-20261219-04`, `Evidence`, `evidence/issue-2079`.
- PR #2096 passed all 8 required CI checks (`automerge`, `static-lints`, `constraints-lint`, `build`, `ai-bench-report`, `ux-vlm`, `e2e-smoke`, `tests`) and squash-merged into `main`. All issue tasks are complete; ready for review.
