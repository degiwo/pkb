# agents

My personal, evolving setup for AI coding agents (Claude Code, GitHub Copilot CLI).

This repo is public: no secrets, no employer-internal information.

## Principles
- Minimal: as few rules, files and skills as possible.
- Evolve, don't perfect: the setup is never finished.
- Evidence-driven: add a rule only for a recurring problem, remove it when it no longer helps.
- Tool-agnostic core: shared rules live in AGENTS.md, tool-specific files only when needed.
- Traceable: every change is committed and explained in CHANGELOG.md.
- Controlled autonomy: agents work independently but ask before critical or irreversible actions.

## Layers
Every change to this setup belongs to one layer. Layers differ in how often
they change, which tells you what to re-test after a model switch.

| Layer | Content | Changes | Lives in |
|---|---|---|---|
| L1 Principles | safety, privacy, quality, approvals | rarely | `AGENTS.md` |
| L2 Instructions | how to work: conventions, testing, communication | from experience | `AGENTS.md`, later `skills/` |
| L3 Model optimization | prompting, context, tool- or model-specific tweaks | often | tool-specific files, later `claude/`; mark with model and date |
| L4 Experiments | trying changes to L1-L3 | continuously | git branch `exp/...` + CHANGELOG entry |

Rules of thumb:
- Add a rule only for a real, recurring problem.
- Prefer deterministic enforcement (linters, tests, tool permissions) over prompt rules.
- Do not repeat what the tools already do by default.
- Project-specific rules belong in the project repo, not here.

## Files
- `AGENTS.md` - global rules, loaded by all agents
- `OBSERVATIONS.md` - recurring problems, evidence for future rules
- `CHANGELOG.md` - what changed and why
- `claude/settings.json` - Claude Code permissions (deny secrets, ask before push/PR)
- `claude/merge_settings.py` - merges `claude/settings.json` into `~/.claude/settings.json`
- `install.sh` - links and merges the files into place

## Install

    ./install.sh

Creates symlinks (existing files are backed up with a timestamp suffix):
- `~/.claude/CLAUDE.md` -> `AGENTS.md`
- `~/.copilot/copilot-instructions.md` -> `AGENTS.md`

Merges `claude/settings.json` into `~/.claude/settings.json` (backup first).
That file is not linked because Claude Code and other tools write to it.
Lists are only extended: to remove a rule, delete it in both places.

## Verify
- Claude Code: run `/memory` and check that `~/.claude/CLAUDE.md` is listed.
- Copilot CLI: start `copilot` and ask it to quote its custom instructions.

## Review
Monthly, go through `OBSERVATIONS.md`:
- Seen several times: turn into a rule (or better, a deterministic check)
  and log it in CHANGELOG.md.
- One-off or no longer relevant: remove it.
- Before pushing, check that new entries and commit messages are generic
  (public repo): `git log -p origin/main..`

After switching to a new model, and otherwise every few months:
- For each rule: is the reason still valid? Does the model still need it?
- Remove what is no longer needed and log the change in CHANGELOG.md.
