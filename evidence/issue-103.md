# Evidence — issue #103

- Issue: https://github.com/waigore/footballsim/issues/103
- Sub-issues: #104, #105, #106, #107, #108, #109, #110 (all closed); their own
  pages where one exists — [issue-104](issue-104), [issue-107](issue-107),
  [issue-109](issue-109)
- Merged PRs: #142 (interest model and Watch sync), #148 (left panel, Stats,
  Teams of Interest), #149 (long press on a club name), #150 (the match HUD
  picks up a club followed mid-match)
- Platform(s) exercised: Linux desktop, real windowed runs on a display at
  **1600×900** and **2560×1440**. No physical handset run in this pass; the
  panel, its search and its destinations are covered headlessly at phone
  metrics by `tests/test_league_panel_ui.gd`.

## Expected

A season's **Teams of Interest** shortlist puts every unplayed fixture a
followed club plays on **Watch**, and unmarking releases them; a long press on
any club name opens the card that follows or releases it, and followed names are
gold. The hub's bottom door bar is gone: **BACK** sits top-left, **CONTINUE**
top-right, and every other destination lives in a **left slide panel**
(Today's Fixtures, Tables, Calendar, Teams of Interest, Stats, System) with its
own icons and a slide-in/out motion. **Stats** holds the played matchdays with
their reports and the **Podium** door. **System** offers Quick Save, Save As,
Load (which fully unloads the save it leaves), Main Menu and Quit. Interest and
window choices survive a reload, older saves still open, and the wiki documents
the chrome and the interest rules.

## Proof

`tools/league_panel_shots.gd` is a real windowed run — it boots the game scene,
builds a generated season, plays eight matchdays and walks the surfaces,
writing one PNG per pose:

```
xvfb-run -a -s "-screen 0 1600x900x24" godot --path . --resolution 1600x900 \
  --script res://tools/league_panel_shots.gd
xvfb-run -a -s "-screen 0 2560x1440x24" godot --path . --resolution 2560x1440 \
  --script res://tools/league_panel_shots.gd

SHOT league_panel_closed
SLIDE held at 0.64
SHOT league_panel_sliding
SHOT league_panel
SHOT league_interest
SHOT league_interest_search
SHOT league_interest_marked
SHOT league_interest_menu
SHOT league_hub_marked
SHOT league_stats
SHOT league_system
SHOT league_save
SHOT league_stats_podium
EXIT interest=["ARS", "AVL", "LIV"] slug=panel-evidence-9
```

### Hub chrome — no bottom door bar

`BACK` top-left, `CONTINUE` top-right, the panel's tab on the left edge, and the
fixtures and table running to the window's bottom edge. Nothing on the bottom of
the hub is a door any more.

![The hub: BACK top-left, CONTINUE top-right, the panel tab at the left edge, no bottom bar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-hub-chrome.jpg)

### The panel and its motion

The panel caught mid-slide and then settled open with all six icon rows. The
sliding frame is the panel's own clock held at `slide` 0.64, frozen and
repainted: its gold right edge sits at 262 px of the 374 px it reaches when
settled (the closed hub paints only the 18 px edge tab).

![The panel part-way through its slide: its right edge is still inside the window](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-panel-sliding.jpg)

![The settled panel: Today's Fixtures, Tables, Calendar, Teams of Interest, Stats and System, each with its icon](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-panel.jpg)

### Teams of Interest

The panel's shortlist reading opens with its search field, an empty state, then
search results, and two followed clubs with their `REMOVE` chips:

![The empty shortlist: search field, "YOUR CLUBS", and the empty-state line](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-interest-empty.jpg)

![Typing ARS lists the matching clubs with an ADD chip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-interest-search.jpg)

![Two followed clubs, 2 MARKED, a REMOVE chip on each row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-interest-marked.jpg)

### Long press, and the gold mark on the hub

A hold on a club name raises the Teams of Interest card over the hub; the
fixtures a followed club plays read `FOLLOWED` and the names are gold:

![A held club name: TEAMS OF INTEREST, ASTON VILLA, the rule in one line, FOLLOW AVL](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-interest-menu.jpg)

![AVL, ARS and LIV are gold; their fixtures read FOLLOWED instead of AUTO](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-hub-marked.jpg)

### Stats — reports and the Podium door

The Stats reading lists the played matchdays with their result counts; once the
season is complete the `PODIUM` door appears beside `MATCHDAY REPORTS`:

![Stats: MATCHDAY REPORTS, played matchdays 1–8, 10 RESULTS each](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-stats.jpg)

![The same Stats with the season complete: PODIUM beside MATCHDAY REPORTS](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-stats-podium.jpg)

### System — Quick Save, Save As, Load, Main Menu, Quit

![The System sheet: QUICK SAVE, SAVE AS, LOAD, MAIN MENU, QUIT, each with its hint](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-system.jpg)

![SAVE AS with the name field open, SAVE and CANCEL](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-save-as.jpg)

### The same chrome at 2560×1440

The panel and its type grow with the window; the six rows keep their icons and
labels, and nothing overlaps or clips:

![The panel at 2560×1440](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-panel-2560.jpg)

![The hub at 2560×1440: BACK, CONTINUE and the tab in the same places](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-103-hub-chrome-2560.jpg)

### Tests

Eight suites, 120 tests, all green on this tree:

```
gd-tools test tests/test_league_panel_ui.gd tests/test_league_interest.gd \
  tests/test_league_system.gd tests/test_league_save.gd \
  tests/test_wiki_interest.gd tests/test_interest_long_press.gd \
  tests/test_league_doors.gd tests/test_league_sheets.gd

Total 120 · Passed 120 · Failed 0 · Skipped 0 · 29.48s
```

| Suite | Covers |
|-------|--------|
| `test_league_panel_ui.gd` | No bottom bar, `BACK` top-left / `CONTINUE` top-right, the panel's slide and every destination, the six distinct icon PNGs, the shortlist's search/add/remove, Stats reports + Podium door, phone metrics |
| `test_league_interest.gd` | A followed club's 38 unplayed games go on Watch, unmarking releases them unless the opponent is followed, the shortlist survives `close()`/`open()`, a save written before the shortlist existed opens with an empty one |
| `test_league_system.gd` | Quick Save, Save As with a typed name, Load unloading the previous season first, A→B→A keeping each season's state, Main Menu keeping the session, QUIT's answerable confirm |
| `test_league_save.gd` | Self-contained saves, named copies, an older save gaining the side columns when it opens |
| `test_wiki_interest.gd` | The team page's follow door: wording, geometry, target and its write against the open season |
| `test_interest_long_press.gd` | The shared 0.45 s hold, its travel slop, and the card's follow/unfollow on the name surfaces |
| `test_league_doors.gd` | The season's key map and press table: every door a press can reach on the hub, table, calendar and Stats |
| `test_league_sheets.gd` | Sheet geometry with no renderer: empty hub, compact and wide, watched and suggested fixtures, a full load list, reports and roundups, a podium with and without a summary, calendar month edges |

## Notes

- The wiki follow-up on the issue is done in this pass: [UX — League
  season](ux/league-season) now documents the panel, `BACK`/`CONTINUE` chrome,
  Teams of Interest, Stats (reports + Podium) and three System actions as the
  only route; the bottom-bar wording is gone from the hub, the flow, the actions
  table and the platform notes. [UX](ux) lists the panel in the screen map.
  [Season](season) already carried the Watch/interest rules (DR-20261125-09).
- The panel owns no league state: it reports the destination on screen and the
  screen decides the pose, which is why the same panel serves the hub, the table,
  the calendar, Stats, the shortlist and System.
- The table sheet keeps its own bottom doors (`BACK`, `COMPACT`, `FULL`); only
  the hub lost its bar.
- Captured with `tools/league_panel_shots.gd`. Two fixes landed on it in this
  pass: it had drifted from the shipped API (`record.completed_matchdays`,
  `open_interest_at`, `system:save`) and could not run as committed; and its
  sliding pose advanced the panel clock without repainting, so the "mid-slide"
  image was the closed hub pixel for pixel. The pose now holds the clock, asks
  the overlay to redraw and prints the held value (PR #159).
