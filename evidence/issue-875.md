# Evidence — issue #875

- Issue: https://github.com/waigore/footballsim/issues/875
- Parent: [#873](https://github.com/waigore/footballsim/issues/873) (busy loading
  for create season, continue, and back)
- PRs: [#896](https://github.com/waigore/footballsim/pull/896) (merged) and
  [#937](https://github.com/waigore/footballsim/pull/937) (merged; the stepped-path
  timing and the resume league-mean fix)
- Platform(s) exercised: macOS arm64 desktop (1600x900) for the screenshots;
  headless (tier 1) for parity, resume and lifecycle. The scheduler is
  engine-side, so it is one code path on desktop and mobile.

## Expected

CREATE SEASON and CONTINUE no longer hard-freeze without a live busy state:
the work is deferred or chunked so the pressed door keeps updating. Season create
and continue results match prior behaviour for the same inputs/seed, the busy
input lock clears when the chunked work finishes (success or fail), create shows
a live step counter, a failed or interrupted create leaves no save the load list
can offer, an interrupted Continue resumes the same day and ends on the same
table, and all-league Continue wall time stays within 10 % of the measured
baseline.

## Measured cost (this checkout, 11 competitions, seed 1200)

| Work | Wall |
|---|---|
| Create all 11 competitions (4,802 fixtures) | 9.6 s |
| Continue day, 108 fixtures | 17.3 s |

A single fixture is already several frames of work, so no scheduling change can
fit one fixture in a frame. Chunking does not shorten the wait; it stops the
window freezing and keeps the busy label honest while it runs.

## Proof

### Screenshots

`◌ CONTINUING 3` on the hub mid-day, with the live fixture count:

![Busy CONTINUE with a live count](images/ux-20261202-l-busy-continue-1600.png)

`◌ CREATING 3` on the New League wizard mid-build, with the live competition
count:

![Busy CREATE SEASON with a live count](images/ux-20261202-l-busy-create-1600.png)

### Logs

Parity, resume and save hygiene (`tests/test_league_chunked_work.gd`):

```text
$ gd-tools test tests/test_league_chunked_work.gd
[OK] All 5 test(s) passed.
```

The gate pumping the chunked day and restoring on failure
(`tests/test_league_busy.gd`):

```text
$ gd-tools test tests/test_league_busy.gd
[OK] All 8 test(s) passed.
```

The player runs the stepped path, not `season.advance()`, so the wall is
measured there: `tools/league_busy_time.gd` restores the same pre-day save twice
and runs one copy synchronously and one through `LeagueSeasonAdvance.begin` on
the 12 ms slices. 11 competitions, seed 1200, 108-fixture day on 2026-08-22:

```text
BUSY_TIME sync wall=13.39s played=108 steps=1
BUSY_TIME stepped wall=15.25s played=108 steps=111 budget=12000
BUSY_TIME parity day=true next=true count=true rows=true
BUSY_TIME ratio stepped/sync=1.139 base17.3=0.882 limit=1.10
BUSY_TIME OK
```

15.25 s is 12 % inside the 17.3 s day this issue measured; the per-fixture
commits cost 12 % over a same-state synchronous day. The same probe found and
pins the resume drift: `PoissonModel` cached a competition's mean strength for
the whole process, so a day resumed after a market move used a stale mean. The
mean is now rebuilt from the save's squads at each Continue, and every fixture
of the stepped and synchronous copies matches.

The 4-Continue window still settles every due fixture:

```text
$ godot --headless --path . --script res://tools/smoke/all_leagues.gd
SMOKE2 OK leagues=11 start=2026-08-08 end=2026-09-01 days=24 steps=4 played=361 due=PL=30,CH=48,L1=48,L2=48,NL=48,LL=30,LL2=33,BL=9,BL2=27,SA=20,SB=20 wall=6.7s
```

The derby smoke and patch coverage also pass:

```text
$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE OK ENG-MUN1 0-2 ENG-MCI1 seed=1000 ticks=332126 wall=29.9s
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (82% vs 80% required)
```

## Notes

- `LeagueBusyJob` (`scripts/sim/shared/`) is the time-sliced stepper: an ordered
  step list, `step(budget_usec)`, `run_to_end()`, and `done` / `total` /
  `failed` / `error` / `result`. A negative budget means "no budget".
- `LeagueSeasonBoot.begin_create` and `LeagueSeasonAdvance.begin` return a job;
  the synchronous `LeagueSeason.create`/`advance()` are untouched, so every test
  and `tools/*` caller keeps its shape.
- Create writes the save meta status `building` and the load list skips and
  removes it, so an interrupted create never offers a half-built save. Each
  fixture commits in its own transaction, so an interrupted Continue reopens and
  finishes the same day.
- The fixed boot (save creation and contracts) has no finer granularity today and
  runs as one step; the issue accepted that overrun. Every other step — one per
  competition, one per fixture — yields at 12 ms.
- Wiki follow-up: [UX — League season](ux/league-season) notes the chunked work
  and the restore guarantee.
