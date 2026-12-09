# Evidence — issue #1380

- Issue: https://github.com/waigore/footballsim/issues/1380
- Parent: https://github.com/waigore/footballsim/issues/1377
- PR: https://github.com/waigore/footballsim/pull/1450
- Platform(s) exercised: Linux headless (Godot 4.7.2), GitHub Actions

## Expected

The remaining player-name surfaces carry the shared hold and gold grammar:
Players of Interest rows, pre-match elevens and `OUT` rows, match-report event
lines, Stats leaders, the transfer hub's `LIVE INTEREST` / `ON LOAN` / `NEWS` /
`FREE AGENTS` / `TOP MOVERS`, `OPEN FEED`, deal and negotiation titles, global
search player hits and the podium top scorer. The Player Wiki header star is a
custom PNG (with a 44×44 compact-phone mode), not a text glyph. FFP rows stay
club-only; pitch tokens and `HUD_TOP_BAND` stay excluded.

## Proof

Changed surfaces publish `InterestNames` player zones through the existing
`InterestHold` wiring, so a hold opens the `PLAYERS OF INTEREST` card and a tap
keeps its old door. Starred names paint gold on the pitch, leader tables, report
lines and the top-scorer line; market rows already pin gold.

Local gate on the branch:

```text
63 impacted suites, 1,575 passed, 0 failed
lint_no_comments: 839 in-scope .gd files comment-free
lint_entity_doors: 46 surfaces clean
impact map: complete (872 paths)
```

New assertions cover shortlist rows, Stats leaders, every transfer band, the
news feed, deal/war titles, report event lines, the podium scorer, global search
player hits, the pre-match hold and the compact star door.

## Status

Merged in #1450. Tier-1 checks on the squash merge: `static-lints`,
`constraints-lint`, `build`, `tests` (2m 9s), `e2e-smoke` (2m 25s) and `ux-vlm`
(1m 23s) all pass; patch coverage 81%. The live captures are the `ux-vlm` shots
listed in the PR. Merged PRs #1442, #1444 and #1445 carry the earlier panel,
sheet, brief and wiki/HUD hold work.
