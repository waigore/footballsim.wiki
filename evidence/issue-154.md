# Evidence — issue #154

- Issue: https://github.com/waigore/footballsim/issues/154 (children #155, #156, #157)
- PRs: [#161](https://github.com/waigore/footballsim/pull/161) — merged as `b67363c`
- Platform(s) exercised: Linux desktop (1280x720, OpenGL/Mesa) plus the handheld
  scale on the same window; sim/data layer headless.

## Expected

- A watched league match and a single-match Kick Off open the pre-match screen
  before the sim starts.
- Every club carries injuries and suspensions through the season, the expected
  XI drops anyone ruled out, and the briefing lists who is out.
- Formations, absences, quotes and news share one tab; Kick Off / Continue,
  Skip, auto-advance and Back work on desktop and mobile.

## Proof

### Screenshots

League briefing — Continue reaching a watched fixture. Both expected elevens on
their own pitches (numbers, surnames, a gold armband), three absences a side,
form and place in the club strip, a manager quote each, the desk blurb, and
`CONTINUE` / `SKIP` / `BACK` with the countdown.

![League briefing, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-154-briefing-desktop.png)

The same briefing at handheld scale (the phone layout: three OUT rows a side,
`+n MORE`, touch copy under the doors, nothing under the news strip).

![League briefing, handheld scale](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-154-briefing-phone.png)

A single-match kick-off: `FRIENDLY · SINGLE MATCH`, the primary door reads
`KICK OFF`, and both sides say `OUT · 0` / `NO ABSENCES`.

![Single-match briefing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-154-briefing-friendly.png)

### Logs

A generated season played to mid-December, printing what the save carries. 170
fixtures in, nineteen clubs have absentees: 34 injuries across the four grades
and 9 suspensions, with the disciplinary ledger remembering the five- and
ten-card thresholds it has already punished.

```text
SEASON date=2026-12-19 matchday=18 played=170
CLUB BOU  out=2 M. Senesi(BAN yellow) A. Truffert(INJ ligament)
CLUB ARS  out=2 B. Saka(INJ ligament) M. Zubimendi(INJ knock)
CLUB AVL  out=4 E. Konsa(BAN yellow) B. Kamara(BAN yellow) M. Cash(INJ severe) L. Digne(INJ muscle)
CLUB BRE  out=1 N. Collins(INJ ligament)
CLUB BHA  out=2 L. Dunk(INJ ligament) J. van Hecke(INJ muscle)
CLUB CHE  out=2 L. Colwill(BAN yellow) M. Caicedo(INJ knock)
CLUB COV  out=4 J. Rudoni(INJ ligament) F. Onyeka(INJ knock) B. Thomas(INJ muscle) J. Da Silva(INJ knock)
CLUB CRY  out=1 D. Kamada(INJ muscle)
CLUB EVE  out=1 I. Gueye(INJ muscle)
CLUB FUL  out=1 C. Bassey(INJ ligament)
CLUB HUL  out=3 J. Egan(BAN yellow) S. Thomas(INJ ligament) R. Slater(INJ ligament)
CLUB IPS  out=1 I. Diop(INJ muscle)
CLUB LIV  out=2 A. Mac Allister(INJ ligament) H. Ekitiké(INJ ligament)
CLUB MCI  out=2 T. Reijnders(INJ severe) R. Dias(INJ muscle)
CLUB MUN  out=4 M. de Ligt(INJ muscle) M. Mount(INJ muscle) Casemiro(INJ muscle) N. Mazraoui(INJ knock)
CLUB NEW  out=4 D. Burn(BAN yellow) B. Guimarães(BAN yellow) T. Livramento(INJ ligament) S. Tonali(INJ knock)
CLUB NFO  out=2 E. Anderson(BAN yellow) Murillo(INJ ligament)
CLUB SUN  out=4 G. Xhaka(BAN second_yellow) N. Mukiele(INJ ligament) N. Sadiki(INJ ligament) D. Ballard(INJ muscle)
CLUB TOT  out=1 R. Bentancur(INJ knock)
TOTALS out=43 injuries=34 suspensions=9
DISCIPLINE BOU-m-senesi mark=10
DISCIPLINE SUN-d-ballard mark=5
...
ABSENCES rows=43
EXIT ok
```

The suites that pin the model and the screen:

```text
Test Results
┌───────┬────────┬────────┬─────────┬──────────┐
│ Total │ Passed │ Failed │ Skipped │ Duration │
├───────┼────────┼────────┼─────────┼──────────┤
│    50 │     50 │      0 │       0 │    9.67s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 50 test(s) passed.
```

`test_season_availability.gd` (14) and `test_pre_match.gd` (19) ride beside the
season suite (17) here; the full impacted run (league, picker, menu, wiki, touch
suites, 250+ tests) also passes locally.

## Notes

- Images come from `tools/pre_match_shots.gd`; the log from
  `tools/absence_report.gd`. Both are committed with the PR.
- Wiki work listed on the issue is done: [Injuries](https://github.com/waigore/footballsim/wiki/injuries)
  (season carryover), new [Suspensions](https://github.com/waigore/footballsim/wiki/suspensions),
  [Season](https://github.com/waigore/footballsim/wiki/season) (availability,
  save tables, lineups), [UX](https://github.com/waigore/footballsim/wiki/ux)
  (screen map, match flow), new [UX — Pre-match](https://github.com/waigore/footballsim/wiki/Pre-match),
  [UX — League season](https://github.com/waigore/footballsim/wiki/league-season),
  [Simulation rules](https://github.com/waigore/footballsim/wiki/simulation-rules),
  and [DR-20261125-14](https://github.com/waigore/footballsim/wiki/dr-20261125-13).
