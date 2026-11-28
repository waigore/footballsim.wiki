# Evidence — issue #496

- Issue: https://github.com/waigore/footballsim/issues/496
- PRs: [PR #507](https://github.com/waigore/footballsim/pull/507) (code, data, UX), [PR #502](https://github.com/waigore/footballsim/pull/502) (docs non-goal), wiki `DR-20261128-33` (#497).
- Platform(s) exercised: macOS desktop; the seed and the rules are shared with mobile.

## Expected

The player can start and finish a season with La Liga and / or La Liga 2 on
desktop and mobile, the sub-issues cover the agreed workstreams, and the wiki
records the Spanish pair's rules.

## Proof

| Workstream | Issue | Evidence |
|------------|-------|----------|
| Wiki rules (`DR-20261128-33`, Season) | #497 | [evidence/issue-497](issue-497) |
| Sim: tiers, bracket, pyramid swap, filial block | #498 | [evidence/issue-498](issue-498) |
| UX: New League, bands, podium, encyclopedia | #499 | [evidence/issue-499](issue-499) |
| Data: ESPN seed for La Liga 2 | #500 | [evidence/issue-500](issue-500) |

A desktop season started as the Spanish pair and finished: the hub carries both
tiers' fixtures, the podium settles two blocks, and the swap moves three each way
(pinned in `tests/test_spanish_pyramid.gd`). The phone poses use the same sheets;
the `LL2` chip label is the narrow-column reading.

## Notes

- Copa del Rey and Supercopa stay under #455; this theme leaves their entry pools
  untouched and hands the real `LL2` clubs over for that pool when it is widened.
- Primera Federación is out of scope, so La Liga 2's bottom four read `RELEGATED`
  with nowhere to go, exactly as the National League and Serie B already do.
