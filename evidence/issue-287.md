# Evidence — issue #287

- Issue: https://github.com/waigore/footballsim/issues/287
- PRs: https://github.com/waigore/footballsim/pull/288 (merged), https://github.com/waigore/footballsim/pull/289 (merged — cta_label fallback + tests)
- Platform(s) exercised: desktop catalogue baselines (1600×900 wiki images), graded by the `ux-vlm` CI job on Ubuntu. No VLM key on this machine, so the grader's answer was stubbed for the probe below; the live call runs in CI (tier-2 every 8h and PR runs on UI paths).

## Expected

- Flow screens in the catalogue declare `primary_cta`; the hub requires visible **CONTINUE** on the right.
- PR and tier-2 UX VLM fail when a flow screen's defined CTA is missing or weak.
- Browse/settings still accept **BACK** as primary.
- Wiki visual rubrics carry the CTA map; the in-repo YAML mirrors it.
- Visual only — no new behavioural Continue gate.

## Proof

### The catalogue now names each flow screen's door

`tools/ux_vlm/screens.yaml` (`kind` + `primary_cta`), validated on load:

| Screen | Kind | Required visible CTA |
|--------|------|----------------------|
| `league-hub` | flow | CONTINUE, right-hand side |
| `pre-match` | flow | KICK OFF or CONTINUE |
| `fixture-picker` | flow | KICK OFF |
| `main-menu` | flow | START SIM |
| `quit-confirm` | flow | QUIT (live copy) |
| `match-hud` | overlay | none |
| `settings`, `league-table`, `league-calendar`, `encyclopedia` | browse | BACK acceptable |

### The grader prompt carries the requirement

```text
$ python -c "…build_prompt(rubrics, league-hub)…"
Screen requirement:
This screen is league-hub ("League hub"), a flow screen. Required primary CTA: one clear, legible control labelled 'CONTINUE' and positioned on the right-hand side of the screen. Fail the cta rubric if that exact label is missing, cut off, unreadable, or too weak to spot; another door does not stand in for it.
```

### A lenient grader is forced to fail — and passes only on the real door

Offline probe on the hub baseline image, with the vision call stubbed (no key locally):

```text
== A. grader says pass but read BACK ==
pass=False reason=required primary CTA 'CONTINUE' is not readable (grader read: BACK)

== B. grader read CONTINUE top-right ==
pass=True reason=lenient grader: looks fine
```

### Unit checks (map, prompt, enforcement, validation)

```text
$ python tools/ux_vlm/test_catalogue.py
test_catalogue: OK

$ python tools/ux_vlm/check_screens.py --mode catalogue --dry-run
All screens passed.
Elapsed: 0.0s for 10 image(s)

$ python tools/ux_vlm/pr_gate.py --base origin/main --pr-body none
No UI paths changed — ux-vlm no-op.
```

PR #289 landed the follow-up that accepts a `cta_label` reported at the top of
the reply as well as inside the `cta` row, with tests for both.

The unit checks also prove a flow screen without `primary_cta`, a browse screen
with one, an unknown `side`, and an empty label list are all rejected — so the
old soft "obvious primary door" wording cannot come back through the catalogue.

### CI

The `ux-vlm` job on PR #288 ran the catalogue unit checks (paths filter now
includes `tools/ux_vlm/**`): https://github.com/waigore/footballsim/actions/runs/45852222241

### Current baselines already carry their doors

![League hub: CONTINUE top-right](images/issue-287-hub-continue.png)

![Main menu: START SIM](images/issue-287-menu-start-sim.png)

## Notes

- Hub requirement (CONTINUE, right) is enforced in the prompt **and** in code: the checker fails the `cta` rubric when the label the grader reports reading does not match, or sits on the wrong side.
- Browse screens stay soft on purpose: BACK (or an equally clear leave door) still counts, and `match-hud` is an overlay with no CONTINUE mandate — same as before this change.
- Visual only: no press/behaviour test was added, and #284's CONTINUE paint fix and #282's broken match-hud baseline stay out of scope.
- Wiki: [UX — Visual rubrics](ux-visual-rubrics) now carries the CTA map; `tools/ux_vlm/rubrics.yaml` + `screens.yaml` mirror it.
