# Evidence — issue #244

- Issue: https://github.com/waigore/footballsim/issues/244
- Changes: wiki pages + repo docs (no code)
- Platform(s) exercised: docs-lint, wiki page reads

## Expected

Wiki and in-repo docs match the confirmed German pack, and no out-of-scope line
still bans extra time, shootouts or the German snapshots.

## Proof

### Wiki

- [Match](match): extra time and shootouts in scope, the clock windows, the
  `shootout` phase, the seeded determinism note ([DR-20261126-12](dr-20261126-12)).
- [Season](season): the four shipped competitions, per-competition rules,
  `## Promotion and the Relegation` (place bands, two legs, no away goals,
  penalties, the once-only membership swap, no second season), and the podium's
  blocks.
- [UX — League season](ux/league-season): the linked `GERMAN FOOTBALL` control,
  badges for `BL`/`BL2`, `promotion`/`playoff` bands, the Relegation line on the
  podium.
- [UX — Match screen](ux/match-screen): the picker's winner chips.
- Design records: 12 (extra time), 13 (snapshots), 14 (Relegation), 15 (linked
  control + order), 16 (picker winner choice).

### Repo docs

```text
$ python tools/lint_docs_words.py
All 12 docs ≤ 500 words.

$ grep -n "licensed data" docs/requirements.md docs/deferred.md
requirements.md:65 … beyond the shipped 2026-27 PL/LL/BL/BL2 snapshots …
deferred.md:56 … beyond the shipped PL + La Liga + Bundesliga + 2. Bundesliga snapshots …
```

`docs/data.md` describes the four-competition seed, and no page bans extra time
or shootouts any more.

## Notes

- No out-of-scope line remains for this theme; the docs cap still holds.
