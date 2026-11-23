# Evidence — issue #28

- Issue: https://github.com/waigore/footballsim/issues/28
- PRs: https://github.com/waigore/footballsim/pull/44 (merged)
- Platform(s) exercised: macOS desktop (1600×900), phone design space (2400×1080 @ 2.63)

## Expected

Read-only league, club and player dashboards with FM-style cross-links and a
back stack, reachable from the fixture picker and the in-match HUD, on desktop
and mobile, in the broadcast look.

## Proof

![League dashboard](images/issue-26-league-desktop.png)
![Team dashboard](images/issue-26-team-desktop.png)
![Player dossier](images/issue-26-player-desktop.png)
![Phone league dashboard](images/issue-26-league-phone.png)
![In-match LEAGUE door](images/issue-26-match-league-door.png)
![Picker LEAGUE door](images/issue-26-picker-league-door.png)

- Sections: league (table, top scorers, club index, latest results), club
  (season, tactical profile, squad, results, in-sim), player (attributes,
  season, career, in-sim, club link).
- Navigation: `tests/test_wiki_screen.gd` (tap a row, push, crumb, back, close)
  and `tests/test_wiki_entry.gd` (picker, bar, scoreboard, player card).
- Phone: `tests/test_wiki_render.gd` drives the compact sheet, scrolling and
  taps; the league shot above is the phone layout.
- UX pages: [league](ux/league-dashboard), [team](ux/team-dashboard),
  [player](ux/player-dashboard).

## Notes

Full container evidence: [evidence/issue-26](issue-26).
