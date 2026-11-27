# Evidence — issue #323

- Issue: https://github.com/waigore/footballsim/issues/323
- PRs: https://github.com/waigore/footballsim/pull/325 (merged)
- Platform(s) exercised: Linux desktop, 1600x900 design space; the same poses at a
  handset's 411 design-unit height
- Record: [DR-20261127-03](dr-20261127-03)

## Expected

From the issue:

- The hub title reads `Today's Fixtures` on desktop and mobile.
- The caption shows the date and played/total only (plus the settling text); no
  league gameweek chips in that line.
- The line under the header is the hint only, with no repeated `TODAY'S FIXTURES`.
- Every fixture group has a visible league heading with its gameweek, including
  single-league days.
- The New League name field opens on `My League Sim`.
- Existing saves are not renamed.
- The wiki is updated for the hub chrome and the default save name.

## Proof

### Screenshots

Desktop, one-league season — the title is the page's own name, the caption is the
day and the ledger, the hint line stands alone, and the group is headed
`PREMIER LEAGUE · GW 7`:

![hub, one league, desktop](images/issue-323-hub-single-league-desktop.png)

The same hub at 411 design units of height (a handset), where the hint names the
finger instead of the mouse:

![hub, one league, phone](images/issue-323-hub-single-league-phone.png)

Two leagues on one day — both groups keep their own heading and gameweek:

![hub, two leagues, desktop](images/issue-323-hub-multi-league-desktop.png)

The New League wizard's opening name:

![wizard default name](images/issue-323-wizard-default-name.png)

### Logs

The capture reads the pose back rather than being eyeballed — the header band's
title and caption, the body's hint line and every league heading:

```text
HUB single league desktop: title=[Today's Fixtures] caption=[26/SEP/2026 · 60 OF 380 PLAYED] hint=[CLICK A GAME TO SWITCH AUTO / WATCH]
HUB single league desktop: headings=[PL GW 7]
HUB single league phone: title=[Today's Fixtures] caption=[26/SEP/2026 · 60 OF 380 PLAYED] hint=[TAP A GAME TO SWITCH AUTO / WATCH]
HUB single league phone: headings=[PL GW 7]
HUB multi league desktop: title=[Today's Fixtures] caption=[15/AUG/2026 · 0 OF 760 PLAYED] hint=[]
HUB multi league desktop: headings=[PL GW 1, LL GW 1]
WIZARD default name=My League Sim
```

Full capture log: `images/issue-323-capture-log.txt`
(`godot --path . --resolution 1600x900 --script res://tools/issue323_shots.gd`).

Tests: `tests/test_league_sheets.gd` (46 passed, including
`test_the_hub_names_today_and_its_ledger`,
`test_every_plan_group_opens_with_its_league_heading`,
`test_the_hub_hint_names_the_pointer`, `test_a_new_league_opens_on_my_league_sim`)
and `tests/test_league_ui.gd` (36 passed) on the fix branch.

## Notes

- The hub's title is the pose on **every** season: the capture creates its first
  save with the old default name, `League 1`, and the header still reads
  `Today's Fixtures`, so the save's name cannot leak back into the title.
- Every other league sheet keeps its upper-case kicker: the header now takes the
  case as a parameter and only the hub turns caps off.
- Existing saves are untouched. A save already called `League 1` keeps its name;
  the wizard's default only sets the text a new season opens on.
- Wiki: [UX — League season](ux/league-season) rewritten for the hub's title,
  caption, hint line, always-on league headings and the wizard's default name;
  [DR-20261127-03](dr-20261127-03) records the decision.
