# Evidence — issue #258 (container)

- Issue: https://github.com/waigore/footballsim/issues/258
- Sub-issues: #259 (seed), #260 (promotion, play-offs, swap), #261 (wizard)
- PRs: [262](https://github.com/waigore/footballsim/pull/262) (code, merged),
  [263](https://github.com/waigore/footballsim/pull/263) (docs follow-up, merged),
  [264](https://github.com/waigore/footballsim/pull/264) (podium paint, merged)
- Platform(s) exercised: macOS arm64, 1600x900 and a phone-scaled sheet

## Expected

Ship the English pyramid from the Premier League down to the National League,
linked by promotion and relegation with the real 2026/27 play-offs, and group
New League's picks by country with cascade selection.

## Proof

| Sub-issue | Page |
|-----------|------|
| #259 seed | [evidence/issue-259](evidence/issue-259) |
| #260 bands, play-offs and the swap | [evidence/issue-260](evidence/issue-260) |
| #261 country wizard | [evidence/issue-261](evidence/issue-261) |

Theme acceptance, one line each:

- **Any contiguous English stack runs** — a five-tier save builds all five
  calendars (380 + 4×552 fixtures) and the seed ships every tier.
- **Play-offs and automatic movers resolve; the save matches** — four brackets
  settled and four pairs swapped on the evidence seed, every tier keeping its
  size.
- **The wizard groups by country and enforces the cascade** — see
  [evidence/issue-261](evidence/issue-261).
- **Sub-issues cover the agreed workstreams** — #259, #260 and #261 above.
- **Wiki updated** — `Season` → *Linked tiers*, `ux/league-season` → *New
  league*, [DR-20261126-17](dr-20261126-17) and [DR-20261126-18](dr-20261126-18).

## Notes

- Full impacted tier-1 run on the PR: 29 suites, **410/410 pass**, patch
  coverage **90%** (gate 80%).
- `arch-lint` and `docs-lint` pass; `python tools/pl_snapshot.py verify` reads
  8 competitions / 172 clubs / 4309 players.
