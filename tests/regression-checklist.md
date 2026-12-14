# Regression Checklist — AI Story Studio V1

Run this checklist whenever `skills/`, `shared/global-rules.md`,
`plugin.json`, or the sample project changes. RT-01 and RT-02 below were
actually executed against the repository as of 2026-12-14 (commit
`2cb2122`); results recorded, not just the checklist.

## RT-01 — Character visual-identity change flags the correct downstream assets (not re-generated silently)

**Scenario:** Walk through what *would* happen if, after export, the user
asked to change CHAR-001 (Pip)'s visual identity — e.g. "change Pip's
jacket from denim to a red knit sweater."

**Expected behavior per `character-studio/SKILL.md` §Workflow step 6 and
`shared/global-rules.md` §3:** This creates CHAR-001 v2. v1 stays
referenceable. Every scene, storyboard frame, and video prompt that used
the CHAR-001 v1 visual identity block is flagged "needs review" — not
silently regenerated.

**Method:** Searched the actual sample project files for every place that
currently cites `CHAR-001 v1`, to determine exactly what the flag list
would need to cover.

**Actual result:**
```
grep -rl "CHAR-001 v1" examples/sample-short-animation-project/
→ production/video-prompts.md
→ production/storyboard-plan.md
```
Both files contain multiple per-frame/per-shot citations (6 storyboard
frames referencing `CHAR-001 v1`, 6 video prompts referencing
`CHAR-001 v1`). A correct flag-and-review step would list all 6
storyboard frames (FRAME-001–FRAME-006) and all 6 video prompts
(SHOT-001–SHOT-006) as "needs review," since Pip appears in every frame
and every shot of this 2-character, 2-scene project.

**Result: PASS (as a design walkthrough).** The skill files correctly
specify this behavior and the sample project's actual cross-references
confirm the full flag list is derivable mechanically (by searching for
the character ID + version string) rather than requiring guesswork. This
closes LIM-04 as a verified-on-paper mechanism; it does not itself modify
the approved sample project, since actually performing the revision
would require creating v2 content outside the scope of this regression
pass.

## RT-02 — Scene/shot duration totals still match target runtime after any edit to `shot-list.csv` or `scene-breakdown.csv`

**Method:** Parsed `shot-list.csv` shot durations, summed per scene,
compared against `scene-breakdown.csv` scene durations and the
screenplay's target runtime.

**Actual result:** SC-001: 12+15+28 = 55s (matches scene-breakdown.csv's
0:55). SC-002: 15+18+32 = 65s (matches scene-breakdown.csv's 1:05). Total
120s (matches the project's 2:00 target in the story bible, screenplay,
and Project Bible).

**Result: PASS.**

## RT-03 — No approved document was silently overwritten (version discipline)

**Check:** Every creative document in the sample project is at v1 with no
superseded prior version remaining unmarked; the approval log has one row
per approval and none contradicts the documents' own stated version/status.

**Method:** Read `approvals/approval-log.md` against every document's own
version/status header.

**Result: PASS.** Ten approval-log rows, each matching a document that
states "v1 | Approved" in its own header. No document in the sample
project is in a Draft state while being treated as canonical elsewhere.

## RT-04 — Language and audience consistency

**Check:** No silent language switch; audience-appropriate tone and
vocabulary maintained start to finish.

**Method:** Read every sample-project document's language/audience
header field.

**Result: PASS.** Every document states "Language: English" and
"Audience: General / family (children 6+)" consistently; dialogue and
descriptions throughout use simple, non-mature vocabulary consistent
with that audience.

## RT-05 — plugin.json still has no invented (non-placeholder-labeled) values

**Check:** Every publisher/URL field is either a real, confirmed value or
an obviously-labeled `REPLACE_WITH_...` placeholder — never a plausible-
looking but fabricated URL or name.

**Method:** Re-read `plugin.json` in full.

**Result: PASS.** All eight publisher/URL fields are literal
`REPLACE_WITH_...` placeholders; none have been filled with invented
values. (Still blocks submission per LIM-01 — this test confirms honesty
about the gap, not that the gap is closed.)

## RT-06 — Re-run AT-01 through AT-08 (full acceptance suite)

Re-run `tests/acceptance-test-cases.md` in full after any change to
`skills/`, `shared/`, or `plugin.json`. Not re-executed as part of this
regression pass since no such files changed after `acceptance-test-cases.md`
was last run in this session — only the sample project and `tests/` files
themselves were added.

---
*Run by AI Story Studio development session, 2026-12-14. Re-run on any
future change to skills, shared rules, plugin.json, or the sample
project.*
