# Evidence — issue #784 (formal verification: goal-clip data invariants)

- Issue: https://github.com/waigore/footballsim/issues/784
- Parent: [#779](https://github.com/waigore/footballsim/issues/779)
- PRs: https://github.com/waigore/footballsim/pull/794 (merged)
- Platform(s): headless Linux desktop; CI harness.

## Expected

The goal-clip data invariants are registered predicates with prose mirrors and
named checks. Pack-content predicates run at draw time (`after_draw`), counts and
order keep running at settle time (`after_clips`). `after_draw` is gated like its
siblings and records breaches under `save_meta['constraint_breaches']`. The fuzz
covers an away goal, 45+x and 90+x, a penalty row and a ten-man XI.

## Registry

`data/match_report_constraints.json` / `.md` gain `scope: "clips"`, family
`MATCH`, ids C-MATCH-17..24:

| ID | Meaning | Tiers |
|----|---------|-------|
| 17 | goal frame credits the report scorer | A, B |
| 18 | engine block equals the report row | A, B |
| 19 | last frame carries score_after; earlier frames the before-score | A, B |
| 20 | every v2 frame has an on-pitch official with facing | A, B |
| 21 | goal frame's clock reads the report's minute | A, B |
| 22 | same seed, XI and row rebuild a byte-identical pack | B |
| 23 | draw path uses the director; no `goal_vignette` module | A |
| 24 | frame times start at 0, increase, 12 fps, a frame after the goal | A, B |

The three definitions (on-pitch, reads the minute, same pack) appear in both the
JSON and the prose mirror.

## Hooks

- `MatchReportClips.pack_checks(pack, request)` holds C-MATCH-17..21 and 24.
- `MatchReportConstraints.after_draw(pack, request)` is gated by `audit_enabled`
  and dispatched by `ConstraintOracles.after("clip_draw", ...)` from
  `LeagueClips._draw` / `finish_director` before bytes are cached.
- `after_clips(fixture_id)` is unchanged: C-MATCH-11..13 counts and order.

## Proof

```text
python3 tools/check_match_report_constraints.py --check
  → 24 predicates, 24 with tiers, 0 deferred
python3 tools/check_match_report_constraints.py --plants
  → 21 plants, 1 control, 2 alloy maps
python3 tools/check_constraints_all.py --check
  → 10 registries, 122 facts, 0 pending
```

Named checks in `tests/test_goal_highlights.gd`:

```text
test_the_clip_oracle_names_the_engine_block_and_referee
test_the_clip_oracle_reads_the_score_and_the_minute
test_after_draw_is_gated_and_records_a_breach
test_the_same_pack_bytes_rebuild_from_the_same_seed
test_the_seed_shapes_the_chance
test_the_vignette_module_is_gone
test_seeded_pack_checks_hold_across_the_edges  (away, 45+x, 90+x, penalty, ten-man)
```

Seeded fuzz (`tests/test_match_report_fuzz.gd`, 60 seeds) advances real AUTO
fixtures and scans the clips scope. The clips oracle runs at `after_clips`; the
pack predicates run at `after_draw`, so they read bytes that exist.

Alloy is not required: these are properties of generated data, not a state
machine. The SQL-only plant corpus cannot express a defective pack, so pack
predicates are tier B with the seeded fuzz as the evidence (the issue's option 2).
