# Evidence — issue #2423

- Issue: https://github.com/waigore/footballsim/issues/2423
- Parent container: https://github.com/waigore/footballsim/issues/2422
- PRs: https://github.com/waigore/footballsim/pull/2645 (merged; docs/deferred list; wiki only otherwise)
- Platform(s) exercised: wiki and in-repo docs; rules apply to desktop and mobile

## Expected

The wiki becomes the authoritative specification for Scotland's four-tier SPFL
pyramid (`SPL` → `SCH` → `SL1` → `SL2`): 10-club 36-matchday League One and
League Two, the open Championship floor, the `scottish_lower_playoff` four-club
cross-tier bracket, the updated `SCUP` (52) and `SLC` (27) pools, the closed
League Two floor, and the extended season-geometry prose, with a Design Record
and Design Changelog entry and only Scottish tier 5 left as cup stubs in
`docs/deferred.md`.

## Proof

### Wiki pages updated

- New Design Record: [DR-20261225-20](dr-20261225-20); [Design Records](design-records) index and [Design Changelog](design-changelog) prepended.
- [Season](season): four-tier Scotland chain, counts, rules rows, full Scottish place bands (including provisional bands), `scottish_lower_playoff` bracket and tie law, `SCUP`/`SLC` reach and tier-5 out-of-scope note.
- [Domestic cups and supercups](domestic-cups): Scottish Cup 52-club and Scottish League Cup 27-club entry pools built from real Championship, League One and League Two clubs, plus season-two refill rows and the inactive-lower-tier behaviour.
- [Season geometry constraints](season-geometry-constraints): extended `C-GEOM-01`, `C-GEOM-03`, `C-GEOM-04` and `C-GEOM-05`; added the SPFL lower play-off as `C-GEOM-30` (the next free ID: `C-GEOM-24` is the pyramid-link predicate, `#2555` claims `C-GEOM-28` and Italy #2586 holds `C-GEOM-29`) and its prose section.
- [Simulation rules](simulation-rules) and [Home](Home): Scotland four-tier pyramid and lower play-off listed with the record link.
- [Evidence](Evidence): this issue added to the index.

### In-repo docs

`docs/deferred.md` updated so only the Scottish tier-5 (Highland/Lowland) clubs
remain listed as cup stubs, the pyramid row cites #2422, and the word count
stays at 500. Merged PR: https://github.com/waigore/footballsim/pull/2645

```text
$ python3 tools/lint/lint_docs_words.py
docs/deferred.md                      500  ok
All 41 docs ≤ 500 words.
```

### Checks

```text
DR-20261225-20 present in design-records.md and design-changelog.md
All pages above contain SL1/SL2 references and link DR-20261225-20
No wiki page still says League One and League Two are cup stubs
```

## Notes

- Wiki-only workstream: the registry/mirror (`data/season_geometry_constraints.*`), oracle, fuzz and Alloy proofs for the SPFL lower brackets and the 4-tier cascade land with the Sim sub-issue #2425, which mirrors this prose.
- Data (#2424) is merged; UX (#2426) and Sim (#2425) implement from the same specification.
- Evidence index: [Evidence](Evidence).
