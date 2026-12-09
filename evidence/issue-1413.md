# Evidence — issue #1413

- Issue: https://github.com/waigore/footballsim/issues/1413
- PRs: https://github.com/waigore/footballsim/pull/1467 (merged as 38e1d722)
- Platform(s) exercised: phone design space 913×411 on the macOS renderer; CI
  Linux renderer at 1600×900 (the `ux-vlm` live capture).

## Expected

The Europe hub says that more sits below the fold, so the sheet's own action
(`RUN THE DRAW`) is not invisible until the player guesses the body scrolls.
The cue appears only when the body can scroll.

## Proof

### Phone, after

The hub lands with its three competition cards, then `DRAW CEREMONY` and the
first `RUN THE DRAW · UCL · Q1` door cut by the bottom edge. The gold
`MORE BELOW` strip now marks the scroll.

![Europe hub on the phone design space with MORE BELOW](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1413-europe-hub-phone.png)

### Desktop, unchanged

At 1600×900 the hub does not overflow, so no cue is drawn and the pixels match
the previous capture byte for byte (SHA-256
`64a79609275f846b1babc55aa55515e6f5b43b0e3745eba9a946041ebca4d0d9`).

![Europe hub at 1600×900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1413-league-hub.png)

### Test

`test_the_phone_europe_hub_says_more_lies_below` lays out the real phone hub,
asserts it can scroll and reports `MORE BELOW`, then checks the wizard keeps
its cue and the day board does not claim one.

```text
test_the_phone_europe_hub_says_more_lies_below  pass
assert_true(body.can_scroll(), "the phone Europe hub fits without scrolling")
assert_true(body.more_below(), "the phone Europe hub drew no MORE BELOW cue")
assert_true(LeagueView.scroll_cue(MODE_WIZARD), "the wizard lost its scroll cue")
assert_false(LeagueView.scroll_cue(MODE_HUB), "the day board claimed a scroll cue")
```

## Notes

The cue is driven by a per-mode `cue` flag in `LeagueView`, so sheets opt in
explicitly. The wizard and Europe hub opt in today; the cue still only paints
while the body actually has more below.
