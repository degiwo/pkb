# Global rules for all agents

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
