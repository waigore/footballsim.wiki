# Evidence — issue #1279

- Issue: https://github.com/waigore/footballsim/issues/1279
- PRs: [#1315](https://github.com/waigore/footballsim/pull/1315) — merged `402b8ccd`
- Platform(s) exercised: macOS 27.2.1 (Apple M5), Godot 4.7.2 — the real game scene at 1600×900, a generated Premier League season, an 8-day `ADVANCE TO DATE`.
- Playtest finding: F5 on [ux-playtest-20261206](ux-playtest-20261206).

## Expected

After `ADVANCE TO DATE` settles one or more fixtures, the player gets a RESULTS-style roundup of what was played before returning to the calendar/hub. A truly empty clock day may still use the existing "No fixtures on this day" copy.

## Proof

### The RESULTS roundup the jump now opens

![Results after an 8-day advance](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1279-advance-results.png)

Header `RESULTS · 15–22 AUG 2026`; one head per day (`PREMIER LEAGUE · GW 1 · 15/AUG/2026`, `PREMIER LEAGUE · GW 2 · 22/AUG/2026`); `CONTINUE` top-right.

### CONTINUE returns to the calendar with the landing line

![Calendar after CONTINUE](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1279-calendar-after.png)

### Measured (in-engine probe)

```text
CALENDAR current=2026-08-15 target=2026-08-23 settled=0 doors=46
AFTER mode=report roundup=20 notice=ADVANCED TO 23/AUG/2026 clock=2026-08-23 settled=20
CONTINUE mode=calendar notice=ADVANCED TO 23/AUG/2026 day=2026-08-23 clock=2026-08-23
```

The advance job only hands back the last day's `played` rows — a 44-day jump reports `played=0` — so the door collects every played fixture in the window the jump crossed (`LeagueSeasonDoors.settled_between`). On that 44-day probe the scan built 70 rows in 8 ms.

## Notes

- A jump that settles nothing (a stop before any day) keeps the plain `STOPPED AT …` / `ADVANCED TO …` landing line and the existing empty-day copy; the stopped-run test asserts that path.
- A roundup that spans days heads each day and the header caption names the span; a one-day roundup keeps its single head-less grid and its day caption (unchanged).
