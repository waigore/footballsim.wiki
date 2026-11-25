# Evidence — issue #125

- Issue: https://github.com/waigore/footballsim/issues/125
- PR: [#138](https://github.com/waigore/footballsim/pull/138) (squash merged, `604c28a`)
- Rules: [UX — League season](ux/league-season) (Roundup); decision record
  [DR-20261125-07](dr-20261125-07)
- Platform(s) exercised: real windowed run under a virtual display at 1600×900 —
  the desktop design space (1280×720 at chrome scale 1.25) and the handheld one
  (727×409 at overlay scale 2.2). **No physical handset run** in this pass; the
  run's fitting is also covered by the headless suite at both row widths.

## Expected

A roundup row lets the reader attribute every goal to a club, and the scorers
read in minute order, on desktop and on the handheld sheet.

## Proof

`tools/league_shots.gd` (a real rendered run, not headless) built a generated
season, played a matchday and shot the roundup at both design spaces.

### Before — the playtest finding

One unlabelled run, in storage order: `CRY 3 – 1 MUN · J. Mateta 7', Y. Pino 6', …`
(three Palace goals and one United goal, no marker, minutes out of order).

![Before: one unlabelled scorer run](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261125-f3-roundup.png)

### After — desktop (1280×720 design space)

Every entry reads `ABBR MIN' NAME`, and the run walks the match's timeline
across both sides.

![After: every scorer names its club, in minute order](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-125-roundup-desktop.png)

### After — handheld (727×409 design space)

Same grammar and ordering in the handset design space; each run stays inside its
card and a run too long to fit counts the rest as `+n`.

![After on the handheld sheet](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-125-roundup-handheld.png)

### The rows as machine text

The same run, printed from the reading behind the paint with the row width
lifted so no entry is counted (generated season, one matchday). Mixed-side rows
are the acceptance case — `MCI 4–2 NFO` and `SUN 1–2 IPS` interleave clubs in
minute order:

```text
ROW AVL 2-0 BOU | AVL 22' O. Watkins  ·  AVL 77' J. Ramsey
ROW BRE 4-0 COV | BRE 13' Y. Yarmoliuk  ·  BRE 57' V. Janelt  ·  BRE 82' I. Thiago  ·  BRE 90' I. Thiago
ROW LEE 0-9 CHE | CHE 2' J. Pedro  ·  CHE 3' E. Fernández  ·  CHE 40' J. Pedro  ·  CHE 40' M. Caicedo  ·  CHE 40' J. Pedro  ·  CHE 42' P. Neto  ·  CHE 51' J. Pedro  ·  CHE 60' J. Pedro  ·  CHE 69' J. Pedro
ROW SUN 1-2 IPS | IPS 19' Emersonn  ·  IPS 75' Emersonn  ·  SUN 82' W. Isidor
ROW FUL 0-1 MUN | MUN 60' M. Cunha
ROW MCI 4-2 NFO | MCI 17' A. Semenyo  ·  MCI 22' P. Foden  ·  MCI 23' P. Foden  ·  NFO 53' C. Wood  ·  NFO 65' C. Wood  ·  MCI 84' P. Foden
ROW TOT 2-1 BHA | TOT 8' P. Sarr  ·  BHA 46' D. Welbeck  ·  TOT 83' D. Solanke
ROW ARS 2-0 LIV | ARS 4' V. Gyökeres  ·  ARS 89' V. Gyökeres
ROW CRY 0-0 HUL |
ROW EVE 0-1 NEW | NEW 19' A. Gordon
```

The 0-0 row's empty run is painted as `no goals`, the blank-scoreline rule.

### Headless suites

```text
gd-tools test tests/test_league_sheets.gd tests/test_league_ui.gd tests/test_league_doors.gd
→ 80 passed, 0 failed (11.3 s)
python tools/lint_docs_words.py → All 12 docs ≤ 500 words
```

The sheet suite asserts the exact labelled entries in minute order for a
hand-built report and that a run with room counts nothing (`+n` only when the
row is too narrow), so ordering and labelling cannot regress silently.

## Notes

- Both acceptance boxes are shown above: attribution on every goal, minute order
  across both sides.
- Wiki follow-ups from the issue are in: [UX — League season](ux/league-season)
  now names the entry grammar, the minute order and the `+n` count, and
  [DR-20261125-07](dr-20261125-07) is indexed in
  [design-records](design-records) and [design-changelog](design-changelog).
- Remaining check: a phone install (both design spaces are exercised, not a
  device).