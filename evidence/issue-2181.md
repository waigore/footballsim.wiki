# Evidence — issue #2181

- Issue: https://github.com/waigore/footballsim/issues/2181
- PRs: https://github.com/waigore/footballsim/pull/2200 (merged)
- Part of: [issue #2177](evidence/issue-2177) · Design: [DR-20261221-03](dr-20261221-03)
- Platform(s) exercised: macOS desktop (real debug game + loopback tests). Android / iOS forwarding not exercised on hardware in this run (no device attached).

## Expected
A read-only HTTP GET + JSON bridge on `127.0.0.1:<port>`, only in debug mode,
polled each frame without blocking. It serves health, live state, the UI tree,
breadcrumbs, incidents by key with byte-exact screenshots and match traces,
plus live match state and trace queries. 404 `{error}` for unknown keys or
paths, 405 for other methods; a busy port turns the bridge off without a crash.

## Proof
### Logs
Real desktop game started with `tools/e2e/launch_game_debug.sh --restart`:

```text
== /health
{"debug":true,"ok":true,"port":8765,"version":""} [200]
== /state
{"frozen":false,"has_match":true,"has_season":false,"league_nav":["wizard"],"paused":true,"screen":"shell:menu","viewport":[1600.0,900.0],"wiki_nav":[]} [200]
== /breadcrumbs?limit=3
[{"detail":null,"kind":"screen","screen":"shell:menu","seq":1,"t_ms":2504,"target":"shell:menu", ...}] [200]
== /incidents        (earlier sessions, served from disk)
[{"comment_preview":"Menu door label is clipped on the right","key":"DBG-N5N4A","screen":"shell:menu","tag":"bug", ...},
 {"comment_preview":"Winger run stalls","has_match_trace":true,"key":"DBG-U7CJE", ...}, ...] [200]
== /match/state      (on the menu)
{"error":"no_active_match"} [404]
ui-tree 200 7567B
POST /health -> {"error":"method_not_allowed"} [405]
key DBG-AT8DB
full png byte-identical          (cmp against user://debug/incidents/DBG-AT8DB/full.png)
match-trace 200 209703B

$ tools/e2e/launch_game.sh --restart     # no --debug
$ curl -m 3 127.0.0.1:8765/health
exit=7 (connection refused)
```

`version` now falls back to `dev` when the project sets no version.

Tests: `tests/test_debug_bridge.gd` (parsing, framing, 400/404/405, disk
incidents byte-for-byte for crop and full, busy port → `DEBUG (bridge off)`,
real loopback round trip, idle poll under 0.5 ms) and the live-game routes in
`tests/test_debug_breadcrumbs.gd` (`/state` menu → match, `/ui-tree`,
`/match/state` with every player and the seed, `/match/trace` limit and
timeline). Patch coverage 96%.

## Notes
The bridge binds the device loopback, which `adb forward tcp:8765 tcp:8765`
and `iproxy 8765 8765` target; a hands-on Android / iOS check is still open.
