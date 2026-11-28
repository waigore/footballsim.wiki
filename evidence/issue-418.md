# Evidence — issue #418

- Issue: https://github.com/waigore/footballsim/issues/418
- PRs: [footballsim#431](https://github.com/waigore/footballsim/pull/431) (merged 2026-11-28)
- Platform(s) exercised: macOS arm64, real window — 1600 × 900 desktop and a
  1826 × 822 window read as a 913-unit handset space (touch pose, scale 2.2)
- Design: [DR-20261128-14](dr-20261128-14)
- Wiki: [UX — Match screen](ux/match-screen) §States; [UX — League season](ux/league-season) step 5

## Expected

From the issue's acceptance list:

1. During a league watch, Change teams / TEAMS / `T` are hidden or inert.
2. During a league watch, Restart / PLAY AGAIN / `R` are hidden or inert.
3. Menu and the full-time return to the season still work.
4. A single-match Start Sim still has Change teams and Restart.
5. Expected behavior restored (or clarified via wiki if rules were wrong).

## Proof

Captured with `godot --path . --script res://tools/league_watch_doors_shots.gd`
on a real window; the readings below are that tool's own output.

```text
SINGLE viewer=MUN v LIV friendly=true
single match: doors=["hud", "teams", "pause", "speed", "mode", "skip", "camera",
  "league", "restart", "menu", "team_0", "team_1"]
  card=T@[P: (36.0, 92.0), S: (262.0, 20.0)] card_answers=teams
  R_reseeded=true T_picker=true
WATCH fixture=gw01-ARS-CHE viewer=ARS v CHE watching=gw01-ARS-CHE friendly=false
league watch: doors=["hud", "pause", "speed", "mode", "skip", "camera",
  "league", "menu", "team_0", "team_1"]
  card=T@[P: (36.0, 92.0), S: (262.0, 20.0)] card_answers=none
  R_reseeded=false T_picker=false
league watch (phone): doors=["hud", "pause", "speed", "mode", "skip", "camera",
  "league", "menu", "team_0", "team_1"]
  card=T@[P: (36.0, 92.0), S: (262.0, 20.0)] card_answers=not on this pose
  R_reseeded=false T_picker=false
LEFT settling=false slices=1710 played=true shell=false season_open=true
EXIT ok fixture=gw01-ARS-CHE
```

- `doors` is the list the overlay actually registered that frame: a door that
  answers prints its id. `restart` and `teams` are absent for the whole of the
  league watch on both poses, and present in the single match.
- `R_reseeded` is `scene.seeded` changing or the clock going backwards after `R`;
  `T_picker` is `select_open` after `T`. Both false on the watch, both true in
  the single match.
- `card_answers=none` is `hud.button_at()` at the fixture card's `CHANGE TEAMS`
  rect, which is 36, 92, 262 × 20 in design units — the same rect that answers
  `teams` in the single match. On the handset pose the card is not drawn at all
  (desktop-only), so the bar's own `TEAMS` tile is the one that must not answer.
- `LEFT` is `MENU` pressed mid-watch: the season came straight back
  (`season_open=true`), played the match out at speed (`settling=false` after
  1710 slices) and saved it (`played=true`). The full-time card's own return is
  [DR-20261127-02](dr-20261127-02), unchanged.

### Screenshots

| Pose | Shows |
|------|-------|
| League watch, desktop | [watch desktop](images/issue-418-league-watch-desktop.png) — `RESTART` dimmed with no key, the card's `CHANGE TEAMS` dimmed, `MENU`/`LEAGUE`/camera/mode live |
| League watch, handset space | [watch phone](images/issue-418-league-watch-phone.png) — `RESTART` and the bar's `TEAMS` both dimmed, the rest of the strip live |
| Single match, desktop | [single match](images/issue-418-single-match-desktop.png) — `RESTART` live beside `TEAMS` and the card's `CHANGE TEAMS`, on `FRIENDLY` |
| Match HUD hidden | [hud hidden](images/issue-418-match-hud-hidden.png) — unchanged: the score and the pitch stay, the chrome leaves |

![League watch on the desktop](images/issue-418-league-watch-desktop.png)

![League watch in a handset space](images/issue-418-league-watch-phone.png)

![A single match keeps both doors](images/issue-418-single-match-desktop.png)

## Notes

- Unit coverage: `tests/test_pre_match.gd` pins `MatchBilling.league_watch` (null
  scene, fresh binding, fixture binding, friendly); `tests/test_hud_chrome.gd`
  pins the strip on both poses and both phases (live and full time), the dead
  card plate, and that a friendly brings both doors back;
  `tests/test_match_input.gd` pins the router's two refusals and the friendly's
  two doors.
- Wiki follow-ups finished: [UX — Match screen](ux/match-screen) exits, regions
  and the new league-watch row; [UX — League season](ux/league-season) step 5;
  [DR-20261128-14](dr-20261128-14) and its [design-changelog](design-changelog)
  entry.
- Nothing was stored: the gate reads the scene's existing binding, so a
  save/load round trip and the fixture card's competition line are untouched.
