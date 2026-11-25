# Evidence — issue #124

- Issue: https://github.com/waigore/footballsim/issues/124
- PR: [#131](https://github.com/waigore/footballsim/pull/131) (merged into
  `main` as `5e1359a`)
- Design record: [DR-20261125-03](dr-20261125-03)
- Rules: [Season](season) · [UX — League season](ux/league-season) ·
  [UX — Match screen](ux/match-screen)
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900 (chrome
  scale 1.25 → 1280×720 design space). **No physical handset run** in this pass;
  the card's touch line is one `tap` swap and the sheet layout is covered
  headlessly at phone metrics.
- Playtest finding: F2 on
  [evidence/ux-playtest-20261125](evidence/ux-playtest-20261125) — at the whistle
  `phase=full_time`, `hud_visible=false`, `league_open=true`, and the hub's row
  for that fixture still read `WATCH` with no scoreline.

## Expected

A fixture marked **Watch** shows the broadcast's `FULL TIME` card when its match
ends, and the hub afterwards keeps that day with the played rows reading `FT` and
their scores. No match control may touch a fixture that is already in the ledger.

## Proof

`tools/league_result_shots.gd` (a real windowed run, not headless) built a
generated season, marked the opening fixture to watch, settled the day's AUTO
games through CONTINUE, played the watch to the engine's own whistle, then
walked the surfaces:

```
WATCH date=2026-08-15 fixture=gw01-ARS-BOU viewer=ARS v BOU paused=false
SHOT issue-124-viewer (1600, 900)
WHISTLE phase=full_time score=[0, 0] holding=true result_hold=true hud=true paused=false
SHOT issue-124-full-time-card (1600, 900)
HUB date=2026-08-15 holding=false hub_open=true played=true score=[0, 0]
HUB doors=fixture:gw01-ARS-BOU, … fixture:gw01-MCI-IPS, club:LIV, …, continue, table, calendar, system
SHOT issue-124-hub-result (1600, 900)
SHOT issue-124-report (1600, 900)
```

At the whistle the broadcast stays up — `hud=true`, `holding=true`, the season
sheet closed — and after the dismissal the hub is on the same date with the
played fixture, and **no `toggle:` door exists for any row on that day**.

![The whistle keeps the FULL TIME card, its line pointing back at the season](images/issue-124-full-time-card.jpg)

![The hub keeps the day: FT in the kickoff slot and the score where the chip was](images/issue-124-hub-result.jpg)

`tests/test_league_ui.gd` drives the same path through the real scene: the
whistle holds (`league_holding()`, `result_hold`, HUD visible), `R` neither
dismisses the card nor restarts the match, `Space` hands the hub back, and the
played row of the day reads `played` with its score and no watch door.

`tests/test_league_season.gd` fixes the clock: the played day stays current, the
fixture is still in the day's plan, and the next Continue moves the clock on.

`tests/test_league_sheets.gd` fixes the reading: a played row lays out without a
chip, and `LeagueSheet.watch_pending()` stops promising CONTINUE opens a watch
once that watch has a result.

## Verification on merged `main`

Re-run on `main` at `5e1359a` (the squash of PR #131) on Linux desktop under a
virtual display at 1600×900:

```
WATCH date=2026-08-15 fixture=gw01-ARS-BOU viewer=ARS v BOU paused=false
WHISTLE phase=full_time score=[0, 0] holding=true result_hold=true hud=true paused=false
HUB date=2026-08-15 holding=false hub_open=true played=true score=[0, 0]
EXIT ok fixture=gw01-ARS-BOU
```

The sheet's doors after the dismissal contain no `toggle:` entry — every row on
the played day is `FT` with its score. `gd-tools test tests/test_league_ui.gd
tests/test_league_sheets.gd tests/test_hud_chrome.gd tests/test_league_season.gd`
passed **99 / 99** (16.0 s), so the acceptance holds on the merged tree.
