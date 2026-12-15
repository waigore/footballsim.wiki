# Evidence — issue #1689

- Issue: https://github.com/waigore/footballsim/issues/1689
- Container sub-issues: #1690 (sim/data, merged #1705), #1691 (UX, merged #1781), #1692 (constraints/wiki/formal, merged #1782)
- PRs: https://github.com/waigore/footballsim/pull/1705 · https://github.com/waigore/footballsim/pull/1781 · https://github.com/waigore/footballsim/pull/1782 · https://github.com/waigore/footballsim/pull/1783
- Platform(s) exercised: headless Godot 4.7.2 (shared sim path) and desktop 1600×900 captures (touch shares the same controls at 44 units)

## Expected

The player can turn Watch off on a Teams of Interest fixture, choose this match
only or all for each followed side, and keep that choice across reload and
re-sync. A per-club preference defaults new ties to Watch, a second followed
side resolves watch-wins, and the ToI sheet restores a club with WATCH ALL.
Continue / Auto Advance auto-sim opted-out ties without opening the viewer.

## Proof

### Sim/data slice (merged #1705)

- `league_fixture.watch_choice` (`unset | watch | auto`) stores the per-fixture player choice.
- `league_watch_pref (club_id, watch)` stores the per-club preference beside the interest shortlist; a missing row means watch.
- `LeagueInterest.resync()` updates only `unset` fixtures and applies watch-wins across the followed sides.
- Follow resets the preference to watch and re-forces Watch; unfollow deletes the preference and releases the flags.
- Continue / Auto Advance sim any `watched = 0` fixture, so opted-out ties sim and move on.

### UX slice (merged #1781)

- Turning Watch off on a followed fixture opens one confirm: `THIS MATCH ONLY`,
  `ALL FOR <ABBR>` for each followed side (both sides when both clubs are
  followed), or `CANCEL`. `Enter` toggles the focused choice and `Esc` cancels;
  touch taps the choices and `CONFIRM`.
- The followed fixture chip is the normal `WATCH`/`AUTO` door. Turning Watch on
  for one match skips the confirm; an opted-out tie reads `AUTO` and is
  auto-simmed.
- The Teams of Interest sheet adds a per-club `WATCH ALL` control beside
  `ALERTS` and `REMOVE`; it restores the club preference and re-arms its
  unplayed ties.
- The follow card states that a followed club's games default to Watch.
- The confirm choices stay on one line (follow-up #1783) so label and subtitle
  cannot collide in the shared tick layout.

![League hub with a followed fixture on Watch](images/ux-issue1689-league-hub-ci2.png)

![Teams of Interest with WATCH ALL for two followed clubs](images/ux-issue1689-league-interest-ci.png)

### Tests

The final PR runs passed every impacted suite and every required CI check:

```text
#1781 tests  pass  3m46s
#1781 ux-vlm pass  1m3s
#1782 tests  pass  3m4s
#1782 ux-vlm pass  18s
```

The focused suites cover the confirm choices and persistence
(`test_ui_league_watch_confirm`, `test_league_surface`), the ToI WATCH ALL
control (`test_league_setup`, `test_league_sheets`), the watch chip
(`test_ui_plan_rows`, `test_league_interest`), marker survival / watch-wins /
bulk resets (`test_interest_constraints`), and the ADVANCE TO DATE carve-out
(`test_league_advance_date`).

### Formal checks (merged #1782)

```text
python3 tools/constraints/check.py --domain interest --check --plants \
  --oracle scripts/sim/league/interest_constraints.gd --print-summary
11 predicates, 11 with tiers, 0 deferred, 11 plants, 2 controls, 1 alloy maps

python3 tools/constraints/check.py --all --check
31 registries, 333 facts, 0 pending

python3 tools/formal/alloy_check.py --model tools/formal/interest/model.als \
  --broken-from data/interest_plants.json
alloy: model.als clean and satisfiable; 1 broken variant(s) caught
```

- `C-INT-02` now covers explicit choices and sanctions the ADVANCE TO DATE
  force-Auto pass.
- `C-INT-09` proves marker survival, `C-INT-10` proves watch-wins, and
  `C-INT-11` proves the player bulk reset.
- Oracle plants add an explicit-Auto mismatch, a two-sided watch-wins breach and
  a must-miss played force-Auto control; the Alloy sanity run requires a played
  followed tie on Auto with no choice.

### Wiki

[Interest constraints](interest-constraints), [Season §Teams of Interest](season),
[UX — League season](ux/league-season), [UX](ux), [Domestic cups](domestic-cups)
and [UEFA](uefa) now document per-fixture and per-club Auto, WATCH ALL, the
marker table, watch-wins and the ADVANCE TO DATE carve-out.

### CI

#1705, #1781, #1782 and #1783 all merged with their required checks green:
`static-lints`, `constraints-lint`, `tests`, `build`, `e2e-smoke`,
`ai-bench-report` and `ux-vlm`.

## Notes

All container tasks are complete: sim/data, the UX confirm and WATCH ALL
control, the constraint registry/oracle/plants/Alloy revision, and the wiki
follow-promise update. Ready for verification.
