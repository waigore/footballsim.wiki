# Evidence — issue #605

- Issue: https://github.com/waigore/footballsim/issues/605
- PRs: wiki-only (parent #603); no code change — live shootout already matches the settled law.
- Platform(s) exercised: docs; engine behaviour already pinned by `test_extra_time.gd`.

## Expected

Simulation rules state the shootout law (best takers first; outfield first; keeper last resort; kicks are not goals) without re-deciding those points.

## Proof

[Match](match) § Kicks from the penalty mark states the settled law and cites [DR-20261126-12](dr-20261126-12). Existing tests keep the score unchanged and field the keeper when no outfielders remain.

## Notes

- No new Design Record; the law was already fixed when extra time shipped.
