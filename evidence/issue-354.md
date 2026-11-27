# Evidence — issue #354

- Issue: https://github.com/waigore/footballsim/issues/354 (parent
  [#352](https://github.com/waigore/footballsim/issues/352))
- PRs: [#355](https://github.com/waigore/footballsim/pull/355)
- Platform(s) exercised: Linux desktop (1600x900) and the compact phone layout
  on the same window (1096x493 design space, touch).

## Expected

- While a league season has a player out, his page shows the kind and a
  calendar return day.
- A fit player, and a page opened outside a season, shows no status at all.
- The wording matches the club page, from the same formatter.

## Proof

### Screenshots

An injured keeper, phone layout: the summary ends with `STATUS · INJ · BACK
15/SEP/2026`, under `OVERALL`, `POSITION`, `ROLE`, `HEIGHT` and `SQUAD`.

![Player page, injured](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-player-injured-phone.png)

A two-match ban, desktop: `STATUS · BAN · BACK 5/SEP/2026`.

![Player page, banned](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-player-banned-desktop.png)

A team-mate on the same save: the summary stops at `SQUAD`, with no status and
no return promise.

![Player page, fit](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-352-player-fit-desktop.png)

### Logs

```text
STATUS MUN-s-lammens -> "INJ  ·  BACK 15/SEP/2026"
STATUS MUN-n-mazraoui -> "BAN  ·  BACK 5/SEP/2026"
```

`tests/test_wiki_season.gd` reads both pages in one test and asserts they
return the identical string (`the player page disagrees with the squad row`),
plus the fit player's silence: 10 passed, 0 failed. `tests/test_wiki_model.gd`
pins that a snapshot player page carries no `STATUS`: 9 passed, 0 failed.

## Notes

- The page adds one cell to the summary it already had — no new section, no
  badge, nothing to read when the player is available.
- Same kind pair and same date form as the club page, both owned by
  [DR-20261127-06](https://github.com/waigore/footballsim/wiki/dr-20261127-06).
  Wiki: [UX — Player dashboard](https://github.com/waigore/footballsim/wiki/player-dashboard).
