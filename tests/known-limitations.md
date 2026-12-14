# Known Limitations — recorded 2026-12-14

Referenced from `acceptance-test-cases.md`. See `docs/limitations.md` for
the user-facing version of the limitations that matter to someone using
the finished plugin (not the publisher-facing ones below).

## LIM-01 — Publisher identity: mostly resolved; two URLs still outstanding
**Resolved this session:** `plugin.json`'s `author.name` (Abhishek
Thakur), `author.email`, `author.url`, `homepage`, and
`extensions.com.openai.websiteURL` now hold real, user-provided values
(https://www.abhix.in/). No `repository` field is set — none was given,
and the field is optional under the schema, so it was omitted rather
than left as a placeholder.

**Still outstanding:** `extensions.com.openai.privacyPolicyURL` and
`termsOfServiceURL` remain `REPLACE_WITH_...` placeholders. The page
*content* is now drafted (`docs/privacy-policy-page.md`,
`docs/terms-of-service-page.md`), but neither is published at a real
URL yet — that step (hosting + confirming the URL) is the publisher's
to do, then the two `plugin.json` fields can be filled in.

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

## LIM-03 — Listing materials drafted; policy pages drafted but not published
Spec §13's listing copy (name, descriptions, keywords) exists only inside
the specification document, not as a standalone listing file. Publisher
identity is now known (LIM-01), and privacy-policy/terms-of-service page
*text* now exists (`docs/privacy-policy-page.md`,
`docs/terms-of-service-page.md`), but neither has been published at a
real public URL. Required before public listing per spec §12 and likely
for OpenAI Platform identity verification too.

## LIM-04 — "Needs review" downstream-flagging mechanism not exercised end-to-end
The sample project (`examples/sample-short-animation-project/`) was built
with no post-approval revisions, so while every skill's `SKILL.md`
documents the flagging behavior (a character/scene/frame change should
flag dependent downstream assets as "needs review" rather than silently
regenerating them), the sample project itself never triggers this path.
`tests/regression-checklist.md` RT-01 exercises this directly as a
written walkthrough against the sample project's actual files, to close
this gap without modifying the approved sample itself.
