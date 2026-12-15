# Evidence — issue #1791

- Issue: https://github.com/waigore/footballsim/issues/1791
- PRs: merged https://github.com/waigore/footballsim/pull/1793
- Platform(s) exercised: macOS headless Godot 4.7.2, Python 3.11 constraints CLI

## Expected

A keeper's feet possession inside his own penalty area is protected for two
seconds or until release; held-ball protection stays true at runtime; an
illegal contest never transfers the last touch for own-goal credit; and the
keeper does not carry in his six-yard box while near-line scatter stays out of
his goal.

## Proof

### Seeded engine and constraint suites

```text
$ gd-tools test --timeout 240 tests/test_match_phase_constraints.gd tests/test_match_ai_choices.gd
Total 181  Passed 181  Failed 0  Skipped 0

GitHub CI on merged PR #1793: tests, e2e-smoke, constraints-lint and
static-lints passed.
```

The seeded tests cover the protected feet window, the normal tackle returning
after it, release closing it, the runtime hold audit, an illegal-contest touch
not becoming a keeper own goal, six-yard scatter direction at both ends, and
the pressed keeper clearing from his own six-yard box.

### Tier-C model and broken plant

```text
$ python3 tools/formal/alloy_check.py --jar .gd-tools/alloy.jar \
    --model tools/formal/match_phase/model.als \
    --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 33 broken variant(s) caught
```

`C-PHASE-36` (protected feet possession) and the extended `C-PHASE-14` (fair
touch) are declared, asserted, and caught by the new `keeper_feet_stripped`
broken variant.

### E2E smoke

```text
$ godot --headless --path . --script res://tools/e2e/e2e_smoke.gd
SMOKE kickoff ENG-MUN1 v ENG-MCI1 seed=1000
SMOKE half time ENG-MUN1 1-0 ENG-MCI1 clock=45:00 +00:58
SMOKE full time ENG-MUN1 1-1 ENG-MCI1 clock=90:00 +02:52
SMOKE OK ENG-MUN1 1-1 ENG-MCI1 seed=1000 ticks=334352 wall=54.5s
```

### Constraint and lint gates

```text
$ python3 tools/constraints/check.py --domain match_phase --check --print-summary
36 predicates, 36 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --domain match_phase --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 44 plants, 1 controls, 33 alloy maps

$ python3 tools/lint/lint_docs_words.py
All 38 docs ≤ 500 words.

$ python3 tools/lint/lint_no_comments.py
All 929 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

## Notes

- Game wiki updated: [Open play — goalkeeping](open-play#goalkeeping), [Open
  play — assists / own goals](open-play#assists--own-goals), [Restarts](restarts),
  and [Match phase constraints](match-phase-constraints).
- Code PR #1793 is merged; wiki changes and this evidence page are pushed.
  Ready for review.
