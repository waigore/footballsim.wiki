# Evidence — issue #1216

- Issue: https://github.com/waigore/footballsim/issues/1216
- PRs: https://github.com/waigore/footballsim/pull/1224 (squash-merged as `1d0c9345`)
- Platform(s) exercised: Linux (GitHub Actions runner, Xvfb 1920x1080, game at 1600x900) and macOS 15 (local capture at 1600x900)

## Expected

Every desktop search field names a shortcut the host can actually press:
`CTRL K` on Linux and Windows, `⌘K` on macOS.

## Proof

### Screenshots

Linux CI live capture, league hub — the hint now reads `Search the world   /   CTRL K`:

![Linux league hub search hint](images/issue-1216-linux-league-hub.png)

Linux CI live capture, New League header (the surface named in the playtest finding F2):

![Linux New League search hint](images/issue-1216-linux-new-league.png)

macOS capture of the same field — the Command glyph is kept where it is real:

![macOS league hub search hint](images/issue-1216-macos-league-hub.png)

### Logs

Impacted suites on the PR branch:

```text
$ gd-tools test --coverage --timeout 240 --parallel 4 <19 impacted suites>
546 passed, 0 failed, 0 skipped — 113.17 s

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/platform/display_caps.gd   2/3  (67%)
ui/components/search_overlay.gd    4/4 (100%)
TOTAL                              6/7  (86%)  gate PASS (80% required)
```

The new checks:

```text
test_the_search_hint_names_the_modifier_this_host_can_press
  - touch hint is plain ("Search the world")
  - desktop hint equals "Search the world   /   " + DisplayCaps.primary_shortcut("K")
  - the painted field carries the same text
  - no Command glyph on a non-Mac host
test_the_adapter_answers_density_and_touch_on_this_runner
  - primary_shortcut("K") is "⌘K" on macOS, "CTRL K" elsewhere
```

CI: `ux-vlm` passed with live captures of all 24 catalogue screens, and the
`tests` job passed on rerun (the first attempt hit the known shared
`user://` SQLite lock: `SELECT id FROM competition ORDER BY rowid; (database is locked)`).

## Notes

- `DisplayCaps.primary_shortcut` owns the platform answer (the same adapter that
  already answers screen size and touch); `SearchOverlay.hint_text` builds the
  field's copy from it, so Linux and Windows print `CTRL K` and macOS prints `⌘K`.
- The shortcut itself was already correct on every host: focus accepts Ctrl or
  Cmd in `SearchFocus.wants_focus`; only the printed hint was wrong.
- Touch fields still show the plain `Search the world` hint, with no key named.
- Both acceptance boxes on the issue are met: the hint names a shortcut the host
  can press, and the UX defect is fixed rather than accepted.
