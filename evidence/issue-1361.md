# Evidence — issue #1361 (wiki and Design Record supersession)

- Issue: https://github.com/waigore/footballsim/issues/1361
- PRs: wiki commit `0440f38`; https://github.com/waigore/footballsim/pull/1423; https://github.com/waigore/footballsim/pull/1452
- Platform(s) exercised: wiki + repo docs

## Expected

A new Design Record accepted and indexed, `DR-20261128-25` marked superseded,
new `Player development` and `Development constraints` pages consistent with the
code and registry, no stale "OVR is static" / "intake lands on senior bench"
claims on live rule pages, UX player and club pages documenting the new sections,
and `docs/deferred.md` updated and passing `docs-lint`.

## Proof

### Pages

- [Player development](player-development) — monthly curve, five families, grades,
  academy staging, promotion and graduation.
- [Development constraints](development-constraints) — prose mirror of `C-DEV-01..07`.
- [DR-20261208-07](dr-20261208-07) — accepted; `DR-20261128-25` reads
  `superseded by DR-20261208-07`.
- [design-records](design-records) and [design-changelog](design-changelog) index it.
- [UX — Player dashboard](ux/player-dashboard) documents `DEVELOPMENT`;
  [UX — Team dashboard](ux/team-dashboard) documents the `ACADEMY` hub.

### Logs

```text
python3 tools/lint/lint_docs_words.py
All 36 docs ≤ 500 words.
```

Live rule pages (Youth intake, Multi-season, Player attributes, Transfers,
Registration and associations, Simulation rules) carry no stale claims.
`docs/deferred.md` now records the whole theme as live (PR #1452); the only
remaining item is the deferred Tier C Alloy model, filed as #1451.

## Notes

The old "no development" rule is gone from live pages; only the two Design
Records describe the supersession, which is correct.
