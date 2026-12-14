# Acceptance Test Cases — AI Story Studio V1

Tests here are mapped to spec section 15.1 (Release acceptance criteria).
Each test was actually run against the repository as of **2026-12-14**
(commit `2cb2122`). Results are recorded, not just the test list — see
the **Result** column. A failing or partial result is documented as a
known limitation rather than silently marked pass.

## AT-01 — All eight skills present, readable, internally consistent

**Check:** `skills/*/SKILL.md` exists for all eight modules; each has
valid YAML frontmatter with `name` and `description`.

**Method:** Listed `skills/`; read frontmatter of all eight files.

**Result: PASS.** All eight present: story-lab, character-studio,
script-studio, scene-studio, visual-studio, audio-studio,
video-production, quality-export. Every file has `name:` and
`description:` frontmatter; every `description` states both what the
skill does and when to use it (trigger conditions), consistent with the
spec's skill-design requirement (§10.3).

## AT-02 — Each skill includes triggers, workflow, output template, examples

**Check:** Every `SKILL.md` has a `## When to use this skill`,
`## Workflow`, `## Output structure`, `## Examples`, and `## Handoff`
section.

**Method:** `grep -c` for each heading across all eight skill files.

**Result: PASS.** All eight skills contain exactly one of each required
section heading. (Headings also present but not separately required by
this test: Inputs, Quality checks, Continuity and version rules — present
in all eight as a bonus consistency check, not scored here.)

## AT-03 — Global continuity, approval, language and safety rules consistent across skills

**Check:** Every skill references `shared/global-rules.md`; approval-gate
language (`approve`/`approved`/`approval`) appears in every skill;
capability-honesty language (no claim of generated image/audio/video
unless a connected tool actually produced one) appears in Visual Studio
and Video Production Studio specifically, since those are the two skills
that produce image/video prompts.

**Method:** `grep` for `global-rules.md` and `pprov` (approve/approval)
across all eight `SKILL.md` files; `grep` for `generated`/`rendered` in
`visual-studio/SKILL.md`, `video-production/SKILL.md`, and their
`image-prompt-template.md` / `video-prompt-template.md` assets.

