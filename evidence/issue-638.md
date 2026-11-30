# Evidence — issue #638

- Issue: https://github.com/waigore/footballsim/issues/638
- PRs: https://github.com/waigore/footballsim/pull/753 (merged 2026-11-30, squash `2191d3b`)
- Platform(s) exercised: headless Godot 4.7.2 (Linux); desktop + mobile share the
  code paths, the surface flags are covered by the UI suites.

## Expected

From the issue:

- Follow a club still in a cup, let the next round draw: the new tie reads
  `FOLLOWED` and holds the clock; an unfollowed club's new cup tie stays Auto.
- League interest behaviour unchanged.
- Interest is one shortlist for leagues, cups and UEFA; a mid-season fixture
  install re-syncs interest before Continue can auto-sim.
- Wiki updated for the listed pages; a Design Record and Changelog entry.
- The three formal-verification predicates are listed, checked and proved.

## Proof

### Tier A — the runtime oracle

`tests/test_interest_constraints.gd` (12 tests):

- `test_following_a_club_holds_its_cup_and_uefa_nights` follows a club that
  holds fixtures in more than one competition and asserts every unplayed one is
  `watched = 1`.
- `test_a_new_round_draw_re_syncs_the_followed_club` follows a club, draws the
  next FA Cup round, and asserts the club's new tie is on Watch.
- `test_the_install_counter_returns_to_zero` proves no install outlived its
  re-sync.
- `test_the_cup_hub_marks_a_followed_tie` and
  `test_the_europe_bracket_marks_a_followed_tie` prove the `FOLLOWED` mark on the
  cup and Europe read models.
- Two plants (`followed_on_auto`, `install_without_sync`) trip their predicates;
  the must-miss control does not.

### Tier B — the seeded fuzz

`tests/test_interest_fuzz.gd` (3 tests): a seeded corpus of follows proves a
followed club's every unplayed fixture is Watch across every competition, no
manual Auto escapes the shortlist, and every install re-syncs.

### Tier C — the Alloy model

`tools/formal/interest/model.als` proves `C-INT-02` at a finite scope;
`broken/followed_on_auto.als` removes the fact and yields a counterexample in the
tier-2 `alloy (interest)` job.

### Logs

```text
interest-constraints-lint: 3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
interest-constraints-plants: 3 plants, 1 controls, 1 alloy maps
interest-constraints-oracle: ok
interest-constraints-alloy: ok
constraints-all: 9 registries, 83 facts, 0 pending
```

## Notes

Registry, prose mirror (`data/interest_constraints.md`), wiki page
([Interest constraints](interest-constraints)), plant corpus, oracle, fuzz, Alloy
model and the owner map all move together. The wiki pages Season, Domestic cups,
UEFA, UX — Cups, UX — Europe and UX — League season name the one shortlist and
the `FOLLOWED` mark; the design decision is
[DR-20261130-01](dr-20261130-01).
