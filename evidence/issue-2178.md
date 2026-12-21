# Evidence — issue #2178

- Issue: https://github.com/waigore/footballsim/issues/2178
- PRs: https://github.com/waigore/footballsim/pull/2183 (merged)
- Part of: [issue #2177](evidence/issue-2177) · Design: [DR-20261221-03](dr-20261221-03)
- Platform(s) exercised: macOS desktop (windowed and headless); Android / iOS covered by the `debug_mode` feature tag on the debug export presets.

## Expected
Debug mode turns on only with `--debug` (desktop launcher) or the `debug_mode`
export feature tag. When on, one `DebugHost` and a tap-through `DEBUG :8765`
badge appear (`DEBUG (bridge off)` if the port is busy). When off, nothing is
created and no port is open.

## Proof
### Screenshots
Debug build main menu; the badge sits at the bottom-right safe inset.

![Debug badge on the main menu](images/issue-2178-badge.png)

### Logs
```text
$ tools/e2e/launch_game_debug.sh --restart
running pid=30646
bridge=http://127.0.0.1:8765
$ curl 127.0.0.1:8765/health
{"debug":true,"ok":true,"port":8765,"version":"dev"} [200]

$ tools/e2e/launch_game.sh --restart        # no --debug
$ curl -m 3 127.0.0.1:8765/health
exit=7 (connection refused)
```

`tests/test_debug_mode.gd`: no flag and no feature means no host and nothing
attached; `--debug-port` parsing and range fallback; the badge never takes
taps; only the `* Debug` export presets carry `debug_mode`.

## Notes
The badge shows `DEBUG (bridge off)` when the port is taken; this is covered
by `test_a_busy_port_turns_the_bridge_off_without_crashing` (PR for #2181).
