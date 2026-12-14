# Changelog

All notable changes to this package are recorded here. Versioning
follows semantic versioning (`MAJOR.MINOR.PATCH`) once published; this
package has not yet been submitted or published (see `README.md` —
"Current status").

## [Unreleased]

Nothing yet beyond `1.0.0`'s pre-release content below.

## [1.0.0] — in development, not yet submitted

### Added
- `plugin.json` manifest scaffold (publisher fields still placeholders).
- `shared/global-rules.md` and `shared/project-bible-template.md`.
- All 8 skills, each with a complete `SKILL.md` and supporting
  `assets/` templates: story-lab, character-studio, script-studio,
  scene-studio, visual-studio, audio-studio, video-production,
  quality-export.
- End-to-end sample project: `examples/sample-short-animation-project/`
  ("Pip and the Cloud Whale," PRJ-001) — a complete 2-minute project
  demonstrating handoff through every skill, from story concept to a
  final production pack and filled Project Bible.
- `tests/acceptance-test-cases.md` and `tests/regression-checklist.md`
  — written against specification section 15, and actually run against
  this repository with recorded results (not just a test list).
- `tests/known-limitations.md` — consolidated publisher-facing gap list.
- `docs/user-guide.md`, `docs/privacy-and-data-handling.md`,
  `docs/limitations.md`.
- Root `README.md`, this `CHANGELOG.md`, and a placeholder `LICENSE`.

### Changed (session 3)
- Fixed a real schema violation in `plugin.json`: removed a `"skills"`
  field not permitted by the Agent Plugins 1.0.0 manifest schema
  (verified by fetching the schema directly).
- Filled in real publisher identity in `plugin.json`: author name
  (Abhishek Thakur), email, website/homepage (https://www.abhix.in/).
- Chose MIT as the license; added real `LICENSE` text.

### Changed (session 4)
- Published the privacy-policy and terms-of-service pages at real
  public URLs: https://www.abhix.in/ai-story-studio/privacy and
  https://www.abhix.in/ai-story-studio/terms (hosted as static pages
  under `abhix-portfolio/public/ai-story-studio/`, deployed via that
  repo's existing S3 + CloudFront `scripts/deploy.sh`).
- `plugin.json`'s `privacyPolicyURL` and `termsOfServiceURL` updated
  from placeholders to the live URLs above.

### Known gaps before this can be submitted
See `README.md` ("For the publisher: what still needs to happen before
submission") and `tests/known-limitations.md` for the full list — a
pre-submission re-check of current platform packaging requirements,
and real screenshots if the listing wants them.
