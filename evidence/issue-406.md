# Evidence — issue #406

- Issue: https://github.com/waigore/footballsim/issues/406
- PRs: the `feat(ui)` commit that carries it (fix PR opened from `feat/results-filter`)
- Platform(s) exercised: macOS arm64, real window, 1600 × 900 (desktop) and the
  411-unit design sheet (phone pose)
- Wiki: [UX — League season](ux/league-season) §Results filters

## Expected

From the issue's acceptance list:

1. Mixed-day `RESULTS` shows competition chips (`ALL` + the shorts for leagues
   with results that day), usable with touch and mouse.
2. Choosing a league chip shows only that league's results.
3. The Teams of Interest filter keeps only matches with at least one followed
   club and combines with a league chip.
4. `ALL` with the interest filter off restores the full grouped day.
5. Single-league days hide the competition chip row.
6. `CONTINUE` / `BACK` behaviour is unchanged.
7. Desktop and mobile both playable.
8. Automated tests cover: chips absent on one competition, chips present and
   filtering on two or more, the interest filter and its combination, `ALL`
   restoring the list.

## Proof

Captured with `godot --path . --resolution 1600x900 --script
res://tools/result_chips_shots.gd` on a real window; the numbers are that
tool's own output.

```text
CHIPS mixed desktop vp=(1280.0, 720.0) touch=true rows=20 resultleague:=150x44@24,66 resultleague:PL=150x44@182,66 resultleague:LL=150x44@340,66
CHIPS ll desktop vp=(1280.0, 720.0) touch=true rows=10 resultleague:=150x44@24,66 resultleague:PL=150x44@182,66 resultleague:LL=150x44@340,66
CHIPS interest desktop vp=(1280.0, 720.0) touch=true rows=1 resultleague:=150x44@24,66 resultleague:PL=150x44@182,66 resultleague:LL=150x44@340,66 resultinterest=150x44@498,66
CHIPS mixed phone vp=(730.6667, 411.0) touch=true rows=20 resultleague:=150x44@24,66 resultleague:PL=150x44@182,66 resultleague:LL=150x44@340,66
```

Every chip is 44 design units tall in both poses — over the 44-unit tap
minimum — and the strip sits at `y = 66`, under the 58-unit header, pinned so
the list scrolls beneath it.

### Screenshots

Mixed day, desktop — `ALL` selected, 20 rows:

![RESULTS with competition chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-406-mixed-desktop.png)

The same sheet scrolled 420 units — the chips stay under the header on an
opaque strip and no row bleeds through:

![RESULTS scrolled under the sticky chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-406-scrolled-desktop.png)

`LA LIGA` chosen — 10 rows, all La Liga, its league heading kept:

![RESULTS filtered to La Liga](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-406-ll-desktop.png)

`FOLLOWED` on — one row, the Arsenal match; `ALL` stays selected because no
competition is chosen:

![RESULTS with the Teams of Interest filter](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-406-interest-desktop.png)

The 411-unit design sheet — the chips keep 44-unit targets and the header keeps
`CONTINUE` top-right:

![RESULTS at 411 design units](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-406-mixed-phone.png)

## Notes

- Acceptance 1–5 are read off the shots and the printed geometry; 5 also has a
  test that a one-competition roundup lays out no chip at all.
- Acceptance 6: the RESULTS header still carries `BACK` and `CONTINUE` in the
  shared corners; `CONTINUE` still only leaves the sheet and settles nothing
  (the doors are untouched — the new chips route through their own action file).
- Acceptance 8 lives in `tests/test_multi_league.gd`: a mixed-day layout test
  (chips, selection, pinned, 44-unit targets in two poses), a league-filter
  test (kept rows and `ALL` restoring the count), a one-league test (no chips),
  an interest test (chip only for a followed day, kept match, combination with
  a league, empty note) and a live screen test that presses the chips through
  `LeagueScreen.click` and checks a new roundup resets them.
- The wiki follow-up is done: the Roundup row and the new §Results filters on
  [UX — League season](ux/league-season) describe the chips, the `FOLLOWED`
  toggle, the hidden single-league row and the session-only reset.
