# Evidence — issue #2417

- Issue: https://github.com/waigore/footballsim/issues/2417 — custom competition setups, part 2: save bootstrap, participant install, tier replacement, participant rollover and load checks (container #2414).
- PRs: [#2491](https://github.com/waigore/footballsim/pull/2491) — install selected custom competitions in new saves, seed participants and fixtures, replace tiers, refill cup slots, and record/check loaded competition copies; [#2516](https://github.com/waigore/footballsim/pull/2516) merged — batch the install, replacement, cup-refill and Danish cup geometry queries so the sql-loops gate passes.
- Rules: [Custom competitions](Custom-Competitions), [League setup constraints](League-setup-constraints).
- Platform(s) exercised: headless Godot 4.7 (CI and local); sim and data modules shared by desktop and mobile.

## Expected

Selected custom leagues, cups and supercups install during season creation
before custom-club placement and market seeding. Each gets a `custom:<uuid>`
internal id while showing the user's code and name. Saves keep a metadata copy
with SHA-256 fingerprints: clean opens, drift is a notice and the save copy is
unchanged, and missing or invalid files block with an error naming the
competition. Tier replacement evicts unreplaced clubs, refills domestic cup
slots, and clamps promotion/relegation counts to the same smaller number.
Standalone custom leagues allow dual membership with a congestion warning, and
season rollover keeps league sizes and promotion/relegation working across the
boundary.

## Proof

| Check | Result |
|-------|--------|
| Attached league (`tests/test_custom_competition_schema.gd`, `tests/test_league_rules.gd`) | Custom league attaches below NL and installs six clubs, code/name fields, one competition and one referenced custom club in metadata, and catalog references |
| Standalone dual membership | Existing clubs keep their shipped league and appear in the custom league table/membership without a claim rejection |
| Custom cup and supercup | Eight inline cup clubs draw four first-round ties and the supercup draws one final; every inline club gets a club row, finance row and seated manager |
| Tier replacement | Custom Serie B replaces SB, five unretained SB clubs are deleted, the Coppa pool refills to PR 8 / R1 28 / R16 8 with replacement clubs and no evicted clubs, and SA/custom counts clamp to 2 |
| Promotions and relegation | Across the NL/custom boundary the custom top four rise and the NL bottom four drop; both leagues keep their club count |
| Rejections | Two attaches below the same parent, a claim on an active shipped league, and a saved custom club used by a competition and Place Custom Clubs are rejected with clear errors |
| Load checks | Editing a referenced competition raises a dismissible notice and keeps the save's name; deleting it blocks opening with the competition named; catalog lists the referencing save |
| Formal | `C-SETUP-13` and `C-SETUP-14` in registry JSON + md mirror; 60 plants and 12 controls proved in Python; dynamic and load audit cases cover cycles, duplicate links, unbalanced boundaries, double-used clubs, lost clubs, named blocks and no-mutation; seeded fuzz (60 dynamic + 30 load) and runtime audit stay clean |
| Patch coverage | 81% patch coverage locally and in CI (gate 80%) |
| SQL loops | `python3 tools/lint/lint_sql_loops.py` and `--self-test` pass after batching install, replacement, excise and Danish cup geometry reads; zoned custom league test checks six zone rows, two zones and generated fixtures |
| CI | tests shards, constraints-lint, static-lints, build, e2e-smoke, ux-vlm and tests aggregate green on #2491 |

## Notes

- The internal id keeps user codes from colliding with shipped competition ids; season screens display the code and name from the competition row.
- Count coupling is reported by the install result and stored in `custom_competition_couplings`.
- Cup-only inline participants are included briefly in the bootstrap active list so the existing finance bootstrap seeds their rows without changing the shared finance flow.
- Custom group, split and zoned fixture builders run from installed membership so dual clubs and inline clubs are included without changing shared fixture calendar queries.
