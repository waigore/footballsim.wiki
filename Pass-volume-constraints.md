# Pass volume constraints

The combined-attempt distribution for open play: how many passes both sides
attempt across a regulation match, how rare the 1000-attempt tail must be, how
the attempt counter is allowed to behave, and how the decide cadence tracks the
live tempo knob. The machine view is `data/pass_volume_constraints.json`; the
prose mirror is `data/pass_volume_constraints.md`, so both move in the same
change. The checker
`python tools/constraints/check.py --domain pass-volume --check --print-summary`
fails when an ID is on one side and not the other.

A match means regulation 90 minutes plus added time. The league engine never
plays extra time, so every sampled match is one league match per seed. Attempts
are counted in `pass_ball`, keeper and restart passes included; completions are
claimed on a teammate receiving the ball.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-PASS-01 | Combined full-match attempts have a pooled median inside the 700 to 900 central band, with p10 and p90 inside the envelope's soft bands. | B |
| C-PASS-02 | At most 3 of a 40-match seeded sample reach 1000 combined attempts. | B |
| C-PASS-03 | A team's attempt counter never falls and never sits below its completion count, so it is monotone and uncapped. | A |
| C-PASS-04 | The envelope file exists with its pass-count source, link, and p10/p50/p90 bands. | A |
| C-PASS-05 | The decide cooldown shortens with live tempo and pressure, keeps deep attack no slower than open play, and stays bounded. | A, B |

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | sandbox and tests now; debug builds assert |
| B | Seeded full-match harness | `tools/sim/pass_volume.gd` over 40 seeds |

The two tier-A structural facts ride the runtime oracle at half time and full
time. The distribution and tail facts need a bank of complete matches, so the
calibrated harness plays them and gates the pooled percentiles. Both use the
same `PassVolumeCalibration` read, so the harness and the gate cannot drift.

## Envelope

`data/pl_pass_volume_envelope.json` is sourced from the 2023-24 Premier League
squad passing totals (StatMuse, mirroring FBref): each club's season attempts
divided by 38, then the 380 ordered pairings of those rates give the implied
combined-attempt distribution. The completed-pass series sets the central mass
(pooled p10 592.6, p50 782.5, p90 986.0); the attempt series sets the spread
reference (p10 760.9, p50 940.1, p90 1131.0, 32.1% at 1000+). The calibrated
target keeps the completed central mass with a rarer high tail than the raw
attempt series.

| Band | Gate |
|------|------|
| p10 combined attempts | 700 to 860 |
| p50 combined attempts | 700 to 900 |
| p90 combined attempts | 860 to 1100 |
| Combined 1000+ | at most 3 of 40 |
| Unfinished matches | 0 |

The soft p10 and p90 bands stop a centred median alone from passing; a U-shaped
sample fails its p10. The bands span the completed and attempted source
percentiles, widened to the match-level spread the engine actually plays. The
tail gate is a rarity check, not a clamp: a high total remains possible, it just
stays rare.

## Decide cadence

`MatchAIPlanning.decide_cadence(tempo, pressure, deep_attack)` is the one
cooldown law:

- base `0.15 s` deep attack × `2.08`, and `0.68 s` open play × `12.0`;
- multiplied by `clamp(1 + (0.5 − tempo) × 0.9, 0.55, 1.60)`, so a higher live
  tempo decides sooner and a lower tempo recycles slower, bounded at both ends;
- multiplied by `1 − 0.18 × pressure`, the existing pressure compression;
- floored at `0.15 s`, with `0–0.12 s` jitter.

At the neutral tempo `0.5` that is `0.31 s` deep and `8.16 s` open; club tempo
`0.54–0.62` puts the open base at `7.3–7.9 s`, before pressure compression. The
same cooldown starts when a player claims the ball, so a one-touch chain cannot
bypass the cadence by deciding instantly on receipt. Pressure compression and
the settled pressure-recycle break are unchanged. Intent-driven goal
re-enactments keep the pre-calibration `2.08` open scale so their clips still
reach the delivery deadline. The longer build-up hold is
paired with a dribble run whose target stretches with the remaining hold and
proactive runs that commit inside `1.6 s` of the next decision, so possession
slows without stalling attacks. The cadence bound is `0.15–12.0 s`.

A pass must beat the dribble score by `1.60` in the middle and defensive thirds.
The final third and cross/through balls keep the pre-tuning bar (`0`), so
attacking combination play, shots and runner passes behave as before while
midfield recycling is cut. Shots and goals are not clamped; the live support
figures print beside the gate, and the Poisson scoring envelope remains the
guard on the scoreline model.

Two heavy-pressure exceptions join the cadence in
[DR-20261219-07](dr-20261219-07): a claim at `pressure ≥ 0.70` caps the initial
receipt wait at `0.35 s` (including a waiting carrier that comes under that
pressure), and `pressure ≥ 0.80` in the middle or defensive thirds drops the
pass-over-dribble margin to `0`, matching the final third. Unpressed play
keeps the law and the `1.60` margin. The build-up and challenge calibration is
recorded in [DR-20261220-04](dr-20261220-04).

## Checker

```bash
python tools/constraints/check.py --domain pass-volume --check --print-summary
python tools/constraints/check.py --domain pass-volume --plants --print-summary
python tools/constraints/check.py --domain pass-volume \
  --oracle scripts/sim/match_engine/pass_volume_constraints.gd
```

Tier A is `PassVolumeConstraints.audit(engine, scope)`, dispatched from the
half-time and full-time clock arms behind the same test-only `enabled` switch as
`match_shape_constraints.gd`, never aborting a release match.

Tier B is the calibrated full-match harness:

```bash
godot --headless --path . --script res://tools/sim/pass_volume.gd -- 40 20000
```

It rotates the ten-fixture Premier League round across the seeds, exits
non-zero when the median, a soft band, or the 1000-attempt tail gate fails, and
prints live shots and goals per match beside the gate.

## For agents

- Registry: `data/pass_volume_constraints.json`; mirror: this page.
- The pre-tuning `0.3–0.55 s` recycle is not the fidelity target.
- Do not carry IDs in `.gd` comments; the registry is the machine view.
- Design: [DR-20261215-02](dr-20261215-02).
