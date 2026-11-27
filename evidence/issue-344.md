# Evidence — issue #344

- Issue: https://github.com/waigore/footballsim/issues/344
- Parent: https://github.com/waigore/footballsim/issues/343
- PRs: https://github.com/waigore/footballsim/pull/345 (merged)
- Platform(s) exercised: Linux CI / local Python 3 lints (repo hygiene; no game UI)

## Expected

- In-scope paths have zero banned comment forms
- Lint/CI fails on a deliberate comment and passes on a clean tree
- AGENTS.md and docs/pull-requests.md state the ban
- Tools and YAML remain unrestricted

## Proof

### Logs

Clean tree:

```text
All 259 in-scope .gd files are comment-free.
```

Deliberate comment probe (string-aware finder on `scripts/main.gd` + trailing `# deliberate`):

```text
probe hits: (198, 1, '#')
would fail: True
```

Docs + arch (after policy notes):

```text
docs/rubric.md          500  ok
docs/skills.md          207  ok
docs/testing.md         500  ok

All 12 docs ≤ 500 words.
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

### Notes

- Scope: `scripts/`, `tests/`, `playtests/` `.gd` only
- `tools/lint_no_comments.py` + CI job `no-comments-lint`
- `tools/strip_gd_comments.py` was the one-shot stripper used for the cleanup
- No Simulation-rules wiki change (owner: repo docs only)

## Status

ready for review (merged #345)
