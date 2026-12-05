# Evidence — #1191 Wiki: live match reads sub-stats; Poisson keeps faces

Landed in [#1202](https://github.com/waigore/footballsim/pull/1202) (merged) plus a
wiki push.

## What changed

- Wiki `player-attributes`: the layer table names the watched match (through
  locked blends) as the sub-stat reader and Poisson + the Simplified cards as
  the face-bar readers; the In the UI copy and "What the sim sees" now describe
  the dual path.
- New `DR-20261205-04`; indexed on `design-records` and prepended to
  `design-changelog`.
- `docs/data.md` drops the "sim reads face bars only" claim.
- `docs/deferred.md` records the live sub-stat work; `docs/constraints-registry.md`
  lists the live-attrs domain.

## Proof

- Wiki: [player-attributes](https://github.com/waigore/footballsim/wiki/player-attributes),
  [DR-20261205-04](https://github.com/waigore/footballsim/wiki/dr-20261205-04).
- `python tools/lint_docs_words.py` — all docs ≤ 500 words.
