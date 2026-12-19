# Evidence — issue #2078

- Issue: https://github.com/waigore/footballsim/issues/2078
- PR: https://github.com/waigore/footballsim/pull/2104 (merged)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261219-07
- Platform(s) exercised: headless Godot 4.7.2 on macOS (the shared match engine
  runs on desktop and mobile; no platform-specific code or UI changed)

## Expected

A challenge settles within a few seconds: a won tackle is either a clean claim
or a knock-loose that sends the ball away from the beaten carrier, the beaten
carrier cannot touch, claim or tackle during the 0.95 s recovery window, a
pressed carrier can release the ball quickly, and a same-pair duel is stopped by
the 3.0 s backstop and the 3.5 s hard ceiling without inflating tackles or
dispossessions.

## Proof

### Six-seed full-match survey

Command: `godot --headless --path . --script res://tools/sim/duel_survey.gd`

```text
Duel survey - 6 matches, ENG-MUN1 v ENG-MCI1
  seed 101   5666.6s  combined 1343  goals 1-1  fouls  8- 4  tackles 228-170  max-duel 3.50s  max-xfer 4  recovery 1  FAIL
  seed 202   5656.6s  combined 1309  goals 2-4  fouls 10- 8  tackles 244-203  max-duel 3.50s  max-xfer 5  recovery 0  FAIL
  seed 303   5622.2s  combined 1339  goals 0-2  fouls 10- 6  tackles 261-215  max-duel 3.50s  max-xfer 3  recovery 0  FAIL
  seed 404   5619.6s  combined 1287  goals 1-2  fouls  6-11  tackles 246-188  max-duel 3.50s  max-xfer 6  recovery 0  FAIL
  seed 505   5638.6s  combined 1327  goals 1-0  fouls 12- 6  tackles 244-197  max-duel 3.50s  max-xfer 4  recovery 0  FAIL
  seed 606   5678.3s  combined 1315  goals 2-1  fouls 12- 4  tackles 220-187  max-duel 3.50s  max-xfer 4  recovery 0  FAIL

Sample - 6 matches in 326.2s
  worst active duel 3.50s (cap 3.50s), tackles per side 99..261 (target 12..25)
  mean combined passes 1320 (target 700..900), mean goals 2.83
  contact-oracle breaches 0
```

The single recovery marker in seed 101 came from a restart taker who had been
stripped inside the window; the restart selector now skips a locked carrier and
the seed 101 recheck reads `recovery 0`, `max-duel 3.50s`, `contact-oracle
breaches 0`.

```text
  seed 101   5603.4s  combined 1376  goals 1-2  fouls  6- 7  tackles 222-203  max-duel 3.50s  max-xfer 6  recovery 0  FAIL
```

### Focused checks

```text
$ python tools/constraints/check.py --domain match-contact --check --plants --oracle scripts/sim/match_engine/match_contact_constraints.gd --print-summary
8 predicates, 8 with tiers, 0 deferred, 16 plants, 3 controls, 0 alloy maps

$ python tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.

$ gd-tools test --timeout 240 --parallel 4 $(python tools/ci/select_impacted_tests.py --base origin/main)
1189 passed, 0 failed

$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)
```

### Calibration gap

- Pass volume: the quick 20-minute sample projects about `1376` combined
  attempts against the `700–900` envelope.
- Tackles: the six-seed sample reads about `170–261` per side against the
  `12–25` target.
- Scoring smoke: `poisson_goals_ok=false`, `mci_ips_ok=false`
  (`goals_per_game 1.17`, `shots_per_game 37.3`).

These are recorded as open acceptance work; the issue stays on `todo` until the
calibration targets are met.

## Notes

- Design record: [DR-20261219-07](dr-20261219-07)
- Wiki rules updated: Open play, Match AI, Pass volume constraints, Match
  contact constraints.
- Formal predicates added: `C-CONTACT-07` (scope `tackle`) and `C-CONTACT-08`
  (scope `duel`), with runtime oracle, planted-fault cases and seeded fuzz.
- UX layouts are N/A (no screen, panel or control changed).
