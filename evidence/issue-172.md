# Evidence — issue #172

- Issue: https://github.com/waigore/footballsim/issues/172 (container; tools
  #173, retune #174, skill #175)
- PRs: [#181](https://github.com/waigore/footballsim/pull/181) — merged
  (3942e2d); envelope, calibration tools and the retune;
  [#182](https://github.com/waigore/footballsim/pull/182) — merged (8bfd347),
  `calibrate-poisson-model` skill.
- Platform exercised: macOS desktop, headless Godot 4.7.2; no physics render, no UI.
- Design: [DR-20261125-19](dr-20261125-19).

## Expected

- AUTO seasons sit inside the last-10 PL scoring envelope — no 50+ GF in ~15
  games for a top club as the normal case.
- Extreme blowouts (margin ≥ 3) are tamped down against the old model.
- Home / draw / away stays close to the pre-tune mix.
- Envelope data is in-repo and names its seasons; λ audit + Monte Carlo run
  without the physics engine or UI, in about a minute or less, on fixed seeds.
- The report prints H/D/A drift next to the scoring bands, and fails a candidate
  that reshapes 1X2.
- Wiki `poisson-model` retargeted to the envelope; physics retune noted as a
  separate follow-up.

## Proof

### The calibration gate

`godot --headless --path . --script res://tools/poisson_calibrate.gd`, default
20 seasons, seed 7000, 7600 sampled matches, 0.6 s:

```text
Poisson calibration — 20 seasons, seed 7000, 7600 matches
model   home_xg=1.35 away_xg=1.16 attack=0.98 defence=0.98 rho=0.08
λ       2.74 goals a game from expected goals (chance model, not sampled)
time    0.6s

λ audit (clear weather)
  MCI v IPS   λ 2.46 - 0.63   H/D/A 0.78 / 0.14 / 0.08
  MCI v MUN   λ 1.84 - 0.84   H/D/A 0.62 / 0.21 / 0.18
  MCI v ARS   λ 0.95 - 1.64   H/D/A 0.23 / 0.23 / 0.55
  MCI v MCI   λ 1.29 - 1.11   H/D/A 0.42 / 0.25 / 0.33
  IPS v MCI   λ 0.73 - 2.12   H/D/A 0.12 / 0.17 / 0.70
Last-10 PL envelope — football-data.co.uk Premier League full-time results (E0.csv), 10 seasons, 3800 matches
  metric                           model   envelope             verdict
  goals per game                    2.77   2.68 .. 3.28         PASS
  home share of goals              0.535   0.502 .. 0.573       PASS
  champion GF (mean)                 101   68 .. 106            PASS
  champion best 15 GF (mean)          47   32 .. 51             PASS
  blowout rate (margin 3+)         0.201   0.158 .. 0.205       PASS
  home share vs pre-tune           0.438   0.421 .. 0.461       PASS
  draw share vs pre-tune           0.202   0.169 .. 0.209       PASS
  away share vs pre-tune           0.360   0.351 .. 0.391       PASS

PASS: 8 of 8 gates passed
```

The frozen pre-tune constants fail the same gates, which is what gives the
envelope teeth — `-- 20 7000 home_xg=1.65 away_xg=1.45
attack_elasticity=1.15 defence_elasticity=1.15 rho=-0.10`:

```text
  goals per game                    3.54   2.68 .. 3.28         FAIL
  champion GF (mean)                 140   68 .. 106            FAIL
  champion best 15 GF (mean)          63   32 .. 51             FAIL
  blowout rate (margin 3+)         0.294   0.158 .. 0.205       FAIL
FAIL: 4 of 8 gates passed
```

`MCI v IPS` at those constants is `λ 3.34 – 0.71`; a 140-goal champion is the
"52 goals in 15 games" shape the owner reported.

Same candidate at other seeds and lengths (all 8/8): seed 9000 (2.72 gpg,
champion 96), seed 12345 (2.75, champion 92), 10 seasons (2.78), 40 seasons (2.76).

### A real AUTO season, before and after

The same generated save (seed 20260701), driven through `LeagueSeason.create` +
`advance()` to a completed 380-match season — the path a player's CONTINUE takes,
where `_sim_fixture` calls `PoissonModel.sample()`:

| Metric | Before (3.43 goals a game) | After | Last-10 PL band |
|--------|---------------------------|-------|-----------------|
| Goals per game | 3.43 | 2.63 | 2.68 – 3.28 |
| Home share of goals | 0.535 | 0.533 | 0.502 – 0.573 |
| Home / draw / away | .442 / .195 / .363 | .429 / .208 / .363 | pre-tune .441 / .189 / .371 |
| Blowout rate (margin ≥ 3) | 0.284 | 0.182 | 0.158 – 0.205 |
| Champion GF | 114 (ARS, 98 pts) | 93 (LIV, 89 pts) | 68 – 106 |
| Champion's best 15 GF | 51 | 43 | 32 – 51 |
| Top-scoring club GF | 129 (LIV) | 93 (LIV) | — |

The old model's top club scored 129 and the champion 114; the retune lands one
season at 93 with a 43-goal best 15-game block. That single season reads 2.63
goals a game — 0.05 under the band's floor and within one season's sampling noise
of the gate's 2.77, which is the reading that is actually gated. No season in
either run, and no 20-season run above, produces a 50-goal 15-game block as the
normal case.

### Envelope data

`data/pl_scoring_envelope.json` holds ten per-season rows (2015-16 … 2024-25,
3800 matches) with goals, home share, champion GF, champion best-15 and blowout
rate, the bands derived from them, the real 1X2 reference, and the frozen
pre-tune baseline (3.54 goals a game, champion 140, blowout 0.294, mix
.441/.189/.371). Source URL and collection date are in the file.

### Tests

```text
gd-tools test tests/test_poisson_model.gd           15/15 (0.75 s)
  includes test_calibration_sits_inside_the_pl_scoring_envelope
gd-tools test <league + engine suites>              97/97 and 80/80
python tools/lint_docs_words.py                     all 12 docs ok
python tools/lint_arch.py                           OK
```

### Physics path

The engine is untouched: its constants did not move. A 2-match probe
(`tests/check_poisson_agreement.gd -- MCI IPS 2 8100`) reads engine xG 3.69 v 0.17
against the new λ 2.46 v 0.63 — the engine now overshoots the model, which is the
retune direction the census follow-up on #172 will close. Dispersion is untouched;
the tier-2 census is not a PR gate.

## Logs

Commands above were run from the repo root with `HOME=/tmp/gdhome` so the shared
Godot user directory could not collide with other checkouts. The season probe was
a throwaway `SceneTree` script; it is not part of the PR.
