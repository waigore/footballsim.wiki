# Evidence — issue #473

- Issue: https://github.com/waigore/footballsim/issues/473
- PR: https://github.com/waigore/footballsim/pull/585 (merged)
- Platforms exercised: desktop (headless Godot 4.7 on macOS arm64)
- Code: `tools/market_sim/sandbox.gd`, `tools/market_sim/move.gd`,
  `tools/market_sim.gd`, `tools/market_sim.sh`,
  `tests/support/market_fixture.gd`, `tests/test_market_sandbox.gd`
- Design record: [DR-20261128-31](dr-20261128-31) (the sandbox contract)
- Docs: `docs/market-sim.md`

## Expected

Run any one part of the transfer system on its own — contracts, ledger,
windows, the deal pipeline, loans, clauses, clearance, registration, FFP, AI,
youth, news or a mid-season move — from one headless command, without a season
or the UI. Each verb declares a module allowlist and loads only those modules;
`--json` is byte-identical for the same seed and args; `--inject` forces every
failure path and exits non-zero; single-subsystem verbs run in ≤2 s and `ai` in
≤20 s; a shared fixture opens one sandbox per suite; no verb loads a scene, a
view or the match engine. Not player-facing; no wiki rule change.

## Proof

### Every verb runs headless and loads only its allowlist

`MarketSandbox.loaded_modules(verb)` reads the class names a verb's source
names, and the CLI reports whether the set equals the declared allowlist. All
fifteen verbs isolate:

```text
ai isolated=True          news isolated=True
clauses isolated=True     register isolated=True
clearance isolated=True   season isolated=True
contracts isolated=True   ui-fixture isolated=True
deal isolated=True        windows isolated=True
ffp isolated=True         youth isolated=True
ledger isolated=True      loan isolated=True
move isolated=True
```

### The windows verb from one command (`--json`)

```text
$ tools/market_sim.sh windows --date 2026-08-01 --json
{"associations":[{"closes_on":"2026-09-01","code":"FA","country":"ENG","id":"summer","open":true,"opens_on":"2026-06-10","season_label":"2026-27","source":"real","window_id":"2026-27-summer"}, ... ],
 "date":"2026-08-01","fee":{"ok":true,"opens_on":"","reason":"open"},
 "free_agent":{"ok":true,"reason":"free_agent"},"isolated":true,
 "loaded":["FixtureCalendar","MarketWindows"],"ok":true,"open":4,
 "season_label":"2026-27","verb":"windows"}
```

### The move verb keeps both clubs' lines

A mid-season move plays a fixture for the old club, moves the player, plays one
for the new club and asserts a stat line for both plus the history spell, with
no AI or news module loaded (`clubs` carries both, `history` is non-empty):

```text
$ tools/market_sim.sh move --json
{"ok":true,"from":"ENG-ARS1","to":"ENG-AVL1",
 "clubs":["ENG-ARS1","ENG-AVL1"], ... "isolated":true, "verb":"move"}
```

### Injection forces the failure and exits non-zero

```text
$ tools/market_sim.sh deal --inject clearance --json     # exit 1
$ tools/market_sim.sh register --inject permit --json    # exit 1
$ tools/market_sim.sh register --inject list_full --json # exit 1
$ tools/market_sim.sh ffp --inject embargo --json        # exit 1
$ tools/market_sim.sh ffp --inject deduction --json      # exit 1
$ tools/market_sim.sh windows --json                     # exit 0
```

### The gate suite

`tests/test_market_sandbox.gd` covers registration, per-verb isolation, no UI
loaded, determinism for every verb, injection landing, CLI-vs-in-process parity,
per-verb speed budgets and the shared fixture.

```text
$ gd-tools test tests/test_market_sandbox.gd
[OK] All 21 test(s) passed.
```

### Tier-1 selection

The `market` domain maps the sandbox, the CLI, the wrapper and the shared
fixture to the sandbox suite, so a sandbox edit stays inside the five-minute
tier-1 job:

```text
$ python tools/select_impacted_tests.py --base origin/main
tests/test_hud_layout.gd
tests/test_market_sandbox.gd
```

## Notes

All acceptance boxes are asserted by the suite, not by eye. The verbs are
development tooling under `tools/`, excluded from coverage; a player reaches the
same code through the season and the club/player pages. `ffp --inject embargo`
was tightened to force a real breach, since the earlier run only read a
monitored season and proved nothing.
