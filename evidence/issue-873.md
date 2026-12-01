# Evidence — issue #873

- Issue: https://github.com/waigore/footballsim/issues/873
- Sub-issues: [#874](https://github.com/waigore/footballsim/issues/874) (busy button flip and input lock), [#875](https://github.com/waigore/footballsim/issues/875) (defer or chunk create and continue)
- PRs: pending this run
- Platform(s) exercised: macOS arm64 desktop (1600x900) for the metered
  screenshots; headless (tier 1) for the parity, resume and lifecycle suites.
  The scheduler is engine-side (a `Control._process` pump), so it is the same
  code path on Android and iOS; touch input is gated by the same busy lock.

## Expected

`CREATE SEASON`, `CONTINUE` and every `BACK` show a busy state and block other
league input until the action finishes; input and normal labels always restore
when it ends (including errors); the heavy create/Continue work is deferred or
chunked so the busy feedback stays live on a long wait (all leagues enabled).

The measured cost on this checkout (11 competitions, seed 1200): create 9.6 s,
Continue a 108-fixture day 17.3 s. A loading label alone does nothing if the
main thread blocks for nine seconds, so the work is time-sliced, not a blocking
call.

## Proof

### Screenshots

Busy `CONTINUE` mid-day, with a live fixture count and the door disabled:

![Busy CONTINUE on the hub](images/ux-20261202-l-busy-continue-1600.png)

Busy `CREATE SEASON` mid-build, with a live competition count:

![Busy CREATE SEASON on the New League wizard](images/ux-20261202-l-busy-create-1600.png)

The idle hub right before the press, for contrast — `CONTINUE` reads normally:

![Idle hub](images/ux-20261202-l-hub-idle-1600.png)

### Logs

Stepped-vs-synchronous parity, resume and save hygiene
(`tests/test_league_chunked_work.gd`):

```text
$ gd-tools test tests/test_league_chunked_work.gd
[OK] All 5 test(s) passed.
```

Busy lifecycle on the screen (`tests/test_league_doors.gd`): the pressed door
flips, a second press and another door do nothing, the label and input come back
on success and on failure, `BACK` is swallowed while busy:

```text
$ gd-tools test tests/test_league_doors.gd
[OK] All 25 test(s) passed.
```

Both e2e smoke legs still pass, and the all-league Continue wall stays far inside
its budget (4 Continues over a 24-day window, all 361 due fixtures played):

```text
$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE OK ENG-MUN1 0-2 ENG-MCI1 seed=1000 ticks=334551 wall=41.1s
$ godot --headless --path . --script res://tools/smoke/all_leagues.gd
SMOKE2 OK leagues=11 start=2026-08-08 end=2026-09-01 days=24 steps=4 played=361 wall=6.7s
```

Patch coverage over the 62 impacted suites:

```text
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (83% vs 80% required)
```

## Notes

- `LeagueBusyJob` (`scripts/sim/shared/`) is the time-sliced stepper: an ordered
  step list, `step(budget_usec)`, `run_to_end()`, and `done` / `total` /
  `failed` / `error` / `result`. A negative budget means "no budget", mirroring
  `MatchEngineClock.run_to_full_time(-1)`.
- `LeagueSeasonBoot.begin_create` and `LeagueSeason.begin_advance` return a job;
  `LeagueSeason.create` and `advance()` run the same job to the end, so the 129
  test and `tools/*` call sites keep working untouched. Only the two UI doors and
  the screen change.
- Create writes the save meta status as `building`; the load list skips and
  removes any `building` save it finds, so a failed or interrupted create never
  offers a half-built season. Each fixture still commits in its own transaction,
  so an interrupted Continue reopens and finishes the same day.
- `LeagueWork` pumps one step per frame at a 12 ms budget from the screen's
  `_process`, repainting at most every 250 ms and only when the count changes.
- The wiki follow-up from both sub-issues is in
  [UX — League season](ux/league-season): the busy doors, the chunked work and
  the restore guarantee.
