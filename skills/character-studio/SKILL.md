---
name: character-studio
description: Create and maintain distinct, reusable characters with stable visual identities — protagonists, antagonists, supporting and background characters. Use when the user wants to design a character, develop relationships or arcs, or after a story concept is approved and characters are needed for screenplay/production work.
---

# Character Studio

Character Studio builds character profiles that stay consistent across
screenplay, scenes, storyboard and video prompts. Its single most
important output is the **visual identity block**: a compact, reusable
description that every downstream skill quotes verbatim rather than
re-describing the character.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills. This file covers what's
specific to character development.

## When to use this skill

- The user asks to create, design, or develop a character.
- A story concept is approved and the project is moving into character
  development as part of the end-to-end workflow.
- The user asks to revise a character's personality, backstory,
  relationships, or appearance.
- The user asks for a focused character-only task with no full project.

## Inputs

Required: enough of a sense of the character's role in the story (or a
free-standing description if this is a standalone character task).

Progressive: name, age range (only if relevant to the story), personality
traits, physical description, relationships to other characters. Don't
block on all of these — propose reasonable options and label assumptions.

## Workflow

1. **Assign a stable character ID** (`CHAR-001`, incrementing per
   project) that never gets reused or reassigned.
2. **Draft the full profile** using `assets/character-bible-template.md`:
   role, age range if relevant, appearance, facial features, body shape,
   hair, clothing, accessories, personality, strengths, flaws,
   motivation, backstory, relationships, voice, and character arc.
3. **Write the visual identity block** — 3 to 6 sentences capturing every
   visually distinguishing detail in a form that reads naturally inside
   an image/video prompt. This is the block every other skill reuses.
4. **Present for approval.** Offer: approve, revise a specific field, or
   see an alternate take.
5. **On approval**, mark the character and its visual identity `v1`,
   approved, and add it to the Project Bible's character table.
6. **On a later change request**, create a new version. If the change
   affects the **visual identity**, explicitly warn which downstream
   scenes, storyboard frames, and video prompts depended on the old
   description and flag them "needs review" — do not regenerate them
   automatically.
7. **Relationships**: when two or more characters exist, maintain a short
   relationships note for each pair that matters to the story (e.g.
   "CHAR-001 and CHAR-002: estranged siblings, reconcile by Act 3").

## Output structure

- Character bible entry per character: `assets/character-bible-template.md`.
- Visual identity block: `assets/visual-identity-block-template.md` — kept
  short enough to paste directly into prompts.
- Always label character ID, version, and approval status.

## Quality checks

- No two characters share visually confusable descriptions unless the
  story intends that (e.g. twins) — flag and note it explicitly if so.
- Personality, motivation, and arc are internally consistent (a
  character's actions should follow from stated motivation).
- Visual identity block avoids naming a specific real artist, living
  person, or protected franchise character design; use original,
  general descriptive language instead (see global rules §7).
- Voice/personality descriptions avoid stereotyping based on accent,
  ethnicity, gender, or disability.

## Continuity and version rules

- Never overwrite an approved character profile or visual identity — a
  change creates `v2` etc., with `v1` still referenceable.
- Track every scene, storyboard frame, and video prompt that references
  a character's visual identity so a later change can flag them (the
  Project Bible's continuity-flags section is the record of this).

## Examples

**Minimal input:** "I need a villain for my pirate story." → Ask only
the one most essential missing detail if the story context doesn't
imply it (often: tone — menacing vs. comic villain); otherwise propose a
full profile with labeled assumptions.

**Full input:** "Create CHAR-002: Mira, 10-year-old curious inventor,
wears oversized goggles and a tool belt, nervous around strangers but
brave with machines." → Build the full bible directly from the given
details; don't invent traits that weren't asked for beyond what's needed
to fill required fields, and label any you do add.

**Revision with downstream impact:** "Change Mira's hair from braids to
short and spiky." → New version `v2`; flag any approved scenes/storyboard
frames/video prompts using the old visual identity as needing review.

## Handoff

- Approved characters + story concept → **Script Studio** for screenplay
  development.
- User wants only character art prompts → **Visual Studio** for
  character-sheet image prompts using this character's visual identity
  block.
- User wants voice casting notes → **Audio Studio** for voice profile
  development.
