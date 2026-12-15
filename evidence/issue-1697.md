# Evidence — issue #1697

- Issue: https://github.com/waigore/footballsim/issues/1697
- Design: [DR-20261215-02](../dr-20261215-02)
- PR: https://github.com/waigore/footballsim/pull/1777
- Platform(s) exercised: Linux headless (Godot 4.7.2). The match engine and
  the pass counters are shared by desktop and mobile; no UI or export path
  changed.

## Expected

Full-match combined pass attempts (both teams, regulation 90 minutes plus added
time) sit in the calibrated envelope: typical `700–900`, p10 and p90 inside the
soft bands, and 1000+ in at most 3 of a 40-match seeded sample. The decide
cadence is one law scaled by the live tempo knob and by pressure, the same
cooldown starts on receipt so one-touch chains cannot bypass it, and the attempt
counter stays a monotone, uncapped tally. MATCH STATS PASSES still reads the
existing completed/attempts counters.

## Proof

`tools/sim/pass_volume.gd` plays real headless league matches over the
ten-fixture Premier League round:

```bash
godot --headless --path . --script res://tools/sim/pass_volume.gd -- 40 20000
```

The 40 seeds `20000–20039` were run as four 10-match shards on this machine
(each shard is the same seed→fixture mapping as the single 40-run) and pooled:

| Row | Value | Gate |
|-----|-------|------|
| p10 combined attempts | 834.7 | 700–860 |
| p50 combined attempts | 879.5 | 700–900 |
| p90 combined attempts | 949.7 | 860–1100 |
| Combined 1000+ | 0 of 40 | ≤3 |
| Unfinished | 0 | 0 |

Sorted sample: 800, 804, 827, 832, 835, 838, 841, 844, 846, 849, 850, 852, 854,
857, 859, 860, 863, 864, 871, 876, 883, 884, 886, 890, 894, 898, 910, 911, 915,
920, 927, 931, 943, 945, 945, 949, 956, 964, 981, 986. Mean 886.0, max 986, so
the high tail is rare and no mid-match clamp exists.

Live support in the same sample: 8.97 shots and 1.90 goals a match.

Every shard passed its own gate:

| Shard | Seeds | p10 | p50 | p90 | 1000+ | Gate |
|-------|-------|-----|-----|-----|-------|------|
| A | 20000–20009 | 837 | 902 | 982 | 0 | passes but pooled below |
| B | 20010–20019 | 852 | 862 | 915 | 0 | all pass |
| C | 20020–20029 | 837 | 888 | 945 | 0 | all pass |
| D | 20030–20039 | 829 | 870 | 957 | 0 | all pass |

The pooled sample passes every row; shard A's own median of 902 is why the
pooled figure, not a single shard, is the gate.

## Checks

- `python tools/constraints/check.py --domain pass-volume --check --print-summary`
  — 5 predicates, 5 with tiers, 0 deferred; prose mirror matches.
- `python tools/constraints/check.py --domain pass-volume --plants --print-summary`
  — 3 plants, 1 control, all tier-A counter defects caught.
- `python tools/constraints/check.py --domain pass-volume --oracle scripts/sim/match_engine/pass_volume_constraints.gd`
  — the oracle's deferral table matches the registry.
- `python tools/constraints/check.py --all --check` — 32 registries, 330 facts,
  0 pending.
- `gd-tools test tests/test_pass_volume_constraints.gd` — 10 tests: envelope
  source and bands, cadence monotonicity and live-tempo wiring, monotone
  uncapped counter, all plants, percentile and U-shape/tail gates.
- `tests/test_poisson_model.gd` — 28 tests pass, so the Poisson / scoring
  envelope is unchanged.
- Impacted suite — 636 tests pass.
- `arch-lint`, `no-comments-lint`, `tools-hygiene`, `dupes`,
  `dep-graph --check-complete` and `lint_pr_size --estimate` all pass.

## Status

PR #1777 open with squash auto-merge armed; awaiting required checks. The wiki
follow-up (Match AI cadence line, Open play pass volume, Pass volume
constraints, DR-20261215-02) is pushed separately.
