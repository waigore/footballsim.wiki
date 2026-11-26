# Evidence — issue #238

- Issue: https://github.com/waigore/footballsim/issues/238
- PRs: https://github.com/waigore/footballsim/pull/247 (open)
- Platform(s) exercised: headless engine at fixed seeds; HUD rendered at desktop
  1600x900 and handset 411 dp design metrics

## Expected

A level match in a competition that needs a winner plays extra time and, if
still level, a penalty shootout; the watched and leftover paths both finish;
outcomes are deterministic from the match seed; the broadcast names the extra
periods and the shootout; the wiki Match page is updated.

## Proof

### A real 120-minute tie (headless probe, seed 4242)

The probe played regulation, forced the 90-minute score level to enter extra
time, then ran the second half of the decider lane to the whistle:

```text
et_break reached=true clock=5656.8166666685 score=[1, 1]
step=20000 phase=play half=3 clock=5990.14 added=[169.5, 256.8, 21.47, 0.0]
step=40000 phase=play half=4 clock=6323.48 added=[169.5, 256.8, 21.47, 32.03]
step=60000 phase=play half=4 clock=6656.81
step=80000 phase=play half=4 clock=6990.14
done phase=full_time clock=7232.05 score=[1, 1] pens=[4, 5] winner=1 kicks=12
tail=["Saved! J. Doku is denied.", "N. O'Reilly scores.",
      "MCI win the shootout 5-4.",
      "Full time: MCI 1-1 MCI. MCI win 5-4 on penalties."]
```

Both extra periods ran (clock 5400–6300, 6300–7200), each with its own added
time; the shootout took 12 kicks and named a winner. The match score stayed
`1-1` and the tally lives in `shootout_score`.

### Tests

The new decider suite covers the life cycle and the state it leaves:

```text
gd-tools test tests/test_extra_time.gd
12 passed, 0 failed

gd-tools test tests/test_extra_time.gd tests/test_hud_chrome.gd tests/test_match_laws.gd
45 passed, 0 failed
```

Impacted suites (tier 1 selection) all pass; the patch coverage gate reports
90% against the 80% floor. The suite includes:

- a level tie enters `et_break`, a decisive one ends at 90, and a match without
  the rule still allows a draw;
- both extra periods, then `shootout`, then `full_time` with a winner;
- the same seed settles the same shootout (score, kick count, winner);
- a three-goal lead with three kicks left is decided early;
- `run_to_full_time()` finishes a leftover shootout without moving the clock;
- the clock reads `100:00`, `105:00 +00:01`, `116:40` and `PENALTIES`;
- a snapshot taken mid-shootout restores the phase, tally, kicks and order.

### Broadcast cards

`test_hud_chrome.gd` draws the extra-time break card and the shootout card at
phone metrics and a full-time card with `PENS 4 – 3` at desktop metrics. The
static lines are pinned too (`EXTRA TIME`, `PENALTIES`, `EXTRA TIME STARTS
SHORTLY`, `PENALTIES DECIDE IT`).

## Notes

- Wiki follow-up done: Match page now lists extra time and shootouts in scope,
  documents the two periods, the shootout procedure, the extra added-time
  windows, the phases and the determinism rule; DR-20261126-12 records the
  decision.
- The rule is opt-in (`requires_winner`), so Premier League and La Liga draws
  and old saves are unchanged.
- Status: in progress until PR #247 is merged.
