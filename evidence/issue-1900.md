# Evidence — issue #1900

- Issue: https://github.com/waigore/footballsim/issues/1900
- Container: https://github.com/waigore/footballsim/issues/1897
- PRs: https://github.com/waigore/footballsim/pull/2206 (merged), https://github.com/waigore/footballsim/pull/2209 (merged), https://github.com/waigore/footballsim/pull/2210 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS; the sim is shared by desktop and mobile builds.

## Expected

An Austria save settles the pyramid, the matchday-22 full-points 6/6 split with band-locked standings, the Austrian Conference League play-off (cascade for every ÖFB-Cup-winner finish, Qualification Group host in the semi-final, bye club hosting leg one of the final), the four 2. Liga reserve sides with refill to 16, and the 64-club all-in-round-one ÖFB-Cup with no Super Cup. Table order uses the band lock after matchday 22 and the Bundesliga head-to-head chain. The rank-13 UEFA places (`UEL Q3MP = OFC`, `UECL Q2MP #1 = playoff`) refill from live Austrian results after season one. Formal-verification rows list the predicates and the prose mirror matches.

## Proof

### Play-off and live UEFA picks (PR #2206)

- `AustrianEuropePlayoff`: bye = first club 4th–6th that is not the cup winner; semi-final = next such club away at the best club from 7th down (not the cup winner), one leg with extra time and penalties; two-leg final, bye club at home in leg one; the winner takes the UECL slot.
- `EuropePlayoffs` registry (NED, AUT) feeds settle, rollover and projection; `LeagueEuropeEntries` / `LeagueEuropePicks` read `ABL` and the `OFC` UEL slot.

```text
$ gd-tools test tests/test_austria_europe.gd
Total 10  Passed 10  Failed 0
$ gd-tools test --parallel 6 <37 impacted suites vs origin/main>
Total 674  Passed 674  Failed 0
```

### Bundesliga split and tie-breaks (PR #2209)

- `AustrianSplit`: after matchday 22 the table locks into top six and bottom six, each plays a double round robin (10 rounds), points carry in full; no fixture crosses the bands.
- Shared `SplitLock.next_lock` serves the Czech and Austrian splits.
- Austrian chain for `ABL` and `AL2`: points, head-to-head points, head-to-head goal difference, head-to-head goals, goal difference, goals, wins, away wins, away goals, club name.

```text
$ gd-tools test tests/test_austria_split.gd
Total 11  Passed 11  Failed 0
$ gd-tools test --parallel 6 <21 impacted suites>
Total 447  Passed 447  Failed 0
```

### Reserves, swap and ÖFB-Cup (PR #2210)

- `ReserveFloor.AUSTRIA`: a reserve on top passes promotion to the next senior; a senior relegated into the 2. Liga sends its reserve out as SENIOR ENTERED THE TIER; the bottom three drop to the cup stubs; the tier refills to 16 with senior stubs.
- `ABL`↔`AL2` direct swap, one each way.
- ÖFB-Cup: 64 clubs in round one (12 + 12 eligible + 40 stubs), no reserve, no Super Cup.

```text
$ gd-tools test tests/test_austria_reserves.gd
Total 5  Passed 5  Failed 0
$ gd-tools test --parallel 6 <51 impacted suites, split + reserves>
Total 905  Passed 905  Failed 0
```

### Formal verification

- `data/season_geometry_constraints.{json,md}`: C-GEOM-05 (ÖFB-Cup 64 in round one), C-GEOM-08 (Austrian play-off slot), C-GEOM-10 (Austrian reserves), C-GEOM-12 (6/6 split after matchday 22).
- Wiki [Season geometry constraints](../Season-geometry-constraints) rows mirror the repo text.

```text
$ python3 tools/constraints/run_constraints_lint.py      -> OK
$ python3 tools/constraints/domain_season_geometry.py --check -> OK
$ python3 tools/ci/select_impacted_tests.py --check-complete -> graph impact complete
```
