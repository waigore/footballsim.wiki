# Evidence — issue #279

- Issue: https://github.com/waigore/footballsim/issues/279
- PRs: https://github.com/waigore/footballsim/pull/296 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900

## Expected

The fixture picker's key legend names every league key the sheet answers, and
says what key `1` really selects (`ALL`).

## Proof

The footer's key line is now built from the same chip list the sheet draws —
`ALL` first, then each active league in chip order:

![picker footer](images/issue-279-picker-footer.png)

The full sheet, so the legend can be read against the chips it describes:

![picker](images/issue-279-picker-desktop.png)

### Logs

```
PICKER chips=9 legend=1  ALL   ·   2  PREMIER LEAGUE   ·   3  CHAMPIONSHIP   ·
4  LEAGUE ONE   ·   5  LEAGUE TWO   ·   6  NATIONAL LEAGUE   ·   7  LA LIGA   ·
8  BUNDESLIGA   ·   9  2. BUNDESLIGA
```

`chips` is `LeagueChrome.competition_rows().size()` — the count the sheet really
draws in that pose — so a league added to the seed lengthens the legend by the
same key, and a key past the last chip now does nothing instead of clamping onto
the final league.
