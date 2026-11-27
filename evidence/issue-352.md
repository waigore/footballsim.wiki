# Evidence — issue #352

- Issue: https://github.com/waigore/footballsim/issues/352 (children
  [#353](https://github.com/waigore/footballsim/issues/353),
  [#354](https://github.com/waigore/footballsim/issues/354))
- PRs: [#355](https://github.com/waigore/footballsim/pull/355)
- Platform(s) exercised: Linux desktop (1600x900, OpenGL/Mesa) plus the compact
  phone layout on the same window (1096x493 design space, touch); sim/data layer
  headless.

## Expected

- Club and player encyclopedia pages show live absences with calendar return
  cues on desktop and mobile.
- Fit players and non-season mode show no status at all.
- Unavailable players still never appear in pre-match / auto XI.
- The child issues cover the two workstreams (club squad row, player page).
- The UX wiki documents the club and player status display.

## Proof

### Screenshots

Desktop club page: the squad table carries `#`, `PLAYER`, `POS`, `OVR` and
`STATUS`. The injured keeper reads `INJ · BACK 15/SEP/2026`, the suspended
right-back `BAN · BACK 5/SEP/2026`, and every fit row keeps an empty cell.

![Club squad, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-club-squad-desktop.png)

The same table in the phone layout on the same window: the status column is
readable and does not push the name out.

![Club squad, phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-club-squad-phone.png)

A player who is out: the summary's last cell reads `STATUS · INJ · BACK
15/SEP/2026`.

![Player page, injured](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-player-injured-phone.png)

A fit player on the same save: the summary stops at `SQUAD` — no `STATUS`, no
`BACK`.

![Player page, fit](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-player-fit-desktop.png)

The two workstreams have their own pages:
[evidence/issue-353](issue-353) (club squad table) and
[evidence/issue-354](issue-354) (player page).

### Logs

`tools/issue352_shots.gd` builds a generated season, puts one body on the
injury list and one on a two-match ban through the sim's own entry points, and
prints what the pages read:

```text
SEASON day=2026-08-22 club=MUN
STATUS MUN-s-lammens -> "INJ  ·  BACK 15/SEP/2026"
STATUS MUN-n-mazraoui -> "BAN  ·  BACK 5/SEP/2026"
XI size=11 out_picked=false
NEXT 2026-08-22
NEXT 2026-08-29
NEXT 2026-09-05
SHOT issue352_phone_club_squad (1600, 900)
SHOT issue352_phone_player_injured (1600, 900)
SHOT issue352_phone_player_banned (1600, 900)
SHOT issue352_desktop_club_squad (1600, 900)
SHOT issue352_desktop_player_banned (1600, 900)
SHOT issue352_desktop_player_fit (1600, 900)
EXIT done
```

The ban's day is the fixture that serves its last match: two matches from
22/AUG are served on 22/AUG and 29/AUG, so he is back for 5/SEP. The injured
keeper was hurt for 24 days on 22/AUG and reads 15/SEP.

Impacted tier-1 suites (11, the whole wiki domain plus the chrome suites the
formatter's page rides):

```text
test_hud_chrome            24 passed   0 failed   0 skipped
test_hud_layout            16 passed   0 failed   0 skipped
test_pl_competitions        5 passed   0 failed   0 skipped
test_touch_flow            14 passed   0 failed   0 skipped
test_wiki_entry             5 passed   0 failed   0 skipped
test_wiki_interest          6 passed   0 failed   0 skipped
test_wiki_model             9 passed   0 failed   0 skipped
test_wiki_render           12 passed   0 failed   0 skipped
test_wiki_screen           18 passed   0 failed   0 skipped
test_wiki_season           10 passed   0 failed   0 skipped
test_wiki_upcoming          6 passed   0 failed   0 skipped
TOTAL 125 passed 0 failed 0 skipped
```

Patch coverage on the change: `scripts/ui/wiki_absence.gd` 49/55 (89%),
`scripts/ui/wiki_model.gd` 20/20 — total 69/75 (**92%** vs the 80% gate).

## Notes

- Wiki work the issue listed is done: [UX — Team dashboard](https://github.com/waigore/footballsim/wiki/team-dashboard)
  (squad region and states), [UX — Player dashboard](https://github.com/waigore/footballsim/wiki/player-dashboard)
  (summary region and states), [Season](https://github.com/waigore/footballsim/wiki/season#availability)
  (availability reads, no longer "briefing only"), [Injuries](https://github.com/waigore/footballsim/wiki/injuries)
  (the return day beside the weeks/months wording), [Suspensions](https://github.com/waigore/footballsim/wiki/suspensions)
  (the day a ban ends), and [DR-20261127-06](https://github.com/waigore/footballsim/wiki/dr-20261127-06)
  with its changelog row.
- The pre-match briefing and the strongest XI are untouched: the test plan pins
  that a player the save has ruled out is still skipped by `StrongestXI`, so the
  new status only reports what selection already does.
- Images come from `tools/issue352_shots.gd`, committed with the PR; the log
  above is the same run.
