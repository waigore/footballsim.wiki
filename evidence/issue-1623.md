# Evidence — issue #1623

- Issue: https://github.com/waigore/footballsim/issues/1623
- PRs: https://github.com/waigore/footballsim/pull/1628 (merged)
- Container: [evidence/issue-1621](issue-1621)

## Expected

Batch the per-player writes in `DevelopmentBootstrap` and remove the redundant
lookups, mirroring the same pattern for `player_development_history`.

## Proof

- `club_academy`, `player_development` and `player_development_history` are
  written with `insert_many` inside one transaction.
- Academy grades are prefetched once into a map, so the per-academy-player
  `grades()` lookup is gone.
- The player query selects only the columns the bootstrap reads, and the
  exact/ceiling/floor maps are built in one pass with a cached glove-key set.

```text
$ gd-tools test tests/test_boot_write_budget.gd
development writes stay within ceil(players / 40) + 5 queries
2 passed, 0 failed
```

Max-create queries fell 119,013 -> 49,818 across #1628 (the development writes
were the largest single block at 34,022 statements).

## Notes

Counts keep their old meaning: the second `ensure()` still reports the saved
academy rows and zero rewritten players (covered by `test_development_tick`).
