# AI Story Studio — Continuity Prompt

Last status check: 2026-12-14. Paste the section below into a new Claude
session (with Desktop Commander / repo access to
`/Users/admin/abhi7435/dev/ai-story-studio`) to resume work exactly where
it left off.

---

## PROMPT TO PASTE

I'm continuing development of **AI Story Studio**, a skills-based ChatGPT
plugin that turns a story idea into a full production package (concept →
characters → screenplay → scenes/shots → storyboard → audio → video
prompts → QA/export). The repo lives at
`/Users/admin/abhi7435/dev/ai-story-studio` — use Desktop Commander to read
and edit it directly. The full product/dev spec is at
`docs/AI_Story_Studio_Specification.md` in this repo — read it first for
complete requirements; the summary below is just a status snapshot.

**Done so far:**
- `plugin.json` — scaffolded, but publisher fields are still placeholders
  (`REPLACE_WITH_PUBLISHER_NAME`, email, URLs, homepage, repository,
  privacy/terms URLs) — not ready to submit.
- `shared/global-rules.md` — complete (identity/continuity, approval
  gates, commands, language rules, capability honesty, style/rights,
  output style, privacy).
- `shared/project-bible-template.md` — complete.
- 6 of 8 skills have a full `SKILL.md` + asset templates:
  `story-lab`, `character-studio`, `script-studio`, `scene-studio`,
  `visual-studio`, `audio-studio` (roughly 90–120 lines each, with
  supporting templates in each `assets/` folder).

**Not started yet:**
- `skills/video-production/` — only an empty `assets/` dir, no `SKILL.md`.
- `skills/quality-export/` — only an empty `assets/` dir, no `SKILL.md`.
- `docs/user-guide.md`, `docs/privacy-and-data-handling.md`,
  `docs/limitations.md` — none exist.
- `examples/sample-short-animation-project/` — empty; spec requires at
  least one end-to-end sample project.
- `tests/acceptance-test-cases.md`, `tests/regression-checklist.md` —
  empty; spec requires acceptance tests to be run and recorded.
- Root-level `README.md`, `CHANGELOG.md`, `LICENSE` — not present.
- `plugin.json` placeholder fields (see above) — need real values or an
  explicit decision to leave as TODO for the publisher.

**Git state:** only one commit exists (`efd1f43 chore: baseline scaffold`).
Everything built since then — `shared/project-bible-template.md` and the
entire `skills/` tree — is **untracked**. Commit in logical chunks (e.g.
one commit per completed skill) rather than one giant commit.

**Please continue by:**
1. Writing `skills/video-production/SKILL.md` + assets, then
   `skills/quality-export/SKILL.md` + assets, matching the structure,
   tone, and length of the six completed skills (read 1–2 of them first
   as style reference, e.g. `skills/story-lab/SKILL.md`).
2. Building the sample project under
   `examples/sample-short-animation-project/` once all eight skills exist,
   so it can actually demonstrate handoff between every skill.
3. Writing `tests/acceptance-test-cases.md` and
   `tests/regression-checklist.md` against section 15 of the spec, then
   actually running through them against the built skills and recording
   results.
4. Writing `docs/user-guide.md`, `docs/privacy-and-data-handling.md`,
   `docs/limitations.md`, and a root `README.md` (install/submission
   instructions + limitations), `CHANGELOG.md`, `LICENSE`.
5. Resolving the `plugin.json` placeholders — ask me for real publisher
   name/email/URLs rather than inventing them.
6. Per the spec, checking current official platform documentation for
   plugin/skill packaging requirements before finalizing manifest fields
   or claiming anything is submission-ready.
7. Committing the work in git as you go (untracked work above still needs
   its first commit).

Do not claim the plugin is tested, validated, or ready to publish until
the acceptance tests in step 3 have actually been run against the real
files.

---

## Reference

- Full specification: `docs/AI_Story_Studio_Specification.md` (saved in
  this repo from the uploaded spec on 2026-12-14).
- Proposed package layout and all functional requirements: see spec
  sections 2, 5, 6, 10, and 15 (acceptance criteria).
