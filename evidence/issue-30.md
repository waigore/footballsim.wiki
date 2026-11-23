# Evidence — issue #30

- Issue: https://github.com/waigore/footballsim/issues/30
- PRs: https://github.com/waigore/footballsim/pull/45 (skills-only, merged)
- Platform(s) exercised: authoring-time tooling (macOS, Python 3.11)

## Expected

A project skill that rebuilds the snapshot from exactly one source (ESPN
preferred, Sofifa otherwise), stamps the version and never mixes sources, with
facades and a catalog entry.

## Proof

- `.agents/skills/update-pl-data-snapshot/SKILL.md` + Cursor/OpenCode/Grok
  facades + `.agents/skills/README.md` catalog row.
- The workflow runs `python tools/pl_snapshot.py fetch --source espn
  --bump-version` → `build` → `verify`, and the tool refuses an unimplemented
  source.
- The PR touches only skill trees, so `skills-isolation` stays green.

## Notes

Source policy: [DR-20261123-01](dr-20261123-01).
