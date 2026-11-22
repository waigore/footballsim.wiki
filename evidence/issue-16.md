# Evidence — issue #16

- Issue: https://github.com/waigore/footballsim/issues/16
- Parent: [#11](https://github.com/waigore/footballsim/issues/11) · full proof: [evidence/issue-11](issue-11)
- PRs: https://github.com/waigore/footballsim/pull/18 · https://github.com/waigore/footballsim/pull/19 (merged)
- Platform(s): desktop 1600×900 and compact landscape 1280×720; touch relies on Godot's mouse emulation, and the card is one tap target anywhere on its surface.

## Expected

Commentary + log fire for manager tactics and sub events; the overlay shows the change without freezing or blocking the match; usable with touch and mouse/keyboard; playable on both; wiki UX page updated.

## Proof

- Substitution card: [screenshot](images/issue-11-manager-sub.png) — managers, minute, players on/off, change count and window; ticker and log carry the same line.
- Tactics card: [screenshot](images/issue-11-manager-tactics.png) — formation/mentality and key instruction labels.
- Compact 1280×720: [screenshot](images/issue-11-manager-compact.png) — card clear of fixture panel, stats and control bar.
- `test_manager_card_shows_without_blocking_the_match` — geometry vs control bar and fixture panel, tappable hit rect, dismissal.
- `test_manager_card_holds_when_paused_and_expires`, `test_manager_card_draws_a_tactics_change` — non-blocking behaviour and fading.
- Ticker freshness for `TACTICS`/`SUBSTITUTION` in `hud_commentary.gd`; event types added to the typed log.

## Notes

The card is presentational only: it never pauses play, never takes input away from the control bar, and fades after ~7 s. No hover-only path. Wiki: [UX — Match screen](../ux/match-screen).
