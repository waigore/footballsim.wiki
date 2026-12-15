# Evidence — issue #1697

- Issue: https://github.com/waigore/footballsim/issues/1697
- Design: [DR-20261215-02](../dr-20261215-02)
- PRs: https://github.com/waigore/footballsim/pull/1777 (merged, `8fc95a31`) ·
  https://github.com/waigore/footballsim/pull/1780 (merged, `1a62bf3e`)
- Platform(s) exercised: Linux headless (Godot 4.7.2). The match engine and the
  pass counters are shared by desktop and mobile; no UI or export path changed.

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
| p10 combined attempts | 841.9 | 700–860 |
| p50 combined attempts | 881.5 | 700–900 |
| p90 combined attempts | 959.2 | 860–1100 |
| Combined 1000+ | 0 of 40 | ≤3 |
| Unfinished | 0 | 0 |

Sorted sample: 758, 835, 836, 841, 842, 849, 852, 860, 862, 862, 862, 865, 867,
868, 870, 873, 875, 876, 877, 880, 883, 883, 885, 888, 888, 894, 894, 900, 901,
912, 922, 922, 927, 931, 942, 959, 961, 962, 966, 976. Mean 887.6, min 758, max
976, so the high tail is rare and no mid-match clamp exists.

Live support in the same sample: 15.05 shots and 2.35 goals a match. The
movement evaluator and Poisson scoring smoke pass (`ai-bench-report` green on
both PRs).

Every shard passed its own gate:

| Shard | Seeds | p10 | p50 | p90 | 1000+ | Gate |
|-------|-------|-----|-----|-----|-------|------|
| A | 20000–20009 | 840 | 868 | 891 | 0 | all pass |
| B | 20010–20019 | 852 | 891 | 926 | 0 | all pass |
| C | 20020–20029 | 834 | 898 | 967 | 0 | all pass |
| D | 20030–20039 | 858 | 886 | 932 | 0 | all pass |

The first merged pass (#1777) landed at p10 866.2 / p50 903.5 — just over the
bands. #1780 raised the base cadence scale from 2.00 to 2.08 with the 1.50
midfield pass bar unchanged, which centred the pooled sample above.

## Checks

- `python tools/constraints/check.py --domain pass-volume --check --print-summary`
  — 5 predicates, 5 with tiers, 0 deferred; prose mirror matches.
- `python tools/constraints/check.py --domain pass-volume --plants --print-summary`
  — 3 plants, 1 control, all tier-A counter defects caught.
- `python tools/constraints/check.py --domain pass-volume --oracle scripts/sim/match_engine/pass_volume_constraints.gd`
  — the oracle's deferral table matches the registry.
- `python tools/constraints/check.py --all --check` — 32 registries, 330 facts,
  0 pending.
- `gd-tools test tests/test_pass_volume_constraints.gd` — 11 tests: envelope
  source and bands, cadence monotonicity and live-tempo wiring, the calibrated
  midfield/final-third pass bars, monotone uncapped counter, all plants,
  percentile and U-shape/tail gates.
- `tests/test_poisson_model.gd` — 28 tests pass, so the Poisson / scoring
  envelope is unchanged.
- `ai-bench-report` — movement bands and the Poisson scoring smoke pass on both
  PRs.
- `arch-lint` (including RUB-P3-04 / rubric-test rules), `no-comments-lint`,
  `tools-hygiene`, `dupes`, `dep-graph --check-complete` and
  `lint_pr_size --estimate` all pass.

## Status

Merged in #1777 and #1780. Wiki follow-up (Match AI cadence line replaced,
Open play pass volume, Pass volume constraints, DR-20261215-02) is pushed. Issue
#1697 is marked `resolved` and left open for review.
