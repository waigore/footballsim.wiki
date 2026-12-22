# Evidence — issue #2177

- Issue: https://github.com/waigore/footballsim/issues/2177
- PRs: https://github.com/waigore/footballsim/pull/2183, https://github.com/waigore/footballsim/pull/2184, https://github.com/waigore/footballsim/pull/2185 (merged); https://github.com/waigore/footballsim/pull/2191 (merged); https://github.com/waigore/footballsim/pull/2200 (merged)
- Sub-issues: [#2178](evidence/issue-2178), [#2179](evidence/issue-2179), [#2180](evidence/issue-2180), [#2181](evidence/issue-2181)
- Design: [DR-20261221-03](dr-20261221-03) · Constraints: [Match trace constraints](match-trace-constraints)
- Platform(s) exercised: macOS desktop (windowed + headless); mobile through the debug export presets.

## Expected
Debug builds let a playtester freeze any screen, file a keyed incident and let
an agent fetch it over a local bridge. On the live match the game records a
zero-perturbation trace of every simulated action plus 10 Hz kinematics,
attaches a trace window to match incidents and serves live match state and
trace queries.

## Proof
### Match trace (container slice, PR #2185)
```text
$ godot --headless --path . --script res://tools/sim/match_trace.gd -- 2 31000
  ENG-MUN1 v ENG-MCI1  seed 31000  entries 7677  frames 56620  full time  ok
  ENG-ARS1 v ENG-LIV1  seed 31001  entries 8238  frames 56234  full time  ok
Match trace: 2 of 2 matches clean

$ python tools/constraints/check.py --domain match-trace --check --print-summary
3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/constraints/check.py --domain match-trace --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 9 plants, 1 controls, 0 alloy maps
```

Formal verification: C-TRACE-01 zero perturbation (seeded run pairs with
tracing on vs off end bit-identical), C-TRACE-02 ledger parity, C-TRACE-03
frame fidelity. Tier A oracle `MatchTraceConstraints.audit`; tier B seeded
fuzz in `tests/test_match_trace_constraints.gd` plus the harness above.

Sample timeline lines from a match incident:

```text
00:49 tackle (miss) MUN #30 B. Šeško on MCI #33 N. O'Reilly chance=0.02 roll=0.78 @(68.7,21.0)
00:52 tackle (miss) MUN #30 B. Šeško on MCI #33 N. O'Reilly chance=0.01 roll=0.05 @(54.1,20.4)
```

![Match incident key with trace](images/issue-2180-match-key.png)

Capture during a live highlight replay anchors the trace window on the
displayed replay clock (38:16 → `since_clock` 2266.93, `until_clock` 2298.93),
not the live head 1.5 s+ ahead (2304.78). Screens exercised: menu, league
wizard, wiki, live match and live replay ([evidence/issue-2180](evidence/issue-2180)).

![Replay capture](images/issue-2180-replay.png)

### Wiki
[DR-20261221-03](dr-20261221-03), Design Records, Design Changelog,
[Match](match) (Debug trace), [UX](ux) (Debug mode),
[Match trace constraints](match-trace-constraints),
[Constraints registry](Constraints-registry).

## Notes
Release builds create nothing. Debug how-to: `docs/debug-mode.md` in the game repo. All four sub-issues (#2178, #2179, #2180, #2181) are closed. Hands-on Android and iOS device + bridge verification are tracked separately in #2236 and #2237.
