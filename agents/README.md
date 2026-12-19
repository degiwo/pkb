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

## Layout
- `AGENTS.md` - global rules, loaded by all agents
- `CHANGELOG.md` - what changed and why
- `install.sh` - links the files into place

## Install

    ./install.sh

Creates symlinks (existing files are backed up with a timestamp suffix):
- `~/.claude/CLAUDE.md` -> `AGENTS.md`
- `~/.copilot/copilot-instructions.md` -> `AGENTS.md`

## Verify
- Claude Code: run `/memory` and check that `~/.claude/CLAUDE.md` is listed.
- Copilot CLI: start `copilot` and ask it to quote its custom instructions.

## Review
After switching to a new model, and otherwise every few months:
- For each rule: is the reason still valid? Does the model still need it?
- Remove what is no longer needed and log the change in CHANGELOG.md.
