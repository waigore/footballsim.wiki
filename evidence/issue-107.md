# Evidence — issue #107

- Issue: https://github.com/waigore/footballsim/issues/107
- Parent: #103 · Design record: [DR-20261125-12](dr-20261125-12)
- Rules: [Season](season) · [UX — League season](ux/league-season) ·
  [UX — Match screen](ux/match-screen) · [UX — Team dashboard](ux/team-dashboard)
- Platform(s) exercised: Linux desktop in a real windowed run at 1600×900
  (Xvfb with Mesa **llvmpipe**, software rendering). **No physical handset run**
  in this pass; the gesture, the card's geometry and the picker/HUD doors are
  covered headlessly at phone metrics by the suite.

## Expected

A club name is a door to the shortlist wherever the game prints one: holding it —
long-press on touch, click-and-hold with a mouse — raises one card naming the
club and offering `FOLLOW <ABBR>` / `STOP FOLLOWING <ABBR>`. A short tap keeps
the press it always ran, a drag scrolls instead, and with no league save open the
hold is an ordinary press. A followed club's name prints gold on the same
surfaces, and the one write it makes is the season's shortlist.

## Proof

`tools/interest_long_press_shots.gd` (a real windowed run, not headless) built a
generated season, played a round, held the first club name the hub painted, took
the card's door, then held the scoreboard's name in a match between two clubs:

```
SHOT long_press_hub
SHOT long_press_followed
SHOT long_press_hud
EXIT season=long-press-season-3 interests=["BOU"] club=BOU
```

![The held name raises the card: TEAMS OF INTEREST, the club, the rule, FOLLOW BOU](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-107-hub-menu.jpg)

![After the door: BOU is gold in the fixture list, and its game's chip reads FOLLOWED](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-107-hub-followed.jpg)

![The same hold on the broadcast scoreboard, over a followed club: STOP FOLLOWING BOU](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-107-hud-menu.jpg)

### What the suite pins

`tests/test_interest_long_press.gd` (27 tests) drives the grammar, the card and
every surface that hosts them:

- **Clock and travel** — a short tap is still a click, the hold fires once after
  0.45 s, travel past 8 units cancels it, a shaky hand below the slop still
  holds, and a press on plain chrome never holds.
- **The card** — stays inside the sheet at the bottom-right corner, flips above
  the press when there is no room below, the door says what a press *does*
  (`FOLLOW` / `STOP FOLLOWING`), and every press is answered while it is up.
- **The strips** — the registry names the club under a point, a repaint that
  moved nothing does not grow it, and the strip covers the glyphs it painted.
- **The hold** — opens for the named club, the release that raised the card does
  not dismiss it, the door writes exactly once, a press beside the card dismisses
  without a write, and with no season there is no card and the press is ordinary.
- **The shared pointer** — a hold under the pointer swallows the click the row
  would have run, a short tap still clicks, a drag scrolls instead of holding.
- **The real surfaces** — the league hub raises the card from a painted fixture
  name and its door writes the season; `Esc` closes the card before the sheet;
  the fixture picker holds a card and follows from it; the match overlay holds a
  scoreboard name, follows from the card, picks the new set up for the gold, and
  a short tap on the same name still opens the club page; the encyclopedia's
  league rows and the team page's own title name their clubs, and a followed club
  is gold on the page.

The neighbouring suites that paint these surfaces all still pass: 369 tests over
the 27 suites the impact map selects for this change.

## Notes

- The overlay (HUD, picker, modals) needs a league save for the shortlist: with
  no save the card is not drawn at all, per the issue's "prefer hide/disable when
  no save".
- Interest writes go through `LeagueSeason.set_interest`, so the Watch rule
  from [#104](https://github.com/waigore/footballsim/issues/104) applies the
  moment the door is pressed: the followed club's unplayed games are on Watch
  before the card closes.
- Follow-up fix (merged, PR #150) made the scoreboard re-read the shortlist
  when the season's state changes; the first pass read it once per season and
  could show a stale gold.
