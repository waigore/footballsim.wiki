# Evidence — issue #856

- Issue: https://github.com/waigore/footballsim/issues/856
- PRs: https://github.com/waigore/footballsim/pull/893
- Platform(s) exercised: macOS arm64 desktop, 1600x900

## Expected

A side with 7–10 able bodies kicks off short; below seven the fixture is never
played (forfeit 0–3, or a 0–0 void when both are short); a side reduced below
seven mid-match sees the whistle at once with a 3–0 award (or the live lead kept
above 3–0). The report and the briefing name it, and the watched and auto paths
write the same row.

## Proof

### Screenshots

Pre-match briefing: the short club's briefing carries the floor notice and its
gold door reads `FORFEIT` instead of `KICK OFF`.

![Briefing, a forfeit](images/issue856-prematch-floor.png)

Match report: the header names the result `FORFEIT · TOO FEW PLAYERS` and the
report reads the awarded `Fulham 3 – 0 Brentford`.

![Report, a forfeit](images/issue856-hub-short.png)

Match screen: a side reduced below seven is ended at once — the top band and the
break card read `ABANDONED`, and the score is the awarded `3 – 0`.

![Match screen, an abandon](images/issue856-abandon.png)

The same abandon with the HUD hidden, in the follow camera: the scoreboard keeps
the awarded score and reads `ABANDONED`.

![Match HUD hidden, an abandon](images/issue856-hud-follow-abandon.png)

### Logs

```text
BRIEFING notice=Brentford cannot field seven — the fixture is a forfeit. home_short=false away_short=true
REPORT mode=report kind=forfeit
ABANDON aband=true reason=forfeit score=[3, 0] phase=full_time
```

## Notes

- Captures boot the real game on a desktop window, shorten a club's squad to six,
  then read the briefing, the saved report, and a live match reduced to six by
  reds.
- Code: `scripts/sim/shared/match_floor.gd`, `scripts/sim/league/league_floor.gd`,
  the match engine removal paths, the season sim/watch gates, the report writer
  and schema, the report and briefing surfaces, and `tests/test_match_floor.gd`
  (15 cases).
- Formal verification: `C-LINEUP-02`/`C-LINEUP-05` (lineup) and
  `C-PHASE-12`/`C-PHASE-13` (match-phase) at tiers A, B and C; Alloy tiers run
  clean (`lineup` 5 variants, `match_phase` 16 variants caught).
