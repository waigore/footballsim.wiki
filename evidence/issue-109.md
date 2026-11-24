# Evidence — issue #109

- Issue: https://github.com/waigore/footballsim/issues/109 (parent #103)
- PR: [#119](https://github.com/waigore/footballsim/pull/119) (squash auto-merge)
- Design record: [DR-20261124-07](dr-20261124-07)
- Rules: [UX — League season](ux/league-season) · [Season](season) — saves
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900 (chrome
  scale 1.25 → 1280×720 design space). **No physical handset run** in this pass;
  every door is a design-unit tap target and the sheet fits the phone design
  space by construction, which the headless suite covers.

## Expected

The hub's fourth door opens **SYSTEM**. `QUICK SAVE` stamps the live save and
says so without a modal; `SAVE AS` takes a name, writes a copy and leaves play on
the season's own file; `LOAD` opens another save only after the open season, its
ledger and every cached reading are unloaded; `MAIN MENU` returns to the menu with
the session still resumable; `QUIT` raises the shell's own confirmation.

## Proof

`tools/league_system_shots.gd` (a real windowed run, not headless) built a
generated season, settled three matchdays, then walked the sheet:

```
SHOT issue109_hub_system_door (1600, 900)
SHOT issue109_system (1600, 900)
system doors=sys:quick, sys:save, sys:load, sys:menu, sys:quit, back
SHOT issue109_save_as (1600, 900)
SAVE AS name=System Evidence copy
SHOT issue109_quick_saved (1600, 900)
QUICK status=SAVED 00:46:10
SHOT issue109_load_from_season (1600, 900)
LOAD mode=load saves=7
```

![The System sheet: five actions, BACK pinned at the bottom](images/issue-109-system.jpg)

`tests/test_league_system.gd` (9 cases) drives the same sheet through the scene:

- the hub door opens the sheet with exactly `sys:quick`, `sys:save`, `sys:load`,
  `sys:menu`, `sys:quit`, and BACK returns to the hub without unloading;
- Quick Save acknowledges on the sheet, stamps `saved_at` and leaves the live
  save bound;
- Save As takes a typed name, writes `named-origin-copy`, acknowledges, and the
  season keeps its own slug; the default name needs no keyboard;
- Load unloads first: `LeagueSeason.active`, the screen's season and the bound
  database are the loaded save, the old report/roundup/table pose are empty, and
  the loaded clock is the loaded save's own;
- A → B → A restores A's clock and gameweek, not B's;
- Main Menu returns to the menu and keeps the session as its resume point;
- Quit raises `AppShell.SCREEN_CONFIRM` and leaves the season loaded;
- BACK from a load list opened over the season returns to the System sheet.

`tests/test_league_save.gd` (4 new cases) pins the storage behaviour: Quick Save
stamps without moving the live file, Save As writes a reopenable copy while play
stays on the original (and a later write to the original does not touch the
copy), naming the save itself rewrites in place, and an empty name writes nothing.

## Notes

- The panel entry in the issue's parent (#105) is not shipped yet, so the door
  sits in the hub's bottom bar where `MENU` used to be; `RUB-P5-07` parity is
  unchanged (one tap, both platforms).
- No unsaved-work prompt: play writes every result as it happens, so Load cannot
  discard work that was never written.
