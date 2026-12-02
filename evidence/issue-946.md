# Evidence — issue #946

- Issue: https://github.com/waigore/footballsim/issues/946
- Parent: https://github.com/waigore/footballsim/issues/944
- PRs: https://github.com/waigore/footballsim/pull/949 (rubrics)
- Platform(s) exercised: `tools/ux_vlm/` catalogue and rubric harness (no
  device); the criteria apply to every desktop catalogue capture

## Expected

The UX VLM gate fails screens whose non-match chrome is crushed or whose type
reads as a broken scale, with the same numeric floors the layout PR implements
([DR-20261202-02](dr-20261202-01)). The match overlay stays exempt.

## Change

`tools/ux_vlm/rubrics.yaml`:

- `spacing` is no longer "gaps look intentional". It names the floors (≥ 8 clear
  between stacked glyph boxes, row pitch ≥ label box + 4, inset ≥ 8 L/R and ≥ 4
  T/B) and lists the concrete failures: a date or caption sitting on the
  scoreline, a hint touching its label, a row shorter than the text it paints,
  a cramped header, colliding columns. A live match overlay is judged only on
  collision — the floors are non-match chrome.
- `density` is new: one type scale per screen. It fails a densified header over
  hairline body rows, a body row larger than its own header, a screen using two
  scales, and any chip/tab/header/door label cut off, needlessly ellipsised or
  painted past its plate edge. The broadcast HUD keeps its per-device scale and
  passes.

The wiki mirror [ux-visual-rubrics](ux-visual-rubrics) carries the same criteria
table.

## Proof — the criteria are pinned, not prose

`python3 tools/ux_vlm/test_catalogue.py` (the tier-1 `Catalogue unit checks`
step) now asserts the floors and each named failure on both rubric prompts, and
that both carry their exemption. Deleting a floor from `rubrics.yaml` fails the
step with the missing phrase quoted:

```
AssertionError: the spacing rubric lost the '8 design units' floor: ...
```

`DEFAULT_MAX_TOKENS` moves 1024 → 1280 so a seven-rubric JSON reply is not
truncated into the "unparseable verdict" retry path.

## Proof — the live gate still grades a clean screen

The seven live captures on [evidence/issue-945](issue-945) are clean under the
tightened wording: evenly spaced header stacks, whole chip labels, one type
scale per screen.
