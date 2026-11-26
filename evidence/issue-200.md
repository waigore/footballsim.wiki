# Evidence — issue #200

- Issue: https://github.com/waigore/footballsim/issues/200
- PRs: https://github.com/waigore/footballsim/pull/246 (merged)
- Platform(s) exercised: desktop 1600x900; handset design spaces 411 dp and 360 dp
  (landscape, 2400x1080 and 1280x720 renders through the handheld chrome scale)

## Expected

The venue name stays inside the centre column between the two club cards at every
handset size, or is shortened to fit it.

## What was wrong

`scripts/ui/team_select.gd` painted the caption at `card_y + card_h * 0.64` — a
fraction of the card's height — with no width limit. The two inner arrows are a
fixed 46-unit door with 12 units of air either side, so on a handset's shorter
cards that fraction landed inside their band: the caption crossed both arrow
doors and the two card borders.

## Proof

### Screenshots

Before — 411 dp handset, `MUN v MCI` (the pose the playtest reported):

![Before: OLD TRAFFORD across both cards](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-before-phone-411.png)

After — the same pose:

![After: the venue sits inside the column](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-after-phone-411.png)

Same crop of the centre column, before and after:

![Before, zoomed](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-before-zoom.png)

![After, zoomed](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-after-zoom.png)

After — 360 dp handset:

![360 dp handset](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-after-phone-360.png)

After — the seed's widest ground (`COVENTRY BUILDING SOCIETY ARENA`) on a 360 dp
handset: the column cannot hold it, so it is shortened with an ellipsis rather
than painted over the cards:

![Widest ground shortened to the column](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-after-phone-360-long.png)

After — desktop 1600x900, unchanged reading:

![Desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-200-after-desktop.png)

### Logs

`xvfb-run -a godot --path . --resolution 2400x1080 --script res://tools/issue200_shots.gd`:

```text
issue200_desktop: vp=(1280.0, 720.0) scale=1.25 gap=179.2 room=155.2 venue=OLD TRAFFORD shown=OLD TRAFFORD w=51.0
issue200_phone_411: vp=(913.3334, 411.0) scale=2.19 gap=130.0 room=106.0 venue=OLD TRAFFORD shown=OLD TRAFFORD w=51.0
issue200_phone_360: vp=(800.0, 360.0) scale=2.50 gap=130.0 room=106.0 venue=OLD TRAFFORD shown=OLD TRAFFORD w=51.0
issue200_phone_360_long: vp=(800.0, 360.0) scale=2.50 gap=130.0 room=106.0 venue=COVENTRY BUILDING SOCIETY ARENA shown=COVENTRY BUILDING SOCIET… w=104.0
SHOT issue200_phone_411 (2400, 1080)
SHOT issue200_phone_360 (2400, 1080)
SHOT issue200_phone_360_long (2400, 1080)
```

`gd-tools test tests/test_league_sheets.gd` — 38 pass, including
`test_a_venue_caption_is_fitted_to_its_centre_column`.

`gd-tools coverage diff --patch --base origin/main --patch-fail-under 80` — 100%
of the patch.

## Notes

- The caption now rides under the arrow band instead of at a fraction of the
  card's height, so a shorter card can no longer put it across the doors.
- It is fitted to the column (the card gap less 12 units of air either side)
  through the shared `LeagueColumns.fit_name` path, behind a new `fit_caption`
  that answers "no room" with no caption at all.
- Every seeded ground fits the handset column as it is; only the widest name is
  shortened, and only on the narrower type of handset.
- The picker's paint is marked `# gd-tools: no cover` — it only runs on a
  rendered frame — so the suite pins the fit it reads rather than the pixels.
