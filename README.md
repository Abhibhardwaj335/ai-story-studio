# AI Story Studio

> From imagination to production-ready storytelling.

AI Story Studio is a skills-based plugin that turns a story idea into a
full production package: concept → characters → screenplay →
scenes/shots → storyboard → audio plan → video-generation prompts →
QA/export. It is **not currently published or publicly installable** —
see "Current status" below.

It produces planning text and prompts only. It does not render images,
audio, or video — see `docs/limitations.md`.

## Current status

**This package is a release candidate, not a submitted or published
plugin.** See `tests/acceptance-test-cases.md` for the full acceptance
test results. In short:

- ✅ All 8 skills are complete, internally consistent, and
  cross-reference the shared global rules.
- ✅ A full end-to-end sample project exists
  (`examples/sample-short-animation-project/`).
- ✅ Acceptance tests and a regression checklist have been written and
  actually run against this repository (not just drafted) — see
  `tests/`.
- ⬜ `plugin.json`'s publisher fields (`author.name`, `author.email`,
  `author.url`, `homepage`, `repository`, `websiteURL`,
  `privacyPolicyURL`, `termsOfServiceURL`) are still placeholders. They
  need real values from the publisher before submission — see
  "What the publisher still needs to do" below.
- ⬜ No real public support/privacy/terms pages exist yet.
- ✅ `plugin.json` fixed: a `"skills"` field that violated the actual
  Agent Plugins 1.0.0 manifest schema (closed schema, fetched and
  checked directly) has been removed. Remaining fields are schema-valid.
- ⬜ Platform packaging requirements were re-verified this session (see
  `docs/CONTINUITY.md` "Platform notes") and **must be re-checked again
  immediately before actual submission** — in particular, whether
  website/support/privacy/terms URLs are truly optional for a
  skills-only submission was not confirmed either way this session;
  verify directly in the live submission portal at
  `https://platform.openai.com/plugins` before relying on it.
- ⬜ No LICENSE has been chosen yet (see `LICENSE` in this folder).

**No public installation link exists for this plugin, and none should
be shared, until it has actually been submitted, reviewed, and
approved by the hosting platform.**

## Repository layout

```
ai-story-studio/
  plugin.json                 # package manifest (publisher fields still placeholders)
  shared/                     # rules and templates every skill follows
  skills/                     # the 8 skills — see docs/user-guide.md
  examples/sample-short-animation-project/   # complete worked example
  tests/                      # acceptance tests + regression checklist, actually run
  docs/                       # user-guide, privacy, limitations (this folder)
  assets/                     # icon.png / logo.png referenced by plugin.json (not yet added)
```

## For users: how to use this

See `docs/user-guide.md` for how to actually work with the eight
skills, approvals/versions, the Project Bible, and a walkthrough of the
sample project. See `docs/limitations.md` for what it won't do, and
`docs/privacy-and-data-handling.md` for how your content is (and isn't)
handled.

## For the publisher: what still needs to happen before submission

1. **Supply real publisher identity and URLs** for `plugin.json`:
   publisher name, support email, publisher website, homepage,
   repository URL (or remove the field), and real public
   website/privacy-policy/terms-of-service URLs. None of these should
   be invented — the placeholders are intentional until you provide
   real values.
2. **Stand up real public pages** for support, privacy policy, and
   terms of service before listing (specification §12 requires this;
   do not use placeholder or invented URLs in a public listing).
3. **Add the referenced image assets**: `assets/icon.png` and
   `assets/logo.png` (and any screenshots) — `plugin.json` references
   these paths but the files aren't in the repo yet.
4. **Choose and add a real LICENSE.** The current `LICENSE` file is a
   placeholder explaining that this decision is still open — it is not
   a valid license grant as written.
5. **Re-verify current platform packaging requirements** at
   `https://developers.openai.com/plugins/build/plugins` and
   `https://developers.openai.com/plugins/deploy/submission` (and the
   submission-errors reference page) immediately before submitting —
   platform documentation changes, and the notes in
   `docs/CONTINUITY.md` are from a specific past session, not a live
   source.
6. **Resolve all automated validation errors** on the actual submission
   portal once the above are in place.
7. **Test installation and usage** on the real supported surfaces and
   representative plans/regions before telling anyone it's available.
8. **After approval, publish and verify the public listing URL** before
   sharing it anywhere.

See specification section 12 (`docs/AI_Story_Studio_Specification.md`)
for the complete distribution checklist, and `tests/known-limitations.md`
for the consolidated gap list (LIM-01 through LIM-04) with more detail
on each item above.

## Listing copy (draft, for when the above is ready)

- **Name:** AI Story Studio
- **Short description:** Turn your ideas into complete stories,
  screenplays, characters, storyboards and video-production prompts.
- **Keywords:** AI storytelling, story generator, screenplay writer,
  character design, animation, storyboard, video scripts, creative
  writing.

Full listing copy, including the full description, is in specification
section 13.

## Version

See `CHANGELOG.md`. Current version: `1.0.0` (pre-release / not yet
submitted).
