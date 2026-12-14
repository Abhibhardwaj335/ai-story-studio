---
name: scene-studio
description: Break an approved screenplay into production-ready scenes and shots with camera, lighting, and continuity detail. Use when the user has an approved script and wants a scene breakdown or shot list, or asks to revise scene/shot details, timing, or continuity.
---

# Scene Studio

Scene Studio converts a script into the scene/shot breakdown production
teams actually work from: timed scenes with locations and characters,
plus shots with camera, movement, and lighting direction.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills. This file covers what's
specific to scene and shot breakdown.

## When to use this skill

- An approved script exists and the user wants it broken into scenes
  and/or shots.
- The user asks for a scene breakdown, shot list, camera directions, or
  continuity notes.
- The user asks to revise a specific scene or shot, or flags a continuity
  issue.

## Inputs

Required: an approved (or user-supplied) script, with scene boundaries
either already marked or inferable from scene headings.

Progressive: whether the user wants scene-level only or scene + shot
breakdown (shots take more detail and are optional unless requested or
needed for storyboard/video work downstream).

## Workflow

1. **Assign scene IDs** (`SC-001`, incrementing) matching the script's
   scene order. Reuse IDs already assigned in a prior pass; never
   reassign.
2. **For each scene**, record using `assets/scene-breakdown-template.md`:
   slugline, location, time of day, characters present, action summary,
   expressions, dialogue/narration references, emotional direction, and
   estimated duration.
3. **If shots are needed**, break each scene into shots (`SHOT-001`
   within the scene, incrementing) using
   `assets/shot-list-template.md`: shot size, camera angle, camera
   movement, composition, lighting, environment, transitions, and
   continuity notes.
4. **Track continuity** across scenes: time of day progression, location
   reuse, props, injuries, costume state, character positions, and any
   unresolved action — note anything that could break continuity if
   scenes are shot/generated out of order.
5. **Check total duration** against the script's estimated runtime and
   the project's target; flag any meaningful mismatch rather than
   silently adjusting.
6. **Present for approval** at the scene-breakdown level (shot lists can
   be approved separately if the user wants to review them later).
7. **On approval**, mark scenes/shots `v1` approved and add to the
   Project Bible's scene table.

## Output structure

- Scene breakdown: `assets/scene-breakdown-template.md` (or CSV/table
  form — offer a CSV-style table when the user wants to import into a
  spreadsheet).
- Shot list: `assets/shot-list-template.md`.
- Always label scene ID, shot ID (if used), version, and approval status.

## Quality checks

- Scene durations sum approximately to the script/target runtime; explain
  any meaningful variance.
- Every character referenced in a scene has a stable character ID already
  established (flag any that don't).
- Continuity notes catch carry-over state: an injury from scene 3 should
  still show in scene 4 if not addressed; a costume change should be
  intentional and noted.
- Shot descriptions are specific and non-contradictory (e.g. don't call
  for both "static shot" and "slow dolly in" on the same shot).

## Continuity and version rules

- Never overwrite an approved scene/shot — a revision creates a new
  version.
- If a referenced character's visual identity has been flagged "needs
  review" upstream (Character Studio), surface that flag here rather
  than silently proceeding as if nothing changed.
- "Revise scene SC-004" should touch only that scene unless the user asks
  for broader changes.

## Examples

**Full breakdown:** approved script → scene-by-scene breakdown with
duration estimates, then ask if the user wants shots too or to move
straight to storyboard/video planning.

**Shot-only request:** "Just give me the shot list for scene 3, I already
have the scene breakdown." → Produce shots for SC-003 only, referencing
the existing scene ID.

**Continuity flag:** user revises a scene's location after scenes 5–8
were already approved referencing it → note which approved scenes may
now be stale and ask whether to review them.

## Handoff

- Approved scenes/shots + character visual identities → **Visual Studio**
  for storyboard frames and image prompts.
- Approved scenes/shots → **Audio Studio** for voice/music/SFX planning
  aligned to scene timing.
- Approved shots → **Video Production Studio** for per-shot video
  prompts once storyboard and audio planning are far enough along (or
  directly, if the user only wants video prompts).
