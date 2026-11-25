# Evidence — issue #169

- Issue: https://github.com/waigore/footballsim/issues/169
- Parent: [#167](https://github.com/waigore/footballsim/issues/167)
- PR: [#179](https://github.com/waigore/footballsim/pull/179) (squash-merged as 1ae620f)
- Platform(s) exercised: macOS desktop and the phone design space (same headless/real-scene suite)

## Expected

- BACK / Esc / Backspace pop one page inside the season and never open the main menu.
- At the stack root BACK is disabled (visible, not actionable).
- The stack holds 30 pages and drops the oldest.
- System → MAIN MENU still leaves the league and clears the trail.
- The stack is not persisted in the save.

## Proof

The capture run prints the BACK door each pose laid out — `back=disabled nav=0` at the hub
root, `back=enabled` on every reading with history behind it — on the container page:
[evidence/issue-167](issue-167).

```text
POSE mode=hub back=disabled nav=0
POSE mode=calendar back=enabled nav=1
POSE mode=report back=enabled nav=2
POSE mode=report back=enabled nav=3
POSE mode=table back=enabled nav=3
```

`tests/test_league_nav_stack.gd` covers the rule end to end: the cap drops the oldest page,
the root consumes back keys and the click without moving, a panel jump pops to the sheet it
came from, a Stats matchday returns to Stats, System returns to the page it covered, Load
over the season returns to System, MAIN MENU closes and clears, `open_season` starts at the
root, and no `nav` key ever reaches the save. The door and panel suites were updated to the
new exit path (`BACK` no longer closes the season).

## Notes

Rule recorded in [DR-20261125-18](dr-20261125-18). Stack lives in `LeagueNavStack` on the
screen (session UI state); every forward door pushes once through `LeagueDoors.go` /
`LeagueScreen.push_page`.
