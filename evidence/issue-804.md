# Evidence — issue #804

- Issue: https://github.com/waigore/footballsim/issues/804
- PRs: https://github.com/waigore/footballsim/pull/831 (merged)
- Platform(s) exercised: desktop (Linux, 1600x900 real scene under Xvfb; design
  viewport 1280x720), plus the phone poses 913x411 and 640x360 in the layout suite

## Expected

`REAL FIXTURES` and `GENERATED` are clickable, `ADVANCE` (`FIXTURE DAYS` /
`EVERY DAY`) is reachable, and `CREATE SEASON` sits below them without
overlapping. A wizard whose whole form fits keeps the door in the flow with a
zero bar.

## Before

![The wizard at 1600x900: FIXTURES half-drawn above CREATE SEASON](images/ux-20261201-wizard-16.png)

From [ux-playtest-20261201](ux-playtest-20261201), finding F1. Measured on the
live layout at 1600x900: `create` pinned at `(24, 668) 240x46`, `mode:real` at
`(24, 664) 249.6x40`, `adv:fixture_days` at `(24, 716)` — wholly below the
clipped body. `body.hit()` at the centre of `REAL FIXTURES` answered `create`,
and a press there created a generated season on the default setting.

![After clicking where REAL FIXTURES is drawn: a season is already on the hub](images/ux-20261201-f1-click_real_fixtures_created_season-16.png)

## After

Desktop 1600x900, the real scene booted and driven through `open_wizard()`. The
wizard now pins the whole tail — `FIXTURES`, `ADVANCE` and the door — and
reserves a 156-unit bar that holds all of it, so the body scrolls in `58..564`
and the door sits at `670..716`, below the chips.

![The wizard at 1600x900: the two toggle rows and CREATE SEASON below them](images/issue-804-wizard-1600.png)

Every pinned door now answers itself:

```text
body pos=(0,58) size=(1280,506) bar=156 max_scroll=88 pinned=6
  PIN create             670..716  hit=create             OK
  PIN mode:real          564..604  hit=mode:real          OK
  PIN mode:generated     564..604  hit=mode:generated     OK
  PIN adv:fixture_days   616..656  hit=adv:fixture_days   OK
  PIN adv:every_day      616..656  hit=adv:every_day      OK
  PIN back                12..44   hit=back               OK
misrouted=0
```

Driving the same scene: `calendar_mode` read `generated` before a press on the
`REAL FIXTURES` chip and `real` after it, with `season` still `null` — the press
no longer starts a season.

## Guard

`tests/test_league_sheets.gd` gains three tests, all of which fail on the
previous layout and pass on the fix:

| Test | Guards |
|------|--------|
| `test_no_wizard_row_hides_under_the_create_bar` | no visible row intersects the door at 1280x720, 1320.8x720, 913x411, 640x360; every pinned row answers itself; every scrolling row is reachable |
| `test_real_fixtures_answers_its_own_chip_on_a_desktop_wizard` | a press on `REAL FIXTURES` routes to `mode:real` and switches `calendar_mode` |
| `test_advance_answers_its_own_chip_on_a_desktop_wizard` | both `ADVANCE` chips route to themselves and take |

The `#397` branch is preserved: at 1600x900 and 1920x1080 the whole form fits,
the door stays in the flow and `bar_of()` is `0.0`
(`test_a_tall_new_league_leaves_create_in_the_flow`).

## Any window size

The acceptance asks for no overlap at *any* window size, so beyond the four
sizes the suite pins I swept the real layout over 6,480 viewports — every whole
height from 320 to 1400 at widths 640, 913, 1280, 1320.8, 1600 and 2560 — and
checked the door is on the sheet and answers itself, no visible row intersects
it, every pinned row sits fully inside the body and answers its own press, and
every scrolling row is reachable by scrolling:

```text
failures=0   (6480 viewports: 1081 heights x 6 widths)
```

That covers the narrow band where the door misses the fold but the `ADVANCE`
row still fits above the shallow bar, which is the case a hand-picked viewport
can miss.

## Notes

- The rows only leave the scroll when they would collide with the bar band. A
  phone sheet whose tail is far below the fold (913x411, 640x360) keeps the
  shallow 58-unit bar and scrolls to them, so touch density is unchanged.
- Pinned `FIXTURES` / `ADVANCE` group captions are dropped: the chip labels
  (`REAL FIXTURES`, `GENERATED`, `FIXTURE DAYS`, `EVERY DAY`) are
  self-describing, and a caption inside the band collided with the league row
  above it.
- Lint gates: `lint_arch`, `lint_no_comments`, `lint_tools_hygiene`, `lint_ui`.
