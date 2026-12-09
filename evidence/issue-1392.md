# Evidence — issue #1392 (shots family: config catalogue for the shot themes)

- Issue: https://github.com/waigore/footballsim/issues/1392
- PRs:
  - https://github.com/waigore/footballsim/pull/1399 (commit `a90bf407`) — the family cut
  - https://github.com/waigore/footballsim/pull/1462 — the post-cut driver folded in
- Platform(s) exercised: macOS desktop + Linux CI

## Expected

One shots entrypoint, `godot --script res://tools/shots/run.gd -- --theme=<id>`
(plus `--list`). All former themes are `catalogue.json` entries whose bodies live
in grouped library modules under `tools/shots/scenarios/`. No per-theme
`*_shots.gd` / `*_sweep.gd` driver remains. PNG names, `SHOT`/`EXIT` markers and
output dirs are unchanged, so Evidence/VLM stays stable. A coverage test proves
every theme resolves and keeps its former SHOT names.

## Proof

### Logs

```text
$ gd-tools test tests/test_shots_catalogue.gd
Total 4 · Passed 4 · Failed 0 · Skipped 0
[OK] All 4 test(s) passed.

$ python3 -c "import json;d=json.load(open('tools/shots/catalogue.json'));print(len(d['themes']))"
89

catalogue 89 {'capture': 82, 'probe': 6, 'clip': 1}
former themes 88

$ find tools -name '*_shots.gd' -o -name '*_sweep.gd' | wc -l
0

$ godot --headless --path . --script res://tools/shots/run.gd -- --list
advance_stop_shots           capture  league
aggression_sweep             probe    sweep
android_fix_shots            capture  wizard
... (89 themes)
```

CI and skills use the family entrypoint:

```text
tier2.yml:534        --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots
ux_vlm/README.md:37  --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=new-league
```

`tests/test_shots_catalogue.gd` asserts: catalogue size equals the ledger,
every id resolves to an inner class in its group module, every former SHOT name
still appears in that module, and every `kind` is `capture` / `probe` / `clip`.

## Notes

The family cut shipped 88 former themes. A later UI PR (#1442) added
`tools/shots/player_interest_shots.gd`, a second entrypoint outside `run.gd`, so
the "zero leftover drivers" acceptance was briefly false. #1462 moves that body
into `tools/shots/scenarios/league.gd` as `player_interest_shots`, adds it to the
catalogue and the SHOT-name ledger (4 names), deletes the script and its `.uid`,
and adds a `*_shots.gd` / `*_sweep.gd` ban to `lint_tools_hygiene` so it cannot
recur. The catalogue is now 89 themes: 88 former + 1 later surface.
