# Evidence — issue #104

- Issue: https://github.com/waigore/footballsim/issues/104
- Design record: [DR-20261125-09](dr-20261125-09)
- Rules: [Season](season) · [UX — League season](ux/league-season) ·
  [UX — Team dashboard](ux/team-dashboard)
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900 and at
  980×520 (narrow sheet). **No physical handset run** in this pass; the sheet
  layout and the door's clearance are covered headlessly at phone metrics.

## Expected

A club on a season's **Teams of Interest** shortlist has every unplayed fixture
it plays on **Watch**: the clock holds on that fixture's date and Continue opens
it on the engine. Unmarking returns those fixtures to `AUTO` unless the opponent
is still followed, and the shortlist survives a quit and a reload. A followed
game's chip states the rule (`FOLLOWED`) instead of offering a switch the rule
would undo, and the club's name is gold wherever the season lists clubs.

## Proof

`tools/league_interest_shots.gd` (a real windowed run, not headless) built a
generated season, played two rounds, followed **MUN**, and walked the surfaces:

```
SHOT interest_hub
SHOT interest_table
SHOT interest_team_page
EXIT season=interest-season interests=["MUN"]
```

![The followed club's name is gold and its game's chip reads FOLLOWED](images/issue-104-hub-followed.jpg)

![The full table carries the same gold mark](images/issue-104-table-followed.jpg)

![The team page's header carries the gold FOLLOWING door, clear of BACK and ✕](images/issue-104-team-page-following.jpg)

`tests/test_league_interest.gd` drives the rule through the real season: marking
a club puts all 38 of its unplayed games on Watch, `Continue` holds exactly that
one game while the rest of the day settles, `set_watch(…, false)` on a followed
fixture is refused, unmarking releases the club's other games while a fixture
between two followed clubs stays on Watch until neither side is, the shortlist
survives `close()`/`open()`, and a save written before the table existed opens
with an empty shortlist. `tests/test_wiki_interest.gd` covers the door's target,
wording, geometry and press, and the host's write against the open season.

## Notes

- Unmarking releases a manual `WATCH` on the same club's unplayed fixtures too:
  the save keeps no record of which flag came from the shortlist.
- The left panel list/search (#106), long-press on every name surface (#107) and
  the Stats panel item (#108) are not part of this pass.
