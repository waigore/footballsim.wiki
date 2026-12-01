# Evidence — issue #805

- Issue: https://github.com/waigore/footballsim/issues/805
- PRs: https://github.com/waigore/footballsim/pull/833 (merged)
- Platform(s) exercised: desktop (Linux, 1600x900 real scene under Xvfb; design
  viewport 1280x720), plus the phone pose 913x411 in the layout suite

## Expected

After `SYSTEM → MAIN MENU` from a live season the season stays loaded, the menu
leads with `RESUME SEASON` and `ENTER` returns to that season's hub; with a
paused match too, the match keeps gold and the season is one row under with `R`;
`NEW LEAGUE` asks once that the old save stays on disk.

## Proof

### The season-waiting menu

Desktop 1600x900, the real scene booted with a generated season open, `MAIN MENU`
pressed. `RESUME SEASON` is the leading gold door and the six doors stay inside
the sheet:

```text
MENU season waiting vp=(1280, 720) match=false season=true primary=resume_season
  resume_season hit=resume_season y=360 h=44  START SIM hit=start y=411 h=44
  new_league y=462  load_league y=514  settings y=565  quit y=616   (all h=44)
```

![The menu after MAIN MENU from a live season: RESUME SEASON is gold](images/issue805_menu_season_waiting.jpg)

### NEW LEAGUE asks once

A press on `NEW LEAGUE` while the season waits raises the one-step confirm;
`CANCEL` returns to the same season-waiting menu with the season still loaded.

```text
CONFIRM screen=confirm title='START A NEW SEASON?' body='Your current season stays on disk.'
CANCEL screen=menu season_loaded=true
```

![START A NEW SEASON? with START and CANCEL over the menu](images/issue805_new_league_confirm.jpg)

### Enter resumes the season

A press on the gold door (or `ENTER`, which resolves through
`MenuLayout.primary_id(has_match, has_season)`) closes the menu and reopens the
hub — no save list, no deep page:

```text
RESUME sheet_open=true mode=hub menu_visible=false
```

![The season hub straight back from RESUME SEASON](images/issue805_season_hub_after_enter.jpg)

### Match and season both waiting

With a paused match too, `RESUME MATCH` keeps gold and `ENTER`, and
`RESUME SEASON` sits directly under it with `R`. Seven doors still fit:

```text
MENU match and season vp=(1280, 720) primary=resume
  resume y=352 h=44   resume_season y=396 h=44   start y=440   new_league y=484
  load_league y=528   settings y=572   quit y=616                       (all h=44)

MENU match and season, phone vp=(730.7, 411) primary=resume
  resume y=85 h=44   resume_season y=129 h=44   start y=173   new_league y=217
  load_league y=261   settings y=305   quit y=349                      (all h=44)
```

![RESUME MATCH gold with RESUME SEASON one row under](images/issue805_menu_match_and_season.jpg)

![The same seven doors on a 411-unit-high handset pose](images/issue805_menu_match_and_season_phone.jpg)

### Settings and the quit confirm

Both sheets are unchanged by this work and read as before at 1600x900; they are
here because the menu host and the shell's confirm dispatch moved.

![Settings at 1600x900](images/issue805_settings.jpg)

![QUIT FOOTBALL SIM? with QUIT and CANCEL](images/issue805_quit_confirm.jpg)

## Tests

`tests/test_menu_season.gd` (new, mapped to the `shell` domain) covers the cold
start, the season-waiting door and its key, `ENTER` returning to the hub, the
match-over-season precedence with `R`, the seven-door layout on nine window
sizes, the New League confirm (click and `N`, cancel and confirm), and
`START SIM` still detaching the season. `tests/test_league_ui.gd` and
`tests/test_menu_nav.gd` were updated where they pressed `NEW LEAGUE` over a
loaded season.

## Notes

- `MAIN MENU` unloads nothing; `START SIM`, `LOAD`, a confirmed `NEW LEAGUE` and
  quitting are still the only unloads.
- Design: [DR-20261201-01](dr-20261201-01); pages updated:
  [UX — Main menu](ux/main-menu), [UX — League season](ux/league-season),
  Design Records, Design Changelog.
