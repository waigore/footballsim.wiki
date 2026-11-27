# Evidence — issue #333

- Issue: https://github.com/waigore/footballsim/issues/333
- PRs: https://github.com/waigore/footballsim/pull/335 (merged)
- Platform(s) exercised: CI / docs (no game UI)

## Expected

- Tier-2 overall coverage gate is 90% in CI and docs
- Tier-1 patch coverage remains 80%
- Coverage path scope unchanged
- Sticky failure issues are labelled `ci-tier2` and `todo`

## Proof

### Workflow / docs

- `.github/workflows/tier2.yml`: `gd-tools coverage show --min 90`; sticky create/refresh applies `ci-tier2` and `todo`
- `docs/testing.md`, `docs/pull-requests.md`, `AGENTS.md`: tier-2 overall **90%**; sticky `ci-tier2`+`todo`; tier-1 patch still **80%**

### Logs

Last successful tier-2 `tests-full` before this change (run 45873192705):

```text
gd-tools coverage show --min 80
90.3% line coverage
90.3% line coverage (threshold: 80%)
```

Docs lint:

```text
All 12 docs ≤ 500 words.
```

## Notes

Gate raise only; path excludes unchanged. Coverage already ≥90% on that trunk run, so #334 can confirm under `--min 90`.

Status: ready for review after merged #335.
