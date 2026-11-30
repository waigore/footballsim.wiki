# Evidence — issue #783 (wiki: engine-directed clips supersede the vignette DR)

- Issue: https://github.com/waigore/footballsim/issues/783
- Parent: [#779](https://github.com/waigore/footballsim/issues/779)
- PRs: wiki pushed with https://github.com/waigore/footballsim/pull/794
- Platform(s): docs only.

## Expected

Season goal-clip rules describe the directed engine run; a new design record
supersedes [DR-20261125-15](dr-20261125-15) and the goal-clip paragraphs of
[DR-20261125-16](dr-20261125-16). No wiki page still says auto clips are
vignette-only, that a clip carries no attributes, or that the clip is not an
engine snapshot.

## Proof

- [DR-20261130-10](dr-20261130-10) — "Auto report clips are a directed engine
  run" — is listed at the top of [Design Changelog](design-changelog) and marks
  [DR-20261125-15](dr-20261125-15) superseded. It states the correct boundary:
  attributes, formation and the XI ride along; fatigue, tactics sliders,
  substitution windows and table state do not.
- [DR-20261125-15](dr-20261125-15) carries a **Superseded** note that keeps the
  guarantee, seed recipe, 12 fps pack, lazy first open and viewer, and retires
  the "no attributes" sentence.
- [DR-20261125-16](dr-20261125-16) is marked "goal-clip paragraphs superseded";
  the penalty tag, seeded share, no-assist rule, `(PEN)` mark and
  `match_event.penalty` / `goal_highlight.penalty` columns still stand; its
  spot-kick *layout* is retired in favour of a penalty restart inside the run.
- [Season · Goal clips](season) replaces the vignette row with the directed run,
  says the pack is cut from engine ticks and carries the official, and keeps the
  "background is still not the match that happened" caveat.
- [Officiating](officiating) notes the official travels in the pack.
- The older [DR-20261124-04](dr-20261124-04) is already marked superseded, so
  its historical "not an engine snapshot" wording is a superseded record, not a
  live rule.

## Check

```text
grep -rn -i 'vignette|not an engine snapshot|no attributes' *.md
  → only superseded records and their Superseded notes, plus the C-MATCH-23
    predicate text ("no goal_vignette module exists")
```
