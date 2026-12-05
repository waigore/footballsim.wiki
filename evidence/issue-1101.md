# Evidence — issue #1101

- Issue: https://github.com/waigore/footballsim/issues/1101
- Parent: #1100 (day-by-day clock)
- PRs: https://github.com/waigore/footballsim/pull/1168 (merged as a770bd1f) — core clock, save
  refusal, wizard, System and rules; https://github.com/waigore/footballsim/pull/1177 — this run
  closes the retired tool surface #1168 left behind; https://github.com/waigore/footballsim/pull/1178
  drops the dead `adv:` wizard prefix the retirement left in a test and a tool.
- Platform(s) exercised: Linux desktop headless test harness. The retired mode lives only in
  developer tools and headless suites, so no windowed pass is required for this slice.

## Expected

League time always steps one calendar day. No create path, settings path, rules row or tool can
select `fixture_days`; the new save schema carries no advance mode; a save written before the
change refuses to open with a clear message and a new-save prompt; the two mode-parity suites and
the market tools' `--mode` flag are gone.

## Proof

### The `ai` verb was broken on main

On `main` (`91bec670`) the `ai` market verb failed to load, because it still read
`LeagueRules.ADVANCE_MODES`, which #1168 deleted:

```text
SCRIPT ERROR: Parse Error: Identifier "MarketSandbox" not declared in the current scope.
SCRIPT ERROR: Parse Error: Cannot find member "ADVANCE_MODES" in base "LeagueRules".
  (at res://tools/market_sim/ai.gd:20)
```

After this change the same verb loads, runs its season and reports isolation:

```text
$ tools/market_sim.sh ai --clubs 6 --days 5
ai: 20 clubs, 5 days, 0 deals signed, 0 wars, fingerprint 3905833531
market_sim ai: ok=false isolated=true
```

### No tool can select the retired mode

`tools/market_sim/ai.gd`, `fuzz.gd` and `sandbox.gd` no longer carry `--mode`, `ADVANCE_MODES`,
`fixture_days` or `every_day`; `tools/check_market_fuzz.py` no longer runs the two-mode parity
check; and `docs/market-sim.md` no longer documents `--mode`. A new guard,
`test_no_verb_can_select_the_retired_advance_mode`, scans every registered verb and the sandbox for
the retired tokens and fails if any reappears.

### Fuzz gate (determinism, replay, budget)

```text
$ python tools/check_market_fuzz.py
fuzz: deterministic, plant replays at step 3, bench 61323 ms
```

### Suites

```text
gd-tools test --coverage tests/test_market_ai.gd tests/test_market_fuzz.gd \
  tests/test_market_permit.gd tests/test_market_permit_ui.gd tests/test_market_registration.gd
[OK] All 55 test(s) passed.
```

The two mode-parity suites are gone: `test_market_ai.gd` no longer loops both mode snapshots (one
pristine world now) and keeps a full-season determinism check in their place;
`test_market_fuzz.gd` drops `test_both_tick_modes_agree`. The `ai` and `fuzz` verbs lost their
`mode` output key, and the `ai` allowlist drops the now-unread `LeagueRules`.

### Constraints

```text
$ python tools/check_season_advance_constraints.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_market_constraints.py --check --plants --print-summary
70 predicates, 70 with tiers, 0 deferred, 64 plants, 1 controls, 38 alloy maps
```

C-ADV-06 ("No live advance mode remains in the rules row or the save meta") is unchanged and still
green; the market registry is unaffected by the tool cleanup.

## Notes

The wiki follow-ups named on the issue (Simulation rules, Market AI, Multi-season, UX — League
season) were already moved to day-by-day-only in #1168; [Season](season) states "Day by day,
always". The core clock, the schema-24 save refusal and the season-advance formal domain are
unchanged by this run — this slice only removes the mode from the developer tool surface and its
docs.
