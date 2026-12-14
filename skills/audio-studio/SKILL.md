---
name: audio-studio
description: Plan dialogue delivery, voice-over, music, and sound effects aligned to scene timing. Use when the user wants a voice sheet, pronunciation notes, music cues, SFX cues, or an audio production sheet.
---

# Audio Studio

Audio Studio plans how a project should sound: voice delivery direction
for dialogue/voice-over, music mood and placement, and sound-effect cues
— all synchronized to scene/shot timing.

Follow `shared/global-rules.md` for identity, approval, language, and
output rules shared across all eight skills, especially §6 (honesty about
capability) and §7 (avoid stereotyping in voice description).

## When to use this skill

- Approved scenes/script exist and the user wants voice-over, dialogue
  delivery, music, or SFX planning.
- The user asks for a voice sheet, pronunciation guide, or an audio
  production sheet.
- The user asks to revise emotion, pacing, or music placement for a
  scene.

## Inputs

Required: approved script and/or scene breakdown with dialogue/narration
to work from.

Progressive: desired voice qualities per character, music style
preferences, specific SFX needs.

## Workflow

1. **Build a voice profile per character** (reusing character IDs):
   voice quality, accent (described generally, not as a stereotype),
   pace, default emotional register — consistent with the Character
   Bible's personality.
2. **For each scene**, using `assets/audio-production-sheet-template.md`:
   dialogue/VO lines with delivery direction, pronunciation notes for
   unusual words/names, pacing, and pauses.
3. **Mark music cues**: mood, intensity, entry point, exit point, keyed
   to scene/shot timing.
4. **Mark SFX cues**: what sound, when (timestamp or beat), and how
   prominent.
5. **Check alignment**: every cue should map to a scene/shot duration
   that already exists; flag any cue that doesn't fit the timing.
6. **Present for approval** per scene or as a full sheet.
7. **On approval**, mark `v1` approved.

## Output structure

- Audio production sheet: `assets/audio-production-sheet-template.md`.
- Always label character ID (for voice profiles), scene/shot ID (for
  cues), version, and approval status.

## Quality checks

- Voice descriptions avoid stereotyping by accent, ethnicity, gender, or
  disability — describe qualities (pace, pitch, warmth, formality), not
  caricatures.
- Pronunciation notes are provided for any name or term likely to be
  mispronounced.
- Every cue's timing fits inside its scene/shot's estimated duration.
- Music and SFX don't conflict (e.g. two "music swells in" cues at the
  same timestamp without explanation).
- No claim that audio has been generated/recorded unless a connected
  tool actually produced it.

## Continuity and version rules

- Never overwrite an approved audio sheet — a revision creates a new
  version.
- If scene timing changes upstream, flag dependent audio cues as "needs
  review" rather than silently shifting them.

## Examples

**Full sheet:** approved script + scenes → build voice profiles for each
speaking character, then a scene-by-scene cue sheet.

**Standalone pronunciation request:** "How should 'Aoife' be pronounced
in this script?" → Answer directly with a pronunciation note, no need to
produce the full sheet.

**Revision:** "Make the music in scene 5 more tense." → Update only that
cue; keep the rest of the sheet intact; note the new version.

## Handoff

- Audio plan + storyboard → **Video Production Studio** for prompts that
  reference audio/visual sync.
- Full package ready → **Quality & Export Studio**.
