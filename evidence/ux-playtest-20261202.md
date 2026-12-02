# UX playtest — 2026-12-02 (Linux, 1600x900 + 2540x1420)

- Platform: desktop Linux (X11, Xvfb :91), Godot 4.7.2.stable.official.ed1daf0bf
- Build: worktree of `6d7ac09` (`docs(deferred): note the two in-flight DRs and fix the census path (#964)`), main @ 2026-12-02
- How: `tools/launch_game.sh`, driven with `xdotool` keyboard/mouse into the real Godot window; frames read with ImageMagick `import`
- Session: existing league save (`My League Sim`) → Today's Fixtures hub → drawer screens (TABLES, CALENDAR, STATS, TEAMS OF INTEREST, TRANSFERS, SYSTEM) → pre-match briefing → **UEFA Europa League Q1 second leg, Derry City 1–0 Vestri watched to full time** (goal 57' K. Nielsen, whistle 90:48) → match report → back to the hub → armed `WATCH` on the next fixture and continued the season
- Sizes: every non-match surface read at **1600x900** and **2540x1420**

## Findings

### F1 — A watched fixture left mid-play wedges the season on "FINISHING THE WATCHED MATCH"

- Issue: https://github.com/waigore/footballsim/issues/969
- Kind: bug, **blocker**
- Reproduced twice. The header keeps saying `14/JUL/2026 · 85 OF 515 PLAYED · FINISHING THE WATCHED MATCH`
  while nothing advances: `CONTINUE` is enabled, takes the click, and changes nothing.
  The watched fixture (`uefa-UCL-Q1-01-2`, Petrocub Hîncești v KuPS, 12:30) stays `status = 'pending',
  watched = 1` in the save for over **40 minutes** of wall clock and across an app restart; the played
  counter is frozen at 85 of 515. Leaving the match with `LEAGUE` (or `Esc` on the report) is what puts
  the hub into this state; a reload clears the caption but the fixture is still pending, so the next
  `CONTINUE` re-enters it.
- Screenshots:
  ![Hub wedged on FINISHING THE WATCHED MATCH at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f1-a-wedged-1600.png)
  ![The frozen fixture list under the wedged caption](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f1-b-wedged-rows.png)
  ![The same caption at 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f1-c-wedged-2540.png)

### F2 — Fixture rows reserve a kick-off gutter but never print the time, and played rows never print `FT`

- Issue: https://github.com/waigore/footballsim/issues/970
- Kind: bug
- Every pending row starts about 30 px further right than a played row and nothing is drawn in that
  space, although the save holds the kick-off time (`12:30`, `15:00`, `17:30`). Measured first ink:
  **74 px** on the pending `Petrocub Hîncești · KuPS` row against **43 px** on the played
  `Tre Fiori · Egnatia` row at 1600x900, and the same shape at 2540x1420. The played rows also never
  show an `FT` token, so the two row kinds can only be told apart by the score. This is the symptom of
  [#309](https://github.com/waigore/footballsim/issues/309) recurring on a season that *does* store a
  time: `ResultCard.show_fixture` / `show_result` place the kick label with a zero width, so it clips to
  nothing while the row still indents past it.
- Screenshots:
  ![Blank kick-off gutter on pending and played rows at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f2-a-gutter-1600.png)
  ![Same gutter at 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f2-b-gutter-2540.png)

### F3 — Today's Fixtures splits one competition into several blocks with the same heading

- Issue: https://github.com/waigore/footballsim/issues/971
- Kind: bug, minor
- On 14/JUL the list reads `UEFA NIGHT · CHAMPIONS LEAGUE · 01` (5 rows), then
  `UEFA NIGHT · CONFERENCE LEAGUE · 01` (9 rows), then `UEFA NIGHT · CHAMPIONS LEAGUE · 01` again
  (4 rows). The day is sorted by kick-off time across competitions, but the block heading is emitted
  every time the competition changes, so a competition re-appears under a repeated heading instead of
  one block. Headings measured at y = 124, 346 and 724 at 1600x900; the repeat is the same shape at
  2540x1420.
- Screenshots:
  ![Champions League heading appears twice with Conference League between](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f3-a-headings-1600.png)
  ![Same three blocks at 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261202-f3-b-headings-2540.png)

## Clean passes worth recording

- **A watched match to full time works.** Armed `WATCH` on the Derry City v Vestri row, continued,
  took the pre-match briefing (`CONTINUE IN 10 s - SKIP HOLDS THE BRIEFING`), and watched the match
  through half time to the whistle at 90:48. The goal event (57' K. Nielsen) on the match report matches
  the scoreline the hub stored.
- **Drawer, table, calendar, stats, teams of interest, transfers and system** all read cleanly at both
  sizes: nine nav items and the `LONG-PRESS A TEAM NAME TO MARK IT` footer fit, the league table spreads
  its columns to the window at 2540, and the calendar legend is legible.
- **Type scales with the window.** Row names go 12 px → 18 px between 1600 and 2540 and the table header
  grows with them, so nothing here is the `RUB-P1-07` fixed-size failure.
- **Load League lists 61 saves** with an inline delete affordance, and the empty-state copy is present
  when a season has no saves.
- **Pre-match briefing** for `uefa-UCL-Q1-01-2` shows both formations (4-4-2 L / 4-4-2 W), OUT/BAN
  lines, quotes and a `MATCHDAY BRIEFING` line that names the round.

## Method note

The game was left running under `DISPLAY=:91`; the wedge in F1 means this save cannot be advanced any
further, so the session stopped there rather than restarting a fresh save. The match HUD's own sizing
was not judged, per the skill scope.
