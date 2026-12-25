# Evidence — issue #2640

- Issue: https://github.com/waigore/footballsim/issues/2640
- PRs: https://github.com/waigore/footballsim/pull/2642 (merged), https://github.com/waigore/footballsim/pull/2643 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on merged `main` `b6733156`; UI playtest robot on desktop, phone landscape and phone portrait; suites `test_wiki_entry` and `test_match_trace_constraints`; post-merge tier-2 run on `main`

## Expected

The tier-2 gate on `main` stays green. That includes:

- the UI playtest robot reporting no league-table overlap on phone landscape
- `test_match_trace_constraints.test_entries_carry_the_clock_and_a_rounded_payload` tracing an `out_of_play` entry
- `test_wiki_entry.test_the_tracked_player_card_opens_the_profile` opening the tracked player from the profile door

## Proof

### UI playtest (PR #2642, merged)

```text
$ godot --headless --path . --script res://tools/e2e/ui_playtest.gd
UI_ROBOT viewport=desktop seed=1400 visited=31 findings=0 wall=55.3s
UI_ROBOT viewport=phone_landscape seed=1401 visited=31 findings=0 wall=118.9s
UI_ROBOT viewport=phone_portrait seed=1402 visited=31 findings=0 wall=187.5s
UI_ROBOT OK visited=31/37 findings=0 wall=187.5s
```

### Remaining suite failures (before PR #2643)

```text
test_match_trace_constraints.test_entries_carry_the_clock_and_a_rounded_payload:
a out_of_play entry was traced

test_wiki_entry.test_the_tracked_player_card_opens_the_profile:
the player card has no profile door
```

The seeded match still leaves the pitch, but the first out-of-play tick is 5378, past the old 3600-tick window. The encyclopedia test scaled a square 1600×1600 headless window to height 411, which made a 411×411 design space. After the shared bottom band, that pose has only 70 units of card room, below the 96-unit minimum, so the card and its profile door were hidden.

### After PR #2643 on merged main

```text
$ gd-tools test tests/test_wiki_entry.gd tests/test_match_trace_constraints.gd --timeout 240
│    12 │     12 │      0 │       0 │   31.95s │
[OK] All 12 test(s) passed.
```

PR #2643 checks: build, static-lints, constraints-lint, tests-plan, tests (shard 1/1 + gate), e2e-smoke, ux-vlm, ai-bench-report and automerge all passed.

### Tier-2 re-run

Dispatched on `main` after the merge: https://github.com/waigore/footballsim/actions/runs/51858339328

```text
Conclusion: success (54 jobs, 0 failed)
Passed: tests-full shards 1-8, coverage-gate (merged 90%), ui-playtest-e2e,
ux-vlm-catalogue, census, movement-final, all fuzz, alloy, e2e and query gates
```

## Notes

- PR #2642 clipped scrolling league rows before the overlap audit.
- PR #2643 raises the trace window to 10800 ticks and poses the encyclopedia entry test on a landscape window, with a width-based fallback if the headless window stays square.
- Both fix PRs are merged; the post-merge tier-2 run passed on `main`, including the 90% coverage gate. Ready for review.
