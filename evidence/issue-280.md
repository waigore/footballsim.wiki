# Evidence — issue #280

- Issue: https://github.com/waigore/footballsim/issues/280
- PRs: https://github.com/waigore/footballsim/pull/296 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900

## Expected

The Load League row shows player-facing status copy, never the save's raw stored
token.

## Proof

The row now reads `17/OCT/2026 · IN PROGRESS · PREMIER LEAGUE + LA LIGA +
BUNDESLIGA + 2. BUNDESLIGA`:

![load row](images/issue-280-load-row.png)

### Logs

```
LOAD status label=IN PROGRESS
```

The stored value is untouched (`in_progress` stays in the save); the sheet maps
`in_progress` → `IN PROGRESS` and `complete` → `COMPLETE`, and any future token
is read as words (`paused_by_user` → `PAUSED BY USER`) so a raw key can never
reach the row again.
