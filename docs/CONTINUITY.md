# AI Story Studio — Continuity Prompt

Last status check: 2026-12-14 (session 2). Paste the section below into a
new Claude session (with Desktop Commander / repo access to
`/Users/admin/abhi7435/dev/ai-story-studio`) to resume work exactly where
it left off.

---

## PROMPT TO PASTE

I'm continuing development of **AI Story Studio**, a skills-based plugin
(current platform format: Agent Plugins / OpenAI plugin portal, skills-only
track — see Platform notes below) that turns a story idea into a full
production package (concept → characters → screenplay → scenes/shots →
storyboard → audio → video prompts → QA/export). The repo lives at
`/Users/admin/abhi7435/dev/ai-story-studio` — use Desktop Commander to read
and edit it directly. The full product/dev spec is at
`docs/AI_Story_Studio_Specification.md` in this repo — read it first for
complete requirements; the summary below is just a status snapshot.

**Done so far:**
- `plugin.json` — scaffolded against the correct current schema
  (`agent-plugins.org/schemas/1.0.0`), but publisher fields are still
  placeholders (`REPLACE_WITH_PUBLISHER_NAME`, email, URLs, homepage,
  repository, privacy/terms URLs) — not ready to submit.
- `shared/global-rules.md` and `shared/project-bible-template.md` — complete.
- **All 8 of 8 skills** now have a full `SKILL.md` + asset templates:
  `story-lab`, `character-studio`, `script-studio`, `scene-studio`,
  `visual-studio`, `audio-studio`, `video-production`, `quality-export`
  (roughly 90–130 lines each, with supporting templates in each `assets/`
  folder, consistent structure/tone/handoffs across all eight).

**Platform notes (verified via web search this session, 2026-12-14):**
- The current OpenAI plugin platform supports skills-only plugins with a
  root `plugin.json` using the Agent Plugins schema
  (`https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`) — this
  repo's `plugin.json` already matches that schema.
- Portable packages auto-discover skills from the root `skills/`
  directory; the manifest's `"skills": "./skills/"` field is not required
  by the schema (harmless to keep, but could be dropped).
- For **skills-only ZIP submissions**, website/support/privacy/terms URLs
  are listed as optional (they're required for remote-MCP submissions,
  not plain skills-only ZIPs) — though real pages are still good practice
  and section 12 of the spec still calls for them before public listing.
  Verify current requirements again at submission time, as this changes.
- The submission portal also accepts `.codex-plugin/plugin.json`,
  `.agent-plugin/plugin.json`, or `.claude-plugin/plugin.json` as
  alternate manifest locations — not needed here since root `plugin.json`
  already uses a supported schema.
- Re-verify all of this against
  https://developers.openai.com/plugins/build/plugins and
  https://developers.openai.com/plugins/deploy/submission (and the
  submission-errors reference page) immediately before actual submission,
  since this platform's docs change.

**Not started yet:**
- `docs/user-guide.md`, `docs/privacy-and-data-handling.md`,
  `docs/limitations.md` — none exist.
- `examples/sample-short-animation-project/` — directory exists but is
  empty; spec requires at least one end-to-end sample project
  demonstrating handoff between every skill.
- `tests/acceptance-test-cases.md`, `tests/regression-checklist.md` —
  don't exist; spec requires acceptance tests to be written AND actually
  run against the built skills, with results recorded.
- Root-level `README.md`, `CHANGELOG.md`, `LICENSE` — not present.
- `plugin.json` placeholder fields (see above) — still need real values
  from the user, or an explicit decision to leave as TODO for the
  publisher at submission time.

**Git state:** all work through the 8 completed skills is committed
(latest: `6344fe5 feat: add video-production and quality-export skills
(all 8 skills now complete)`). Nothing is untracked as of this writing.
Keep committing in logical chunks going forward.

**Please continue by, in order:**
1. Building the sample project under
   `examples/sample-short-animation-project/`, now that all eight skills
   exist, so it demonstrates actual handoff through every stage (story →
   character → script → scene/shot → storyboard → audio → video prompts
   → QA/export) using the real templates from each skill's `assets/`.
2. Writing `tests/acceptance-test-cases.md` and
   `tests/regression-checklist.md` against spec section 15, then actually
   running through them against the built skills/sample project and
   recording real results (not just writing the test list).
3. Writing `docs/user-guide.md`, `docs/privacy-and-data-handling.md`
   (reflecting shared/global-rules.md §9 and spec §14 — no external data
   transmission, no publisher-controlled storage), `docs/limitations.md`,
   and a root `README.md` (install/submission instructions + limitations
   + the platform notes above), `CHANGELOG.md`, `LICENSE`.
4. Asking the user for real publisher name/email/URLs for `plugin.json`
   rather than inventing them — do this before claiming the manifest is
   submission-ready.
5. Re-checking current official platform documentation (see Platform
   notes above) immediately before finalizing manifest fields or making
   any submission-readiness claim.
6. Committing the work in git as you go, in logical chunks.

Do not claim the plugin is tested, validated, or ready to publish until
the acceptance tests in step 2 have actually been run against the real
files.

---

## Reference

- Full specification: `docs/AI_Story_Studio_Specification.md` (saved in
  this repo from the uploaded spec on 2026-12-14).
- Proposed package layout and all functional requirements: see spec
  sections 2, 5, 6, 10, and 15 (acceptance criteria).
