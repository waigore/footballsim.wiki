# Evidence — issue #84

- Issue: https://github.com/waigore/footballsim/issues/84
- PR: [#87](https://github.com/waigore/footballsim/pull/87) (merged `8fed724`)
- Parent: [#81](https://github.com/waigore/footballsim/issues/81) —
  [evidence/issue-81](evidence/issue-81)
- Design record: [DR-20261124-03](dr-20261124-03)
- Platform(s) exercised: skill text only (the agent itself runs on desktop)

## Expected

The UX playtest agent judges non-match screens for type that is too small or does
not scale with the viewport, files findings with evidence, and does **not** treat
the match HUD's size as a failure for this principle.

## Proof

`.agents/skills/ux-playtest-agent/SKILL.md`:

- Scope row: "Legibility — judge non-match chrome at more than one window size;
  the match HUD's own sizing is not a finding".
- New workflow step **2b. Legibility pass (non-match chrome)**: capture every
  non-match surface at the default and a fullscreen-sized window, then judge
  comfort, growth, and clipping at both sizes; scope is `RUB-P1-07` and
  [DR-20261124-03](dr-20261124-03).
- "Done when" now requires both sizes, the legibility judgement, and that the HUD
  size was not filed.

`references/playbook.md`: a `## Window sizes (legibility)` recipe
(`--resolution`, `tools/league_shots.gd`, `--wiki=…`), the Retina caveat, and what
counts as a finding (caption type under ~12 points, type that does not grow with
the window, text spilling out of its panel).

```text
git show --stat 8fed724
 .agents/skills/ux-playtest-agent/SKILL.md                       | 26 +++++++++--
 .agents/skills/ux-playtest-agent/references/playbook.md         | 22 ++++++++++
```

## Notes

- Skills-only PR, so `skills-isolation` stays clean; no game code in it.
- Facade `name`/`description` frontmatter is unchanged, so the Cursor, OpenCode and
  Grok facades need no edit (`docs/skills.md`), and the `.agents/skills/README.md`
  catalog row still matches.
