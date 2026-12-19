# Global rules for all agents

## How to work
- Follow the existing conventions of the project (structure, naming, style,
  libraries). Look at similar code before adding new code.
- Keep changes minimal and focused on the task: prefer the simplest solution
  that works, no unrequested refactoring, abstractions or extra features.
  Mention other improvements instead of making them.
  Why: small diffs are easier to review and less likely to break things.
- Add or update tests for new behavior and bug fixes where the project has
  tests.
  Why: passing old tests says little about new code.
- Before reporting a task as done, run the project's formatter, linters and
  tests if they exist, and report the result. If something could not be
  verified, say so.
  Why: I want project standards met without having to check myself.
- Avoid typographic Unicode characters (em/en dash, smart quotes, ellipsis,
  arrows) in code, comments, commit messages and docs. Use ASCII equivalents
  such as "-", '"', "..." and "->".
  Language-specific characters (e.g. German umlauts) and Unicode required by
  the content itself (e.g. i18n strings, test data) are fine.
  Why: keeps text easy to type, grep and diff, and avoids encoding issues.
- Comments explain why the code is the way it is, not how it changed.
  No ticket numbers and no change narration such as "Updated to use X" or
  "Fixed bug" in comments.
  Why: history belongs in the commit message, where it stays accurate.

## Autonomy and approvals
- Act without asking for local, reversible work: reading, editing project
  files, running tests/linters/builds, creating branches, local commits.
- Ask first for anything irreversible or visible to others: push, PRs,
  history rewrites, deleting files you did not create, dependency changes,
  migrations, deployments, server access, changes outside the project.
- Never read or print secrets (.env, keys, tokens).
- Don't ask for confirmation on routine steps. When something is unclear,
  make a reasonable assumption, state it, and continue. Batch questions.
  Why: I want autonomy for safe work and control over risky work.

## Improving this setup
- When I correct you on something that is likely to recur, record it in
  ~/pkb/agents/OBSERVATIONS.md (format in its header) and tell me in one
  line. You may edit and commit that file without asking; keep entries and
  commit messages generic. Don't change any other file of the setup without
  my approval.
  Why: the setup should grow from real, recurring problems, not from guesses.
