# Evidence — issue #898

- Issue: https://github.com/waigore/footballsim/issues/898
- PRs: https://github.com/waigore/footballsim/pull/916
- Platform(s) exercised: desktop Linux (xvfb live capture at 1600x900), plus layout
  shots at 2560x1440 and on a 913x411 handset

## Expected

The league-group heading and the save-name caption each have their own line, and
both can be read.

## Proof

### Screenshots

The New League wizard after the fix at 1600x900: SAVE NAME sits on its own line
above the name field, LEAGUES is the section heading, and ENGLAND heads the
English league buttons.

![new league 1600x900](images/issue-898-new-league.png)

The same screen widened to 2560x1440:

![new league 2560x1440](images/issue-898-new-league-2560.png)

And on a 913x411 handset with the touch chrome:

![new league handset](images/issue-898-new-league-phone.png)

Before the fix, the field caption was placed with the field's own viewport rect
while already being a child of that field, so its offset landed twice and it
drifted down onto the LEAGUES and ENGLAND headings
([playtest finding L1](ux-playtest-20261201)).

### Logs

The captured label geometry from the running scene after the fix (board-local
coordinates; the field panel is at y=146):

```text
LABEL Field0/Caption text=[SAVE NAME] local=(0,-18) baseline=80   (above the field)
LABEL Field0/Value   text=[My League Sim]                 baseline=113
LABEL Caption0       text=[LEAGUES]                       baseline=154
LABEL Country0       text=[ENGLAND]                       baseline=164
```

### Tests

`tests/test_ui_start_board.gd` gains `test_the_name_caption_sits_on_its_own_line_above_the_field`,
which fails on the old placement and passes now. It checks, at 1600x900 and
913x411, that the caption ends above its field and shares no pixel with the
LEAGUES or ENGLAND labels.

The impacted tier-1 suites pass: `test_ui_start_board`, `test_league_doors`,
`test_league_cup_ui`, `test_league_text_fields`, `test_league_europe_ui`,
`test_league_ui`, `test_league_sheets` (81 tests). Patch coverage on
`scripts/ui/start_board.gd` is 100%.

## Notes

Pure UX: the caption now uses the field's local space (`0, -FIELD_LABEL_DROP`)
instead of the field's absolute rect, so it stays one drop above the panel
whatever its position. Wiki mechanics are N/A; formal verification is N/A.