# Evidence — issue #806

- Issue: https://github.com/waigore/footballsim/issues/806
- PRs: https://github.com/waigore/footballsim/pull/846 (merged)
- Platform(s) exercised: headless sim (desktop and mobile share the same engine)

## Expected

From the issue: position is judged at the teammate's kick, an offside position on
its own is not an offence, only defined involvement is, a defender's deliberate
play resets the phase but a deflection or save does not, a goal kick, throw-in or
corner cannot produce an offside offence, and the engine names the player and
counts him once with an indirect free kick.

## Proof

### Behaviour (unit and seeded)

The offside laws suite drives each case directly:

```text
tests/test_match_offside.gd
- position needs the opponents' half, past the ball and past the second-last
- a defender past the ball is the second-last (keeper is not assumed last)
- position alone never whistles
- a challenge on the carrier whistles and names him (indirect free kick, one count)
- a rebound from a save stays live
- a defender's claim clears the phase; an attacker's claim keeps it
- goal kick, throw-in and corner are exempt; kick-off and free kick use the test
- one whistle per phase: one player count, one team count, every flag cleared
- the offside event names the player
```

```text
tests/test_match_phase_fuzz.gd drives the five offside plants
(offside_misplaced, offside_position_only, offside_reset_missed,
offside_from_restart, two_whistles) through the tier-B oracle and the seeded
position/involvement sweeps.
```

### Numbers

```text
# match-phase checker --check --plants --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 11 alloy maps

# gd-tools test test_match_offside.gd test_match_phase_fuzz.gd
All 26 test(s) passed.
```

### Design Record and wiki

- [DR-20261201-03](dr-20261201-03) — the offside law.
- [Open play](open-play) carries the position, involvement, reset and restart
  rules; [Match](match) cites the indirect restart and the auto path;
  [Restarts](restarts) notes the indirect offside free kick.

## Notes

The auto resolver is a scoreline model with no phases, so it carries no offside
detail and never invents a call. `C-PHASE-07..11` are proved at all three tiers
(runtime oracle, seeded fuzz, Alloy model). The position model is ground
position, so arms cannot be excluded; the metre margins are clear-daylight
margins, not Law geometry.
