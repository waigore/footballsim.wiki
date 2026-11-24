# Evidence — issue #83

- Issue: https://github.com/waigore/footballsim/issues/83
- Design record: [DR-20261124-03](dr-20261124-03) (pushed to this wiki)
- Parent: [#81](https://github.com/waigore/footballsim/issues/81) —
  [evidence/issue-81](evidence/issue-81)
- Platform(s) exercised: wiki only

## Expected

A published Design Record stating that non-match UI type stays comfortable to read
and scales with the viewport on all platforms, listing the surfaces, with the match
overlay out of scope and the tightened REQ-P1-07 / RUB-P1-07 noted.

## Proof

- [DR-20261124-03](dr-20261124-03) — "Non-match type legibility: comfort and
  viewport scale": sources, ambiguity, the four-part change (comfort, viewport
  scale, match overlay out of scope, one shared path), reasoning, impact and the
  REQ/RUB note.
- Indexed newest-first on [Design records](design-records) and summarised on the
  [Design changelog](design-changelog).
- A `## Reading size` section on [UX](ux) now carries the same bar for every
  screen page to inherit, pointing at `RUB-P1-07` and this record.

```text
git log --oneline -1
DR-20261124-03 + ux reading size + evidence for #81–#84
```

## Notes

- The record names the code path (`ChromeDensity`) so a future sheet inherits the
  rule instead of inventing sizes; the HUD keeps its own sizing on purpose.
- "Match overlay out of scope" is stated as a rule, not a preference, so a playtest
  cannot file the broadcast HUD's size as a breach.
