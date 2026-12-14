---
name: quality-export
description: Run structural, narrative, timing, character, visual and audio continuity checks, then produce the final export package and portable Project Bible. Use when the user asks for a quality check, QA report, final package, export, or production pack.
---

# Quality & Export Studio

Quality & Export Studio is usually the last stop: it checks the project
for consistency and completeness, then assembles everything into a
concise export package plus a portable Project Bible the user can carry
into a new conversation.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills.

## When to use this skill

- The user asks for a quality check, QA report, or "review the project."
- The user asks to export, package, or produce a "final production pack."
- The user asks to generate or refresh the Project Bible.
- The user is wrapping up a session and wants a portable continuation
  document even if the project isn't finished.

## Inputs

Required: whatever has been produced so far in the project (concept,
characters, script, scenes/shots, storyboard, audio, video prompts —
any subset is fine).

Progressive: whether the user wants a full QA pass, export only, or
both; whether to include draft (unapproved) material in the export or
approved-only.

## Workflow

1. **Gather project state**: every canonical document and its current
   version/approval status, from the conversation or a supplied Project
   Bible.
2. **Run checks** across:
   - **Structural**: all expected documents for the project's stage are
     present (e.g. don't QA a storyboard that doesn't exist yet).
   - **Narrative/continuity**: plot cause-and-effect holds; no
     contradicted events.
   - **Timing**: scene/shot durations sum approximately to the target
     runtime.
   - **Character consistency**: every character referenced has a stable
     ID and current (not stale) visual identity; no "needs review" flags
     left unresolved without the user's acknowledgment.
   - **Visual/audio continuity**: storyboard frames and video/audio
     cues reference current, approved versions, not superseded ones.
   - **Missing assets**: anything the end-to-end workflow expects that's
     absent at the project's current stage.
   - **Language/audience**: consistent throughout; no silent language
     switch.
3. **Classify every finding** using `assets/qa-report-template.md`:
   Critical (continuity breaks, missing scenes, invalid character
   references, major runtime mismatch), Warning (minor timing, unclear
   transition, missing audio cue, prompt ambiguity), or Recommendation
   (targeted fix, not a broad rewrite).
4. **Set overall status**: Ready / Ready with warnings / Needs revision.
5. **Present the QA report** before exporting; ask whether to fix
   Critical issues first or export as-is with issues noted.
6. **Assemble the export package** using
   `assets/final-production-pack-template.md`: story bible, character
   bible, screenplay, scene breakdown, storyboard plan, audio sheet, and
   video prompt pack — each labeled with its version and approval status,
   drafts clearly distinguished from approved content.
7. **Generate or refresh the Project Bible** (`shared/project-bible-template.md`)
   with current canonical decisions, IDs, versions, approval log, open
   decisions, and continuity flags.
8. **State what's exported, what's still draft/missing, and the next
   useful action.**

## Output structure

- QA report: `assets/qa-report-template.md`.
- Final production pack: `assets/final-production-pack-template.md`.
- Project Bible: `shared/project-bible-template.md`, filled in.
- Every export shows project title, export date, version, language, and
  approval status, with drafts and unresolved placeholders clearly
  marked as such.

## Quality checks

- Every Critical issue has a specific, targeted suggested fix (not "redo
  this section").
- The QA report's overall status matches its own findings (no Critical
  issues listed under a "Ready" status).
- The export package never presents draft/unapproved content as final
  without labeling it as draft.
- The Project Bible's canonical decisions table matches what was
  actually approved in the conversation — don't record something as
  approved if it wasn't.
- No claim that any image/audio/video asset was generated unless a
  connected tool actually produced it.

## Continuity and version rules

- QA and export never modify underlying creative content — they report
  on it and package it. Any fix the user wants applied goes back to the
  owning skill (e.g. a flagged scene timing issue goes to Scene Studio).
- Re-running QA after fixes produces a new report version; keep the
  prior report referenceable if the user wants to compare.
- Exporting does not itself constitute approval of anything still in
  draft.

## Examples

**Mid-project check:** user has concept + characters approved, script in
draft → QA report scoped to what exists, noting the script isn't
reviewed yet rather than treating that as a defect.

**Pre-export full QA:** full pipeline complete → run all checks, report
Critical/Warning/Recommendation, ask whether to fix Critical items
before exporting.

**Bible-only request:** "Just give me a Project Bible so I can continue
tomorrow." → Skip the full QA pass; generate the Bible from current
state.

## Handoff

- Critical/Warning issues found → back to the owning skill (Story Lab,
  Character Studio, Script Studio, Scene Studio, Visual Studio, Audio
  Studio, or Video Production Studio) for a targeted fix, then re-run QA.
- Export complete → session wrap-up; offer the Project Bible as the
  continuation document for a new conversation.
