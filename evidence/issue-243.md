# Evidence — issue #243

- Issue: https://github.com/waigore/footballsim/issues/243
- PR: https://github.com/waigore/footballsim/pull/252 (merged)
- Platform(s) exercised: headless Godot 4.7.2 wiki and season suites

## Expected

The encyclopedia carries a hub per German competition on both metrics, and a
club moved by the Relegation reads in its new tier afterwards.

## Proof

```text
$ gd-tools test tests/test_wiki_screen.gd tests/test_german_relegation.gd
26 passed, 0 failed
```

- opening `BL` and `BL2` at desktop and phone scale gives the right title, an
  `18 CLUBS` subtitle and at least 18 laid-out table rows each;
- after a finished German pair's swap, a promoted club's page links `BL` and a
  relegated club's page links `BL2` — the membership written into the save;
- both competitions still carry 18 clubs after the swap (two out, two in).

## Notes

- The hubs are built from the seed by the shared competition code (#190); the
  new proof is the post-swap reading, where the club page follows
  `club.competition_id` rather than the finished table.
