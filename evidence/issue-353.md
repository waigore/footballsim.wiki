# Evidence — issue #353

- Issue: https://github.com/waigore/footballsim/issues/353 (parent
  [#352](https://github.com/waigore/footballsim/issues/352))
- PRs: [#355](https://github.com/waigore/footballsim/pull/355)
- Platform(s) exercised: Linux desktop (1600x900) and the compact phone layout
  on the same window (1096x493 design space, touch).

## Expected

- During a live season, a squad row whose player is injured or suspended shows
  the kind and a calendar return day; fit rows show nothing.
- The wording follows the agreed algorithm: injury from `due_on` (or the
  season's day + `days_left`), suspension from the club's upcoming fixture at
  `matches_left`, `BACK AFTER SEASON` when the slate is too short, and never a
  raw day count.
- Outside a live season the squad table is the four-column snapshot one.
- The UX wiki documents the club squad status display.

## Proof

### Screenshots

Desktop: `STATUS` is appended to the squad table only because two bodies are
out. `S. Lammens` reads `INJ · BACK 15/SEP/2026`, `N. Mazraoui` reads
`BAN · BACK 5/SEP/2026`, and every other row is empty.

![Club squad, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-club-squad-desktop.png)

Phone layout, same table: the column stays readable and the player names keep
their room.

![Club squad, phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-club-squad-phone.png)

### Logs

```text
STATUSES out=2 off={ "MUN-n-mazraoui": "BAN  ·  BACK 5/SEP/2026", "MUN-s-lammens": "INJ  ·  BACK 15/SEP/2026" }
NEXT 2026-08-22
NEXT 2026-08-29
NEXT 2026-09-05
```

The ban was taken on 22/AUG with two matches left: the 22/AUG and 29/AUG
fixtures serve it, so the row names 5/SEP — the next fixture on the club's
calendar. The injury was 24 days from 22/AUG, so `due_on` reads 15/SEP.

The suite that pins the row, the calendar wording and the empty cases
(`tests/test_wiki_season.gd`): 10 passed, 0 failed. The snapshot guard
(`tests/test_wiki_model.gd`) asserts the four-column table with no save: 9
passed, 0 failed. The impacted tier-1 run is 125 passed, 0 failed across 11
suites.

## Notes

- One `STATUS` column, no separate `OUT` block — the decision the issue owner
  made, recorded in [DR-20261127-06](https://github.com/waigore/footballsim/wiki/dr-20261127-06).
- Wiki: [UX — Team dashboard](https://github.com/waigore/footballsim/wiki/team-dashboard)
  (squad region and states), [Season](https://github.com/waigore/footballsim/wiki/season#availability),
  [Injuries](https://github.com/waigore/footballsim/wiki/injuries),
  [Suspensions](https://github.com/waigore/footballsim/wiki/suspensions).
- `tools/issue352_shots.gd` produced the poses; the log is the same run.
