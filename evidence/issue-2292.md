# Evidence — issue #2292

- Issue: https://github.com/waigore/footballsim/issues/2292 (container https://github.com/waigore/footballsim/issues/2290)
- PRs: https://github.com/waigore/footballsim/pull/2413 (merged) — seed ACL Elite and ACL Two, East/West clubs and stubs, prize tables and the AFC toggle
- Platform(s) exercised: seed build and headless seed tests; static seed data shared by desktop and mobile

## Expected

Seed the two Asian continental competitions before the simulation lands:

- `ACLE` and `ACL2` rules, round dates, the fixed 2026/27 East and West access
  lists, authored inactive-nation clubs/stubs, real ratings where the EA FC sheet
  already covers Saudi Arabia, UAE, China and India.
- The `AFC` continental toggle under `asia_oceania` in the league regions.
- Asian prize tables converted to pounds sterling in the market rules.
- No New Zealand club in any Australian Asian entry slot, and `docs/data.md` at
  or under 500 words.

## Proof

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| 32-club ACL Elite (16 West + 16 East) and 32-club ACL Two fields | #2413 `tools/seed/afc_seed_data.py`, `afc_club_order`, `competition_member` | `tests/test_afc_seed.gd` field counts (`ACLE:LS` 14+14 plus `ACLE:PS` 4+4; `ACL2:GS` 12+13 plus `ACL2:PS` 4+2 and four ACL Elite drops) |
| Saudi, UAE, China and India map to real ratings; other associations ship stubs | #2413 authored clubs and sheet matching | `tests/test_afc_seed.gd` `SHEET_CLUBS` all have ≥18 sheet players; 53 stub clubs |
| No New Zealand club in any Australian Asian slot | #2413 seed filter plus pass-down | `tests/test_afc_seed.gd` counts 0 `NZL` clubs in `competition_member` |
| League regions metadata and Asian prize tables | #2413 `data/league_regions.json` (`AFC`, `ADDS ACLE · ACL2`, `default_on`), `data/market_rules.json` `prize.afc` | `tests/test_afc_seed.gd` champion/participation/knockout amounts; `docs/data.md` word check |
| `docs/data.md` at or under 500 words | #2413 docs | `python3 tools/lint/lint_docs_words.py` |
| Desktop and mobile playable once Sim and UX land | #2293 and #2294 | [evidence/issue-2293](evidence/issue-2293), [evidence/issue-2294](evidence/issue-2294) |

### Seed test run

```text
$ gd-tools test tests/test_afc_seed.gd
Total: 5  Passed: 5  Failed: 0  Skipped: 0  Duration: 0.39s
[OK] All 5 test(s) passed.
```

### Docs word check

```text
$ python3 tools/lint/lint_docs_words.py
All 41 docs ≤ 500 words.
```

## Notes

- The Wiki sub-issue (#2291) published the rules first; the seed fields follow the
  fixed 2026/27 access table and the corrected prize figures (`$10m` ACL Elite
  champion, `$4m` runner-up, wins only) — see
  [evidence/issue-2291](evidence/issue-2291) and [AFC Continental Competitions](../afc).
