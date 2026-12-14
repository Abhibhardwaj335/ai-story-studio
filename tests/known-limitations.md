# Known Limitations — recorded 2026-12-14

Referenced from `acceptance-test-cases.md`. See `docs/limitations.md` for
the user-facing version of the limitations that matter to someone using
the finished plugin (not the publisher-facing ones below).

## LIM-01 — Publisher identity fields are placeholders
`plugin.json`'s `author.name`, `author.email`, `author.url`, `homepage`,
`repository`, and the three `extensions.com.openai` URL fields
(`websiteURL`, `privacyPolicyURL`, `termsOfServiceURL`) are still literal
`REPLACE_WITH_...` strings. These must be supplied by the publisher (real
values, not invented ones) before the package is submission-ready. Not
something this session can resolve — flagged for the user.

## LIM-02 — Platform packaging requirements re-verified this session; one real defect found and fixed, one prior claim corrected
Re-verified in session 3 (2026-12-14) via live web search and a direct
fetch of the Agent Plugins 1.0.0 schema
(`https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`).

Two findings:
1. **Real defect, now fixed:** the schema is closed
   (`"additionalProperties": false`), and `"skills": "./skills/"` — which
   session 2 added to `plugin.json` — is not an allowed key. It has been
   removed. The remaining fields (`$schema`, `name`, `version`,
   `description`, `author`, `homepage`, `repository`, `license`,
   `keywords`, `extensions`) are all within the schema's allowed set.
2. **Prior claim corrected, not confirmed:** session 2 stated that
   website/support/privacy/terms URLs are optional for skills-only ZIP
   submissions. This session's search results instead showed these URLs
   listed as part of OpenAI's general developer/business identity
   verification requirement for public submissions, without a clear
   skills-only exemption. Treat session 2's claim as **unconfirmed** —
   plan for these URLs to be required, and verify the exact scope
   directly in the live submission portal
   (`https://platform.openai.com/plugins`) at submission time rather
   than trusting either session's notes.

Platform documentation can still change again before actual submission —
re-verify once more immediately before that step, per the spec's own
instruction.

## LIM-03 — Listing materials and policy pages not yet created
Spec §13's listing copy (name, descriptions, keywords) exists only inside
the specification document, not as a standalone listing file. No real
public support/privacy/terms pages exist. Required before public listing
per spec §12; intentionally deferred until publisher identity (LIM-01) is
known, since the pages' content depends on who the publisher is.

## LIM-04 — "Needs review" downstream-flagging mechanism not exercised end-to-end
The sample project (`examples/sample-short-animation-project/`) was built
with no post-approval revisions, so while every skill's `SKILL.md`
documents the flagging behavior (a character/scene/frame change should
flag dependent downstream assets as "needs review" rather than silently
regenerating them), the sample project itself never triggers this path.
`tests/regression-checklist.md` RT-01 exercises this directly as a
written walkthrough against the sample project's actual files, to close
this gap without modifying the approved sample itself.
