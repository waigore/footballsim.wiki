# Evidence — issue #2179

- Issue: https://github.com/waigore/footballsim/issues/2179
- PRs: https://github.com/waigore/footballsim/pull/2184 (merged)
- Part of: [issue #2177](evidence/issue-2177) · Design: [DR-20261221-03](dr-20261221-03)
- Platform(s) exercised: macOS desktop (windowed drive and live-game suite).

## Expected
A 500-entry ring buffer of `screen`, `page`, `action`, `key`, `god_action` and
`match` entries with readable targets (HUD door, player, pre-match door or
Control), key names only and no RNG reads. It is attached to every incident
and served by `/breadcrumbs`.

## Proof
### Logs
Breadcrumbs stored with incident `DBG-AT8DB` (menu, pre-match kick, match):

```text
{"kind": "screen", "screen": "shell:menu", "seq": 1, "t_ms": 3082, "target": "shell:menu"}
{"kind": "screen", "screen": "prematch",   "seq": 2, "t_ms": 5578, "target": "prematch"}
{"kind": "screen", "screen": "match",      "seq": 3, "t_ms": 5622, "target": "shell:"}
{"kind": "screen", "screen": "match",      "seq": 4, "t_ms": 5644, "target": "match"}
```

Live-game suite `tests/test_debug_breadcrumbs.gd`, the ordered trail:
`screen|league:wizard`, `page|wiki:team:ENG-MUN1`, `screen|wiki`,
`page|wiki:closed`, `screen|shell:menu`, `screen|prematch`,
`action|prematch:kick`, `screen|match`, `key|Space`. HUD doors resolve to
`hud:pause` and players to `player:<id>`. Recording leaves the match
bit-identical (same seed, same result).

## Notes
The ring caps at 500 and drops oldest first; `/breadcrumbs?limit=N` returns
the newest N in time order (bridge PR for #2181).
