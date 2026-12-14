# AI Story Studio — Continuity Prompt

Last status check: 2026-12-14 (session 3). Paste the section below into a
new Claude session (with Desktop Commander / repo access to
`/Users/admin/abhi7435/dev/ai-story-studio`) to resume work exactly where
it left off.

---

## PROMPT TO PASTE

I'm continuing development of **AI Story Studio**, a skills-based plugin
(current platform format: Agent Plugins 1.0.0, submitted through OpenAI's
plugin portal at `platform.openai.com/plugins` as a "Skills only" plugin —
see Platform notes below) that turns a story idea into a full production
package (concept → characters → screenplay → scenes/shots → storyboard →
audio → video prompts → QA/export). The repo lives at
`/Users/admin/abhi7435/dev/ai-story-studio` — use Desktop Commander to read
and edit it directly. The full product/dev spec is at
`docs/AI_Story_Studio_Specification.md` in this repo — read it first for
complete requirements; the summary below is just a status snapshot.

**Done so far (as of session 3):**
- **All 8 skills complete** with `SKILL.md` + asset templates: `story-lab`,
  `character-studio`, `script-studio`, `scene-studio`, `visual-studio`,
  `audio-studio`, `video-production`, `quality-export`.
- `shared/global-rules.md` and `shared/project-bible-template.md` — complete.
- **End-to-end sample project** at
  `examples/sample-short-animation-project/` ("Pip and the Cloud Whale,"
  PRJ-001) — 15 files covering story concept through final export pack
  and a filled Project Bible, matching the canonical layout in spec §6.2.
- **Acceptance tests and regression checklist written and actually run**
  (not just drafted) — `tests/acceptance-test-cases.md`,
  `tests/regression-checklist.md`, `tests/known-limitations.md`. Result:
  6 of 8 acceptance tests pass outright, 1 passes with a documented
  limitation, 1 (listing/policy pages) not yet satisfied by design at
  this stage.
- `docs/user-guide.md`, `docs/privacy-and-data-handling.md`,
  `docs/limitations.md` — complete.
- Root `README.md`, `CHANGELOG.md` — complete. `LICENSE` — intentionally
  left as an explicit placeholder (publisher must choose a license; not
  invented on their behalf).
- `plugin.json` — **fixed a real schema violation this session**: removed
  a `"skills": "./skills/"` root field that is not permitted by the
  actual Agent Plugins 1.0.0 schema (see Platform notes — the schema's
  root object has `additionalProperties: false`). The manifest's
  remaining fields (`$schema`, `name`, `version`, `description`, `author`,
  `homepage`, `repository`, `license`, `keywords`, `extensions`) are all
  schema-valid. **Publisher-identity fields are still placeholders**
  (`REPLACE_WITH_PUBLISHER_NAME`, email, URLs, homepage, repository, and
  the three `extensions.com.openai` URL fields) — not ready to submit.

**Platform notes (re-verified via live web search + a schema fetch this
session, 2026-12-14, session 3 — this corrects session 2's notes):**
- The Agent Plugins 1.0.0 root `plugin.json` schema
  (`https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`) was
  fetched directly this session. It is a **closed schema**
  (`"additionalProperties": false`, `"required": ["$schema", "name"]`).
  The only allowed top-level keys are: `$schema`, `name`, `version`,
  `description`, `author` (object: `name`/`email`/`url` only, also
  closed), `homepage`, `repository`, `license`, `keywords`, `extensions`
  (open object, keyed by reverse-domain namespace, e.g. `com.openai`).
  **Correction from session 2:** the `"skills"` field isn't just
  "not required" — it is not a permitted key at all under this schema
  and has been removed from `plugin.json`. Skills are expected to be
  auto-discovered from the `skills/` directory by the client/portal, not
  declared via a manifest field.
- OpenAI's actual current submission flow runs through
  `platform.openai.com/plugins` (the "plugin submission portal"), not
  directly through the `developers.openai.com` docs pages (those are the
  documentation *about* the flow, linked from the portal). You create a
  plugin, choose submission type **"Skills only"** (vs. "With MCP"), and
  upload the ZIP.
- **Correction from session 2:** every public submission — including
  skills-only — appears to require a **verified developer or business
  identity** in the OpenAI Platform (individual or business
  verification, under organization settings), and real, public
  **website, support, privacy, and terms URLs that match the publisher**
  as part of that identity/listing verification. Session 2's note that
  these URLs were "optional for skills-only ZIPs" was **not confirmed**
  by this session's search results and should be treated as unverified
  — plan for these to be required, and re-confirm the exact scope
  (skills-only vs. MCP) directly in the portal at submission time rather
  than relying on either session's notes.
- Submitting also requires an organization role with **"Apps
  Management" write permission** (set in OpenAI Platform → organization
  → people → roles) before a plugin draft can even be created.
