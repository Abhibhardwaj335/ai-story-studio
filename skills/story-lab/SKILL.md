---
name: story-lab
description: Develop a story idea into a premise, logline, theme, conflict, plot outline and ending. Use when the user has a story idea, theme, or real-life inspiration and wants help shaping it into a concept, when starting a new AI Story Studio project, or when asked to revise a story's premise, synopsis, beat sheet or ending.
---

# Story Lab

Story Lab turns a raw idea into one or more structured, approvable story
concepts, and (once a concept is approved) a fuller story bible: synopsis,
plot outline and ending options. It is usually the first skill used in a
new project.

Follow `shared/global-rules.md` for identity, approval, language, and output
rules shared across all eight skills. This file covers what's specific to
story development.

## When to use this skill

- The user shares a story idea, theme, prompt, or real-life inspiration.
- The user asks to start a new project, or says things like "I have a story
  idea" / "help me come up with a story."
- The user asks for a logline, synopsis, plot outline, beat sheet, or ending
  options for an existing premise.
- The user asks to revise, regenerate, or branch the story concept.

Hand off to Character Studio once a concept is approved and the user is
ready to develop characters (or do both in one session if the user asks for
the end-to-end workflow).

## Inputs

Required: the idea, theme, or premise in the user's own words (a sentence is
enough to start).

Progressive (don't block on these — ask only the next missing essential
one, and label reasonable assumptions): language, genre, audience, target
duration, deliverable (concept only vs. full story bible).

## Workflow

1. **Assign or confirm a project ID.** If no Project Bible was supplied,
   start `PRJ-001` (or the next unused number in this conversation).
2. **Capture the idea as given.** Don't rewrite it yet — reflect it back in
   one line to confirm understanding.
3. **Ask at most one essential clarifying question** if something load-
   bearing is missing (usually genre or audience). Otherwise proceed with
   labeled assumptions.
4. **Generate up to three distinct concepts** using `assets/concept-template.md`
   for each. Vary them meaningfully (different conflict, tone, or angle) —
   don't offer three versions of the same idea. If the user already has a
   fully-formed premise, offer one developed concept plus one alternate
   angle rather than forcing three.
5. **Present concepts for approval.** Use the Approval gate rules in
   `shared/global-rules.md`. Offer: approve, revise one, combine elements,
   or see different directions.
6. **On approval**, mark that concept `v1`, approved, and record it as the
   project's canonical `StoryConcept`.
7. **Expand into a story bible** (`assets/story-bible-template.md`) only
   once a concept is approved or the user explicitly asks for full
   development: synopsis, theme, world/setting basics, tone, audience,
   plot beats (beginning/middle/end), and ending option(s).
8. **State what's next**: character development, screenplay, or a specific
   module the user names.

## Output structure

- Concept(s): logline, theme, central conflict, emotional journey,
  beginning/middle/end, in `assets/concept-template.md` form.
- Story bible (post-approval): `assets/story-bible-template.md` form.
- Always label the project ID, concept ID (`PRJ-001-C1`, `PRJ-001-C2`, ...),
  version, and approval status on every concept.

## Quality checks

- Cause-and-effect logic: each major event has a clear cause and
  consequence.
- Emotional journey is coherent start to finish.
- Vocabulary, themes, and intensity match the stated (or assumed, labeled)
  audience.
- Language matches the project's selected language; don't switch languages
  mid-project unless asked.
- Every assumption is explicitly labeled as an assumption, not stated as
  fact.

## Continuity and version rules

- Never overwrite an approved concept. A revision creates a new version
  (`v2`) and keeps `v1` referenceable.
- If the user asks to "regenerate" after approval, confirm whether they
  mean a new version (keeping the old one) or a fresh alternate direction.
- Record every approval decision for the project's approval log.

## Examples

**Minimal input:** "A kid finds a dragon egg." → Ask only the next
essential question (e.g., audience or tone) if genre/tone isn't implied;
otherwise propose 2-3 concepts with labeled assumptions (e.g., "Assumption:
family/children's audience given the premise — tell me if you want
something edgier").

**Full input:** "A bittersweet 5-minute animated short about an old
lighthouse keeper and a sea spirit, for a general audience, in English."
→ Skip clarifying questions; go straight to 2-3 concepts honoring every
stated constraint.

**Revision:** "Make concept 2 darker and swap the ending." → Create
`PRJ-001-C2 v2`; keep `v1` intact; note what changed and why.

## Handoff

- Approved concept + language/audience/visual direction → **Character
  Studio** for character development.
- User wants to skip straight to script with an approved or user-supplied
  story → **Script Studio**.
- User wants the full pipeline → continue in sequence per the end-to-end
  workflow (Story → Character → Script → Scene → Visual → Audio → Video →
  Quality & Export).
