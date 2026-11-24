# Evidence — issue #82

- Issue: https://github.com/waigore/footballsim/issues/82
- PR: [#88](https://github.com/waigore/footballsim/pull/88) (merged `31ee91a`)
- Parent: [#81](https://github.com/waigore/footballsim/issues/81) —
  [evidence/issue-81](evidence/issue-81)
- Platform(s) exercised: docs only

## Expected

REQ-P1-07 and RUB-P1-07 say plainly that all non-match chrome reads comfortably
and scales with the viewport on every platform, match overlay out of scope, with
no new requirement ID and inside the 500-word docs limit.

## Proof

`docs/requirements.md`:

```text
- REQ-P1-07 — Readable UI: contrast, type, density; non-match chrome (menus, settings,
  league hub/table, calendar, encyclopedia, full-time summary, confirms) reads
  comfortably and type/chrome scale with the viewport on every platform;
  match overlay excepted.
```

`docs/rubric.md`:

```text
| RUB-P1-07 | Non-match type comfortable; scales with viewport (REQ-P1-07) |
```

```text
python tools/lint_docs_words.py
docs/requirements.md    498  ok
docs/rubric.md          499  ok
All 12 docs ≤ 500 words.
```

## Notes

- No ID added, removed or renumbered; the extra wording is paid for by trimming
  phrases that repeated other requirements (pillar intents, non-goals, P5-07/08
  clauses).
- The scoring bar and the requirement now match, so a review can fail a PR for
  hairline non-match type without a judgement call. The principle itself is
  recorded in [DR-20261124-03](dr-20261124-03) (issue #83).
