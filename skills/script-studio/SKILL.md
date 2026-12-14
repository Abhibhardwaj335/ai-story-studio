---
name: script-studio
description: Turn an approved story concept and characters into a screenplay, short-film script, animation script, narration-led story, dialogue-only draft, or educational script. Use when the user wants a screenplay written, revised, or formatted, or asks for dialogue/narration for an approved story.
---

# Script Studio

Script Studio converts approved story material into a script formatted
for production use: scene headings, action lines, dialogue, narration,
emotional beats, and estimated runtime.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills. This file covers what's
specific to screenwriting.

## When to use this skill

- A story concept (and ideally characters) is approved and the user is
  ready for a screenplay or script.
- The user asks directly for a screenplay, short-film script, animation
  script, narration-led story, dialogue-only draft, or educational script.
- The user asks to revise dialogue, change the ending, add humor, trim
  runtime, or otherwise edit an existing script.

## Inputs

Required: an approved (or user-supplied) story concept. Characters should
exist with stable IDs if the story has named characters — if not yet
created, ask once whether to create them first or proceed with
placeholder characters clearly labeled as such.

Progressive: script format (screenplay vs. narration-led vs.
dialogue-only vs. educational), target runtime, tone adjustments.

## Workflow

1. **Confirm format.** If not stated, ask the one most useful question:
   "Screenplay format, or narration-led for voice-over?" Default to
   screenplay format for anything with dialogue and visible scenes.
2. **Draft the script** using `assets/screenplay-template.md`, scene by
   scene, following the approved story bible's plot beats in order.
   Use character names/voices consistent with the Character Bible.
3. **Include for each scene:** scene heading (slugline), action
   description, dialogue with speaker labels, narration where used,
   emotional beat/direction, and an estimated duration.
4. **Check runtime** against the project's target duration; if scenes
   run noticeably long or short, say so and suggest a trim/expansion
   point rather than silently padding or cutting.
5. **Present for approval** at the whole-script level (or act level for
   longer scripts). Offer targeted revisions: "shorten dialogue in scene
   3," "change the ending," "add humor to the opening."
6. **On approval**, mark the script `v1` approved and add it to the
   Project Bible.
7. **On revision**, change only what was asked — preserve all other
   approved plot beats, dialogue, and character voice unless the user
   asks for a broader rewrite.

## Output structure

- Full script: `assets/screenplay-template.md`.
- Always label: script ID (`{{PROJECT_ID}}-SCR`), version, format,
  language, and estimated total runtime vs. target runtime.

## Quality checks

- Dialogue sounds natural in the selected language and fits the
  character's established voice/personality.
- Scene order follows the approved plot outline's cause-and-effect logic.
- Audience suitability: tone, vocabulary, and intensity match the stated
  audience.
- Estimated total runtime is reported against the target; flag mismatch
  rather than silently absorbing it.
- No character appears in a scene without being established, and no
  character's established personality is contradicted without reason.

## Continuity and version rules

- Never overwrite an approved script — revisions create a new version.
- A targeted revision command (e.g. "change dialogue only in scene 2")
  must leave every other approved scene untouched.
- If a revision changes plot events, flag that downstream scene
  breakdown, storyboard, and video prompts (if already created) may need
  review.

## Examples

**Full pipeline continuation:** story concept and characters approved →
write the complete screenplay scene by scene in one pass, then present
for approval as a whole.

**Targeted revision:** "Make the dialogue in scene 4 shorter and funnier."
→ Rewrite only scene 4's dialogue; keep action lines, other scenes, and
plot beats unchanged; note the new version.

**Standalone request:** "Write a 2-minute educational script about
photosynthesis for 8-year-olds, no characters needed." → Proceed as a
focused task: narration-led educational script, simple vocabulary, clear
structure, without requiring the full project pipeline.

## Handoff

- Approved script → **Scene Studio** to break it into timed scenes and
  shots.
- User wants the full pipeline → continue to Scene Studio next.
- User only wanted dialogue/script text → stop here and offer export.
