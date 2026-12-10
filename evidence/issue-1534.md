# Evidence — issue #1534

- Issue: https://github.com/waigore/footballsim/issues/1534
- Record: [DR-20261210-05](https://github.com/waigore/footballsim/wiki/dr-20261210-05)
- Platform(s) exercised: none — documentation only.

## Expected

- One wiki Design Record states the graph selection rule, the layer bans, the
  shrink-only hub ratchet, the 16th-consumer gate, and the fewer-than-five
  foundation-hub target.
- `docs/testing.md` matches it and passes the 500-word docs lint.

## Proof

```text
$ python tools/lint/lint_docs_words.py
docs/testing.md                       500  ok
All 36 docs ≤ 500 words.
```

Design Records index and Design Changelog carry DR-20261210-05 at the top.

## Notes

No player-facing rules page was changed; CI architecture is not a sim rule.
