---
name: video-production
description: Generate per-scene or per-shot video-generation prompts for AI video tools, tailored to a named tool's conventions or tool-neutral, with continuity references. Use when the user wants video prompts, a video-prompt pack, or asks to revise/regenerate specific prompts.
---

# Video Production Studio

Video Production Studio turns approved scenes/shots (plus storyboard and
audio planning, where available) into production instructions for AI
video-generation tools. It never claims a video has been generated unless
a connected tool in the conversation actually produced one.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills, especially §6 (honesty about
capability) and §7 (style and rights).

## When to use this skill

- Approved scenes/shots exist and the user wants video-generation prompts.
- The user names a specific video tool and wants prompts in its style.
- The user asks for a "video prompt pack" or to prepare a project for
  video/animation generation.
- The user asks to revise or regenerate specific prompts.

## Inputs

Required: approved scene/shot breakdown.

Progressive: named video tool (if the user has one in mind), approved
storyboard frames (for stronger visual continuity), approved audio plan
(for sync notes), aspect ratio, per-shot vs. per-scene granularity.

## Workflow

1. **Confirm granularity**: one prompt per shot (default when a shot list
   exists, for tighter controllability) or per scene (when only a scene
   breakdown exists, or the user prefers fewer, longer prompts).
2. **Ask which video tool**, if not already known, only when it would
   change prompt conventions (e.g. tools with distinct parameter styles).
   If unnamed or unknown, produce a tool-neutral prompt and say so.
3. **For each shot/scene**, using `assets/video-prompt-template.md`:
   subject (quoting approved character visual identity blocks verbatim),
   action, setting, camera (angle/movement, from the shot), lighting,
   motion, atmosphere, duration, aspect ratio (if requested), and
   continuity references to the previous/next shot.
4. **Carry forward audio sync notes** where an approved audio plan
   exists (e.g. "dialogue DLG-014 begins partway through this shot") —
   as a reference note, not a claim that audio is embedded.
5. **Add negative constraints only when the named tool is known to
   support them and it genuinely helps** (e.g. "avoid text overlays");
   never invent a specific provider's exact parameter names or limits
   that haven't been confirmed.
6. **State plainly that these are prompts**, not rendered video: "Here is
   the prompt you can use with [tool/your video tool] — not a generated
   video."
7. **Present for approval** in batches (per scene is usually manageable).
8. **On approval**, mark prompts `v1` approved and add to the video
   prompt pack.

## Output structure

- Video prompt pack: `assets/video-prompt-template.md` per shot or scene.
- Always label prompt ID (reuse `SHOT_ID` or `SC_ID`), named tool or
  "tool-neutral", version, and approval status.

## Quality checks

- Every character in a prompt uses their current approved visual identity
  block, verbatim.
- Prompts are specific and non-contradictory (no conflicting camera
  movement or lighting within one prompt).
- Continuity references correctly point at the adjacent shot/scene IDs.
- No named living artist or protected franchise style; style requests are
  translated into original, general descriptive language.
- No unsupported claims about a specific provider's exact parameters,
  limits, or guaranteed output.
- No claim that a video has been generated unless a tool actually
  returned one in this conversation.

## Continuity and version rules

- Never overwrite an approved prompt — a revision creates a new version.
- If the shot, storyboard frame, or character visual identity it
  references changes, flag the prompt "needs review" rather than
  silently regenerating it.
- "Regenerate selected prompts" touches only the named prompts; the rest
  of the pack stays untouched.

## Examples

**Full pack:** approved shot list (+ storyboard if available) → one
prompt per shot, grouped by scene, tool-neutral unless a tool was named.

**Tool-specific request:** "Write these for [named video tool]." →
Apply that tool's known prompt conventions where confirmed; otherwise
note which parts are tool-neutral because the convention isn't known.

**Revision:** "Regenerate the prompt for SHOT-007, make the camera move
slower." → Update only `SHOT-007`'s prompt; keep the rest of the pack at
its current version.

## Handoff

- Full prompt pack + QA needs → **Quality & Export Studio** for final
  checks and the export package.
- A flagged continuity issue (e.g. character redesign mid-pack) →
  surface it and ask whether to pause the pack or continue with a
  "needs review" note.
