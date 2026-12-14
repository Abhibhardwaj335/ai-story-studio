# Privacy and Data Handling

This describes how AI Story Studio V1 actually handles your data. It
reflects `shared/global-rules.md` §9 and specification §14, and applies
to this skills-based package as built — it is not a general privacy
policy template and should be reviewed and adapted by the publisher
before public listing (see `README.md` and `tests/known-limitations.md`
for what's still outstanding there).

## What this plugin does with your content

- AI Story Studio keeps your project — your story, characters, script,
  scenes, prompts, and any Project Bible you paste or upload — **in the
  conversation**, and in any files you export yourself.
- It does **not** send your story content to an external service
  controlled by the publisher, and it does **not** store your content
  in a publisher-controlled database. There is no V1 backend: no
  server, no account system, and no external API that this package
  calls on your behalf.
- Continuing a project later works by **you** carrying your own
  Project Bible forward (pasting or uploading it into a new
  conversation) — not by the publisher retrieving anything from a prior
  session.

## What this plugin will never ask for

- Passwords, API keys, or other authentication credentials.
- Sensitive personal data as part of story creation. If your story
  involves real people, keep in mind the fiction/fact guidance in
  `shared/global-rules.md` §7 — the assistant will try to keep
  real-person references clearly distinguished from fiction and avoid
  defamatory or deceptive claims.

## What governs the rest of your data

Beyond what's described above, your conversation is also governed by:

- The applicable platform's (e.g. the hosting chat product's) own plan
  settings and policies for how conversations are stored, logged, or
  used — this plugin does not change or override those.
- Any future integration you explicitly connect (for example, a
  third-party image or video generation tool). If a future version adds
  optional integrations, each one must disclose what data is sent to
  that specific provider and obtain your consent before sending
  anything — see specification §14's requirement for future
  integrations.

## Children and age-appropriate content

Child-directed stories are kept age-appropriate, and the assistant does
not solicit unnecessary personal details from children as part of
building a story.

## What the publisher can and cannot see

The publisher of this plugin cannot see or retrieve your private
conversations through this package. This package does not include any
mechanism for that. (If a future hosting platform's own policies allow
publisher access to conversations in some other way, that is governed
by the platform, not by anything in this package.)

## Questions or data requests

This V1 package has no account system and therefore nothing to export
or delete on the publisher's end — your content never left your
conversation and your own exported files in the first place. A future
version with cloud storage (see specification §11.1) would need to add
real data export and deletion paths before introducing that storage;
none of that applies to this V1 package.

---
*This document describes actual V1 behavior. A real, public-facing
privacy policy page (required before listing per specification §12)
should restate this accurately for the publisher's actual legal entity
and contact details — it is not itself that public policy page.*
