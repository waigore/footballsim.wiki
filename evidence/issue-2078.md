# Evidence — issue #2078

- Issue: https://github.com/waigore/footballsim/issues/2078
- PRs: https://github.com/waigore/footballsim/pull/2104 (merged),
  https://github.com/waigore/footballsim/pull/2129 (merged, calibration)
- Design records: [DR-20261219-07](dr-20261219-07),
  [DR-20261220-04](dr-20261220-04)
- Platform(s) exercised: headless Godot 4.7.2 on macOS (the shared match engine
  runs on desktop and mobile; no platform-specific code or UI changed)

## Expected

A challenge settles within a few seconds: a won tackle is either a clean claim
or a knock-loose that sends the ball away from the beaten carrier, the beaten
carrier cannot touch, claim or tackle during the 0.95 s recovery window, a
pressed carrier can release the ball quickly, and a same-pair duel is stopped by
the 3.0 s backstop and the 3.5 s hard ceiling. Team tackles sit around 12–25 per
side and passes, fouls, movement and Poisson scoring stay in their calibrated
bands.

## Proof

### Challenge rules (PR #2104)

The accepted rules are live: the two-player duel cap is enforced by the runtime
oracle and fuzz, the beaten carrier is locked for 0.95 s, and knock-loose balls
start away from the carrier at `4.5–7.0 m/s` on the ground.

### Final six-seed full-match survey

Command: `godot --headless --path . --script res://tools/sim/duel_survey.gd`

```text
Duel survey - 6 matches, ENG-MUN1 v ENG-MCI1
  seed 101   5627.9s  combined  776  goals 3-2  fouls  5-15  tackles 22-11  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 202   5698.4s  combined  818  goals 0-1  fouls 13-13  tackles 26-16  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 303   5669.4s  combined  899  goals 0-3  fouls  5-13  tackles 19-24  max-duel 3.50s  max-xfer 2  recovery 0  PASS
  seed 404   5636.1s  combined  852  goals 1-0  fouls 10- 8  tackles 14-18  max-duel 3.50s  max-xfer 4  recovery 0  PASS
  seed 505   5634.0s  combined  812  goals 3-4  fouls  8-13  tackles 21-10  max-duel 3.50s  max-xfer 2  recovery 0  PASS
  seed 606   5621.8s  combined  793  goals 0-0  fouls 12-10  tackles 20-16  max-duel 3.50s  max-xfer 2  recovery 0  PASS

Sample - 6 matches in 284.1s
  worst active duel 3.50s (cap 3.50s), tackles per side mean 18.1 range 10..26 (target 12..25)
  mean combined passes 825 (target 700..900), mean goals 2.83
  contact-oracle breaches 0

All duel-survey gates pass
```

Won-tackle next-possession probe (seed 101, merged branch):

```text
OUTCOME wins=33 clean=19 loose=14 tackler_side_next=24 carrier_back=0 unclaimed=0 carrier_touch_2.5s=0
```

The tackler's side owned the next ball 24 of 33 times; the beaten carrier was
never the next owner and never touched within 2.5 s.

### Pass volume, scoring and movement

- 40-seed rotated-fixture full-match sample (same seeds and harness as
  `tools/sim/pass_volume.gd -- 40 20000`, run in parallel):
  `p10 783`, `p50 852`, `p90 924`, mean 853, max 1010, 1 match at 1000+
  (gate: p10 `700–860`, p50 `700–900`, p90 `860–1100`, tail ≤ 3).
- `godot --headless --path . --script res://tools/sim/scoring_smoke.gd`:
  `poisson_goals_ok=true` (`gap 0.342`, `tol 0.525`), `mci_ips_ok=true`,
  `mci_mci_ok=true`, `goals_xg_ok=true` (`gap 0.264`, `tol 0.362`),
  `goals_per_game 2.33`, `shots_per_game 35.8`, `xg_per_game 3.17`.
- `python tools/sim/match_movement_eval.py`:
  `passed=true`, `in_band 7/7`, `failures []`; `width_oop_avg 38.8`,
  `block_len_avg 34.1`, `runs_per_10min 16.9`, `active_runner_share 0.032`,
  `run_to_pass 0.266`, `offsides_per_game 0.875`, `end_stamina_avg 0.969`,
  `hard_ok=true`, `coupling_ok 0.915`, `rest_defence_share 1.0`.

### Focused checks

```text
$ python tools/constraints/check.py --domain match-contact --check --plants --oracle scripts/sim/match_engine/match_contact_constraints.gd --print-summary
8 predicates, 8 with tiers, 0 deferred, 16 plants, 3 controls, 0 alloy maps
$ python tools/constraints/check.py --domain pass-volume --check --plants --print-summary
5 predicates, 5 with tiers, 0 deferred, 3 plants, 1 controls, 0 alloy maps
$ python tools/constraints/check.py --domain fouls --check --plants --print-summary
4 predicates, 4 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps
$ python tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.
$ gd-tools test --parallel 4 --timeout 300 $(python tools/ci/select_impacted_tests.py --base origin/main)
471 passed, 0 failed
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (84% vs 80% required)
$ python tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)
```

`lint_no_comments.py`, `lint_docs_words.py`, `lint_tools_hygiene.py`,
`select_impacted_tests.py --check-complete` and `lint_pr_size.py --estimate`
are green. `tests/test_goal_highlights.gd`, `test_match_ai_choices.gd` and
`test_match_laws.gd` also pass after keeping clip intents on the pre-calibration
open cadence. UX layouts are N/A — no screen, panel or control changed.

## Notes

- Calibration record: [DR-20261220-04](dr-20261220-04)
- Wiki rules updated: Open play, Match AI, Pass volume constraints, Design
  Records, Design Changelog.
- Formal predicates: `C-CONTACT-07` (scope `tackle`) and `C-CONTACT-08` (scope
  `duel`), with runtime oracle, planted-fault cases and seeded fuzz.

## Follow-up: the hold reset (PR: https://github.com/waigore/footballsim/pull/2141, record [DR-20261220-05](dr-20261220-05))

After the calibration landed, a three-seed probe of the duel tracker still
showed the backstop resolving ordinary holds: about `9-14` backstops per match
reached the `3.5 s` ceiling while one pair member legally held the ball, and
about `3-4` of them turned into fouls awarded against the challenger
([DR-20261220-05](dr-20261220-05)). The duel tracker now stamps the last touch
clock and resets the exchange once one pair member holds the ball with no
opposing touch for `1.2 s`.

- Seeded probe (seeds 101, 202, 303, `ENG-MUN1 v ENG-MCI1`): owned backstops
  `9-14` per match on main before the fix, `0` after; backstop fouls `3-4`
  per match on main before the fix, `0` after.
- Six-seed full-match survey after the fix: all gates pass — tackles per side
  mean `18.1` (range `14..23`, target `12-25`), mean combined passes `862`
  (target `700-900`), mean goals `2.50`, worst active duel `3.50 s`, recovery
  breaches `0`, contact-oracle breaches `0`.
- Focused checks: `check.py --domain match-contact --check --plants` clean
  (8 predicates, 16 plants), `run_constraints_lint.py` all 35 domains pass,
  `lint_arch.py` OK, `lint_pr_size.py --estimate` under cap, and the impacted
  suite `1193 + 72` tests pass (the two slow suites hit runner contention and
  pass on a quiet rerun).

