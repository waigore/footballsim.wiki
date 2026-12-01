# Evidence — issue #843

- Issue: https://github.com/waigore/footballsim/issues/843 (container)
- Sub-issues:
  - #844 FA Cup first-drawn home — [evidence/issue-844](issue-844) (merged #850)
  - #845 Neutral cup venues, Poisson and UI — [evidence/issue-845](issue-845) (merged #855, #860)
- Platform(s) exercised: headless sim + tests on Linux; desktop Control-tree tests for the wiki/bracket/HUD surfaces. Android shares the same seed rules and Control tree but was not exercised here (no `adb`/device; #818 records the gap).

## Expected

Domestic-cup hosting matches real law: the FA Cup hands rounds 1–5 to the first
club drawn, and every `host: neutral` round across the cups and supercups plays
at a named venue with no home advantage and neutral presentation. The other cups
keep their existing lower-tier hosting.

## Proof

FA Cup early rounds draw first-ball home; other cups keep the lower-tier host.
Every neutral round carries its named venue, strips the Poisson and engine home
edge, and shows the ground in pre-match, bracket, HUD and cup wiki. Full proof,
logs, screenshots index and formal-verification output are on the two sub-issue
pages:

- [evidence/issue-844](issue-844)
- [evidence/issue-845](issue-845)

Formal verification (knockout domain): `C-KO-05` (draw-order home), `C-KO-06`
(neutral venue named), `C-KO-07` (no neutral home edge); the oracle scan is green
with 7 predicates and both sub-issue plants trip their ids.

## Notes

- #844 landed first as PR #850 (seed `host: draw` flip plus the wiki draw note).
- #845 landed as PR #855 (named venues, no-edge, neutral UI) and PR #860 (derive
  the venue from the round rule; drop the venue column).
- Wiki: Domestic cups, Knockout constraints, DR-20261201-04, Design Changelog.
