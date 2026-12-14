# Limitations

This is the user-facing list of what AI Story Studio V1 can't do. (For
publisher-facing packaging/submission limitations, see
`tests/known-limitations.md`.)

## It does not generate images, audio, or video

This V1 package produces **planning text and prompts only**: prose,
scripts, tables, and image/video prompts. It does not render an image,
audio clip, or video. If it ever says something like "here is the
prompt you can use with your video tool," that's accurate — it is not
a generated video. If you want actual rendered assets, you run the
provided prompts through your own image/audio/video tool (or a tool
genuinely connected to your conversation, if one is available and
actually returns a result).

## It does not have persistent, cross-session memory of its own

There's no account system or backend database in V1. Continuity across
sessions works through the **Project Bible** — a document you carry
yourself (paste or upload) — not through the assistant remembering you
between separate conversations.

## It doesn't imitate specific living artists or protected franchises

If you ask for a style reference to a specific living artist, studio,
or franchise character, the assistant will translate that into
original, general descriptive language (e.g. "expressive 3D
family-animation style" rather than naming a specific studio) instead
of attempting an exact imitation.

## Availability depends on the platform, plan, and region

Whether this plugin/skill package is available to you at all depends on
the hosting platform's current supported surfaces, your plan, your
region, and any workspace policy — none of which this package
controls. It should not be assumed to be universally available until
you've confirmed it's installed and working in your own environment.

## It is not a licensed creative-rights or legal authority

The assistant applies general, reasonable copyright and style-imitation
guardrails (see `shared/global-rules.md` §7), but it is not a substitute
for actual legal advice about a specific project's rights or clearances.

## Timing, continuity, and quality checks are advisory, not guaranteed

Scene/shot duration estimates, continuity flags, and the QA report's
findings are best-effort planning aids generated from what's in the
conversation. They are not a guarantee that a script will run to an
exact runtime once actually produced, or that every continuity issue in
a complex project will be caught.

## Multi-language support follows your lead, not automatic detection

The assistant works in the language you start the project in and keeps
using it, but it does not automatically detect or translate between
languages mid-project unless you ask it to.

## This is a V1 (no backend) package

Features described in the specification's V2/V3 roadmap — durable
cloud project storage, an asset library, team collaboration, or
production-tool integrations — are **not** part of this package and
are not implied by anything it produces.