- The portal's "Skills only" path reads the skill bundle and runs a
  **"Scan Tools" / skill scan** that must finish successfully before
  submission — not something that can be verified from outside the
  portal; expect to address scan findings interactively at submission
  time.
- **Re-verify all of this again immediately before actual submission** —
  platform documentation changes, and even this session's correction may
  be superseded. Primary sources to re-check:
  `https://developers.openai.com/plugins/deploy/submission`,
  `https://developers.openai.com/plugins/build/plugins`, and the portal
  itself at `https://platform.openai.com/plugins`.

**Not started yet / still open:**
- `plugin.json` publisher-identity fields — still placeholders; need
  real values from the user (do not invent them).
- Real public support/privacy/terms pages — don't exist yet; required
  before listing per spec §12, and now believed likely required for
  identity verification regardless of skills-only vs. MCP (see Platform
  notes correction above).
- `assets/icon.png` and `assets/logo.png` — referenced by `plugin.json`
  but not present in the repo.
- A real `LICENSE` — currently an explicit placeholder explaining the
  decision is the publisher's to make.
- OpenAI Platform organization setup: verified developer/business
  identity, and a role with "Apps Management" write access, must exist
  before a submission draft can be created — outside this repo, on the
  publisher's OpenAI Platform account.

**Git state:** all work through this session is committed. Latest
commits (most recent first) should include the sample project, the test
suite, the docs/README/CHANGELOG/LICENSE batch, and the `plugin.json`
schema fix — check `git log --oneline -10` to confirm before continuing.
Keep committing in logical chunks going forward.

**Please continue by, in order:**
1. Asking the user for real publisher name/email/URLs (and confirming
   whether they want a public support/privacy/terms page built, or
   already have one) — do this before touching `plugin.json`'s
   placeholder fields again.
2. Once real values are provided, fill them into `plugin.json` and
   re-validate the full file against the fetched schema (every key must
   be in the allowed set above; re-fetch the schema instead of trusting
   this note, in case it has changed).
3. Helping the user choose and write a real `LICENSE`.
4. Producing `assets/icon.png` / `assets/logo.png` if the user wants
   this session to attempt them, or confirming the user will supply
   their own.
5. Re-checking current official platform documentation and the actual
   submission portal (see Platform notes above) immediately before
   finalizing anything or making a submission-readiness claim — do not
   reuse this session's notes as a substitute for checking the live
   portal at submission time.
6. Committing the work in git as you go, in logical chunks.

Do not claim the plugin is published, publicly installable, or fully
submission-ready — publisher identity, real policy pages, icon/logo
assets, and a real license are all still outstanding, and platform
requirements must be re-confirmed live at submission time.

---

## Reference

- Full specification: `docs/AI_Story_Studio_Specification.md` (saved in
  this repo from the uploaded spec on 2026-12-14).
- Proposed package layout and all functional requirements: see spec
  sections 2, 5, 6, 10, and 15 (acceptance criteria).
- `tests/known-limitations.md` has the consolidated, itemized gap list
  (LIM-01 through LIM-04) referenced throughout this document.
