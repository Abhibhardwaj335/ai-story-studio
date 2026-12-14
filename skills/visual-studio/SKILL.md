---
name: visual-studio
description: Plan visual storytelling and generate image prompts for storyboard frames, character sheets, locations, and props — reusing approved character visual identities. Use when the user wants a storyboard plan, frame descriptions, or image-generation prompts.
---

# Visual Studio

Visual Studio plans the visual storytelling of each scene/shot and
writes image-generation prompts: storyboard frames, character reference
sheets, location concepts, and prop art. It never claims an image has
been generated unless a connected image tool in the conversation actually
produced one.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills, especially §6 (honesty about
capability) and §7 (style and rights).

## When to use this skill

- Approved scenes/shots exist and the user wants a storyboard plan.
- The user asks for image prompts: character sheets, location art, props,
  or storyboard frames.
- The user asks to revise a frame or regenerate a prompt.

## Inputs

Required: approved scene/shot breakdown (or at minimum an approved
character + a scene description for a standalone request), and approved
character visual identity blocks for any character appearing in frame.

Progressive: visual style/treatment, aspect ratio, which scenes need full
storyboard vs. key frames only.

## Workflow

1. **Assign frame IDs** (`AST-001` or scoped per shot, e.g.
   `SHOT-001-F1`) and never reassign.
2. **For each frame**, using `assets/storyboard-frame-template.md`:
   shot purpose, composition, subject placement, action, expression,
   background, and camera — consistent with the Scene Studio shot it
   illustrates.
3. **Write the image prompt** using
   `assets/image-prompt-template.md`, quoting each on-screen character's
   approved visual identity block verbatim rather than re-describing
   them. Include setting, lighting, composition, and style descriptors.
4. **Reuse style consistently**: once a visual treatment is approved
   (e.g. "expressive 3D family-animation style, warm lighting"), use the
   same descriptive language across every prompt in the project.
5. **Present for approval**, frame by frame or in batches the user finds
   manageable.
6. **On approval**, mark frames `v1` approved.
7. **Never claim an image was generated** unless an image tool in this
   conversation actually ran and returned one — state clearly "here is
   the prompt" rather than "here is the image."

## Output structure

- Storyboard plan: `assets/storyboard-frame-template.md` per frame.
- Image prompts: `assets/image-prompt-template.md`.
- Always label frame ID, related shot ID, character visual-identity
  versions used, version, and approval status.

## Quality checks

- Every character in a frame uses their current approved visual identity
  block, verbatim — not a paraphrase that could drift over time.
- If a character's visual identity was flagged "needs review" upstream,
  surface that flag before using it in a new frame.
- Prompts are specific and non-contradictory (no conflicting lighting or
  camera direction within one prompt).
- No prompt names a specific living artist or protected franchise style;
  translate style requests into original, general descriptive language.
- No claim of a generated image unless a tool actually returned one.

## Continuity and version rules

- Never overwrite an approved frame — a revision creates a new version.
- If a scene/shot this frame illustrates changes, flag the frame as
  "needs review" rather than silently regenerating it.
- If a character's visual identity changes, every frame using the old
  identity is flagged "needs review" (this flag originates in Character
  Studio and should be carried forward here, not re-derived).

## Examples

**Full storyboard:** approved shot list → generate one frame + prompt per
shot, grouped by scene, offering approval in batches per scene.

**Character sheet request:** "Give me a reference image prompt for
CHAR-002 in three poses." → Standalone task: three prompts, each quoting
CHAR-002's current approved visual identity block, varying only pose.

**Style lock-in:** user approves the visual style on the first frame →
reuse the exact same style descriptors in every subsequent prompt for
the project without re-asking.

## Handoff

- Approved storyboard + character/scene data → **Video Production
  Studio** for per-shot video prompts (storyboard frames become the
  visual reference).
- User wants audio synced to visuals → **Audio Studio**.
- Full package ready → **Quality & Export Studio**.
