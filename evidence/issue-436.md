# Evidence — issue #436

- Issue: https://github.com/waigore/footballsim/issues/436
- PRs: https://github.com/waigore/footballsim/pull/482 (merged)
- Platform(s) exercised: headless Linux (the desktop CI runtime). The sim is platform-agnostic; the player-facing Europe surfaces are tracked in #437.

## Expected

From the issue: the full UEFA 2026/27 path for the Champions League, Europa League and Conference League runs on the shared season clock — qualifying with both paths and the drops between competitions, deterministic seeded draws, a 36-club league phase (8 matches in the UCL and UEL, 6 in the UECL), and knockouts through the final — with the league phase, the drops and the winners matching [UEFA club competitions](uefa).

## Proof

### Logs

The season suite boots a save with Europe on, advances it to completion and checks the documented shape.

```text
$ gd-tools test tests/test_uefa_season.gd
6 passed, 0 failed

tier-1 on PR #482 (impacted suites + patch coverage):
501 passed, 0 failed
```

The rules checks added to the full-season test failed on `main` before the fix and pass after it:

```text
before  UCL: ENG-MUN1 played 15 league-phase matches
before  UCL: FRA-LEN1 played 16 league-phase matches
before  UEL: ESP-RSO1 played 18 league-phase matches
before  UCL R16 tie 0: the higher seed does not host the second leg
before  UCL SF tie 1: the higher seed does not host the second leg
after   every continental table club has 8 league-phase matches (6 in the UECL)
after   every knockout tie hosts its second leg at the higher seed
```

### What the fix changed

| Defect | Effect | Fix |
|--------|--------|-----|
| Qualifying and knockout fixtures were tallied into the 36-club league table | Clubs finished the season on 10–21 "league" matches, and the polluted table seeded the round of 16 — a knockout play-off winner could take a seeded place | Only league-phase fixtures feed a continental table, in the live record and in `LeagueStandings.recompute` |
| Knockout ties were installed with the seeded club hosting the first leg | The better seed played the second leg away, against the rules page | Every pair is oriented by league-phase place: the worse seed hosts the first leg, the better seed hosts the second (and the final) |

## Notes

- The acceptance checks now asserted by `tests/test_uefa_season.gd`: three competitions boot on the shared clock; first qualifying rounds draw; the league phase is 36 clubs playing 8 (UECL 6) matches; the league table counts only league-phase matches; the knockout play-off pairs 9th–16th with 17th–24th; the round of 16 pairs a top-eight club with a play-off winner; the higher seed hosts the second leg of every two-legged round and is the final's home side; a full season crowns three winners; a lost tie drops into the competition below; the same seed draws the same fixtures.
- The draw ceremony's pots and reveal order are derived from the league-phase places and the stored ties, so the UX work in #437 reads them without a new sim table.
- Remaining player-facing work (Europe hub, tables, bracket, calendar, wizard toggle, animated draw) is #437; the sim side is complete.
