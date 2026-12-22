# Evidence — issue #2273

- Issue: https://github.com/waigore/footballsim/issues/2273
- PRs: https://github.com/waigore/footballsim/pull/2320 (merged)
- Platform(s) exercised: Linux desktop (headless UI robot, desktop viewport, seed 1400); CI tier-1 tests, ux-vlm and UI robot on the PR

## Expected
League News (`league-news`) scrolls on mouse wheel and touch drag, and its controls do not overlap.

## Cause
Pressing **OPEN FEED** on Transfers switched the league screen to Market News but never laid the screen out again. The body kept the Transfers sheet's rows (the `transfer:window:*` doors) and its scroll offset. Those stale rows sat under BACK, and the body was not showing the feed, so the robot's scroll did not move it.

## Fix
The OPEN FEED door now refreshes the screen, like every other market door. The feed opens at the top with only its own rows. Both #2273 entries were removed from `tools/e2e/ui_robot/known_findings.json`, so the UI robot now fails if either problem comes back.

## Proof
### Tests
`tests/test_league_surface.gd` (`test_market_and_save_doors_answer_through_the_hub`): scroll Transfers to the bottom, press OPEN FEED, then check the feed is at scroll 0 and has no `transfer:` door left in its body. Green in CI on PR #2320.

### UI robot (desktop, seed 1400, after the fix, with the #2273 entries removed)
```text
UI_ROBOT viewport=desktop seed=1400 visited=29 findings=12 wall=164.2s
```
No `league-news` finding was reported. The only failures were stale touch-only baseline entries, which a single non-touch viewport cannot reproduce.

### Screenshots
Transfers screen (CI ux-vlm capture for PR #2320; the screen that owns the OPEN FEED door):

![Transfers](images/issue-2273-league-transfers.png)

### Merged
- https://github.com/waigore/footballsim/pull/2320 (merged 2026-12-22, squash `015e7871`)
