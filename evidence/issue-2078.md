# Evidence — issue #2078

- Issue: https://github.com/waigore/footballsim/issues/2078
- PRs: https://github.com/waigore/footballsim/pull/2104 (merged),
  https://github.com/waigore/footballsim/pull/2129 (calibration)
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
start away from the carrier at `4.5–7.0 m/s` on the ground. The earlier PR's
survey read `max-duel 3.50s` and `recovery 0`; the calibration PR keeps those
invariants green while fixing the match totals.

### Final six-seed full-match survey

Command: `godot --headless --path . --script res://tools/sim/duel_survey.gd`

```text
Duel survey - 6 matches, ENG-MUN1 v ENG-MCI1
  seed 101   5690.2s  combined  855  goals 2-3  fouls 13-12  tackles 18-16  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 202   5691.1s  combined  795  goals 2-2  fouls 13-14  tackles 13-22  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 303   5651.5s  combined  815  goals 1-2  fouls 10-12  tackles 14-18  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 404   5683.9s  combined  806  goals 0-0  fouls 16-13  tackles 23-18  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 505   5622.3s  combined  841  goals 0-2  fouls 14- 7  tackles 20-18  max-duel 3.50s  max-xfer 3  recovery 0  PASS
  seed 606   5697.5s  combined  816  goals 2-0  fouls  4- 9  tackles 30-20  max-duel 3.50s  max-xfer 3  recovery 0  PASS

Sample - 6 matches in 313.6s
  worst active duel 3.50s (cap 3.50s), tackles per side mean 19.2 range 13..30 (target 12..25)
  mean combined passes 821 (target 700..900), mean goals 2.67
  contact-oracle breaches 0

All duel-survey gates pass
```

Won-tackle next-possession probe (seed 101, same calibration):

```text
OUTCOME wins=34 clean=19 loose=15 tackler_side_next=31 carrier_back=0 unclaimed=0 carrier_touch_2.5s=0
```

So 31 of 34 won tackles ended with the tackler's side on the ball, the beaten
carrier was never the next owner and never touched within 2.5 s, and every
clean/knock-loose split stayed inside the contact oracle.

### Pass volume, scoring and movement

- 40-seed rotated-fixture full-match sample (same seeds and harness as
  `tools/sim/pass_volume.gd -- 40 20000`, run in parallel):
  `p10 793`, `p50 844`, `p90 915`, mean 851, max 979, 0 matches at 1000+
  (gate: p10 `700–860`, p50 `700–900`, p90 `860–1100`, tail ≤ 3).
- `godot --headless --path . --script res://tools/sim/scoring_smoke.gd`:
  `poisson_goals_ok=true` (`gap 0.201`, `tol 0.525`), `mci_ips_ok=true`,
  `mci_mci_ok=true`, `goals_xg_ok=true`, `goals_per_game 2.83`,
  `shots_per_game 35.0`.
- `python tools/sim/match_movement_eval.py`:
  `passed=true`, `in_band 7/7`, `failures []`; `run_to_pass 0.222`,
  `runs_per_10min 18.4`, `active_runner_share 0.032`, `hard_ok=true`,
  `coupling_ok 0.889`, `rest_defence_share 1.0`, `offsides_per_game 0.875`.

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
$ gd-tools test --parallel 4 --timeout 240 $(python tools/ci/select_impacted_tests.py --base main)
470 passed, 0 failed
$ gd-tools coverage diff --patch --base main --patch-fail-under 80
Patch coverage gate: PASS (91% vs 80% required)
$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)
```

`lint_no_comments.py`, `lint_docs_words.py`, `lint_tools_hygiene.py`,
`select_impacted_tests.py --check-complete` and `lint_pr_size.py --estimate`
are green. UX layouts are N/A — no screen, panel or control changed.

## Notes

- Calibration record: [DR-20261220-04](dr-20261220-04)
- Wiki rules updated: Open play, Match AI, Pass volume constraints, Design
  Records, Design Changelog.
- Formal predicates: `C-CONTACT-07` (scope `tackle`) and `C-CONTACT-08` (scope
  `duel`), with runtime oracle, planted-fault cases and seeded fuzz.
