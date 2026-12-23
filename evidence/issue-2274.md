# Evidence — issue #2274

- Issue: https://github.com/waigore/footballsim/issues/2274
- PRs: https://github.com/waigore/footballsim/pull/2338 (merged)
- Platform(s) exercised: Linux headless UI robot on desktop (1600x900, seed 1400), phone landscape (913x411, seed 1401) and phone portrait (411x914, seed 1402); CI desktop captures (1600x900) for the whole graded catalogue.

## Expected
No overlapping sibling controls or labels, and phone touch targets meet the 44-design-unit floor, on the pre-match, main menu / quit confirm, encyclopedia and league table screens.

## What changed
- **Main menu / quit confirm:** the tagline and its gold rule drop by the wordmark's real font descent. The 96-unit wordmark has a 20-unit descent, which ran 8 units into the tagline under the old fixed drop.
- **Encyclopedia key/value rows:** the key sits at the top of its 34-unit row and the value at the bottom. A large (17-unit) value no longer covers the bottom 3 units of its key.
- **League table header:** the save-name and date caption reserves the same right-hand lane as the search field. It no longer runs under the RULES button or tucks under the search field, and its date hover hint follows the caption.
- **Pre-match:**
  - On touch, the pitch starts below the 44-unit BACK and KICK OFF doors, so the club heading door no longer overlaps them.
  - On touch, the pitch shows shirt numbers without name doors. Eleven 44-unit name targets can't fit in a pitch about 144 units tall, and narrow phones already worked this way. The club heading still opens the team page.
  - On desktop, each name door is sized to the drawn name, so neighbouring names no longer overlap.
- The nine #2274 rows were removed from `tools/e2e/ui_robot/known_findings.json`. With #2275's rows already gone, the list is now empty.

## Proof

### UI robot
Before, run on main with an empty known-findings list so every finding shows (#2274 findings only):

| Viewport | Findings |
|----------|----------|
| desktop | encyclopedia key/value 5, menu and quit confirm wordmark/tagline 2, pre-match name doors overlapping 5 |
| phone landscape | the desktop set, plus league-table caption vs RULES 1, pre-match club door vs BACK / KICK OFF 2, pre-match name doors under 44 tall (14) 22 |
| phone portrait | as phone landscape, but encyclopedia key/value 7 |

After, a full run on the merged PR tree against the empty known-findings list:

```text
UI_ROBOT viewport=desktop seed=1400 visited=29 findings=0
UI_ROBOT viewport=phone_landscape seed=1401 visited=29 findings=0
UI_ROBOT viewport=phone_portrait seed=1402 visited=29 findings=0
UI_ROBOT OK visited=29/33 findings=0
```

### Screenshots (CI desktop captures on the PR)
![main-menu](images/ux-pr2338-8eeee428-main-menu.png)
![quit-confirm](images/ux-pr2338-8eeee428-quit-confirm.png)
![pre-match](images/ux-pr2338-8eeee428-pre-match.png)
![encyclopedia](images/ux-pr2338-8eeee428-encyclopedia.png)
![league-table](images/ux-pr2338-8eeee428-league-table.png)

### Tests
- `test_ui_pre_match`: no two doors overlap on any viewport (touch and desktop); a touch pitch publishes no name doors while desktop keeps them; every touch door meets the 44-unit floor (the old `player:` exemption is gone).
- `test_ui_menu_screen`: the wordmark's descent clears the tagline, and the tagline clears its rule.
- `test_ui_wiki_row`: a key/value pair stacks inside its row without touching.
- Tier-1 impacted suites, `ux-vlm`, `e2e-smoke` and the static lints passed on the PR.

## Notes
League-screen touch targets belong to #2275 (PR #2331) and were left alone.
