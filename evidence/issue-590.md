# Evidence — issue #590

- Issue: https://github.com/waigore/footballsim/issues/590
- PRs: merged — [#641](https://github.com/waigore/footballsim/pull/641), [#644](https://github.com/waigore/footballsim/pull/644)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2

## Expected

A check-only runtime oracle that asserts the registry's predicates after a deal
commit, after clearance, at rollover, at a month tick and at bootstrap; plants
prove it catches the two known defects on `main`; a deferred ID refuses to run;
`--bench` stays inside 2 ms for a deal and 400 ms for the world.

## Proof

### Clean sandbox

```text
constraints: 31 predicates, 26 checked, 5 deferred; 0 breaches
market_sim constraints: ok=true isolated=true
```

### Plants

```text
constraints: planted signed_after_commit -> C-MONEY-02 caught
constraints: planted one_shot_amort -> C-AMORT-01 caught
constraints: C-PRIZE-01 is deferred; the check did not run (exit 1)
```

### Bench (best sample; host under load)

```text
constraints --bench: after_deal samples [0.85, 0.885, ... 1.109] ms
constraints --bench: after_deal 0.85 ms, world 23.05 ms
```

### Registry drift

```text
31 predicates, 26 with tiers, 5 deferred
self-test: 8 bad shapes caught, a clean registry and oracle passed
```

### Suite

```text
tests/test_market_constraints.gd — 13 passed, 0 failed
```

`test_world_scan_writes_nothing` fingerprints `club_ledger`, `club_finance`,
`deal`, `player_registration` and `amort_schedule` (count plus rowid sum) around
a world scan and asserts they are unchanged.

## Follow-ups after this evidence

#651 (L6/L8 wage and arrears) extended the same oracle to 29 tiered
predicates with 2 deferred, and #647/#656 updated the sandbox verb table and
the verb's allowlist. On current `main` the suite is 19 tests and
`test_market_constraints`, `test_every_verb_is_registered_and_has_its_own_file`
and `test_every_light_verb_is_byte_identical_on_a_repeat` are green; the counts
quoted above are this level's snapshot.

## Logs

```text
hecked, 5 deferred; 0 breaches
market_sim constraints: ok=true isolated=true
{"breaches":[],"checked":26,"count":0,"deal":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","deferred":5,"ok":true,"plant":"","scope":"world"}

== --plant signed_after_commit ==

constraints: signed deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1 for £10.0M (signed )
constraints: 31 predicates, 26 checked, 5 deferred; 0 breaches
constraints: planted signed_after_commit -> C-MONEY-02 caught
market_sim constraints: ok=true isolated=true
{"after":[{"deal_id":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","detail":"a cash row outlives a deal that is not signed","id":"C-MONEY-02"}],"breaches":[],"caught":true,"checked":26,"count":0,"deal":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","deferred":5,"expected":"C-MONEY-02","ok":true,"plant":"signed_after_commit","planted":"signed_after_commit","scope":"deal"}

== --plant one_shot_amort ==

constraints: signed deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1 for £10.0M (signed )
constraints: 31 predicates, 26 checked, 5 deferred; 0 breaches
constraints: planted one_shot_amort -> C-AMORT-01 caught
market_sim constraints: ok=true isolated=true
{"after":[{"deal_id":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","detail":"1 slices scheduled for 3 years","id":"C-AMORT-01"},{"deal_id":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","detail":"3333333 posted plus 0 live is not the fee 10000001","id":"C-AMORT-03"}],"breaches":[],"caught":true,"checked":26,"count":0,"deal":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","deferred":5,"expected":"C-AMORT-01","ok":true,"plant":"one_shot_amort","planted":"one_shot_amort","scope":"deal"}

== --plant C-PRIZE-01 (deferred) ==

constraints: signed deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1 for £10.0M (signed )
constraints: 31 predicates, 26 checked, 5 deferred; 0 breaches
constraints: C-PRIZE-01 is deferred; the check did not run
market_sim constraints: ok=false isolated=true
{"breaches":[],"checked":26,"count":0,"deal":"deal:3b026c18-615d-5304-bb15-046f57ad49c7:2026-08-20:1","deferred":5,"ok":false,"plant":"C-PRIZE-01","reason":"deferred predicate","scope":"deal"}

== --bench ==
constraints: 31 predicates, 26 checked, 5 deferred; 0 breaches
constraints --bench: after_deal samples [0.85,0.885,0.933,0.976,0.984,0.999,1.012,1.068,1.109] ms
constraints --bench: after_deal 0.85 ms, world 23.05 ms

== registry checker ==
31 predicates, 26 with tiers, 5 deferred
self-test: 8 bad shapes caught, a clean registry and oracle passed

```

## Notes

Every tiered ID has a plant in `tests/test_market_constraints.gd`; the same
scan without the plant is clean, so a check that always reports would fail. The
oracle's `DEFERRED` table equals the registry's, checked in both directions by
`tools/check_market_constraints.py --oracle`. C-FFP-02 became true in the same lane (#637 landed the gate fix first; this
level reads it through `MarketFFP.projected_cost` and `MarketFFP.term`).
