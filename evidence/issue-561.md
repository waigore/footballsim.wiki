# Evidence — issue #561

- Issue: https://github.com/waigore/footballsim/issues/561
- PRs: (opening)
- Platform(s) exercised: macOS arm64 render, desktop 1600x900

## Expected
The briefing names the round the fixture is actually in, e.g.
`CHAMPIONS LEAGUE · Q1 · 1ST LEG`, matching the hub's `Q1` label. The HUD
repeats that round or leaves it out consistently.

## Proof
### Screenshots
![The briefing header for a UCL Q1 first leg reads CHAMPIONS LEAGUE · Q1 · 1ST LEG](images/ux20261129-issue561-prematch-1600.png)

![The match HUD's competition line now carries the same round and leg](images/ux20261129-issue561-hud-1600.png)

### Logs
```text
briefing caption: CHAMPIONS LEAGUE · Q1 · 1ST LEG
briefing round:   first qualifying round, 1st leg
desk blurb:       The New Saints welcome Sabah to The New Saints Stadium for
                  the first qualifying round, 1st leg.
HUD line:         CHAMPIONS LEAGUE  ·  Q1 · 1ST LEG
gd-tools test tests/test_pre_match.gd: 41 passed
gd-tools test tests/test_hud_chrome.gd: 29 passed
gd-tools test (13 impacted suites, --coverage): 219 passed
patch coverage 89% (85/95)
```

## Notes
- `MatchBilling` now keeps the fixture's `stage` and `leg` and reads the tie's
  leg count from the competition's own round rule. `caption()` prints the round
  (`CHAMPIONS LEAGUE · Q1 · 1ST LEG`) for cup and UEFA ties and keeps
  `MATCHDAY n` for league fixtures and the UEFA league phase.
- The desk blurb reads the same round in prose (`first qualifying round, 1st leg`),
  so it no longer calls a two-legged tie a matchday.
- The HUD's competition line (`HudTopBand.billing_line`) carries the same round,
  so the briefing, hub and broadcast agree.
- Hub header `UEFA NIGHT · CHAMPIONS LEAGUE · Q1`, briefing `CHAMPIONS LEAGUE · Q1 · 1ST LEG`
  and HUD `CHAMPIONS LEAGUE · Q1 · 1ST LEG` now name one tie one way.
