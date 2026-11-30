# Evidence — issue #677

- Issue: https://github.com/waigore/footballsim/issues/677
- PRs: https://github.com/waigore/footballsim/pull/770 (open, auto-merge armed)
- Platform(s) exercised: headless Godot 4.7.2 (Linux). The list, deal, AI and UI
  paths are unit- and oracle-tested headless; the UI blocks are pure data read
  through the same model the desktop and mobile screens paint.

## Expected

From the issue:

- A club at its ceiling can still sign, and the new player shows as unregistered
  with the reason.
- A club over its ceiling is under it within one submission, without the player
  touching it.
- A player left off the list can be listed again at the next window.
- A club that cannot shed legally says which quota stops it.
- A released player shows as a free agent with the payoff on the club's books.
- A full list never refuses a transfer or a loan-in.
- `provisional` means over the ceiling; a floor breach reads `SHORT`.
- `C-ELIG-10`…`C-ELIG-15` are listed, checked and proved.

## Proof

### The list is no longer a transfer ban

`tests/test_squad_quota.gd::test_a_full_list_no_longer_refuses_a_signing_or_a_loan_in`
fills a Premier League club to 25 slots, signs a 26th man and loans another in:
both deals agree and sign, the buyer's cash moves, and the new man's registration
row reads `ineligible` with reason `list_full`. The deal reason is never a list
code.

```text
[OK] test_squad_quota: 16 tests passed
```

### Every club repairs itself at submission

`MarketLists.submit` now runs `MarketRepair.repair` for the domestic list and each
UEFA list. The test `test_the_submission_repairs_an_over_ceiling_club_without_the_player`
takes a club from 26 slots back to 25 at a submission with no player input, and
`test_a_lapsed_exemption_at_the_ceiling_is_repaired_by_the_submission` shows a
lapsed exemption shed at the winter submission.

`test_a_player_left_off_returns_at_the_next_submission` frees a slot and shows the
unlisted player read `registered` again at the next submission.

`test_a_club_inside_the_ceiling_that_breaks_a_floor_reads_short` empties the
club's homegrown places and shows the list read `SHORT` with `homegrown_min`
named, and the club page carry a `BLOCKED BY` note.

### The release is a real cost

`test_release_pays_the_payoff_and_leaves_a_free_agent` releases a player, charges
the payoff to the club's cash, flips the contract to `released`, clears the
player's club, shows him in the free-agent list, and writes one `released` news
line. `test_release_refuses_to_drop_the_club_below_a_playable_squad` proves the
floor refusal.

### Five seasons of rollover stay legal

`test_five_seasons_of_rollover_leave_every_list_legal` plays and rolls over five
seasons and asserts every club every season:

- a list state in `registered` / `short` / `provisional`;
- `short` exactly when a blocking quota is named;
- no player unlisted while his list has room.

```text
[OK] test_squad_quota: 16 tests passed
```

### Formal verification

`data/market_constraints.json` holds `C-ELIG-10`…`C-ELIG-15`, mirrored on the
prose page and owned in `data/constraint_ownership.json`.

```text
python tools/check_market_constraints.py --check --print-summary
49 predicates, 49 with tiers, 0 deferred, 40 plants, 1 controls, 7 alloy maps

python tools/check_market_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 40 plants, 1 controls, 7 alloy maps

python tools/check_constraints_all.py --check
10 registries, 97 facts, 0 pending
```

Each predicate has a plant that flips a resource and the oracle catches it:

```text
constraints: planted listing_over_reads_registered -> C-ELIG-10 caught
constraints: planted listing_keep_only_one_keeper -> C-ELIG-11 caught
constraints: planted listing_unlisted_with_room -> C-ELIG-12 caught
constraints: planted listing_stale_provisional -> C-ELIG-13 caught
constraints: planted listing_signed_reason -> C-ELIG-14 caught
constraints: planted listing_release_too_deep -> C-ELIG-15 caught
```

### Registry and recovery

`python tools/check_market_constraints.py --check`, `--alloy` (the model is
unchanged; no new tier-C predicate) and `--oracle` all pass; `lint_arch`,
`lint_no_comments`, `lint_docs_words` and the UI lint pass.

## Notes

Design Record [DR-20261130-04](dr-20261130-04); wiki pages updated: Registration
and associations, Youth intake, Multi-season, Transfers, Market AI, UX — Transfer
hub, UEFA club competitions, Market constraints, Design Records, Design Changelog.

The six predicates are tier A and B (runtime oracle and seeded fuzz); none is
tier C, so the Alloy model is unchanged. The five-season fixture is the seeded
rollover run the issue asked for.