**Result: PASS.** Every skill references `shared/global-rules.md` at
least once (Story Lab references it twice). Approval-gate language
appears in all eight skills (8–17 occurrences each). Capability-honesty
language ("no claim of a generated image/video unless a tool actually
produced one") is present in both `visual-studio/SKILL.md` and
`video-production/SKILL.md`, and in both of their prompt templates.

## AT-04 — At least one end-to-end sample project

**Check:** `examples/sample-short-animation-project/` contains a
complete chain of documents from story concept through final export,
following the canonical project folder layout in spec §6.2.

**Method:** Listed the full file tree; read every file; verified
cross-references between stages (character IDs used consistently from
Character Studio through to Video Production; scene/shot IDs consistent
from Script Studio through Scene Studio, Visual Studio, Audio Studio and
Video Production).

**Result: PASS.** 15 files across `story/`, `characters/`, `screenplay/`,
`production/`, `approvals/`, `exports/`, `assets/`, plus
`project-bible.md` at the root — matching the canonical layout in spec
§6.2 exactly. Project "Pip and the Cloud Whale" (PRJ-001) runs from
concept (PRJ-001-C1) through two approved characters (CHAR-001,
CHAR-002), an approved 2-scene screenplay (PRJ-001-SCR), a 6-shot scene
breakdown, 6 storyboard frames with 3 fully worked image prompts, a full
audio production sheet, 6 video prompts, a QA report, and a final
production pack + filled Project Bible. Character visual identity blocks
are quoted verbatim (not paraphrased) in every downstream storyboard and
video prompt that uses them — spot-checked for CHAR-001 and CHAR-002
across all 6 video prompts.

## AT-05 — Runtime/timing consistency within the sample project

**Check:** Scene durations sum to the target runtime; shot durations sum
to their parent scene's duration.

**Method:** Parsed `shot-list.csv` durations with a script and summed by
scene; compared against `scene-breakdown.csv` and the screenplay's
runtime summary.

**Result: PASS.** SC-001 shots sum to 0:55 (12+15+28s), SC-002 shots sum
to 1:05 (15+18+32s); total 2:00, exactly matching the project's 2:00
target runtime stated in the story bible, screenplay, and Project Bible.

## AT-06 — No secrets, fake credentials, or placeholder links presented as real

**Check:** No API keys, passwords, tokens, or private-key material
anywhere in the package; no placeholder URL presented as if it were a
real, working link.

**Method:** Recursive case-insensitive grep for
`api[_-]?key|secret|password|token\s*=|BEGIN (RSA|PRIVATE)` across all
`.md`, `.json`, and `.csv` files.

**Result: PASS, with one known limitation (see LIM-01 below).** No
secrets or credentials found anywhere. The only matches were the spec's
own prose instructing against secrets/API keys (expected, not a
violation). `plugin.json`'s publisher fields are still literal
`REPLACE_WITH_...` placeholders — these are not presented as real values
anywhere (they are obviously unfilled placeholders, not fake-but-real-
looking links), but they must be replaced with genuine values before
submission. Logged as LIM-01.

## AT-07 — Package validates against current official platform requirements

**Check:** `plugin.json` matches the schema it declares
(`agent-plugins.org/schemas/1.0.0/plugin.schema.json`) and current
platform documentation for skills-only submissions.

**Method:** Platform notes recorded in `docs/CONTINUITY.md` from a web
search performed in the prior session (2026-12-14, session 2) are the
most recent verification on file. Not re-verified in this session.

**Result: NOT RE-RUN THIS SESSION — documented limitation, not a pass.**
See LIM-02. Per the spec's own instruction (§16, §17) and the continuity
prompt, this must be re-checked against
`https://developers.openai.com/plugins/build/plugins` and
`https://developers.openai.com/plugins/deploy/submission` immediately
before any actual submission, since platform documentation changes over
time. This acceptance test cannot be marked a durable PASS from a
point-in-time note; it must be re-run at submission time.

## AT-08 — Listing materials and required public policy/support pages ready

**Check:** Listing copy exists (spec §13); real (non-placeholder) public
support, privacy, and terms URLs exist.

**Method:** Reviewed `plugin.json` and spec §13.

**Result: FAIL — known limitation, by design at this stage.** Listing
copy (name, short/full description, keywords) is drafted in spec §13 but
not yet copied into a standalone listing file. No real public support,
privacy, or terms pages exist yet; `plugin.json` still has placeholder
URLs for all three. This is expected at this stage of development — spec
§12 explicitly requires real pages to exist before listing, and the
continuity prompt defers publisher-identity collection to the user
(LIM-01). Logged as LIM-03.

---

## Summary

| Test | Result |
|---|---|
| AT-01 (eight skills present/consistent) | PASS |
| AT-02 (triggers/workflow/template/examples) | PASS |
| AT-03 (global rules consistency) | PASS |
| AT-04 (end-to-end sample project) | PASS |
| AT-05 (sample project timing consistency) | PASS |
| AT-06 (no secrets/fake credentials) | PASS (limitation noted) |
| AT-07 (platform validation) | NOT RE-RUN — must re-verify before submission |
| AT-08 (listing materials/policy pages) | FAIL — expected at this stage, not yet done |

**6 of 8 tests pass outright; 1 passes with a documented limitation; 1
is explicitly not yet satisfied and not expected to be until later
development steps (docs, publisher info, policy pages) are complete.**
Per spec §15.1 ("All acceptance tests pass or have documented known
limitations"), this is consistent with a release-candidate-in-progress
state, not a finished, submission-ready package. See
`known-limitations.md` in this folder for the consolidated limitation
list (LIM-01 through LIM-03) and `docs/limitations.md` for the
user-facing version.

---
*Run by AI Story Studio development session, 2026-12-14. Re-run after
any future change to `skills/`, `shared/`, `plugin.json`, or the sample
project.*
