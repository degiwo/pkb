# Changelog

Format: `- [L1-L4] change. Why.` Experiments also state hypothesis and result.

## 2026-12-19 (5)
- [L3] Claude Code permissions in claude/settings.json, merged by
  install.sh: deny reading .env, keys and ~/.ssh; ask before git push and
  gh pr create/merge. Why: enforced by the tool, also in bypass mode,
  instead of relying on the prompt. Prompt rules stay for other agents.

## 2026-12-19 (4)
- [L2] Add OBSERVATIONS.md; agents record recurring corrections there
  instead of only suggesting changes in the session; monthly review in
  README. Why: suggestions not approved right away were lost, and
  "recurring" was not measurable.
- Agents may also commit OBSERVATIONS.md locally, like any other local
  commit. Why: push is the gate to the public repo, so no exception to the
  commit rule is needed.

## 2026-12-19 (3)
- [L2] Keep changes minimal and focused; mention other improvements instead
  of making them. Why: over-engineering and unrequested changes are a common
  agent failure; small diffs are easier to review.
- [L2] Add or update tests for new behavior and bug fixes. Why: the testing
  rule only required running existing tests, which says little about new code.

## 2026-12-19 (2)
- [L2] Follow project conventions; run formatter/linters/tests before done.
  Why: meet project standards without manual checks.
- [L1] Autonomy and approvals: local reversible work incl. commits without
  asking; ask for irreversible or shared actions; never touch secrets;
  fewer routine questions. Why: more autonomy with control over risky work.
- [L2] Suggest setup changes on recurring corrections. Why: grow the setup
  from real problems.

## 2026-12-19
- Initial setup.
- ASCII rule: narrowed to typographic Unicode. Language-specific characters
  and Unicode required by the content are allowed.
- Comment rule: broadened from "no ticket numbers" to "no change history in comments".
