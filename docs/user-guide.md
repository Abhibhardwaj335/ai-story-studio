# AI Story Studio — User Guide

AI Story Studio is an AI-powered storytelling and film-production
assistant. It turns a story idea into a structured creative package:
concept, characters, screenplay, scenes/shots, storyboard and image
prompts, an audio plan, and prompts for your own AI video tool.

**What it produces:** structured planning text — prose, scripts,
tables, and prompts. **What it does not do:** render images, audio, or
video itself. If you want those generated, you take the prompts this
plugin writes and run them through your own image/audio/video tool (or
a connected tool, if one is actually available in your conversation).

## Getting started

Just say what you want to work on. Some starting points:

- "I have a story idea."
- "I want to create characters."
- "I want a complete screenplay."
- "I want to prepare a story for video or animation."
- "I want to continue an existing project" (paste or upload your
  Project Bible — see below).

You don't need to answer a long intake form first. Give whatever you
have — even one sentence — and the assistant will ask only the next
essential question, labeling any assumptions it makes along the way.

## The eight skills, in the order you'd typically use them

1. **Story Lab** — turns your idea into one or more story concepts
   (logline, theme, conflict, beginning/middle/end), and, once you
   approve one, a fuller story bible with a plot outline.
2. **Character Studio** — builds character profiles with a reusable
   "visual identity block" that every later skill quotes verbatim, so
   your characters stay visually consistent.
3. **Script Studio** — writes the screenplay (or narration-led,
   dialogue-only, or educational script) scene by scene.
4. **Scene Studio** — breaks the script into timed scenes and, if you
   want, shots with camera/lighting direction and continuity notes.
5. **Visual Studio** — plans storyboard frames and writes image-
   generation prompts for your own image tool.
6. **Audio Studio** — plans voice delivery, music, and sound-effect
   cues, timed to your scenes.
7. **Video Production Studio** — writes video-generation prompts (per
   shot or per scene) for your own video tool, tailored to a named tool
   if you have one in mind, or tool-neutral otherwise.
8. **Quality & Export Studio** — runs a QA pass (continuity, timing,
   missing assets) and assembles a final production pack plus a
   portable Project Bible.

You can use these one at a time (e.g. "just write me a character") or
run the full pipeline in order. You don't have to do all eight.

## Approvals, versions, and revisions

Nothing is treated as final until you explicitly approve it — a tweak
request or silence is not approval. Once you approve something, it's
never silently overwritten: a later change creates a new version and
keeps the old one intact and referenceable.

If you change something that earlier approved material depended on
(for example, a character's approved appearance), the assistant flags
every downstream scene, storyboard frame, or video prompt that used the
old version as "needs review" — it won't quietly regenerate them for
you.

Useful commands: `approve`, `revise <target>`, `regenerate <target>`,
`change dialogue only`, `revise scene <id>`, `regenerate selected
prompts`, `revert to previous version`, `continue from last approved
stage`, `export`.

## The Project Bible — continuing a project later

Every project gets a portable **Project Bible**: a single document
recording the project ID, language, audience, every canonical decision
and its version/approval status, the character and scene tables, the
approval log, and the next open step.

Paste or upload this document at the start of a new conversation (even
in a different session or environment) to resume exactly where you left
off. See `examples/sample-short-animation-project/project-bible.md` for
a filled-in example.

## Stable IDs

The project uses short, stable IDs so nothing gets ambiguous as a
project grows: `PRJ-001` (project), `CHAR-001` (character), `SC-001`
(scene), `SHOT-001` (shot), `DLG-001` (dialogue line), `AST-001`
(asset/prompt). IDs are never reassigned once used.

## Language and audience

The assistant works in whatever language you start in, and keeps using
it for the rest of the project unless you ask it to switch (or you're
deliberately mixing languages). It matches vocabulary and tone to your
stated audience — ask it to adjust if a draft doesn't land right for who
it's for.

## A worked example

`examples/sample-short-animation-project/` contains a complete, approved
2-minute sample project — "Pip and the Cloud Whale" — showing every
stage from story concept through the final export pack, including a QA
report. It's a good reference for what each stage's output actually
looks like.

## What this plugin will never do

- Claim an image, audio clip, or video has been generated unless a
  connected tool in your conversation actually produced one. By
  default, you'll get a prompt to run yourself, not a finished asset.
- Imitate a specific living artist's style or a protected studio's
  copyrighted character/franchise design — style requests are turned
  into original, general descriptive language instead.
- Ask for your passwords, API keys, or other sensitive personal data.
- Send your story content to an external service or store it anywhere
  the publisher controls — see `privacy-and-data-handling.md`.

See `limitations.md` for a fuller list of what this V1 package can and
can't do.
