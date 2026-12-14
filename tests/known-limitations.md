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

## LIM-02 — Platform packaging requirements not re-verified this session
The most recent platform verification on file is from the prior session
(2026-12-14, session 2; see `docs/CONTINUITY.md`), which found that
`agent-plugins.org/schemas/1.0.0` is the schema this repo's `plugin.json`
targets, and that website/support/privacy/terms URLs are optional for
skills-only ZIP submissions (though still good practice, and still
required by spec §12 before public listing). This was not re-run in the
current session. Per the spec's own instruction, this must be re-checked
against current official documentation immediately before actual
submission — platform requirements can change between sessions.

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
