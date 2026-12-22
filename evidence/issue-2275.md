# Evidence — issue #2275

- Issue: https://github.com/waigore/footballsim/issues/2275
- PRs: https://github.com/waigore/footballsim/pull/2331 (merged)
- Platform(s) exercised: Linux headless UI robot on phone landscape (913x411, seed 1401) and phone portrait (411x914, seed 1402); CI desktop captures (1600x900) for the nine graded league screens.

## Expected
Every non-match control on the league screens is at least 44 design units tall on touch viewports: new-league, league-setup, league-hub, league-table, league-calendar, league-stats, league-rules, league-cups, league-interest and league-player-interest.

## What changed
- **Text fields** (new league name, setup quick search, clubs and players of interest search, stats team filter) are 44 tall on touch.
- **League stats**: matchday rows and leader rows are 44 tall on touch, with their text centred.
- **Domestic cups**: the REVEAL DRAW chip is 44 tall on touch and stays inside its cup card.
- **Club names** in hub fixture cards, the calendar, the league table and the rules board: the tap area around each name is at least 44 tall and 28 wide on touch. It stays inside its fixture card and moves aside from the watch toggle next to it. On table and rules rows the whole row already opens that club, so no extra small door is added there.
- Desktop layouts are unchanged.
- The ten #2275 entries were removed from `tools/e2e/ui_robot/known_findings.json`.

## Proof

### UI robot: touch targets under 44 on the ten league screens
The robot was run with an empty known-findings list, so it reports every finding.

| Viewport | Before (main) | After (PR #2331) |
|----------|---------------|------------------|
| phone portrait 411x914 | 220 (hub 135, table 20, rules 20, calendar 20, stats 18, cups 3, five fields 1 each) | 0 |
| phone landscape 913x411 | 112 (hub 49, calendar 20, stats 18, table 11, rules 7, cups 3, five fields 1 each) | 0 |

No new overlap findings appeared. The one other finding left on these screens is the league-table label overlap, which belongs to #2274.

```text
UI_ROBOT viewport=phone_portrait seed=1402 visited=29 findings=0 (vs trimmed baseline) OK
UI_ROBOT viewport=phone_landscape seed=1401 visited=29 findings=0 (vs trimmed baseline) OK
```

Before, sample sizes reported: fields 38, stats matchday rows 34, stats leader rows 23, REVEAL DRAW chips 24, club names 15 to 18 tall (some only 12 wide).

### Screenshots (desktop CI captures, unchanged layout)
![league-hub](images/ux-pr2331-e13cae8f-league-hub.png)
![league-stats](images/ux-pr2331-e13cae8f-league-stats.png)
![league-cups](images/ux-pr2331-e13cae8f-league-cups.png)
![league-calendar](images/ux-pr2331-e13cae8f-league-calendar.png)
![new-league](images/ux-pr2331-e13cae8f-new-league.png)

### Tests
- New suite `tests/test_league_touch_targets.gd` (8 tests): name-door growth, keeping inside a card, dropping a redundant door, moving off a toggle, stats/cups/interest touch heights, desktop heights unchanged.
- Tier-1 impacted suites and `ux-vlm` passed on the PR.

## Notes
The pre-match, shell and encyclopedia items belong to #2274 and were left alone.
